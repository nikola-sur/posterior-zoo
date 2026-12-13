#!/usr/bin/env python3
"""Ten-spin Ising target.

Requires Python 3.12–3.15.
Install: python -m pip install "pymc==6.5.0"
Run: python sample_pymc.py --draws 1000 --warmup 1000 --chains 4 --seed 2026 --output samples.csv

An independent implementation of the exact Posterior Zoo catalogue instance.
Source: https://doi.org/10.1038/s41586-023-06095-4
All data are embedded; no research archive or network download is needed.
Coefficients: David Layden (2023), Zenodo v1, https://doi.org/10.5281/zenodo.7799889
License: https://creativecommons.org/licenses/by/4.0/ . Transcribed numerical
coefficients were transformed into a Gaussian auxiliary representation; these
changes do not imply endorsement. See catalogue THIRD_PARTY_NOTICES.md. NUTS samples a Gaussian auxiliary field. Each saved field is followed by an independent conditional draw of all ten original spins (-1,+1). CSV includes fields and spins.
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

B = np.array([4.7921821, 1.0207621, -4.780673, -3.9407213000000003, 1.5239486999999998, 4.4938277, 9.1715616, 7.3303354, 4.0145444, 5.591518300000001])
L = np.array([[4.41484410583102, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [-2.2451767632991455, 3.8013194788563185, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 2.2212310612051955, 3.815361195421495, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, -2.1765670600113616, 3.8410160520446146, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 2.4932471695613643, 3.643427923023199, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, -2.821922655593188, 3.3952320987880618, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 3.6807263940691457, 2.437847757919604, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 3.349262673797068, 2.8763323905106333, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -3.203648448420146, 3.0376775829119995, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 3.6670915513427964, 2.4583099952734155]])
VARIABLES = [('z', 10)]


def build_model():
    with pm.Model() as model:
        z = pm.Normal("z", mu=0, sigma=1, shape=10)
        eta = B + pt.dot(L, z)
        pm.Potential("ising", pt.sum(pm.math.logsumexp(pt.stack([eta, -eta]), axis=0)))
    return model


def initial_points(chains, seed):
    return [{"z": np.zeros(10)} for _ in range(chains)]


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
    # p(spin_i=+1 | z) = logistic(2*(B+L*z)_i).
    rng = np.random.default_rng(np.random.SeedSequence(args.seed).spawn(1)[0])
    eta = B + samples @ L.T
    probabilities = 0.5 * (1 + np.tanh(eta))
    spins = 2 * (rng.random(probabilities.shape) < probabilities) - 1
    samples = np.concatenate([samples, spins], axis=2)
    columns += [f"spin{i+1}" for i in range(10)]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["chain", "draw", *columns])
        for chain in range(args.chains):
            for draw in range(args.draws):
                writer.writerow([chain + 1, draw + 1, *samples[chain, draw]])
    metadata = {"model": "physics-layden-10", "framework": "PyMC", "pymc_version": pm.__version__,
                "seed": args.seed, "draws_per_chain": args.draws, "warmup": args.warmup,
                "chains": args.chains, "sampler": "NUTS", "target_accept": 0.9,
                "divergences": int(idata.sample_stats["diverging"].sum()),
                "note": "MCMC output; successful execution is not evidence of global convergence."}
    args.output.with_suffix(".metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"Saved {args.chains * args.draws} draws to {args.output}")
    print(f"Divergences: {metadata['divergences']}; inspect convergence and mode coverage before use.")


if __name__ == "__main__":
    main()
