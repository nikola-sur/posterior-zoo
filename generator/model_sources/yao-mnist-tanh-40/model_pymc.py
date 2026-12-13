# Hierarchical tanh network; output weights are ordered standard Normals.
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import X, Y, M, J

with pm.Model() as model:
    alpha_standard = pm.Normal("alpha_standard",0,1,shape=(M,J))
    beta_first = pm.Normal("beta_first",0,1)
    beta_gap = pm.Exponential("beta_gap",1,shape=J-1)
    beta_standard = pm.Deterministic("beta_standard",pt.cumsum(pt.concatenate([beta_first[None],beta_gap])))
    # Cancel the gap exponential density, leaving the ordered Gaussian density.
    pm.Potential("ordered_prior",pm.logp(pm.Normal.dist(),beta_standard[1:]).sum()+beta_gap.sum())
    sigma_alpha = pm.HalfNormal("sigma_alpha",3)
    sigma_beta = pm.HalfNormal("sigma_beta",3)
    intercept = pm.Normal("intercept",0,3)
    logit = intercept + pt.dot(pt.tanh(pt.dot(X,alpha_standard)*sigma_alpha),beta_standard*sigma_beta)
    pm.Bernoulli("label",logit_p=logit,observed=Y)
