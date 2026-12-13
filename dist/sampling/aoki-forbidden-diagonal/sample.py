#!/usr/bin/env python3
"""Uniform 3×3 tables with unit margins and forbidden diagonal

Source: https://doi.org/10.1080/00949650410001690079
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random
from itertools import permutations

def enumerate_states():
    permutations_ = [p for p in permutations(range(3)) if all(i != p[i] for i in range(3))]
    states = [tuple(int(p[i] == j) for i in range(3) for j in range(3)) for p in permutations_]
    assert len(states) == 2
    return states


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=123)
    parser.add_argument('--output', default='samples.csv')
    args = parser.parse_args()
    if args.draws < 1:
        parser.error('--draws must be positive')
    rng = random.Random(args.seed)
    states = enumerate_states()
    with open(args.output, 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow([f'n_{i}_{j}' for i in range(3) for j in range(3)])
        for _ in range(args.draws):
            writer.writerow(rng.choice(states))
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
