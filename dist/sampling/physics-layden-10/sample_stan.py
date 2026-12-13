#!/usr/bin/env python3
"""Ten-spin Ising chain — standalone Stan NUTS sampler.

Setup (Python, C++ compiler and make required):
    python -m pip install cmdstanpy==1.3.2
    python -c "import cmdstanpy; cmdstanpy.install_cmdstan()"
Run:
    python sample_stan.py --draws 1000 --warmup 1000 --seed 42 --output samples.csv

Contains the complete Stan model and fixed catalogue inputs. No repository checkout needed.
Samples are MCMC output, not certified independent/reference draws. Inspect the
saved CmdStan diagnostics and compare chains before scientific use; difficult
geometry and mode trapping are intentional features of these targets.
Coefficient attribution: David Layden (2023), Quantum-enhanced Markov chain Monte Carlo,
Zenodo v1, https://doi.org/10.5281/zenodo.7799889, CC BY 4.0
https://creativecommons.org/licenses/by/4.0/
Changes: coefficients transcribed to eight decimal places, transformed to an
auxiliary Gaussian representation; original spins reconstructed conditionally.
No endorsement by the original author is implied.
Source: https://doi.org/10.1038/s41586-023-06095-4
Fixed ten spins on an open line, ten fields and nine unequal bonds, T=0.1. Archived energy convention E=sᵀJs+sᵀh, J strictly upper triangular, bit 0 is +1.
"""
import argparse
from pathlib import Path
import json
import numpy as np
from cmdstanpy import CmdStanModel

DATA = {'D': 10, 'b': [4.7921821, 1.0207621, -4.780673, -3.9407213000000003, 1.5239486999999998, 4.4938277, 9.1715616, 7.3303354, 4.0145444, 5.591518300000001], 'L': [[4.41484410583102, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [-2.2451767632991455, 3.8013194788563185, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 2.2212310612051955, 3.815361195421495, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, -2.1765670600113616, 3.8410160520446146, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 2.4932471695613643, 3.643427923023199, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, -2.821922655593188, 3.3952320987880618, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 3.6807263940691457, 2.437847757919604, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 3.349262673797068, 2.8763323905106333, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -3.203648448420146, 3.0376775829119995, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 3.6670915513427964, 2.4583099952734155]]}
STAN = 'data {\n  int<lower=10,upper=10> D;\n  vector[D] b;\n  matrix[D,D] L;\n}\nparameters { vector[D] z; }\nmodel {\n  vector[D] eta=b+L*z;\n  target+=std_normal_lpdf(z);\n  for(i in 1:D) target+=log_sum_exp(eta[i],-eta[i]);\n}\n\ngenerated quantities {\n  array[D] int spin;\n  vector[D] eta = b + L*z;\n  for (i in 1:D) spin[i] = 2*bernoulli_logit_rng(2*eta[i])-1;\n}\n'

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
        values = fit.stan_variable('spin'); names = [f'spin[{i+1}]' for i in range(DATA['D'])]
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
