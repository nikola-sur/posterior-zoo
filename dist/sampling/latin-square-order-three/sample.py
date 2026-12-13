#!/usr/bin/env python3
"""Uniform labeled 3×3 Latin squares

Source: https://doi.org/10.1002/(SICI)1520-6610(1996)4:6%3C405::AID-JCD3%3E3.0.CO;2-J
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random
from itertools import permutations

def enumerate_states():
    rows = list(permutations(range(3)))
    states = [a+b+c for a in rows for b in rows for c in rows
              if all(len({a[j], b[j], c[j]}) == 3 for j in range(3))]
    assert len(states) == 12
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
        writer.writerow([f'L_{i}_{j}' for i in range(3) for j in range(3)])
        for _ in range(args.draws):
            writer.writerow(rng.choice(states))
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
