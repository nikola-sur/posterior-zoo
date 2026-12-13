#!/usr/bin/env python3
"""Four-color complete-graph Potts model with 576 sites

Source: https://arxiv.org/abs/2110.10801
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random
import math

N=576
BETA=1.64
COLORS=4


def logsumexp(values):
    peak=max(values)
    return peak+math.log(sum(math.exp(v-peak) for v in values))


def prepare_sampler():
    logw=[BETA*k*(k-1)/(N-1)-math.lgamma(k+1) for k in range(N+1)]
    z=[[-math.inf]*(N+1) for _ in range(COLORS+1)]
    z[0][0]=0.0
    for colors in range(1,COLORS+1):
        for total in range(N+1):
            z[colors][total]=logsumexp([logw[k]+z[colors-1][total-k] for k in range(total+1)])
    return logw,z


def draw_state(rng,logw,z):
    remaining=N
    counts=[]
    for colors in range(COLORS,1,-1):
        logs=[logw[k]+z[colors-1][remaining-k] for k in range(remaining+1)]
        peak=max(logs)
        k=rng.choices(range(remaining+1),weights=[math.exp(v-peak) for v in logs],k=1)[0]
        counts.append(k)
        remaining -= k
    counts.append(remaining)
    sites=[color for color,count in enumerate(counts) for _ in range(count)]
    rng.shuffle(sites)
    return counts+sites


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=123)
    parser.add_argument('--output', default='samples.csv')
    args = parser.parse_args()
    if args.draws < 1:
        parser.error('--draws must be positive')
    rng = random.Random(args.seed)
    logw,z = prepare_sampler()
    with open(args.output, 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow([f'count_{i}' for i in range(COLORS)]+[f'site_{i}' for i in range(1,N+1)])
        for _ in range(args.draws):
            writer.writerow(draw_state(rng,logw,z))
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
