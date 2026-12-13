"""PyMC model: XY spin windings.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1088/1367-2630/add7fd
theta contains physical angles in (-pi,pi], row-major on the lattice.
The internal Gaussian CDF chart preserves angular Haar measure.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    SIDE, V, GRID, RIGHT, UP, TEMPERATURE
)


def build_model():
    with pm.Model() as model:
        z = pm.Normal("z", mu=0, sigma=1, shape=V)
        # Independent Gaussian CDF coordinates implement product angular Haar.
        angle = 2*np.pi*0.5*(1+pt.erf(z/np.sqrt(2)))
        pm.Potential("xy", (pt.sum(pt.cos(angle-angle[RIGHT]))+pt.sum(pt.cos(angle-angle[UP])))/TEMPERATURE)
        pm.Deterministic("theta", pt.where(angle > np.pi, angle-2*np.pi, angle))
    return model
