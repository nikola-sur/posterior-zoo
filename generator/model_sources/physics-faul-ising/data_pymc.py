# Ising magnetization
# Source: https://doi.org/10.1088/1367-2630/add7fd
# Full 64×64 periodic Ising configuration, J=1, h=0, β=1. The uniform binary encoding contributes only a constant.
import numpy as np
side = 64
n_sites = side*side
# Each periodic undirected bond appears once: right and down from every site.
bonds = np.array([(r*side+c,r*side+(c+1)%side) for r in range(side) for c in range(side)]
    + [(r*side+c,((r+1)%side)*side+c) for r in range(side) for c in range(side)],dtype="int64")
beta = 1.0
