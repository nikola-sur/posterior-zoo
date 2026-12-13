"""Fixed sbibm observation 1, including 1e-6 covariance jitter and all scale-sign modes.

Model definition only. Fixed inputs are in data_pymc.py.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import OBSERVATIONS, JITTER


def build_model():
    with pm.Model() as model:
        theta = pm.Uniform("theta", -3, 3, shape=5)
        scales = theta[2:4] ** 2
        off = scales[0] * scales[1] * pt.tanh(theta[4])
        covariance = pt.stack([pt.stack([scales[0]**2 + JITTER, off]),
                               pt.stack([off, scales[1]**2 + JITTER])])
        pm.MvNormal("observations", mu=theta[:2], cov=covariance, observed=OBSERVATIONS)
    return model
