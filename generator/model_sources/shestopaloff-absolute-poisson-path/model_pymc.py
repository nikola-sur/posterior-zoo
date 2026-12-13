"""Stationary15-dimensional Gaussian AR(1) latent path with Poisson(abs(x)) observations.
All500 times and15 coordinates retained; no sign constraints.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import COUNTS, PHI, RHO, OBSERVATION_SCALE

def build_model():
    with pm.Model() as model:
        x = pm.Flat("x",shape=COUNTS.shape,initval=np.full(COUNTS.shape,.5))
        innovations = pt.concatenate([np.sqrt(1-PHI**2)*x[:1],x[1:]-PHI*x[:-1]],axis=0)
        p=COUNTS.shape[1]
        energy=(pt.sum(innovations**2)-RHO/(1-RHO+p*RHO)*pt.sum(pt.sum(innovations,axis=1)**2))/(1-RHO)
        pm.Potential("stationary_ar_prior",-.5*energy)
        pm.Poisson("counts",mu=OBSERVATION_SCALE*pt.abs(x),observed=COUNTS)
    return model
