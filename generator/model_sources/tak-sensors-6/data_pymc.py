"""Fixed inputs for tak-sensors-6.

Four unknown sensors and two fixed anchors. All fourteen observed/non-observed edges contribute.
Source: https://doi.org/10.6084/m9.figshare.5727080.v2
Network observations: Tak, Meng and van Dyk, Figshare RAM supplement (CC BY 4.0).
"""
import numpy as np

FIRST = np.array([0, 0, 0, 1, 1, 2, 0, 1, 2, 3, 0, 1, 2, 3])
SECOND = np.array([1, 2, 3, 2, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5])
MEASURED = np.array([0, 0, 0.9266, 0.297, 0.8524, 0, 0.6103, 0, 0.2995, 0, 0.3631, 0, 0.5656, 0])
ANCHORS = np.array([[0.5, 0.3], [0.3, 0.7]])
PRIOR_SD = 10.0
DETECTION_SCALE = 0.3
DISTANCE_SD = 0.02
