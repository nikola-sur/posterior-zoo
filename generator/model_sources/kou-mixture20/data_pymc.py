"""Fixed inputs for Twenty Gaussian peaks.

Exact catalogue instance; these are not sampled parameters.
Source: https://doi.org/10.1214/009053606000000515
"""
import numpy as np

CENTERS = np.array([2.18, 5.76, 8.67, 9.59, 4.24, 8.48, 8.41, 1.68, 3.93, 8.82, 3.25, 3.47, 1.7, 0.5, 4.59, 5.6, 6.91, 5.81, 6.87, 5.4, 5.41, 2.65, 2.7, 7.88, 4.98, 3.7, 1.14, 2.39, 8.33, 9.5, 4.93, 1.5, 1.83, 0.09, 2.26, 0.31, 5.54, 6.86, 1.69, 8.11]).reshape(20, 2)
D = 2
COMPONENT_SD = 0.1
