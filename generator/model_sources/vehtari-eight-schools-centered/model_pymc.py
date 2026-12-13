"""PyMC model: Eight schools.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1214/20-BA1221
This is the centered hierarchy. tau is the physical population standard deviation.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    Y, OBS_SD, MU_SD, TAU_SCALE
)


def build_model():
    with pm.Model() as model:
        mu = pm.Normal("mu", mu=0, sigma=MU_SD)
        tau = pm.HalfCauchy("tau", beta=TAU_SCALE)
        theta = pm.Normal("theta", mu=mu, sigma=tau, shape=len(Y))
        pm.Normal("y", mu=theta, sigma=OBS_SD,
                  observed=Y)
    return model
