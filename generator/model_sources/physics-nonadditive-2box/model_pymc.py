"""Uniform labeled configurations subject to species-dependent hard exclusion.
Like diameter 1; unlike diameter 3. Box counts may fluctuate, totals stay fixed.
Requires constraint-aware local/cluster moves; gradients do not see collisions.
No factorial term: particles are labeled and both global species totals are fixed.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from pytensor import wrap_py
from scipy.spatial import cKDTree
from data_pymc import N, SPECIES, SIDE, INITIAL_POSITION, INITIAL_BOX


def support(box, position):
    if np.any((box<0)|(box>1)) or np.any((position<0)|(position>=SIDE)):
        return -np.inf
    for label in [0,1]:
        idx = np.flatnonzero(box==label)
        pairs = cKDTree(position[idx], boxsize=SIDE).query_pairs(3, output_type="ndarray")
        if not len(pairs):
            continue
        first, second = idx[pairs[:,0]], idx[pairs[:,1]]
        delta = np.abs(position[first]-position[second])
        delta = np.minimum(delta, SIDE-delta)
        diameter = np.where(SPECIES[first]==SPECIES[second],1.,3.)
        if np.any(np.sum(delta**2,axis=1)<diameter**2):
            return -np.inf
    return 0.


@wrap_py(itypes=[pt.lvector,pt.dmatrix],otypes=[pt.dscalar])
def hard_core(box,position):
    return np.asarray(support(box,position))


with pm.Model() as model:
    box = pm.Bernoulli("box", p=0.5, shape=N, initval=INITIAL_BOX)
    position = pm.Uniform("position", lower=0, upper=SIDE, shape=(N,2),
                          initval=INITIAL_POSITION)
    pm.Potential("exclusion", hard_core(box,position))
