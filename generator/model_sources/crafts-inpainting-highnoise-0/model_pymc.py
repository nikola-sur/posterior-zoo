"""PyMC model: Gaussian-mixture inpainting.

Fixed inputs are in data_pymc.py. build_model() constructs the probability model.
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC12456369/
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (
    INPUT, Y, IDX, WEIGHTS, MEANS, PRECISION, LOGDET, D, OBS_SD
)


def build_model():
    with pm.Model() as model:
        x = pm.Flat("x", shape=D)
        parts = []
        for k in range(len(WEIGHTS)):
            residual = x-MEANS[k]
            parts.append(np.log(WEIGHTS[k])-0.5*LOGDET[k]-0.5*pt.dot(residual, pt.dot(PRECISION[k], residual)))
        pm.Potential("mixture_prior", pm.math.logsumexp(pt.stack(parts)))
        pm.Normal("observations", mu=x[IDX], sigma=OBS_SD, observed=Y)
    return model
