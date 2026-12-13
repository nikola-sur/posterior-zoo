# Hexagon matchings: complete finite target, not an observable calculation.
# Source: https://arxiv.org/abs/1404.4249
# Each configuration is a 0/1 indicator for each edge in graph(). All 463 perfect or near-perfect matchings have equal probability.
import numpy as np


def graph():
    k = 5
    edges = [(6*i+j, 6*i+(j+1) % 6) for i in range(k) for j in range(6)]
    edges += [(6*i+3, 6*(i+1)) for i in range(k-1)]
    edges += [(30, 0), (27, 31)]
    return edges

def enumerate_states():
    edges = graph()
    neighbors = {i: [] for i in range(32)}
    for edge, (a, b) in enumerate(edges):
        neighbors[a].append((b, edge))
        neighbors[b].append((a, edge))
    states = []
    def visit(remaining, holes, chosen):
        if not remaining:
            if holes in (0, 2):
                states.append(tuple(int(i in chosen) for i in range(len(edges))))
            return
        a = min(remaining)
        rest = remaining - {a}
        if holes < 2:
            visit(rest, holes+1, chosen)
        for b, edge in neighbors[a]:
            if b in rest:
                visit(rest-{b}, holes, chosen | {edge})
    visit(set(range(32)), 0, set())
    assert len(states) == 463 and len(set(states)) == 463
    return states

states = enumerate_states()
probabilities = np.full(len(states), 1.0/len(states))
states = np.asarray(states, dtype="int64")
