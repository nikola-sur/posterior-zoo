"""PyMC model: Two Gaussian shells.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1111/j.1365-2966.2009.14548.x
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    D, LOWER, UPPER, CENTER_OFFSET, RADIUS, RADIAL_SD
)


def build_model():
    with pm.Model() as model:
        x = pm.Uniform("x", lower=LOWER, upper=UPPER, shape=D)
        rest = pt.sum(x[1:]**2)
        a = pt.sqrt((x[0]+CENTER_OFFSET)**2+rest)
        b = pt.sqrt((x[0]-CENTER_OFFSET)**2+rest)
        pm.Potential("shells", pm.math.logsumexp(pt.stack([-0.5*((a-RADIUS)/RADIAL_SD)**2, -0.5*((b-RADIUS)/RADIAL_SD)**2])))
    return model
