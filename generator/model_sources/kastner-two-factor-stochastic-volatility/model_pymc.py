"""Two-factor stochastic volatility with original upper-zero loading constraint.
Column signs remain unconstrained. Twelve log-volatility paths have stationary
initial distributions; two factor levels are fixed at zero.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import OBSERVATIONS, PERSISTENCE_ALPHA, PERSISTENCE_BETA

def build_model():
    n=len(OBSERVATIONS)
    with pm.Model() as model:
        loading_free=pm.Normal("loading_free",0,1,shape=19)
        loading=pm.Deterministic("loading",pt.stack([loading_free[:10],pt.concatenate([pt.zeros(1),loading_free[10:]])],axis=1))
        levels=pm.Normal("levels",0,10,shape=10)
        mu=pt.concatenate([levels,pt.zeros(2)])
        persistence=pm.Beta("persistence",PERSISTENCE_ALPHA,PERSISTENCE_BETA,shape=12)
        phi=pm.Deterministic("phi",2*persistence-1)
        sigma=pm.HalfNormal("sigma",1,shape=12)
        h=pm.Flat("h",shape=(n,12))
        pm.Potential("stationary_initial",pm.logp(pm.Normal.dist(mu,sigma/pt.sqrt(1-phi**2)),h[0]).sum())
        pm.Potential("ar_innovations",pm.logp(pm.Normal.dist(mu+phi*(h[:-1]-mu),sigma),h[1:]).sum())
        factors=pm.Normal("factors",0,pt.exp(h[:,10:]/2),shape=(n,2))
        pm.Normal("observations",pt.dot(factors,loading.T),pt.exp(h[:,:10]/2),observed=OBSERVATIONS)
    return model
