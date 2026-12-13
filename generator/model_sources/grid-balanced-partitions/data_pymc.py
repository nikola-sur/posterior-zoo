# Najt, DeFord & Solomon: https://doi.org/10.1103/PhysRevE.104.064130
# Pinned Pop10 configuration, revision 4ead56ae187f32149f7e24ed3bdd459278b6f89f.
import numpy as np
L = 40
MU = 2.63815853
LAMBDA = 1/(2*MU)
MIN_POP, MAX_POP = 720, 880  # each district is within 10% of ideal population 800
EDGES = [(i*L+j, i*L+j+1) for i in range(L) for j in range(L-1)] + \
        [(i*L+j, (i+1)*L+j) for i in range(L-1) for j in range(L)]
NEIGHBORS = [[] for _ in range(L*L)]
for a,b in EDGES:
    NEIGHBORS[a].append(b)
    NEIGHBORS[b].append(a)
INITIAL = np.tile(np.arange(L) >= L//2, L).astype(int)
