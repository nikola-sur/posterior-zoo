#!/usr/bin/env python3
"""Ten-dimensional Gaussian-mixture inpainting posterior.

Requires Python 3.12–3.15.
Install: python -m pip install "pymc==6.5.0"
Run: python sample_pymc.py --draws 1000 --warmup 1000 --chains 4 --seed 2026 --output samples.csv

Independent implementation of the exact catalogue instance.
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC12456369/
All numerical inputs are embedded; no archive or network download is needed.
Frozen trial 0 observations and precision matrices reproduce the catalogue instance. Covariance determinants are retained, so component weights are unchanged. New independent implementation; numeric inputs attributed to the original Crafts et al. deposit and catalogue provenance.
Numeric inputs: Crafts et al., https://doi.org/10.7910/DVN/0L5KGB
Dataset license: CC0 1.0, https://creativecommons.org/publicdomain/zero/1.0/
The dataset license was checked against official DataCite metadata.
"""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
import pymc as pm
import pytensor.tensor as pt


INPUT = {'D': 10, 'y': [1.6394025087356567, -4.562442779541016, 3.2823410034179688, -12.587349891662598, 4.277684211730957, -2.8516409397125244, 2.931307315826416, 0.7254118323326111], 'idx': [1, 2, 3, 5, 6, 7, 8, 10], 'weights': [0.4, 0.3, 0.3], 'means': [[-5.0, -5.0, -5.0, -5.0, -5.0, -5.0, -5.0, -5.0, -5.0, -5.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0]], 'precision': [[[1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0]], [[1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.8999999570846579, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.818181827048625, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.7499999776482589, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.69230770500454, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.6428571319093511, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.6000000143051151, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.5624999958090484, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.5294117795554828, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.5]], [[0.7226501991119447, -0.0050835737741200294, 0.03925320149923125, 0.0522112918170475, 0.07385422468097792, 0.018194478566598452, -0.008640202640854291, -0.09647019651248494, 0.06425280618329453, -0.030885126483870172], [-0.005083573774120027, 0.7590313434996477, -0.08918278289510316, -0.0026252067178126003, -0.017422384048011524, -0.033297354043423634, -0.024227871277981188, 0.058860849861634666, 0.007609737337268381, 0.0589561042108577], [0.03925320149923124, -0.08918278289510316, 0.6346681460916138, 0.04016589073724587, 0.05744267427435567, -0.003256036267552804, 0.0026912195319823006, -0.08133580282411682, 0.012620081156911458, -0.044096336213454386], [0.05221129181704749, -0.0026252067178126, 0.040165890737245864, 0.757124722378612, -0.04823820135012563, -0.06434999943008125, -0.06763991841159915, -0.03395508677173925, 0.06683187513308297, -0.0129982166429701], [0.07385422468097791, -0.017422384048011524, 0.057442674274355635, -0.04823820135012563, 0.6538867879004466, 0.02173643143657455, 0.08171003559471265, -0.10159053835692071, 0.059610815422008225, 0.004383086139739296], [0.01819447856659845, -0.033297354043423634, -0.0032560362675528045, -0.06434999943008124, 0.02173643143657455, 0.6642687597102326, -0.003481910498743471, 0.009513781095322481, 0.05826093250291942, 0.035762650198784995], [-0.008640202640854291, -0.024227871277981185, 0.0026912195319822984, -0.06763991841159915, 0.08171003559471264, -0.00348191049874347, 0.6893159240184549, -0.04537114894973317, 0.008069293040476003, 0.06963115968308901], [-0.09647019651248495, 0.05886084986163466, -0.08133580282411682, -0.03395508677173926, -0.10159053835692072, 0.009513781095322481, -0.04537114894973317, 0.7255802817507633, -0.04097433634784559, -0.0641626056254215], [0.06425280618329453, 0.007609737337268381, 0.012620081156911456, 0.06683187513308297, 0.05961081542200823, 0.05826093250291942, 0.008069293040476004, -0.0409743363478456, 0.634092604119594, -0.042622917576531964], [-0.030885126483870172, 0.058956104210857695, -0.04409633621345438, -0.012998216642970104, 0.004383086139739295, 0.03576265019878499, 0.06963115968308901, -0.0641626056254215, -0.04262291757653197, 0.7546400482888521]]], 'logdet': [0.0, 3.818596552823923, 3.8185960542387227]}
Y = np.array(INPUT["y"])
IDX = np.array(INPUT["idx"]) - 1
WEIGHTS = np.array(INPUT["weights"])
MEANS = np.array(INPUT["means"])
PRECISION = np.array(INPUT["precision"])
LOGDET = np.array(INPUT["logdet"])
VARIABLES = [('x', 10)]


def build_model():
    with pm.Model() as model:
        x = pm.Flat("x", shape=10)
        parts = []
        for k in range(3):
            residual = x-MEANS[k]
            parts.append(np.log(WEIGHTS[k])-0.5*LOGDET[k]-0.5*pt.dot(residual, pt.dot(PRECISION[k], residual)))
        pm.Potential("mixture_prior", pm.math.logsumexp(pt.stack(parts)))
        pm.Normal("observations", mu=x[IDX], sigma=5, observed=Y)
    return model


def initial_points(chains, seed):
    return [{"x": MEANS[c % 3].copy()} for c in range(chains)]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--draws", type=int, default=1000, help="Saved draws per chain")
    parser.add_argument("--warmup", type=int, default=1000, help="Discarded tuning iterations per chain")
    parser.add_argument("--chains", type=int, default=4)
    parser.add_argument("--seed", type=int, default=2026)
    parser.add_argument("--output", type=Path, default=Path("samples.csv"))
    args = parser.parse_args()
    if args.draws < 1 or args.warmup < 0 or args.chains < 1:
        parser.error("draws and chains must be positive; warmup must be nonnegative")
    model = build_model()
    with model:
        idata = pm.sample(draws=args.draws, tune=args.warmup, chains=args.chains,
                          cores=1, random_seed=args.seed, step=pm.NUTS(target_accept=0.9),
                          initvals=initial_points(args.chains, args.seed),
                          return_inferencedata=True, progressbar=False)
    arrays = [np.asarray(idata.posterior[name]).reshape(args.chains, args.draws, width)
              for name, width in VARIABLES]
    samples = np.concatenate(arrays, axis=2)
    columns = [name if width == 1 else f"{name}{i+1}"
               for name, width in VARIABLES for i in range(width)]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["chain", "draw", *columns])
        for chain in range(args.chains):
            for draw in range(args.draws):
                writer.writerow([chain + 1, draw + 1, *samples[chain, draw]])
    metadata = {"model": "crafts-inpainting-highnoise-0", "framework": "PyMC", "pymc_version": pm.__version__,
                "seed": args.seed, "draws_per_chain": args.draws, "warmup": args.warmup,
                "chains": args.chains, "sampler": "NUTS", "target_accept": 0.9,
                "divergences": int(idata.sample_stats["diverging"].sum()),
                "note": "MCMC output; successful execution is not evidence of global convergence."}
    args.output.with_suffix(".metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"Saved {args.chains * args.draws} draws to {args.output}")
    print(f"Divergences: {metadata['divergences']}; inspect convergence and mode coverage before use.")


if __name__ == "__main__":
    main()
