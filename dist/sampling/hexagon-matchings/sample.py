#!/usr/bin/env python3
"""Uniform perfect and near-perfect matchings on five joined hexagons

Source: https://arxiv.org/abs/1404.4249
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random


def graph():
    k = 5
    edges = [(6*i+j, 6*i+(j+1) % 6) for i in range(k) for j in range(6)]
    edges += [(6*i+3, 6*(i+1)) for i in range(k-1)]
    edges += [(30, 0), (27, 31)]
    return edges


def enumerate_states():
    edges = graph()
    neighbors = {i: [] for i in range(32)}
    for edge, (a, b) in enumerate(edges):
        neighbors[a].append((b, edge))
        neighbors[b].append((a, edge))
    states = []
    def visit(remaining, holes, chosen):
        if not remaining:
            if holes in (0, 2):
                states.append(tuple(int(i in chosen) for i in range(len(edges))))
            return
        a = min(remaining)
        rest = remaining - {a}
        if holes < 2:
            visit(rest, holes+1, chosen)
        for b, edge in neighbors[a]:
            if b in rest:
                visit(rest-{b}, holes, chosen | {edge})
    visit(set(range(32)), 0, set())
    assert len(states) == 463 and len(set(states)) == 463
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
        writer.writerow([f'edge_{a}_{b}' for a,b in graph()])
        for _ in range(args.draws):
            writer.writerow(rng.choice(states))
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
