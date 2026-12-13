# Lattice protein folding
# Source: https://doi.org/10.1214/009053606000000515
# Uniform direction encodings plus self-avoidance and exp(contacts/T). Reflections are distinct. Discrete inference is required; local changes can mix poorly.
import numpy as np
sequence = "HPHPPHHPHPPHPHHPPHPH"
temperature = 0.5
steps = np.array([(1,0),(0,1),(-1,0),(0,-1)], dtype="int64")
hydrophobic_pairs = [(i,j) for i in range(20) for j in range(i+2,20)
                     if sequence[i] == sequence[j] == "H"]
all_pairs = [(i,j) for i in range(20) for j in range(i+1,20)]
