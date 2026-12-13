# Pedigree genotypes: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1186/1297-9686-33-4-337
# Each configuration contains mother, father and untyped-child genotypes: 0=aa,1=Aa,2=AA. Weights include founder allele frequency 0.75 and 17 AA plus 17 Aa observed offspring.
import numpy as np


def weighted_states():
    # Allele-A counts: 0=aa, 1=Aa, 2=AA. Common denominators cancel.
    founder = [1,6,9]
    states,weights = [],[]
    for m in range(3):
        for f in range(3):
            transmission = [(2-m)*(2-f),m*(2-f)+(2-m)*f,m*f]
            for u in range(3):
                weight = founder[m]*founder[f]*transmission[1]**17*transmission[2]**17*transmission[u]
                if weight:
                    states.append((m,f,u))
                    weights.append(weight)
    assert len(states) == 7
    return states,weights

states, weights = weighted_states()
probabilities = np.asarray(weights, dtype=float)
probabilities /= probabilities.sum()
states = np.asarray(states, dtype="int64")
