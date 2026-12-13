"""PyMC model: Unequal Gaussian mixture.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://arxiv.org/html/2504.08916v1
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    D, VARIANCE, SEPARATION, LEFT_WEIGHT
)


def build_model():
    with pm.Model() as model:
        x = pm.Flat("x", shape=D)
        # Determinants are equal, so their common normalizer cancels.
        left = np.log(LEFT_WEIGHT) - 0.5*pt.sum((x+SEPARATION)**2 / VARIANCE)
        right = -0.5*pt.sum((x-SEPARATION)**2 / VARIANCE[::-1].copy())
        pm.Potential("mixture", pm.math.logsumexp(pt.stack([left, right])))
    return model
