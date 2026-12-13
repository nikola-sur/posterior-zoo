"""Fixed inputs for XY spin windings.

Exact catalogue instance; these are not sampled parameters.
Source: https://doi.org/10.1088/1367-2630/add7fd
"""
import numpy as np

SIDE = 64
V = SIDE*SIDE
GRID = np.arange(V).reshape(SIDE,SIDE)
RIGHT = np.roll(GRID,-1,axis=1).ravel()
UP = np.roll(GRID,-1,axis=0).ravel()
TEMPERATURE = 0.84265
