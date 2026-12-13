"""PyMC model: Twenty Gaussian peaks.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1214/009053606000000515
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    CENTERS, D, COMPONENT_SD
)


def build_model():
    with pm.Model() as model:
        x = pm.Flat("x", shape=D)
        # Equal normalized Gaussian components with covariance 0.01 I.
        component_logp = -0.5 / COMPONENT_SD**2 * pt.sum((x[None, :] - CENTERS)**2, axis=1)
        pm.Potential("mixture", pm.math.logsumexp(component_logp))
    return model
