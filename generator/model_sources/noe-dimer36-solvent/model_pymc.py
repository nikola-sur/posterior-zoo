"""Executable NumPy/Monte-Carlo potential from the archived instance, including wall coefficient 200, with no permutation-label energy. Coordinates alternate x,y by particle; coincident particles have zero density.

Model definition only. Fixed inputs are in data_pymc.py.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import PAIRS, SIGMA, DIMER_DISTANCE, BOX_HALF_WIDTH


def build_model():
    with pm.Model() as model:
        positions = pm.Flat("positions", shape=(38, 2))
        delta = positions[PAIRS[:, 0]] - positions[PAIRS[:, 1]]
        r2 = pt.sum(delta**2, axis=1)
        repulsion = pt.sum((SIGMA**2 / r2)**6)
        distance = pt.sqrt(pt.sum((positions[0] - positions[1])**2))
        q = 2 * (distance - DIMER_DISTANCE)
        dimer = -0.5*q - 25*q**2 + 10*q**4
        confinement = 20 * ((positions[0,0] + positions[1,0])**2 +
                             positions[0,1]**2 + positions[1,1]**2)
        wall = 200 * pt.sum(pt.maximum(pt.abs(positions) - BOX_HALF_WIDTH, 0)**2)
        pm.Potential("boltzmann", -(repulsion + dimer + confinement + wall))
    return model
