#!/usr/bin/env python3
"""Five-target, sixteen-observation data-association posterior

Source: https://doi.org/10.1109/TAC.2009.2012975
Independent implementation of the catalogue instance; Python 3.11+, stdlib only.
Run: python3 sample.py --draws 1000 --seed 123 --output samples.csv
Outputs independent full-state samples, not only a chosen observable.
"""
import argparse
import csv
import random
import math
from functools import lru_cache

CENTERS = [(0,0),(0,1),(0,-1),(1,0),(-1,0)]
OBSERVED = [(0.33,0.07),(-1.50,0.58),(-0.02,-0.77),(-0.01,-0.66),(-0.44,-1.19),(1.45,-1.30),(-0.87,-0.11),(1.49,-1.05),(-0.69,0.89),(-1.16,0.81),(-0.43,0.63),(-0.97,-0.30),(0.13,-0.26),(-1.43,0.95),(0.45,-0.40),(1.37,0.74)]


def prepare_sampler():
    # Divide all five factors by miss probability 0.2 (a common constant).
    candidates=[]
    for x,y in CENTERS:
        candidates.append([(0,1.0)]+[(j,8*math.exp(-((u-x)**2+(v-y)**2)/2)/(2*math.pi))
                                     for j,(u,v) in enumerate(OBSERVED,1) if (u-x)**2+(v-y)**2 <= 4])
    @lru_cache(None)
    def z(i,used):
        if i == len(CENTERS):
            return 1.0
        return sum(weight*z(i+1,used|(1 << (j-1)) if j else used)
                   for j,weight in candidates[i] if j == 0 or not used & (1 << (j-1)))
    z(0,0)
    return candidates,z


def draw_state(rng,candidates,z):
    used=0
    result=[]
    for i in range(len(CENTERS)):
        options=[]
        for j,weight in candidates[i]:
            if j == 0 or not used & (1 << (j-1)):
                new_used=used|(1 << (j-1)) if j else used
                options.append((j,new_used,weight*z(i+1,new_used)))
        total=sum(item[2] for item in options)
        ticket=rng.random()*total
        chosen=options[-1]  # protect the final interval from floating-point roundoff
        for option in options:
            ticket -= option[2]
            if ticket < 0:
                chosen=option
                break
        j,used,_=chosen
        result.append(j)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=123)
    parser.add_argument('--output', default='samples.csv')
    args = parser.parse_args()
    if args.draws < 1:
        parser.error('--draws must be positive')
    rng = random.Random(args.seed)
    candidates,z = prepare_sampler()
    with open(args.output, 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow([f'assignment_{i}' for i in range(1,6)])
        for _ in range(args.draws):
            writer.writerow(draw_state(rng,candidates,z))
    print(f'Wrote {args.draws} independent samples to {args.output} (seed={args.seed}).')


if __name__ == '__main__':
    main()
