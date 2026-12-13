"""M1a Gaussian fluorescence measurements with uniform LOG10 priors.
Physical order: onset, amplitude, protein degradation, mRNA degradation, noise SD.
The continuous equal-rate response includes the amplitude. No rate ordering.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import TIMES, OBSERVATIONS, LOWER, UPPER


def build_model():
    with pm.Model() as model:
        log10_parameters = pm.Uniform("log10_parameters", LOWER, UPPER, shape=5)
        parameters = pm.Deterministic("parameters", 10**log10_parameters)
        onset, amplitude, beta, delta, sigma = [parameters[j] for j in range(5)]
        elapsed = pt.maximum(TIMES-onset, 0)
        gap = pt.abs(beta-delta)
        h = (beta-delta)*elapsed/2
        # Symmetric series supplies the removable equal-rate limit and derivative.
        near = amplitude*elapsed*pt.exp(-(beta+delta)*elapsed/2)*(1+h*h/6+h**4/120)
        safe_gap = pt.switch(pt.eq(gap,0), 1., gap)
        far = amplitude*pt.exp(-pt.minimum(beta,delta)*elapsed)*(-pt.expm1(-gap*elapsed))/safe_gap
        response = pt.switch(pt.abs(h)<1e-4, near, far)
        pm.Normal("observations", response, sigma, observed=OBSERVATIONS)
    return model
