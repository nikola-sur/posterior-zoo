#!/usr/bin/env python3
"""Independent Gaussian draws conditioned on four-branch failure

Source: https://doi.org/10.1016/j.strusafe.2011.01.002
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random
import math

def failure(u,v):
    return abs(v) >= 3 or abs(u) >= 3+0.2*v*v


def draw_state(rng):
    while True:
        u,v = rng.gauss(0,1),rng.gauss(0,1)
        if failure(u,v):
            return [(u+v)/math.sqrt(2),(u-v)/math.sqrt(2),u,v]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=123)
    parser.add_argument('--output', default='samples.csv')
    args = parser.parse_args()
    if args.draws < 1:
        parser.error('--draws must be positive')
    rng = random.Random(args.seed)
    # No external data or warmup required.
    with open(args.output, 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['x1','x2','u','v'])
        for _ in range(args.draws):
            writer.writerow(draw_state(rng))
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
