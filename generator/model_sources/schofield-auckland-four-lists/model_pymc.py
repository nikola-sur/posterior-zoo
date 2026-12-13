# Conditional Mt law: mass is proportional to product 1/n_h! on A n = Y.
# Use constraint-aware block proposals; coordinate moves need not connect this fiber.
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import BASE, H, TOTAL, INITIAL_FREE

with pm.Model() as model:
    free_count = pm.DiscreteUniform("free_count", 0, TOTAL, shape=7, initval=INITIAL_FREE)
    counts = pm.Deterministic("counts", BASE + pt.dot(H, free_count))
    log_weight = -pt.sum(pt.gammaln(pt.maximum(counts, 0) + 1))
    pm.Potential("conditional_mass", pt.switch(pt.all(counts >= 0), log_weight, -np.inf))
