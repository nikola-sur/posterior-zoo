"""The sbibm packaged log-potential, including half-plane support; it is not the simulator likelihood with a radial Jacobian. The origin has zero density; choose an in-support initialization when sampling.

Model definition only. Fixed inputs are in data_pymc.py.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import OBSERVATION, OFFSET, RADIUS_MEAN, RADIUS_SD


def build_model():
    with pm.Model() as model:
        theta = pm.Uniform("theta", -1, 1, shape=2)
        u = OBSERVATION[0] + pt.abs(pt.sum(theta)) / np.sqrt(2) - OFFSET
        v = OBSERVATION[1] - (theta[1] - theta[0]) / np.sqrt(2)
        radius = pt.sqrt(u*u + v*v)
        pm.Potential("packaged_log_potential", pt.switch(u >= 0,
            pm.logp(pm.Normal.dist(RADIUS_MEAN, RADIUS_SD), radius), -np.inf))
    return model
