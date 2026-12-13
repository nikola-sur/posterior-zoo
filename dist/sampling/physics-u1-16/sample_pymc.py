#!/usr/bin/env python3
"""Two-dimensional compact U(1) lattice,16x16,beta7.

Requires Python 3.12–3.15.
Install: python -m pip install "pymc==6.5.0"
Run: python sample_pymc.py --draws 1000 --warmup 1000 --chains 4 --seed 2026 --output samples.csv

Independent implementation of the exact catalogue instance.
Source: https://doi.org/10.1103/PhysRevLett.125.121601
All numerical inputs are embedded; no archive or network download is needed.
Output is 512 physical wrapped link angles in(-pi,pi]: 256 horizontal followed by 256 vertical, row-major by lattice site. Internal Gaussian coordinates exactly represent Haar measure but their chart can impede topology changes. Cold-start NUTS is not a validated reference sampler.
"""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
import pymc as pm
import pytensor.tensor as pt


SIDE = 16
V = SIDE*SIDE
GRID = np.arange(V).reshape(SIDE,SIDE)
RIGHT = np.roll(GRID,-1,axis=1).ravel()
UP = np.roll(GRID,-1,axis=0).ravel()
VARIABLES = [('theta', 512)]


def build_model():
    with pm.Model() as model:
        z = pm.Normal("z", mu=0, sigma=1, shape=2*V)
        # Gaussian CDF pushes each independent normal onto uniform angular Haar.
        angle = 2*np.pi*0.5*(1+pt.erf(z/np.sqrt(2)))
        h, v = angle[:V], angle[V:]
        plaquette = h + v[RIGHT] - h[UP] - v
        pm.Potential("wilson", 7*pt.sum(pt.cos(plaquette)))
        pm.Deterministic("theta", pt.where(angle > np.pi, angle-2*np.pi, angle))
    return model


def initial_points(chains, seed):
    return [{"z": np.zeros(2*V)} for _ in range(chains)]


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
    metadata = {"model": "physics-u1-16", "framework": "PyMC", "pymc_version": pm.__version__,
                "seed": args.seed, "draws_per_chain": args.draws, "warmup": args.warmup,
                "chains": args.chains, "sampler": "NUTS", "target_accept": 0.9,
                "divergences": int(idata.sample_stats["diverging"].sum()),
                "note": "MCMC output; successful execution is not evidence of global convergence."}
    args.output.with_suffix(".metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"Saved {args.chains * args.draws} draws to {args.output}")
    print(f"Divergences: {metadata['divergences']}; inspect convergence and mode coverage before use.")


if __name__ == "__main__":
    main()
