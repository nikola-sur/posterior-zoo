"""Brewer unknown-count sine-wave posterior (paper section 3).
Independent product-space model: N is uniform on 0,...,10. Only the first N
labelled atoms are active; unused atoms retain normalized conditional priors.
Use count together with the first count periods, amplitudes and phases to recover
the variable-dimensional scientific state. Never interpret all ten as active.
Source: https://arxiv.org/abs/1411.3921
Target pin: RJObject 7450cbc708413b39e7d2d74e9df0c3a8c1d85536, Examples/SineWaves.
PyMC includes the discrete count explicitly; it is a mixed discrete/continuous model.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import (MAX_COUNT, TIMES, OBSERVATIONS, LOG_SCALE_LOW,
    LOG_SCALE_HIGH, LOG_PERIOD_LOW, LOG_PERIOD_HIGH)


def build_model():
    with pm.Model() as model:
        log_sigma = pm.Uniform("log_sigma", LOG_SCALE_LOW, LOG_SCALE_HIGH)
        log_scale = pm.Uniform("log_scale", LOG_SCALE_LOW, LOG_SCALE_HIGH)
        sigma = pm.Deterministic("sigma", pt.exp(log_sigma))
        scale = pm.Deterministic("scale", pt.exp(log_scale))
        log_period = pm.Uniform("log_period", LOG_PERIOD_LOW, LOG_PERIOD_HIGH, shape=MAX_COUNT)
        period = pm.Deterministic("period", pt.exp(log_period))
        amplitude = pm.Exponential("amplitude", lam=1/scale, shape=MAX_COUNT)
        phase = pm.Uniform("phase", 0, 2*np.pi, shape=MAX_COUNT)
        count = pm.DiscreteUniform("count", 0, MAX_COUNT)
        waves = amplitude[:,None] * pt.sin(2*np.pi*TIMES[None,:]/period[:,None] + phase[:,None])
        active = pt.arange(MAX_COUNT) < count
        mean = pt.sum(waves*active[:,None], axis=0)
        pm.Normal("observations", mean, sigma, observed=OBSERVATIONS)
    return model
