"""PyMC model: Broken-symmetry φ⁴ field.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://doi.org/10.1103/PhysRevD.108.114501
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    RIGHT, UP, D, QUADRATIC, QUARTIC
)


def build_model():
    with pm.Model() as model:
        x = pm.Flat("x", shape=D)
        pm.Potential("lattice", pt.sum(x*x[RIGHT])+pt.sum(x*x[UP])-QUADRATIC*pt.sum(x**2)-QUARTIC*pt.sum(x**4))
    return model
