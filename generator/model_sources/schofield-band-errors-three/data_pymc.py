# Bird band-reading errors: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1111/biom.12333
# Each configuration gives counts in histories() order. The 120 configurations have equal probability; observed histories all have count 1 and false negatives balance false positives.
import numpy as np
from itertools import product

def histories():
    # First capture must be correctly identified (1); later events may be 0,1,2,3.
    return [h for h in product(range(4),repeat=3) if any(h) and next(x for x in h if x) == 1]

def enumerate_states():
    latent=histories()
    observed=[o for o in product(range(2),repeat=3) if any(o)]
    groups=[[i for i,h in enumerate(latent) if tuple(int(x in (1,3)) for x in h)==o] for o in observed]
    states=[]
    for choice in product(*groups):
        if all(sum(latent[i][t]==2 for i in choice)==sum(latent[i][t]==3 for i in choice) for t in (1,2)):
            states.append(tuple(int(i in choice) for i in range(len(latent))))
    assert len(states)==120 and len(set(states))==120
    return states

states = enumerate_states()
probabilities = np.full(len(states), 1.0/len(states))
states = np.asarray(states, dtype="int64")
