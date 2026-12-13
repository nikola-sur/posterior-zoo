# Ten-color Potts model
# Source: https://arxiv.org/abs/cond-mat/0206333
# Full 20×20 periodic ten-color configuration. Coupling 1.42 equals the paper's 2β convention at β=0.71; no auxiliary field.
import pymc as pm
import pytensor.tensor as pt
import numpy as np
from data_pymc import side,n_sites,bonds,n_colors,coupling

with pm.Model() as model:
    # Python color labels are 0..9; adding one recovers the paper's 1..10 labels.
    color = pm.Categorical("color",p=np.full(n_colors,1/n_colors),shape=n_sites)
    same = pt.sum(pt.eq(color[bonds[:,0]],color[bonds[:,1]]))
    pm.Potential("ferromagnetic_weight",coupling*same)
    lattice = pm.Deterministic("lattice",color.reshape((side,side)))
