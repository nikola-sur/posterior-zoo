#!/usr/bin/env python3
"""Four-state Curie-Weiss Potts model, 576 sites.

Requires Python 3.12–3.15.
Install: python -m pip install "pymc==6.5.0"
Run: python sample_pymc.py --draws 1000 --warmup 1000 --chains 4 --seed 2026 --output samples.csv

An independent implementation of the exact Posterior Zoo catalogue instance.
Source: https://arxiv.org/abs/2110.10801
All data are embedded; no research archive or network download is needed.
NUTS samples the three-dimensional Gaussian auxiliary field. Each saved field is followed by an independent conditional draw of all 576 colors, labeled 1 through 4. CSV includes both auxiliary z and original color states.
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

Q = np.array([[0.7071067811865475, 0.4082482904638631, 0.2886751345948129], [-0.7071067811865475, 0.4082482904638631, 0.2886751345948129], [0.0, -0.8164965809277261, 0.2886751345948129], [0.0, 0.0, -0.8660254037844387]])
N = 576
BETA = 1.64
VARIABLES = [('z', 3)]


def build_model():
    with pm.Model() as model:
        z = pm.Normal("z", mu=0, sigma=1, shape=3)
        field = np.sqrt(2*BETA/(N-1)) * pt.dot(Q, z)
        pm.Potential("potts", N*(pm.math.logsumexp(field)-np.log(4)))
    return model


def initial_points(chains, seed):
    return [{"z": np.zeros(3)} for _ in range(chains)]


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
    # Independent RNG stream for conditional reconstruction of original states.
    rng = np.random.default_rng(np.random.SeedSequence(args.seed).spawn(1)[0])
    colors = np.empty((args.chains, args.draws, N), dtype=int)
    for chain in range(args.chains):
        for draw in range(args.draws):
            field = np.sqrt(2*BETA/(N-1)) * (Q @ samples[chain, draw])
            probabilities = np.exp(field - field.max())
            probabilities /= probabilities.sum()
            colors[chain, draw] = rng.choice(4, size=N, p=probabilities) + 1
    samples = np.concatenate([samples, colors], axis=2)
    columns += [f"color{i+1}" for i in range(N)]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["chain", "draw", *columns])
        for chain in range(args.chains):
            for draw in range(args.draws):
                writer.writerow([chain + 1, draw + 1, *samples[chain, draw]])
    metadata = {"model": "physics-potts-cw4", "framework": "PyMC", "pymc_version": pm.__version__,
                "seed": args.seed, "draws_per_chain": args.draws, "warmup": args.warmup,
                "chains": args.chains, "sampler": "NUTS", "target_accept": 0.9,
                "divergences": int(idata.sample_stats["diverging"].sum()),
                "note": "MCMC output; successful execution is not evidence of global convergence."}
    args.output.with_suffix(".metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"Saved {args.chains * args.draws} draws to {args.output}")
    print(f"Divergences: {metadata['divergences']}; inspect convergence and mode coverage before use.")


if __name__ == "__main__":
    main()
