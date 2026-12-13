#!/usr/bin/env python3
"""Two-storey stiffness — standalone Stan NUTS sampler.

Setup (Python, C++ compiler and make required):
    python -m pip install cmdstanpy==1.3.2
    python -c "import cmdstanpy; cmdstanpy.install_cmdstan()"
Run:
    python sample_stan.py --draws 1000 --warmup 1000 --seed 42 --output samples.csv

Contains the complete Stan model and fixed catalogue inputs. No repository checkout needed.
Samples are MCMC output, not certified independent/reference draws. Inspect the
saved CmdStan diagnostics and compare chains before scientific use; difficult
geometry and mode trapping are intentional features of these targets.
Source: https://doi.org/10.1061/(ASCE)0733-9399(2002)128:4(380)
Two measured frequencies 3.13 and 9.83 Hz, masses 16,500 and 16,100 kg, nominal storey stiffness 29.7 MN/m. Independent lognormal multipliers x₁,x₂ with physical-space modes 1.3 and 0.8, both SD 1. ERA example fixes level i=9 (relative squared-frequency-error variance 1/256).
"""
import argparse
from pathlib import Path
import json
import numpy as np
from cmdstanpy import CmdStanModel

DATA = {'D': 2, 'model_id': 18, 'N': 4, 'dat': [0.5102367348338778, 0.4978679246209648, 0.16957768617312424, 0.6266747461700798], 'bounded': 0, 'lower_box': [0.0, 0.0], 'upper_box': [1.0, 1.0]}
STAN = 'functions {\n  real physical_kernel(vector x, int model_id, vector dat) {\n    int D = rows(x);\n    real k=29.7e6; real m1=16500; real m2=16100;\n    real t=k/m1*(exp(x[1])+(1+m1/m2)*exp(x[2]));\n    real d=square(k)/(m1*m2)*exp(sum(x));\n    real high=(t+sqrt(square(t)-4*d))/2;\n    real low=d/high;\n    return -128*(square(low/square(2*pi()*3.13)-1)+square(high/square(2*pi()*9.83)-1))\n           -0.5*(square((x[1]-dat[1])/dat[2])+square((x[2]-dat[3])/dat[4]));\n  }\n}\ndata {\n  int<lower=1> D;\n  int<lower=18,upper=18> model_id;\n  int<lower=0> N;\n  vector[N] dat;\n  int<lower=0,upper=1> bounded;\n  vector[D] lower_box;\n  vector[D] upper_box;\n}\nparameters { vector[D] z; }\nmodel {\n  vector[D] x=z;\n  if (bounded) {\n    x=lower_box+(upper_box-lower_box) .* inv_logit(z);\n    target += sum(log(upper_box-lower_box)+log_inv_logit(z)+log1m_inv_logit(z));\n  }\n  target += physical_kernel(x,model_id,dat);\n}\n'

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
        values = np.exp(values); names = ['stiffness_multiplier[1]', 'stiffness_multiplier[2]']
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
