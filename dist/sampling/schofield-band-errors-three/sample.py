#!/usr/bin/env python3
"""Uniform latent capture histories with balanced band-reading errors

Source: https://arxiv.org/abs/1504.04566 (Section 5)
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random
from itertools import product

def histories():
    # First capture must be correctly identified (1); later events may be 0,1,2,3.
    return [h for h in product(range(4),repeat=3) if any(h) and next(x for x in h if x) == 1]


def enumerate_states():
    latent=histories()
    observed=[o for o in product(range(2),repeat=3) if any(o)]
    groups=[[i for i,h in enumerate(latent) if tuple(int(x in (1,3)) for x in h)==o] for o in observed]
    states=[]
    for choice in product(*groups):
        if all(sum(latent[i][t]==2 for i in choice)==sum(latent[i][t]==3 for i in choice) for t in (1,2)):
            states.append(tuple(int(i in choice) for i in range(len(latent))))
    assert len(states)==120 and len(set(states))==120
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
        writer.writerow(['count_'+''.join(map(str,h)) for h in histories()])
        for _ in range(args.draws):
            writer.writerow(rng.choice(states))
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
