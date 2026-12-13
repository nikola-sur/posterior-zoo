"""PyMC model: Spike and slab.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1007/s11222-010-9198-8
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    D, LOWER, UPPER, BROAD_SD, NARROW_SD, NARROW_MEAN, NARROW_WEIGHT
)


def build_model():
    with pm.Model() as model:
        x = pm.Uniform("x", lower=LOWER, upper=UPPER, shape=D)
        # Component normalization factors must be retained: widths differ.
        broad = -D*np.log(BROAD_SD) - 0.5*pt.sum((x/BROAD_SD)**2)
        narrow = np.log(NARROW_WEIGHT) - D*np.log(NARROW_SD) - 0.5*pt.sum(((x-NARROW_MEAN)/NARROW_SD)**2)
        pm.Potential("mixture", pm.math.logsumexp(pt.stack([broad, narrow])))
    return model
