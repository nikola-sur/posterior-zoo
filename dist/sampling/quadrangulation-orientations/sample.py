#!/usr/bin/env python3
"""Uniform degree-constrained orientations of Q6

Source: https://arxiv.org/abs/1602.02941
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random
from itertools import combinations

def graph():
    n = 6
    edges = [('x0', 's'), ('x0', 'x1')]
    for i in range(1,n+1):
        for side in ('v','w'):
            bar = f'{side}bar{i}'
            edges.append((f'x{i}',bar))
            if i >= 2:
                edges.extend([(f'{side}{i}',bar),(f'{side}{i}','x0')])
            edges.extend([(bar,f'{side}{i+1}'),(bar,f'x{i+1}')]
                         if i < n else [(bar,'s'),(bar,'t')])
    return edges


def enumerate_states():
    edges = graph()
    vertices = sorted({v for edge in edges for v in edge})
    incident = {v: {i for i,e in enumerate(edges) if v in e} for v in vertices}
    states = []
    def visit(pending, needed, reversed_edges):
        if not pending:
            if not any(needed.values()):
                states.append(tuple(int(i in reversed_edges) for i in range(len(edges))))
            return
        candidates = []
        for v in vertices:
            active = incident[v] & pending
            if not 0 <= needed[v] <= len(active):
                return
            if active:
                candidates.append((min(needed[v],len(active)-needed[v]),len(active),v,active))
        _,_,v,active = min(candidates,key=lambda x:x[:3])
        for outgoing in combinations(sorted(active),needed[v]):
            outgoing = set(outgoing)
            new_needed = needed.copy()
            new_needed[v] = 0
            changed = set(reversed_edges)
            for i in active:
                a,b = edges[i]
                other = b if v == a else a
                if i not in outgoing:
                    new_needed[other] -= 1
                if (v == a) != (i in outgoing):
                    changed.add(i)
            visit(pending-active,new_needed,changed)
    visit(set(range(len(edges))),{v: 0 if v in ('s','t') else 2 for v in vertices},set())
    assert len(states) == 243 and len(set(states)) == 243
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
        writer.writerow([f'reverse_{a}_to_{b}' for a,b in graph()])
        for _ in range(args.draws):
            writer.writerow(rng.choice(states))
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
