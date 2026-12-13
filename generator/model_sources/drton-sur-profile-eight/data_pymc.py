# Sufficient statistics from eight printed simulated observations.
# Column order: y1, x1, y2, x2; gram = A.T @ A.
# Drton & Richardson (2004), doi:10.1093/biomet/91.2.383.
# Verified against ALPS v0.3-5, doi:10.5281/zenodo.23136961.
import numpy as np
N = 8
GRAM = np.array([[21.0942, 9.6349, 23.5227, 3.5083], [9.6349, 7.7048, 3.4194, -5.1073], [23.5227, 3.4194, 114.1915, 48.701], [3.5083, -5.1073, 48.701, 27.3065]])
