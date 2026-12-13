"""PyMC model: Four-color Potts model.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://arxiv.org/abs/2110.10801
The continuous parameters z are an exact Gaussian auxiliary representation.
Use original_state(z, rng) to recover a conditional draw of all physical colors.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    Q, N, BETA, N_COLORS, AUX_DIM
)


def build_model():
    with pm.Model() as model:
        z = pm.Normal("z", mu=0, sigma=1, shape=AUX_DIM)
        field = np.sqrt(2*BETA/(N-1)) * pt.dot(Q, z)
        pm.Potential("potts", N*(pm.math.logsumexp(field)-np.log(N_COLORS)))
    return model

def original_state(z, rng):
    """Draw all N colors conditional on an auxiliary field; labels are 1..4.

    rng is a numpy.random.Generator supplied by the caller.
    """
    field = np.sqrt(2*BETA/(N-1)) * (Q @ np.asarray(z))
    probabilities = np.exp(field-field.max())
    probabilities /= probabilities.sum()
    return rng.choice(N_COLORS, size=N, p=probabilities)+1

