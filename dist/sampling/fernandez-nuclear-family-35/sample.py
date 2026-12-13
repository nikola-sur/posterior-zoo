#!/usr/bin/env python3
"""Nuclear-family genotype posterior with 35 offspring

Source: https://doi.org/10.1186/1297-9686-33-4-337
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random


def weighted_states():
    # Allele-A counts: 0=aa, 1=Aa, 2=AA. Common denominators cancel.
    founder = [1,6,9]
    states,weights = [],[]
    for m in range(3):
        for f in range(3):
            transmission = [(2-m)*(2-f),m*(2-f)+(2-m)*f,m*f]
            for u in range(3):
                weight = founder[m]*founder[f]*transmission[1]**17*transmission[2]**17*transmission[u]
                if weight:
                    states.append((m,f,u))
                    weights.append(weight)
    assert len(states) == 7
    return states,weights


def draw_state(rng,states,weights):
    ticket = rng.randrange(sum(weights))
    for state,weight in zip(states,weights):
        if ticket < weight:
            return state
        ticket -= weight
    raise AssertionError('Integer draw outside support')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=123)
    parser.add_argument('--output', default='samples.csv')
    args = parser.parse_args()
    if args.draws < 1:
        parser.error('--draws must be positive')
    rng = random.Random(args.seed)
    states,weights = weighted_states()
    with open(args.output, 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['mother_A_count','father_A_count','untyped_child_A_count'])
        for _ in range(args.draws):
            writer.writerow(draw_state(rng,states,weights))
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
