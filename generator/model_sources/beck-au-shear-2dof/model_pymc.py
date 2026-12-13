"""PyMC model: Two-storey stiffness.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1061/(ASCE)0733-9399(2002)128:4(380)
x contains positive physical stiffness multipliers, not their logarithms.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    MU, SIGMA, D, STIFFNESS, MASS1, MASS2, FREQUENCIES, ERROR_PRECISION
)


def build_model():
    with pm.Model() as model:
        x = pm.LogNormal("x", mu=MU, sigma=SIGMA, shape=D)
        trace = STIFFNESS/MASS1 * (x[0] + (1+MASS1/MASS2)*x[1])
        determinant = STIFFNESS**2/(MASS1*MASS2)*x[0]*x[1]
        high = (trace+pt.sqrt(trace**2-4*determinant))/2
        low = determinant/high
        residual = pt.stack([low/(2*np.pi*FREQUENCIES[0])**2-1, high/(2*np.pi*FREQUENCIES[1])**2-1])
        pm.Potential("frequency_likelihood", -ERROR_PRECISION*pt.sum(residual**2))
    return model
