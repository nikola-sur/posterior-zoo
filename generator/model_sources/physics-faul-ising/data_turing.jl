# Ising magnetization
# Source: https://doi.org/10.1088/1367-2630/add7fd
# Full 64×64 periodic Ising configuration, J=1, h=0, β=1. The uniform binary encoding contributes only a constant.
side = 64
n_sites = side*side
# Row-major physical site order; Julia indices start at one.
bonds = vcat([(r*side+c+1,r*side+mod(c+1,side)+1) for r in 0:side-1 for c in 0:side-1],
    [(r*side+c+1,mod(r+1,side)*side+c+1) for r in 0:side-1 for c in 0:side-1])
beta = 1.0
