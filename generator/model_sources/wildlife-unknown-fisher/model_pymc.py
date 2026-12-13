"""Latent-ID spatial capture-recapture, unknown fisher population.
Native binary membership variables are retained. Detector-event identities are
integrated out by Poisson superposition; locations include normalized inactive priors.
Use a sampler supporting mixed binary and continuous variables.
"""
import pymc as pm
import pytensor.tensor as pt
from data_pymc import TRAPS, UPPER, COUNTS, M, DAYS

def build_model():
    with pm.Model() as model:
        centers=pm.Uniform("centers",0,UPPER,shape=(M,2))
        psi=pm.Uniform("psi",0,1)
        live=pm.Bernoulli("live",p=psi,shape=M)
        rate=pm.Uniform("rate",0,20)
        sigma=pm.Uniform("sigma",0,50)
        distance2=pt.sum((centers[:,None,:]-TRAPS[None,:,:])**2,axis=2)
        intensity=DAYS*rate*pt.sum(live[:,None]*pt.exp(-distance2/(2*sigma**2)),axis=0)
        pm.Poisson("detector_counts",mu=intensity,observed=COUNTS)
    return model
