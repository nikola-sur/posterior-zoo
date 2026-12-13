# Ising magnetization
# Source: https://doi.org/10.1088/1367-2630/add7fd
# Full 64×64 periodic Ising configuration, J=1, h=0, β=1. The uniform binary encoding contributes only a constant.
import pymc as pm
import numpy as np
from data_pymc import side,n_sites,bonds,beta

with pm.Model() as model:
    # A uniform binary encoding; physical spin values are -1 and +1.
    bit = pm.Bernoulli("bit",p=0.5,shape=n_sites,initval=np.ones(n_sites,dtype="int64"))
    spin = pm.Deterministic("spin",2*bit-1)
    pm.Potential("ferromagnetic_weight",beta*(spin[bonds[:,0]]*spin[bonds[:,1]]).sum())
    lattice = pm.Deterministic("lattice",spin.reshape((side,side)))
