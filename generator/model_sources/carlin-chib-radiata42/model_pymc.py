"""Carlin–Chib Radiata posterior with the model indicator marginalized.
Source: doi:10.1111/j.2517-6161.1995.tb02042.x.
z[0:2] standardize the independent Normal coefficient priors;
z[2] = log(variance/100000). The log-variance Jacobian is included.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import STATS

def build_model():
    n, ybar, yy, xx1, xy1, xx2, xy2 = STATS
    with pm.Model() as model:
        z = pm.Flat("z", shape=3)
        alpha = pm.Deterministic("alpha", 3000 + 1000*z[0])
        slope = pm.Deterministic("slope", 185 + 100*z[1])
        ell = np.log(100000) + z[2]
        variance = pm.Deterministic("variance", pt.exp(ell))
        rss0 = yy + n*(ybar-alpha)**2
        l1 = -0.5*(rss0+slope**2*xx1-2*slope*xy1)/variance
        l2 = -0.5*(rss0+slope**2*xx2-2*slope*xy2)/variance
        terms = pt.stack([np.log(0.9995)+l1, np.log(0.0005)+l2])
        mix = pm.math.logsumexp(terms)
        pm.Deterministic("probability_model_2", pt.exp(terms[1]-mix))
        # IG(3,180000) variance prior plus d(variance)/d(log variance).
        pm.Potential("posterior", -0.5*pt.sum(z[:2]**2)
                     -(3+n/2)*ell-180000/variance+mix)
    return model
