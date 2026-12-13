"""Unbounded two-coordinate Boltzmann target at temperature 1, with the negative third y-quadratic coefficient.

Model definition only. Fixed inputs are in data_pymc.py.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import AMPLITUDES, CENTERS, A, B, C, SCALE


def build_model():
    with pm.Model() as model:
        x = pm.Flat("x", shape=2)
        dx, dy = x[0] - CENTERS[:, 0], x[1] - CENTERS[:, 1]
        energy = SCALE * pt.sum(AMPLITUDES * pt.exp(A*dx**2 + B*dx*dy + C*dy**2))
        pm.Potential("boltzmann", -energy)
    return model
