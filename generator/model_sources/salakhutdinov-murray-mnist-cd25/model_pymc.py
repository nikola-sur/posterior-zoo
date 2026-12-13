# Full joint RBM distribution; visible samples marginalize hidden units automatically.
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import W, A, B

with pm.Model() as model:
    visible = pm.Bernoulli("visible", 0.5, shape=784)
    hidden = pm.Bernoulli("hidden", 0.5, shape=500)
    pm.Potential("rbm_energy", pt.dot(A,visible) + pt.dot(B,hidden)
                 + pt.dot(visible,pt.dot(W,hidden)))
