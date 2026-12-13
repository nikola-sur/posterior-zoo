#!/usr/bin/env python3
"""Length-weighted triangulations of the 1×12 lattice strip

Source: https://arxiv.org/abs/1211.1784
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random


N = 12


def suffix_weights():
    # Z[i,j] is the total remaining integer weight after i left and j right advances.
    z = [[0]*(N+1) for _ in range(N+1)]
    z[N][N] = 1
    for i in range(N,-1,-1):
        for j in range(N,-1,-1):
            if i < N:
                z[i][j] += 2**abs(i+1-j)*z[i+1][j]
            if j < N:
                z[i][j] += 2**abs(i-j-1)*z[i][j+1]
    return z


def draw_state(rng,z):
    i=j=0
    edges=[0,0]
    while i < N or j < N:
        left = 2**abs(i+1-j)*z[i+1][j] if i < N else 0
        right = 2**abs(i-j-1)*z[i][j+1] if j < N else 0
        # Integer sampling avoids losing very small probabilities to float rounding.
        if rng.randrange(left+right) < left:
            i += 1
        else:
            j += 1
        edges.extend((i,j))
    return edges


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=123)
    parser.add_argument('--output', default='samples.csv')
    args = parser.parse_args()
    if args.draws < 1:
        parser.error('--draws must be positive')
    rng = random.Random(args.seed)
    z = suffix_weights()
    with open(args.output, 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow([f'{side}_height_{t}' for t in range(2*N+1) for side in ('left','right')])
        for _ in range(args.draws):
            writer.writerow(draw_state(rng,z))
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
