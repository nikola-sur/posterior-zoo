"""LJ38 canonical ensemble: doi:10.1063/1.481671, Eqs. 1--4.
Last atom is fixed at the origin to remove translation (constant Jacobian).
All pairs are retained; rotation and particle labels are not quotiented out.
Provide distinct confined initial positions; a hard wall can impede local HMC.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import N, TEMPERATURE, RADIUS


def build_model():
    with pm.Model() as model:
        position = pm.Flat("position", shape=(N-1, 3))
        r = pm.Deterministic("r", pt.concatenate([position, pt.zeros((1,3))], axis=0))
        i, j = np.triu_indices(N, k=1)
        d2 = pt.sum((r[i]-r[j])**2, axis=1)
        inv6 = pt.switch(d2 > 0, d2, 1.)**(-3)
        energy = 4*pt.sum(inv6**2-inv6)
        confined = pt.all(pt.sum((r-pt.mean(r,axis=0))**2,axis=1) <= RADIUS**2)
        valid = confined & pt.all(d2 > 0)
        pm.Potential("boltzmann", pt.switch(valid, -energy/TEMPERATURE, -np.inf))
    return model
