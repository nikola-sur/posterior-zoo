# Lattice protein folding
# Source: https://doi.org/10.1214/009053606000000515
# Uniform direction encodings plus self-avoidance and exp(contacts/T). Reflections are distinct. Discrete inference is required; local changes can mix poorly.
sequence = collect("HPHPPHHPHPPHPHHPPHPH")
temperature = 0.5
steps = [(1,0),(0,1),(-1,0),(0,-1)]
hydrophobic_pairs = [(i,j) for i in 1:20 for j in i+2:20
                     if sequence[i] == sequence[j] == 'H']
