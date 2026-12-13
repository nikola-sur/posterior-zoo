"""PyMC model: Cauchy location.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://jmlr.org/papers/v23/20-1426.html
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    OBSERVATIONS, OBS_SCALE
)


def build_model():
    with pm.Model() as model:
        theta = pm.Flat("theta")
        pm.Cauchy("observations", alpha=theta, beta=OBS_SCALE, observed=OBSERVATIONS)
    return model
