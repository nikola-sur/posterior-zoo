#!/usr/bin/env python3
"""Ten-spin Ising chain at temperature 0.1

Source: https://doi.org/10.5281/zenodo.7799889 (David Layden, 2023, v1; coefficients CC BY 4.0)
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random
import math

# Numeric transcription to eight decimals; attribution/license: https://creativecommons.org/licenses/by/4.0/
# Independently written classical sampler; no quantum-proposal code is included.
FIELDS = [-.47921821,-.10207621,.4780673,.39407213,-.15239487,-.44938277,-.91715616,-.73303354,-.40145444,-.55915183]
BONDS = [.99121054,-.84436089,.83043895,-.95766024,1.02814718,-1.24969204,-.81649925,.92147578,-1.11394418]


def energy(s):
    return sum(h*x for h,x in zip(FIELDS,s))+sum(j*a*b for j,a,b in zip(BONDS,s,s[1:]))


def prepare_sampler():
    states=[tuple(1-2*((mask >> (9-i)) & 1) for i in range(10)) for mask in range(1024)]
    logs=[-energy(s)/0.1 for s in states]
    peak=max(logs)
    weights=[math.exp(w-peak) for w in logs]
    return states,weights


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=123)
    parser.add_argument('--output', default='samples.csv')
    args = parser.parse_args()
    if args.draws < 1:
        parser.error('--draws must be positive')
    rng = random.Random(args.seed)
    states,weights = prepare_sampler()
    with open(args.output, 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow([f'spin_{i}' for i in range(1,11)])
        for _ in range(args.draws):
            writer.writerow(rng.choices(states,weights=weights,k=1)[0])
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
