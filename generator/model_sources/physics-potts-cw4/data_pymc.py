"""Fixed inputs for Four-color Potts model.

Exact catalogue instance; these are not sampled parameters.
Source: https://arxiv.org/abs/2110.10801
"""
import numpy as np

Q = np.array([[0.7071067811865475, 0.4082482904638631, 0.2886751345948129], [-0.7071067811865475, 0.4082482904638631, 0.2886751345948129], [0.0, -0.8164965809277261, 0.2886751345948129], [0.0, 0.0, -0.8660254037844387]])
N = 576
BETA = 1.64
N_COLORS = 4
AUX_DIM = 3
