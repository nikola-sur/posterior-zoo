# Forbidden-diagonal tables: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1080/00949650410001690079
# Each configuration is a nine-cell count table in row-major order. Both unit-margin, diagonal-zero tables have equal probability.
import numpy as np
from itertools import permutations

def enumerate_states():
    permutations_ = [p for p in permutations(range(3)) if all(i != p[i] for i in range(3))]
    states = [tuple(int(p[i] == j) for i in range(3) for j in range(3)) for p in permutations_]
    assert len(states) == 2
    return states

states = enumerate_states()
probabilities = np.full(len(states), 1.0/len(states))
states = np.asarray(states, dtype="int64")
