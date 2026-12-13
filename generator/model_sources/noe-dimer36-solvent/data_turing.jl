# Fixed instance inputs; same constants as the Stan/PyMC tabs.
const PAIRS = [(i,j) for i in 1:37 for j in i+1:38 if (i,j)!=(1,2)]
const SIGMA = 1.1
const DIMER_DISTANCE = 1.5
const BOX_HALF_WIDTH = 3.0
