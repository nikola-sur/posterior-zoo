#!/usr/bin/env python3
"""Four-color Potts model — standalone Stan NUTS sampler.

Setup (Python, C++ compiler and make required):
    python -m pip install cmdstanpy==1.3.2
    python -c "import cmdstanpy; cmdstanpy.install_cmdstan()"
Run:
    python sample_stan.py --draws 1000 --warmup 1000 --seed 42 --output samples.csv

Contains the complete Stan model and fixed catalogue inputs. No repository checkout needed.
Samples are MCMC output, not certified independent/reference draws. Inspect the
saved CmdStan diagnostics and compare chains before scientific use; difficult
geometry and mode trapping are intentional features of these targets.
Source: https://arxiv.org/abs/2110.10801
576 sites, complete graph, q=4, β=1.64 in the R implementation. Count vector (k₁,…,k₄) has unnormalized mass 576! ∏ exp[1.64 kᵣ(kᵣ−1)/575]/kᵣ!.
"""
import argparse
from pathlib import Path
import json
import numpy as np
from cmdstanpy import CmdStanModel

DATA = {'D': 3, 'N': 576, 'beta': 1.64, 'Q': [[0.7071067811865475, 0.4082482904638631, 0.2886751345948129], [-0.7071067811865475, 0.4082482904638631, 0.2886751345948129], [0.0, -0.8164965809277261, 0.2886751345948129], [0.0, 0.0, -0.8660254037844387]]}
STAN = 'data {\n  int<lower=3,upper=3> D;\n  int<lower=2> N;\n  real<lower=0> beta;\n  matrix[4,D] Q;\n}\nparameters { vector[D] z; }\nmodel {\n  vector[4] field = sqrt(2*beta/(N-1))*(Q*z);\n  target += std_normal_lpdf(z) + N*(log_sum_exp(field)-log(4));\n}\n\ngenerated quantities {\n  array[N] int<lower=1,upper=4> color;\n  vector[4] field = sqrt(2*beta/(N-1))*(Q*z);\n  for (i in 1:N) color[i] = categorical_logit_rng(field);\n}\n'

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
        values = fit.stan_variable('color'); names = [f'color[{i+1}]' for i in range(DATA['N'])]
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
