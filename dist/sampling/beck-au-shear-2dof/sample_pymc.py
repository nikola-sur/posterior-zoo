#!/usr/bin/env python3
"""Two-storey shear-building posterior.

Requires Python 3.12–3.15.
Install: python -m pip install "pymc==6.5.0"
Run: python sample_pymc.py --draws 1000 --warmup 1000 --chains 4 --seed 2026 --output samples.csv

Independent implementation of the exact catalogue instance.
Source: https://doi.org/10.1061/(ASCE)0733-9399(2002)128:4(380)
All numerical inputs are embedded; no archive or network download is needed.
The CSV contains positive physical stiffness multipliers, not log coordinates. The fixed likelihood uses squared angular-frequency residuals at level i=9. Priors have physical modes 1.3 and 0.8 and standard deviations 1.
"""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
import pymc as pm
import pytensor.tensor as pt


MU = np.array([0.5102367348338778, 0.16957768617312424])
SIGMA = np.array([0.4978679246209648, 0.6266747461700798])
VARIABLES = [('x', 2)]


def build_model():
    with pm.Model() as model:
        x = pm.LogNormal("x", mu=MU, sigma=SIGMA, shape=2)
        stiffness, mass1, mass2 = 29.7e6, 16500.0, 16100.0
        trace = stiffness/mass1 * (x[0] + (1+mass1/mass2)*x[1])
        determinant = stiffness**2/(mass1*mass2)*x[0]*x[1]
        high = (trace+pt.sqrt(trace**2-4*determinant))/2
        low = determinant/high
        residual = pt.stack([low/(2*np.pi*3.13)**2-1, high/(2*np.pi*9.83)**2-1])
        pm.Potential("frequency_likelihood", -128*pt.sum(residual**2))
    return model


def initial_points(chains, seed):
    return [{"x": np.array([1.3, 0.8])} for _ in range(chains)]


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
    metadata = {"model": "beck-au-shear-2dof", "framework": "PyMC", "pymc_version": pm.__version__,
                "seed": args.seed, "draws_per_chain": args.draws, "warmup": args.warmup,
                "chains": args.chains, "sampler": "NUTS", "target_accept": 0.9,
                "divergences": int(idata.sample_stats["diverging"].sum()),
                "note": "MCMC output; successful execution is not evidence of global convergence."}
    args.output.with_suffix(".metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"Saved {args.chains * args.draws} draws to {args.output}")
    print(f"Divergences: {metadata['divergences']}; inspect convergence and mode coverage before use.")


if __name__ == "__main__":
    main()
