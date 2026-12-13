#!/usr/bin/env python3
"""Cauchy location with 100 fixed observations.

Requires Python 3.12–3.15.
Install: python -m pip install "pymc==6.5.0"
Run: python sample_pymc.py --draws 1000 --warmup 1000 --chains 4 --seed 2026 --output samples.csv

An independent implementation of the exact Posterior Zoo catalogue instance.
Source: https://jmlr.org/papers/v23/20-1426.html
All data are embedded; no research archive or network download is needed.
A flat prior on the real location and scale-one Cauchy observations define this target. The fixed synthetic dataset is embedded; local NUTS can remain near one location mode.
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

OBSERVATIONS = np.array([-8.550531141672646, -8.950591755164098, -16.028730736674824, -9.820990981740474, 0.08795404562366826, 9.596329217580724, -10.668621252943979, -7.682736999481884, -16.787933111771885, -9.40748991341214, -12.414289139421339, -10.388079393700789, -8.7884680688723, -6.9713468045543685, -10.924092926416016, -11.702830349717546, -9.25108231874542, -7.9170879379600585, -7.8839559597621065, -11.468570260489956, -18.85103522302733, -11.282491496212053, -18.260211574666656, -11.006478630060665, -6.100097410500373, -9.402563447445514, -10.879935989552378, -10.388845663743977, -16.431828439737007, -8.808657075489045, 17.20767129361182, -10.228462800475318, -8.057167572582973, -10.145021837329846, -11.420254448183492, -10.361962631682688, -9.363584577637939, -12.32305059368479, -10.03279698347397, -9.56618347885903, -8.301055963116971, -10.45106147601008, -10.840135206077916, -10.602890576484084, -12.971717104032969, 26.293671331260526, -10.825376602654856, -10.380646164154296, -9.235760215138132, -8.55713730259792, 11.697349638164999, 10.720221184918024, 10.913925123447187, 11.17000572208197, 6.610546702637315, 11.021534304904156, 10.408656552807086, 10.881093259011624, 6.840628881829732, 10.782791572387977, 18.73110695088194, 7.992399063648425, 9.875499362665442, 8.384123319334972, 15.74551540434408, 12.087093786344969, 17.144012667926212, 15.774069413001902, 10.969631614327259, 8.570956546231564, 13.534552889781157, 11.663664876207678, 5.6896917265805635, 9.89595150703475, 8.204846011390764, 7.579286916311693, 9.516528307198842, 9.144717247264063, 9.425552120855523, 10.295679156687328, 17.82202190215401, 6.902400365147479, 9.742312193346637, 9.94598781583677, 10.119321805724015, 5.997770181355486, 8.889253001497504, 10.992129338440874, 11.38310063240586, 8.890322844562434, 9.699068186138108, 10.774757931963302, 12.093236682676544, 16.10252597563818, 9.697258499808957, 12.76232989824981, -8.212780880154465, 10.415093823855765, 10.094989816239703, 9.128412152809116])
VARIABLES = [('theta', 1)]


def build_model():
    with pm.Model() as model:
        theta = pm.Flat("theta")
        pm.Cauchy("observations", alpha=theta, beta=1, observed=OBSERVATIONS)
    return model


def initial_points(chains, seed):
    return [{"theta": -10.0 if c % 2 == 0 else 10.0} for c in range(chains)]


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
    metadata = {"model": "yao-cauchy-location-100", "framework": "PyMC", "pymc_version": pm.__version__,
                "seed": args.seed, "draws_per_chain": args.draws, "warmup": args.warmup,
                "chains": args.chains, "sampler": "NUTS", "target_accept": 0.9,
                "divergences": int(idata.sample_stats["diverging"].sum()),
                "note": "MCMC output; successful execution is not evidence of global convergence."}
    args.output.with_suffix(".metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"Saved {args.chains * args.draws} draws to {args.output}")
    print(f"Divergences: {metadata['divergences']}; inspect convergence and mode coverage before use.")


if __name__ == "__main__":
    main()
