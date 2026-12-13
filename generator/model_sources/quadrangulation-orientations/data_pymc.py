# Hourglass orientations of a plane quadrangulation: complete finite target, not an observable calculation.
# Source: https://doi.org/10.46298/dmtcs.1376
# Each configuration gives 58 edge reversals in graph() order: 0 keeps a→b, 1 reverses it. All 243 valid degree-constrained orientations have equal probability.
import numpy as np
from itertools import combinations

def graph():
    n = 6
    edges = [('x0', 's'), ('x0', 'x1')]
    for i in range(1,n+1):
        for side in ('v','w'):
            bar = f'{side}bar{i}'
            edges.append((f'x{i}',bar))
            if i >= 2:
                edges.extend([(f'{side}{i}',bar),(f'{side}{i}','x0')])
            edges.extend([(bar,f'{side}{i+1}'),(bar,f'x{i+1}')]
                         if i < n else [(bar,'s'),(bar,'t')])
    return edges

def enumerate_states():
    edges = graph()
    vertices = sorted({v for edge in edges for v in edge})
    incident = {v: {i for i,e in enumerate(edges) if v in e} for v in vertices}
    states = []
    def visit(pending, needed, reversed_edges):
        if not pending:
            if not any(needed.values()):
                states.append(tuple(int(i in reversed_edges) for i in range(len(edges))))
            return
        candidates = []
        for v in vertices:
            active = incident[v] & pending
            if not 0 <= needed[v] <= len(active):
                return
            if active:
                candidates.append((min(needed[v],len(active)-needed[v]),len(active),v,active))
        _,_,v,active = min(candidates,key=lambda x:x[:3])
        for outgoing in combinations(sorted(active),needed[v]):
            outgoing = set(outgoing)
            new_needed = needed.copy()
            new_needed[v] = 0
            changed = set(reversed_edges)
            for i in active:
                a,b = edges[i]
                other = b if v == a else a
                if i not in outgoing:
                    new_needed[other] -= 1
                if (v == a) != (i in outgoing):
                    changed.add(i)
            visit(pending-active,new_needed,changed)
    visit(set(range(len(edges))),{v: 0 if v in ('s','t') else 2 for v in vertices},set())
    assert len(states) == 243 and len(set(states)) == 243
    return states

states = enumerate_states()
probabilities = np.full(len(states), 1.0/len(states))
states = np.asarray(states, dtype="int64")
