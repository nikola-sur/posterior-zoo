"""PyMC model: Compact U(1) gauge field.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1103/PhysRevLett.125.121601
theta contains physical angles in (-pi,pi], horizontal links then vertical links.
The internal Gaussian CDF chart preserves angular Haar measure.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    SIDE, V, GRID, RIGHT, UP, BETA
)


def build_model():
    with pm.Model() as model:
        z = pm.Normal("z", mu=0, sigma=1, shape=2*V)
        # Gaussian CDF pushes each independent normal onto uniform angular Haar.
        angle = 2*np.pi*0.5*(1+pt.erf(z/np.sqrt(2)))
        h, v = angle[:V], angle[V:]
        plaquette = h + v[RIGHT] - h[UP] - v
        pm.Potential("wilson", BETA*pt.sum(pt.cos(plaquette)))
        pm.Deterministic("theta", pt.where(angle > np.pi, angle-2*np.pi, angle))
    return model
