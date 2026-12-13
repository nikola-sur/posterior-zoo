"""PyMC model: Squared-difference inversion.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://arxiv.org/html/2102.00540v2#S3.SS2
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    D, OBSERVATION, PRIOR_SD, OBS_SD
)


def build_model():
    with pm.Model() as model:
        x = pm.Normal("x", mu=0, sigma=PRIOR_SD, shape=D)
        pm.Normal("observation", mu=(x[0]-x[1])**2, sigma=OBS_SD, observed=OBSERVATION)
    return model
