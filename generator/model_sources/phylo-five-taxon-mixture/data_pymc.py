# Mossel & Vigoda (2005): https://doi.org/10.1126/science.1115493
# Frozen catalogue reconstruction: seed 42319, 1000 CFN sites; NOT the historical alignment.
# Generating mixture has cherries (1,2)/(4,5) and (1,4)/(2,5), equal weights,
# terminal lengths .01 and internal lengths .1. Inference fits ONE tree.
import numpy as np

FREQUENCY = np.array([388, 4, 4, 14, 10, 0, 0, 21, 3, 18, 0, 0, 0, 24, 0, 2, 4, 0, 11, 0, 1, 0, 17, 2, 20, 0, 0, 12, 29, 6, 5, 405])
RATE = 10.0  # catalogue-selected independent exponential branch priors
TOPOLOGIES = []  # cherries use zero-based tip labels; leftover tip joins the middle node
for single in range(5):
    choices = sorted(set(range(5)) - {single})
    for other in choices[1:]:
        first = (choices[0], other)
        second = tuple(sorted(set(choices) - set(first)))
        TOPOLOGIES.append((first, second))
# Nodes 0 through 4 are tips, 5 and 6 are cherry centers, and 7 is the middle node.
# Branch order: five tip edges, then the two cherry-to-middle edges.
EDGES = np.array([[(tip, 5 if tip in tree[0] else 6 if tip in tree[1] else 7)
                   for tip in range(5)] + [(5, 7), (6, 7)] for tree in TOPOLOGIES])
STATES = np.array([[[(pattern >> tip) & 1 for tip in range(5)]
                    + [(internal >> node) & 1 for node in range(3)]
                    for internal in range(8)] for pattern in range(32)])
CHANGED = np.array([STATES[:, :, edges[:, 0]] != STATES[:, :, edges[:, 1]]
                    for edges in EDGES])
