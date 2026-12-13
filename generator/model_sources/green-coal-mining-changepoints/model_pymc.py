"""Finite-count posterior with changepoint rates analytically integrated out.
Locations have jumps at event times; use gradient-free location updates. Count is
native discrete. recover_state draws all segment intensities conditionally, so the
returned changepoints and intensities describe the original piecewise Poisson rate.
"""
import numpy as np
from scipy.special import gammaln
import pymc as pm
import pytensor.tensor as pt
from pytensor.compile.ops import as_op
from data_pymc import EVENTS,LAST_DAY,MAX_CHANGEPOINTS,COUNT_MEAN,RATE_PRIOR

def component_log_weights(locations):
    weights=[]
    for k in range(MAX_CHANGEPOINTS+1):
        edges=np.r_[0.,np.sort(locations[:k]),1.]
        widths=np.diff(edges)
        if np.any(widths<=0):
            weights.append(-np.inf)
            continue
        counts=np.diff(np.r_[0,np.searchsorted(EVENTS,LAST_DAY*edges[1:-1],side="left"),len(EVENTS)])
        value=np.sum(np.log(widths)+np.log(RATE_PRIOR)+gammaln(counts+1)-(counts+1)*np.log(RATE_PRIOR+widths*LAST_DAY))
        weights.append(value+k*np.log(COUNT_MEAN)-gammaln(k+1)+gammaln(2*k+2)-gammaln(k+1))
    return np.array(weights)

@as_op(itypes=[pt.dvector],otypes=[pt.dvector])
def log_weights(locations):
    return component_log_weights(locations)

def build_model():
    with pm.Model() as model:
        location_fraction=pm.Uniform("location_fraction",0,1,shape=MAX_CHANGEPOINTS,
            initval=np.arange(1,MAX_CHANGEPOINTS+1)/(MAX_CHANGEPOINTS+1))
        weights=log_weights(location_fraction)
        pm.Potential("marginal_target",pt.logsumexp(weights))
        pm.Categorical("count",p=pm.math.softmax(weights))
    return model

def recover_state(location_fraction,count,rng):
    changepoints=LAST_DAY*np.sort(np.asarray(location_fraction)[:int(count)])
    edges=np.r_[0.,changepoints,LAST_DAY]
    counts=np.diff(np.r_[0,np.searchsorted(EVENTS,changepoints,side="left"),len(EVENTS)])
    intensities=rng.gamma(1+counts,1/(RATE_PRIOR+np.diff(edges)))
    return changepoints,intensities
