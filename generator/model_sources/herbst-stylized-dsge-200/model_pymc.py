"""Stationary two-state linear Gaussian model with unit-square parameter prior.
Latent states are integrated out by an exact Kalman likelihood recursion.
"""
import pymc as pm
import pytensor.tensor as pt
from pytensor import scan
from data_pymc import OBSERVATIONS

def build_model():
    with pm.Model() as model:
        theta = pm.Uniform("theta",0,1,shape=2)
        a=theta[0]**2; d=1-a; c=d-theta[0]*theta[1]
        p=1/(1-a*a); q=a*c*p/(1-a*d)
        r=(c*c*p+2*c*d*q)/(1-d*d)
        def step(y,m1,m2,p,q,r,a,c,d):
            variance=p+2*q+r; error=y-m1-m2
            filtered=m1+(p+q)*error/variance
            v=(p*r-q*q)/variance
            return (a*filtered,d*y+(c-d)*filtered,1+a*a*v,a*(c-d)*v,(c-d)**2*v,
                    -.5*(pt.log(variance)+error**2/variance))
        zero=pt.as_tensor_variable(0.,dtype="float64")
        outputs,_=scan(step,sequences=[OBSERVATIONS],outputs_info=[zero,zero,p,q,r,None],non_sequences=[a,c,d],strict=True)
        pm.Potential("kalman_likelihood",pt.sum(outputs[-1]))
    return model
