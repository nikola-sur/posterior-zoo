# Order-three Latin squares: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1002/(SICI)1520-6610(1996)4:6%3C405::AID-JCD3%3E3.0.CO;2-J
# Each configuration is the nine cells in row-major order, using symbols 0,1,2. All 12 labeled squares have equal probability.
import numpy as np
from itertools import permutations

def enumerate_states():
    rows = list(permutations(range(3)))
    states = [a+b+c for a in rows for b in rows for c in rows
              if all(len({a[j], b[j], c[j]}) == 3 for j in range(3))]
    assert len(states) == 12
    return states

states = enumerate_states()
probabilities = np.full(len(states), 1.0/len(states))
states = np.asarray(states, dtype="int64")
