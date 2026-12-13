"""Fixed inputs for Compact U(1) gauge field.

Exact catalogue instance; these are not sampled parameters.
Source: https://doi.org/10.1103/PhysRevLett.125.121601
"""
import numpy as np

SIDE = 16
V = SIDE*SIDE
GRID = np.arange(V).reshape(SIDE,SIDE)
RIGHT = np.roll(GRID,-1,axis=1).ravel()
UP = np.roll(GRID,-1,axis=0).ravel()
BETA = 7.0
