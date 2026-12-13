"""Fixed inputs for noe-mueller-2d.

Unbounded two-coordinate Boltzmann target at temperature 1, with the negative third y-quadratic coefficient.
Source: https://zenodo.org/records/3242635
Mathematical constants independently transcribed from Noe et al. archive (CC BY 4.0).
"""
import numpy as np

AMPLITUDES = np.array([-200.0, -100.0, -170.0, 15.0])
CENTERS = np.array([[1.0, 0.0], [0.0, 0.5], [-0.5, 1.5], [-1.0, 1.0]])
A = np.array([-1.0, -1.0, -6.5, 0.7])
B = np.array([0.0, 0.0, 11.0, 0.6])
C = np.array([-10.0, -10.0, -6.5, 0.7])
SCALE = 0.1
