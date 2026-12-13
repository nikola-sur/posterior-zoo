#!/usr/bin/env python3
"""Kou’s twenty-component Gaussian mixture.

Requires Python 3.12–3.15.
Install: python -m pip install "pymc==6.5.0"
Run: python sample_pymc.py --draws 1000 --warmup 1000 --chains 4 --seed 2026 --output samples.csv

An independent implementation of the exact Posterior Zoo catalogue instance.
Source: https://doi.org/10.1214/009053606000000515
All data are embedded; no research archive or network download is needed.
Chains start at different listed centers. Local NUTS may remain in one component: the output is not certified to have the correct mode frequencies.
Smoke tests do not establish convergence. Inspect the printed diagnostics and
try longer, independent runs before treating these MCMC draws as representative.
"""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
import pymc as pm
import pytensor.tensor as pt

CENTERS = np.array([2.18, 5.76, 8.67, 9.59, 4.24, 8.48, 8.41, 1.68, 3.93, 8.82, 3.25, 3.47, 1.7, 0.5, 4.59, 5.6, 6.91, 5.81, 6.87, 5.4, 5.41, 2.65, 2.7, 7.88, 4.98, 3.7, 1.14, 2.39, 8.33, 9.5, 4.93, 1.5, 1.83, 0.09, 2.26, 0.31, 5.54, 6.86, 1.69, 8.11]).reshape(20, 2)
VARIABLES = [('x', 2)]


def build_model():
    with pm.Model() as model:
        x = pm.Flat("x", shape=2)
        # Equal normalized Gaussian components with covariance 0.01 I.
        component_logp = -50 * pt.sum((x[None, :] - CENTERS)**2, axis=1)
        pm.Potential("mixture", pm.math.logsumexp(component_logp))
    return model


def initial_points(chains, seed):
    return [{"x": CENTERS[c % len(CENTERS)].copy()} for c in range(chains)]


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
    metadata = {"model": "kou-mixture20", "framework": "PyMC", "pymc_version": pm.__version__,
                "seed": args.seed, "draws_per_chain": args.draws, "warmup": args.warmup,
                "chains": args.chains, "sampler": "NUTS", "target_accept": 0.9,
                "divergences": int(idata.sample_stats["diverging"].sum()),
                "note": "MCMC output; successful execution is not evidence of global convergence."}
    args.output.with_suffix(".metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"Saved {args.chains * args.draws} draws to {args.output}")
    print(f"Divergences: {metadata['divergences']}; inspect convergence and mode coverage before use.")


if __name__ == "__main__":
    main()
