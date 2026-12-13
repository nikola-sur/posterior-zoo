"""PyMC model: Four positions, one color.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://arxiv.org/abs/1808.04730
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
        pm.Potential("mixture", pm.math.logsumexp(-0.5*pt.sum((x[None,:]-CENTERS)**2, axis=1)/COMPONENT_SD**2))
    return model
