"""Fixed inputs for Unequal Gaussian mixture.

Exact catalogue instance; these are not sampled parameters.
Source: https://arxiv.org/html/2504.08916v1
"""
import numpy as np

D = 16
VARIANCE = np.linspace(0.01, 0.20, D)
SEPARATION = 5.25
LEFT_WEIGHT = 2.0
