#!/usr/bin/env python3
"""Seven-vertex edge–triangle exponential random graph

Source: https://doi.org/10.1214/10-AAP740
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random
import math
from array import array
from itertools import combinations

EDGES = list(combinations(range(7),2))


def prepare_sampler():
    # Gray-code enumeration visits every graph exactly once, changing one edge.
    groups = {(0,0): array('I',[0])}
    adjacency = [0]*7
    mask = edge_count = triangle_count = 0
    for step in range(1,1 << len(EDGES)):
        changed = (step & -step).bit_length()-1
        a,b = EDGES[changed]
        delta = -1 if mask & (1 << changed) else 1
        triangle_count += delta*(adjacency[a] & adjacency[b]).bit_count()
        edge_count += delta
        adjacency[a] ^= 1 << b
        adjacency[b] ^= 1 << a
        mask ^= 1 << changed
        key = (edge_count,triangle_count)
        if key not in groups:
            groups[key] = array('I')
        groups[key].append(mask)
    keys = sorted(groups)
    masses = [len(groups[e,t])*math.exp((-40*e+24*t)/7) for e,t in keys]
    assert sum(map(len,groups.values())) == 2**21
    return keys,groups,masses


def draw_state(rng,keys,groups,masses):
    # Select a weighted class, then a uniform full graph within that class.
    key = rng.choices(keys,weights=masses,k=1)[0]
    mask = rng.choice(groups[key])
    return [(mask >> i) & 1 for i in range(len(EDGES))]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=123)
    parser.add_argument('--output', default='samples.csv')
    args = parser.parse_args()
    if args.draws < 1:
        parser.error('--draws must be positive')
    rng = random.Random(args.seed)
    keys,groups,masses = prepare_sampler()
    with open(args.output, 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow([f'edge_{a}_{b}' for a,b in EDGES])
        for _ in range(args.draws):
            writer.writerow(draw_state(rng,keys,groups,masses))
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
