"""PyMC model: Six-petal flower.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://sites.stat.columbia.edu/gelman/research/unpublished/tempering.pdf
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    D, RADIAL_RATE, ANGULAR_STRENGTH, PETALS
)


def build_model():
    with pm.Model() as model:
        x = pm.Flat("x", shape=D)
        pm.Potential("flower", -RADIAL_RATE*pt.sqrt(pt.sum(x**2)) + ANGULAR_STRENGTH*pt.cos(PETALS*pt.arctan2(x[1], x[0])))
    return model
