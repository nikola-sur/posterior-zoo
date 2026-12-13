"""PyMC model: Egg-box likelihood.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1111/j.1365-2966.2009.14548.x
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    D, LOWER, UPPER, OFFSET, SCALE, POWER
)


def build_model():
    with pm.Model() as model:
        x = pm.Uniform("x", lower=LOWER, upper=UPPER, shape=D)
        # This expression is log density, NOT density.
        pm.Potential("eggbox", (OFFSET+pt.cos(x[0]/SCALE)*pt.cos(x[1]/SCALE))**POWER)
    return model
