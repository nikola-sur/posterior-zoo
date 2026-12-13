"""Fixed inputs for Two-storey stiffness.

Exact catalogue instance; these are not sampled parameters.
Source: https://doi.org/10.1061/(ASCE)0733-9399(2002)128:4(380)
"""
import numpy as np

MU = np.array([0.5102367348338778, 0.16957768617312424])
SIGMA = np.array([0.4978679246209648, 0.6266747461700798])
D = 2
STIFFNESS = 29.7e6
MASS1 = 16500.0
MASS2 = 16100.0
FREQUENCIES = np.array([3.13, 9.83])
ERROR_PRECISION = 128.0
