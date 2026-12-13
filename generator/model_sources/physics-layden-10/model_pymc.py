"""PyMC model: Ten-spin Ising chain.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1038/s41586-023-06095-4
The continuous parameters z are an exact Gaussian auxiliary representation.
Use original_state(z, rng) to recover a conditional draw of all physical spins.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    B, L, D
)


def build_model():
    with pm.Model() as model:
        z = pm.Normal("z", mu=0, sigma=1, shape=D)
        eta = B + pt.dot(L, z)
        pm.Potential("ising", pt.sum(pm.math.logsumexp(pt.stack([eta, -eta]), axis=0)))
    return model

def original_state(z, rng):
    """Draw all physical spins conditional on z; values are -1 or +1.

    rng is a numpy.random.Generator supplied by the caller.
    """
    eta = B + L @ np.asarray(z)
    probabilities = 0.5*(1+np.tanh(eta))
    return 2*(rng.random(D) < probabilities)-1

