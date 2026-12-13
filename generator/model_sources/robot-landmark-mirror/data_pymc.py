"""NSFG seed1 graph prefix X0–X2; synthetic MIT-licensed input.
https://github.com/MarineRoboticsGroup/nsfg/tree/1fa85e8912e0ead1669a702ebc608b3731641687
"""
import numpy as np
D = 11
N_POSE = 3
N_LMK = 1
N_RANGE = 3
MOTION = np.array([[80.0, 40.0, 1.5707963267948966], [20.0, 1.2246467991473533e-15, 0.0], [20.0, 1.2246467991473533e-15, 0.0]])
CHOL = np.array([[[0.1, 0.0, 0.0], [0.0, 0.1, 0.0], [0.0, 0.0, 0.02]], [[0.2, 0.0, 0.0], [0.0, 0.04, 0.0], [0.0, 0.0, 0.02]], [[0.2, 0.0, 0.0], [0.0, 0.04, 0.0], [0.0, 0.0, 0.02]]])
POSE_IDX = np.array([1, 2, 3])
LMK_IDX = np.array([1, 1, 1])
RANGE_Y = np.array([89.44271909999159, 100.0, 113.13708498984761])
RANGE_SD = np.array([2.0, 2.0, 2.0])
CENTER = np.array([80.0, 0.0])
SCALE_LMK = 80.0
