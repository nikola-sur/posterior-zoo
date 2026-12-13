# JC69 with an equiprobable edge-insertion code for every unrooted labeled tree.
# This Python pruning Op has no gradient: use discrete and non-gradient branch updates.
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from pytensor.compile.ops import wrap_py
from data_pymc import N, BASE, FREQUENCY, RATE

@wrap_py(itypes=[pt.lvector, pt.dvector], otypes=[pt.dscalar, pt.lmatrix])
def tree_likelihood(code, branch):
    edges = [(0,N),(N,1),(N,2)]
    for leaf in range(3,N):
        e, node = int(code[leaf-3]), N+leaf-2
        parent, child = edges[e]
        edges[e] = (parent,node)
        edges.extend([(node,child),(node,leaf)])
    children = [[] for _ in range(2*N-2)]
    for e,(parent,child) in enumerate(edges):
        children[parent].append((child,e))
    order = [0]
    for node in order:
        order.extend(child for child,_ in children[node])
    message, scale = {}, {}
    for node in reversed(order[1:]):
        if node < N:
            cond = ((BASE[node][None,:] == np.arange(1,5)[:,None]) | (BASE[node][None,:] == 0)).astype(float)
            offset = np.zeros(len(FREQUENCY))
        else:
            cond = np.prod([message[child] for child,_ in children[node]],axis=0)
            offset = sum(scale[child] for child,_ in children[node])
        edge = next(e for e,(_,child) in enumerate(edges) if child == node)
        decay = np.exp(-4*branch[edge]/3)
        mixed = -np.expm1(-4*branch[edge]/3)/4
        msg = decay*cond + mixed*cond.sum(axis=0)
        normalizer = msg.sum(axis=0)
        message[node] = msg/normalizer
        scale[node] = offset + np.log(normalizer)
    child = children[0][0][0]
    root = (BASE[0][None,:] == np.arange(1,5)[:,None]) | (BASE[0][None,:] == 0)
    log_site = np.log((root*message[child]).sum(axis=0)/4) + scale[child]
    return np.array(FREQUENCY@log_site), np.asarray(edges,dtype=np.int64)

with pm.Model() as model:
    insertion = pm.DiscreteUniform("insertion", 0, 2*np.arange(3,N)-4, shape=N-3)
    branch = pm.Exponential("branch", lam=RATE, shape=2*N-3)
    log_likelihood, tree_edges = tree_likelihood(insertion, branch)
    edges = pm.Deterministic("edges", tree_edges)  # zero-based tips 0,...,N-1
    pm.Potential("alignment", log_likelihood)
