#!/usr/bin/env python3
"""Two Gaussian shells — standalone Stan NUTS sampler.

Setup (Python, C++ compiler and make required):
    python -m pip install cmdstanpy==1.3.2
    python -c "import cmdstanpy; cmdstanpy.install_cmdstan()"
Run:
    python sample_stan.py --draws 1000 --warmup 1000 --seed 42 --output samples.csv

Contains the complete Stan model and fixed catalogue inputs. No repository checkout needed.
Samples are MCMC output, not certified independent/reference draws. Inspect the
saved CmdStan diagnostics and compare chains before scientific use; difficult
geometry and mode trapping are intentional features of these targets.
Source: https://doi.org/10.1111/j.1365-2966.2009.14548.x
Feroz et al. §6.2; D=10 matches the released Fortran default. Uniform [−6,6]¹⁰; centers −3.5 and +3.5 on first axis, zero elsewhere. Each term is a Normal radial kernel of width 0.1 around radius 2 with prefactor (√(2π)0.1)^−1.
"""
import argparse
from pathlib import Path
import json
import numpy as np
from cmdstanpy import CmdStanModel

DATA = {'D': 10, 'model_id': 7, 'N': 0, 'dat': [], 'bounded': 1, 'lower_box': [-6.0, -6.0, -6.0, -6.0, -6.0, -6.0, -6.0, -6.0, -6.0, -6.0], 'upper_box': [6.0, 6.0, 6.0, 6.0, 6.0, 6.0, 6.0, 6.0, 6.0, 6.0]}
STAN = 'functions {\n  real physical_kernel(vector x, int model_id, vector dat) {\n    int D = rows(x);\n    real rest = dot_self(tail(x,D-1));\n    real a = sqrt(square(x[1]+3.5)+rest);\n    real b = sqrt(square(x[1]-3.5)+rest);\n    return log_sum_exp(-50*square(a-2),-50*square(b-2));\n  }\n}\ndata {\n  int<lower=1> D;\n  int<lower=7,upper=7> model_id;\n  int<lower=0> N;\n  vector[N] dat;\n  int<lower=0,upper=1> bounded;\n  vector[D] lower_box;\n  vector[D] upper_box;\n}\nparameters { vector[D] z; }\nmodel {\n  vector[D] x=z;\n  if (bounded) {\n    x=lower_box+(upper_box-lower_box) .* inv_logit(z);\n    target += sum(log(upper_box-lower_box)+log_inv_logit(z)+log1m_inv_logit(z));\n  }\n  target += physical_kernel(x,model_id,dat);\n}\n'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws', type=int, default=1000, help='Post-warmup draws per chain')
    parser.add_argument('--warmup', type=int, default=1000)
    parser.add_argument('--chains', type=int, default=4)
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--output', type=Path, default=Path('samples.csv'))
    args = parser.parse_args()
    if min(args.draws, args.chains, args.warmup, args.seed) < 1:
        parser.error('draws, chains, warmup and seed must be positive')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    work = args.output.parent / (args.output.stem + '_stan')
    work.mkdir(exist_ok=True)
    stan_file = work / 'model.stan'
    if not stan_file.exists() or stan_file.read_text() != STAN:
        stan_file.write_text(STAN)
    (work / 'data.json').write_text(json.dumps(DATA))
    model = CmdStanModel(stan_file=str(stan_file))
    fit = model.sample(data=DATA, chains=args.chains, parallel_chains=1,
                       iter_sampling=args.draws, iter_warmup=args.warmup,
                       seed=args.seed, inits=None, adapt_delta=0.9,
                       output_dir=str(work), show_progress=False)
    if True:
        values = fit.stan_variable('z')
        if DATA.get('bounded'):
            values = np.asarray(DATA['lower_box']) + (np.asarray(DATA['upper_box'])-DATA['lower_box']) * (0.5 + 0.5*np.tanh(values/2))
        names = [f'x[{i+1}]' for i in range(DATA['D'])]
    # CmdStanPy concatenates chains, with each chain's iterations contiguous.
    chain = np.repeat(np.arange(1, args.chains+1), args.draws)
    draw = np.tile(np.arange(1, args.draws+1), args.chains)
    np.savetxt(args.output, np.column_stack((chain, draw, values)), delimiter=',',
               header=','.join(['chain','draw'] + names), comments='')
    diagnostics = fit.diagnose()
    (work / 'diagnostics.txt').write_text(diagnostics)
    print(diagnostics)
    print(f'Saved {len(values)} draws to {args.output}; diagnostics in {work}')

if __name__ == '__main__':
    main()
