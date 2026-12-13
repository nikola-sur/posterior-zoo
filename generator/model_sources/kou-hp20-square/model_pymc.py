# Lattice protein folding
# Source: https://doi.org/10.1214/009053606000000515
# Uniform direction encodings plus self-avoidance and exp(contacts/T). Reflections are distinct. Discrete inference is required; local changes can mix poorly.
import pymc as pm
import pytensor.tensor as pt
import numpy as np
from data_pymc import steps, temperature, hydrophobic_pairs, all_pairs

with pm.Model() as model:
    # Origin and first eastward bond are fixed; all later bond directions are unknown.
    direction = pm.Categorical("direction", p=np.full(4,0.25), shape=18,
                               initval=np.zeros(18,dtype="int64"))
    bonds = pt.concatenate([pt.as_tensor_variable(steps[:1]),pt.as_tensor_variable(steps)[direction]])
    positions = pm.Deterministic("positions", pt.concatenate([
        pt.zeros((1,2),dtype="int64"),pt.cumsum(bonds,axis=0)]))
    distance = lambda i,j: pt.sum(pt.abs(positions[i]-positions[j]))
    no_overlap = pt.all(pt.stack([distance(i,j)>0 for i,j in all_pairs]))
    contacts = pt.sum(pt.stack([pt.eq(distance(i,j),1) for i,j in hydrophobic_pairs]))
    pm.Potential("polymer_weight",pt.switch(no_overlap,contacts/temperature,-np.inf))
