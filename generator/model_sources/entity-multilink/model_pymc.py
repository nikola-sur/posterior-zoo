# Full no-duplicates linkage partition. Each cluster is canonically named by its
# smallest record index; no numerical-label multiplicity remains. Comparison
# probabilities and overlap proportions are integrated out under Dirichlet(1) priors.
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from pytensor.compile.ops import wrap_py
from data_pymc import N, FILES, LEVELS, CODE, TOTAL, LOG_FACTORIAL

@wrap_py(itypes=[pt.lvector], otypes=[pt.dscalar])
def linkage_weight(assignment):
    groups = np.unique(assignment)
    overlap = np.zeros(7,dtype=int)
    matched = np.zeros_like(TOTAL)
    for label in groups:
        members = np.flatnonzero(assignment==label)
        if members[0] != label or len(set(FILES[members])) != len(members):
            return np.array(-np.inf)
        overlap[sum(1 << (2-int(FILES[i])) for i in members)-1] += 1
        for a,i in enumerate(members):
            for j in members[a+1:]:
                group = FILES[i]+FILES[j]-1
                code = CODE[i,j]
                for field in range(7):
                    level,code = code%5,code//5
                    if level:
                        matched[group,field,level-1] += 1
    k = len(groups)
    result = LOG_FACTORIAL[overlap].sum()+LOG_FACTORIAL[k]-LOG_FACTORIAL[k+6]
    for counts in [matched,TOTAL-matched]:
        for group in range(3):
            for field,levels in enumerate(LEVELS):
                cell = counts[group,field,:levels]
                result += LOG_FACTORIAL[cell].sum()-LOG_FACTORIAL[cell.sum()+levels-1]+LOG_FACTORIAL[levels-1]
    return np.array(result)

with pm.Model() as model:
    assignment = pm.DiscreteUniform("assignment",0,N-1,shape=N,initval=np.arange(N))
    pm.Potential("linkage_posterior",linkage_weight(assignment))
