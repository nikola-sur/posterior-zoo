#!/usr/bin/env python3
"""Pivot Metropolis samples of the square-lattice HP20 polymer at T=0.5.

Source: Kou, Zhou & Wong (2006), https://doi.org/10.1214/009053606000000515
Independent implementation; Python 3.11+, standard library only.
python3 sample.py --draws 1000 --seed 123 --output samples.csv
Samples are correlated MCMC states; these defaults do not establish convergence.
"""
import argparse
import csv
import math
import random

SEQUENCE = 'HPHPPHHPHPPHPHHPPHPH'
SYMMETRIES = ((1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),
              (0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0))


def contacts(state):
    return sum(SEQUENCE[i] == SEQUENCE[j] == 'H' and
               abs(state[i][0]-state[j][0])+abs(state[i][1]-state[j][1]) == 1
               for i in range(20) for j in range(i+2,20))


def propose(state,pivot,symmetry):
    a,b,c,d = symmetry
    x,y = state[pivot]
    proposal = state[:pivot+1]+tuple((x+a*(u-x)+b*(v-y),y+c*(u-x)+d*(v-y))
                                    for u,v in state[pivot+1:])
    return proposal if len(set(proposal)) == 20 else state


def step(rng,state):
    # Pivot 1..18 keeps r_1=(0,0), r_2=(1,0); reflections remain distinct.
    candidate = propose(state,rng.randrange(1,19),rng.choice(SYMMETRIES))
    delta = contacts(candidate)-contacts(state)
    return candidate if delta >= 0 or rng.random() < math.exp(2*delta) else state


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws',type=int,default=1000)
    parser.add_argument('--seed',type=int,default=123)
    parser.add_argument('--output',default='samples.csv')
    parser.add_argument('--warmup',type=int,default=10000)
    parser.add_argument('--thin',type=int,default=100)
    args=parser.parse_args()
    if args.draws < 1 or args.warmup < 0 or args.thin < 1:
        parser.error('Require draws>0, warmup>=0, thin>0')
    rng=random.Random(args.seed)
    state=tuple((i,0) for i in range(20))
    for _ in range(args.warmup):
        state=step(rng,state)
    with open(args.output,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow([f'{axis}_{i}' for i in range(1,21) for axis in ('x','y')])
        for _ in range(args.draws):
            for _ in range(args.thin):
                state=step(rng,state)
            writer.writerow([value for point in state for value in point])
    print(f'Wrote {args.draws} correlated MCMC configurations to {args.output} (seed={args.seed}).')
    print('Check multiple chains and mixing; the run length is not a convergence guarantee.')


if __name__ == '__main__':
    main()
