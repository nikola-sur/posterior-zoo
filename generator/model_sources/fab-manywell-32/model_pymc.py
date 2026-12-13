"""PyMC model: Many-well distribution.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://arxiv.org/pdf/2208.01893
The x vector interleaves each double-well coordinate and its Gaussian partner.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    N_PAIRS, QUADRATIC, TILT
)


def build_model():
    with pm.Model() as model:
        x = pm.Flat("x", shape=2*N_PAIRS)
        u, v = x[0::2], x[1::2]
        pm.Potential("many_well", pt.sum(-u**4 + QUADRATIC*u**2 + TILT*u - 0.5*v**2))
    return model
