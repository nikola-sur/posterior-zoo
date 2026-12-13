# Buhot (2005), Fig. 1 top: 3200 particles in two equal periodic boxes.
import numpy as np
N = 3200
SPECIES = np.repeat([0, 1], 1600)
SIDE = np.sqrt(1600*np.pi*3**2/(4*1.03))
# Valid initial configuration, not observations or posterior samples.
GRID = (np.indices((40,40)).reshape(2,-1).T + 0.5)*SIDE/40
INITIAL_POSITION = np.vstack([GRID, GRID])
INITIAL_BOX = SPECIES.copy()
