# Ten-color Potts model
# Source: https://arxiv.org/abs/cond-mat/0206333
# Full 20×20 periodic ten-color configuration. Coupling 1.42 equals the paper's 2β convention at β=0.71; no auxiliary field.
import numpy as np
side = 20
n_sites = side*side
# Each periodic undirected bond appears once: right and down from every site.
bonds = np.array([(r*side+c,r*side+(c+1)%side) for r in range(side) for c in range(side)]
    + [(r*side+c,((r+1)%side)*side+c) for r in range(side) for c in range(side)],dtype="int64")
n_colors = 10
coupling = 1.42
