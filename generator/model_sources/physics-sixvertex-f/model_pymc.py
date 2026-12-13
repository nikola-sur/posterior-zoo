# Full physical arrows, not a continuous surrogate. Use ice-rule-preserving loop/block
# proposals: single-arrow updates cannot explore this constrained state space.
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import L, C_WEIGHT

with pm.Model() as model:
    horizontal = pm.Bernoulli("horizontal", 0.5, shape=(L, L+1), initval=np.ones((L,L+1), int))
    vertical = pm.Bernoulli("vertical", 0.5, shape=(L+1, L), initval=np.ones((L+1,L), int))
    left, right = horizontal[:, :-1], 1-horizontal[:, 1:]
    bottom, top = vertical[:-1, :], 1-vertical[1:, :]
    valid = pt.all(pt.eq(left + right + bottom + top, 2))
    # c vertices have both horizontal arrows entering, or both leaving.
    n_c = pt.sum(pt.eq(left, right) & pt.eq(bottom, top))
    pm.Potential("vertex_mass", pt.switch(valid, n_c*np.log(C_WEIGHT), -np.inf))
