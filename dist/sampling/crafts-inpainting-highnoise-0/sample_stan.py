#!/usr/bin/env python3
"""Gaussian-mixture inpainting — standalone Stan NUTS sampler.

Setup (Python, C++ compiler and make required):
    python -m pip install cmdstanpy==1.3.2
    python -c "import cmdstanpy; cmdstanpy.install_cmdstan()"
Run:
    python sample_stan.py --draws 1000 --warmup 1000 --seed 42 --output samples.csv

Contains the complete Stan model and fixed catalogue inputs. No repository checkout needed.
Samples are MCMC output, not certified independent/reference draws. Inspect the
saved CmdStan diagnostics and compare chains before scientific use; difficult
geometry and mode trapping are intentional features of these targets.
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC12456369/
10D three-component prior with means −5,0,+5 in every coordinate, weights .4,.3,.3; I, diagonal variance 1…2 and rotated covariance. Observe zero-based indices [0,1,2,4,5,6,7,9], independent noise SD 5. Archived trial 0 of 100 (fixed y).
"""
import argparse
from pathlib import Path
import json
import numpy as np
from cmdstanpy import CmdStanModel

DATA = {'D': 10, 'y': [1.6394025087356567, -4.562442779541016, 3.2823410034179688, -12.587349891662598, 4.277684211730957, -2.8516409397125244, 2.931307315826416, 0.7254118323326111], 'idx': [1, 2, 3, 5, 6, 7, 8, 10], 'weights': [0.4, 0.3, 0.3], 'means': [[-5.0, -5.0, -5.0, -5.0, -5.0, -5.0, -5.0, -5.0, -5.0, -5.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0]], 'precision': [[[1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0]], [[1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.8999999570846579, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.818181827048625, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.7499999776482589, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.69230770500454, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.6428571319093511, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.6000000143051151, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.5624999958090484, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.5294117795554828, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.5]], [[0.7226501991119447, -0.0050835737741200294, 0.03925320149923125, 0.0522112918170475, 0.07385422468097792, 0.018194478566598452, -0.008640202640854291, -0.09647019651248494, 0.06425280618329453, -0.030885126483870172], [-0.005083573774120027, 0.7590313434996477, -0.08918278289510316, -0.0026252067178126003, -0.017422384048011524, -0.033297354043423634, -0.024227871277981188, 0.058860849861634666, 0.007609737337268381, 0.0589561042108577], [0.03925320149923124, -0.08918278289510316, 0.6346681460916138, 0.04016589073724587, 0.05744267427435567, -0.003256036267552804, 0.0026912195319823006, -0.08133580282411682, 0.012620081156911458, -0.044096336213454386], [0.05221129181704749, -0.0026252067178126, 0.040165890737245864, 0.757124722378612, -0.04823820135012563, -0.06434999943008125, -0.06763991841159915, -0.03395508677173925, 0.06683187513308297, -0.0129982166429701], [0.07385422468097791, -0.017422384048011524, 0.057442674274355635, -0.04823820135012563, 0.6538867879004466, 0.02173643143657455, 0.08171003559471265, -0.10159053835692071, 0.059610815422008225, 0.004383086139739296], [0.01819447856659845, -0.033297354043423634, -0.0032560362675528045, -0.06434999943008124, 0.02173643143657455, 0.6642687597102326, -0.003481910498743471, 0.009513781095322481, 0.05826093250291942, 0.035762650198784995], [-0.008640202640854291, -0.024227871277981185, 0.0026912195319822984, -0.06763991841159915, 0.08171003559471264, -0.00348191049874347, 0.6893159240184549, -0.04537114894973317, 0.008069293040476003, 0.06963115968308901], [-0.09647019651248495, 0.05886084986163466, -0.08133580282411682, -0.03395508677173926, -0.10159053835692072, 0.009513781095322481, -0.04537114894973317, 0.7255802817507633, -0.04097433634784559, -0.0641626056254215], [0.06425280618329453, 0.007609737337268381, 0.012620081156911456, 0.06683187513308297, 0.05961081542200823, 0.05826093250291942, 0.008069293040476004, -0.0409743363478456, 0.634092604119594, -0.042622917576531964], [-0.030885126483870172, 0.058956104210857695, -0.04409633621345438, -0.012998216642970104, 0.004383086139739295, 0.03576265019878499, 0.06963115968308901, -0.0641626056254215, -0.04262291757653197, 0.7546400482888521]]], 'logdet': [0.0, 3.818596552823923, 3.8185960542387227]}
STAN = 'data {\n  int<lower=10,upper=10> D;\n  vector[8] y;\n  array[8] int<lower=1,upper=D> idx;\n  simplex[3] weights;\n  array[3] vector[D] means;\n  array[3] matrix[D,D] precision;\n  vector[3] logdet;\n}\nparameters { vector[D] z; }\nmodel {\n  vector[3] log_parts = log(weights) - 0.5 * logdet;\n  for (j in 1:3)\n    log_parts[j] -= 0.5*quad_form(precision[j], z-means[j]);\n  target += log_sum_exp(log_parts) + normal_lpdf(y | z[idx], 5);\n}\n'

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
