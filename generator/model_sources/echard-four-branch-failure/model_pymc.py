"""Gaussian inputs conditioned on four-branch failure, in original x coordinates.
Source: Echard et al. (2011), doi:10.1016/j.strusafe.2011.01.002.
Hard support needs feasible initialization; local samplers may miss branches.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import OFFSET, CURVATURE


def build_model():
    with pm.Model() as model:
        x = pm.Normal("x", 0, 1, shape=2, initval=[3., 3.])
        u = pm.Deterministic("u", (x[0] + x[1]) / np.sqrt(2.))
        v = pm.Deterministic("v", (x[0] - x[1]) / np.sqrt(2.))
        failure = (pt.abs(v) >= OFFSET) | (pt.abs(u) >= OFFSET + CURVATURE*v**2)
        pm.Potential("failure", pt.switch(failure, 0., -np.inf))
    return model
