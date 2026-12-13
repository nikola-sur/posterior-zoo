"""Q0957 time delay: stationary OU source marginalized exactly.
Tak et al.RAM supplementv2, doi:10.6084/m9.figshare.5727080.v2.
Dense covariance avoids time-order branching while preserving the Kalman target.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import N,TIME,LCA,LCB,SEA,SEB,WIDTH

def build_model():
    with pm.Model() as model:
        delay=pm.Uniform("delay",-WIDTH,WIDTH)
        mu=pm.Uniform("mu",-30,30,initval=2.66)
        brightness_offset=pm.Uniform("brightness_offset",-60,60,initval=-.11)
        diffusion_variance=pm.InverseGamma("diffusion_variance",alpha=1,beta=2e-7,initval=1e-4)
        tau=pm.InverseGamma("tau",alpha=1,beta=1,initval=200)
        times=pt.concatenate([TIME,TIME-delay])
        mean=pt.concatenate([pt.full((N,),mu),pt.full((N,),mu+brightness_offset)])
        covariance=tau*diffusion_variance/2*pt.exp(-pt.abs(times[:,None]-times[None,:])/tau)
        covariance+=pt.diag(np.r_[SEA**2,SEB**2])
        pm.MvNormal("light_curves",mean,cov=covariance,observed=np.r_[LCA,LCB])
    return model
