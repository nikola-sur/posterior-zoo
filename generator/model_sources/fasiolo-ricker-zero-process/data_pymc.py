"""Catalogue reconstruction of Fasiolo et al. Fig1, not a supplied raw dataset.
49 parameter-dependent counts were reconstructed from the vector likelihood plot;
the omitted first count contributes a parameter-independent constant.
The Uniform log-r[2.2,4.2] prior is supplied by this catalogue, not the source paper.
Source: https://doi.org/10.1214/15-STS534
"""
import numpy as np
COUNTS = np.array([167, 0, 0, 3, 46, 29, 91, 0, 36, 23, 110, 0, 7, 137, 0, 0, 5, 151, 0, 0, 1, 47, 20, 142, 0, 0, 7, 155, 0, 0, 5, 82, 2, 83, 4, 31, 38, 65, 8, 157, 0, 0, 1, 54, 8, 165, 0, 0, 0],dtype=int)
INITIAL_POPULATION = 1.
OBSERVATION_SCALE = 10.
LOG_R_LOW = 2.2
LOG_R_HIGH = 4.2
