"""PyMC model: Neal’s funnel.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1214/aos/1056562461
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    N_LOCAL, V_SD
)


def build_model():
    with pm.Model() as model:
        v = pm.Normal("v", mu=0, sigma=V_SD)
        pm.Normal("x", mu=0, sigma=pt.exp(v / 2), shape=N_LOCAL)
    return model
