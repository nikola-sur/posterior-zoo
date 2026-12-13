#!/usr/bin/env python3
"""Broken-symmetry φ⁴ field — standalone Stan NUTS sampler.

Setup (Python, C++ compiler and make required):
    python -m pip install cmdstanpy==1.3.2
    python -c "import cmdstanpy; cmdstanpy.install_cmdstan()"
Run:
    python sample_stan.py --draws 1000 --warmup 1000 --seed 42 --output samples.csv

Contains the complete Stan model and fixed catalogue inputs. No repository checkout needed.
Samples are MCMC output, not certified independent/reference draws. Inspect the
saved CmdStan diagnostics and compare chains before scientific use; difficult
geometry and mode trapping are intentional features of these targets.
Source: https://doi.org/10.1103/PhysRevD.108.114501
16×8 periodic real scalar lattice, λ=0.022, κ=0.5. Paper Eq. 32 gives S=Σₓ[(1−2λ)φₓ²+λφₓ⁴−2κΣμ φₓφₓ₊μ].
"""
import argparse
from pathlib import Path
import json
import numpy as np
from cmdstanpy import CmdStanModel

DATA = {'D': 128, 'V': 128, 'right': [2, 3, 4, 5, 6, 7, 8, 1, 10, 11, 12, 13, 14, 15, 16, 9, 18, 19, 20, 21, 22, 23, 24, 17, 26, 27, 28, 29, 30, 31, 32, 25, 34, 35, 36, 37, 38, 39, 40, 33, 42, 43, 44, 45, 46, 47, 48, 41, 50, 51, 52, 53, 54, 55, 56, 49, 58, 59, 60, 61, 62, 63, 64, 57, 66, 67, 68, 69, 70, 71, 72, 65, 74, 75, 76, 77, 78, 79, 80, 73, 82, 83, 84, 85, 86, 87, 88, 81, 90, 91, 92, 93, 94, 95, 96, 89, 98, 99, 100, 101, 102, 103, 104, 97, 106, 107, 108, 109, 110, 111, 112, 105, 114, 115, 116, 117, 118, 119, 120, 113, 122, 123, 124, 125, 126, 127, 128, 121], 'up': [9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 1, 2, 3, 4, 5, 6, 7, 8]}
STAN = 'data {\n  int<lower=1> D;\n  int<lower=1> V;\n  array[V] int<lower=1, upper=V> right;\n  array[V] int<lower=1, upper=V> up;\n}\ntransformed data {\n  if (D != V) reject("One real field value per lattice site is required.");\n}\nparameters {\n  vector[D] z;\n}\nmodel {\n  // Hopping convention of Nicoli et al. (2023), counting each positive bond once.\n  vector[D] z2 = square(z);\n  target += dot_product(z, z[right]) + dot_product(z, z[up])\n            - 0.956 * dot_self(z) - 0.022 * dot_self(z2);\n}\n'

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
