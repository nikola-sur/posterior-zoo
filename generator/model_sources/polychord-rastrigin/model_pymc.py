"""PyMC model: Rastrigin landscape.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1093/mnras/stv1911
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    D, LOWER, UPPER, AMPLITUDE
)


def build_model():
    with pm.Model() as model:
        x = pm.Uniform("x", lower=LOWER, upper=UPPER, shape=D)
        pm.Potential("rastrigin", -pt.sum(x**2)+AMPLITUDE*pt.sum(pt.cos(2*np.pi*x)))
    return model
