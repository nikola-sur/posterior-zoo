"""Richardson–Green variable-count Gaussian mixture, doi:10.1111/1467-9868.00095.
Count uniform1..30. First count components are active; remaining components
retain normalized conditional priors. Normalize the first count weight_raw
values to recover mixture weights. Labels are exchangeable, not ordered.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import Y,SPAN,MIDPOINT,MAX_COUNT

def build_model():
    with pm.Model() as model:
        beta=pm.Gamma("beta",alpha=.2,beta=10/SPAN**2)
        mean=pm.Normal("mean",MIDPOINT,SPAN,shape=MAX_COUNT)
        precision=pm.Gamma("precision",alpha=2,beta=beta,shape=MAX_COUNT)
        weight_raw=pm.Exponential("weight_raw",1,shape=MAX_COUNT)
        count=pm.DiscreteUniform("count",1,MAX_COUNT)
        # Exp(1) weights normalized within the active prefix give Dirichlet(1).
        log_weight=pt.log(weight_raw[:count]);log_weight-=pm.math.logsumexp(log_weight)
        component=pm.logp(pm.Normal.dist(mean[:count,None],1/pt.sqrt(precision[:count,None])),Y[None,:])
        pm.Potential("mixture",pt.sum(pm.math.logsumexp(component+log_weight[:,None],axis=0)))
    return model
