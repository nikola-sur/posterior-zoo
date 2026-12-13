"""Two-dimensional probit ideal-point posterior; no orientation constraints.
Rotation/reflection symmetry is part of the target. Missing votes are omitted.
"""
import pymc as pm
import pytensor.tensor as pt
from data_pymc import N_SENATORS, N_BILLS, PERSON, BILL, VOTE

def build_model():
    with pm.Model() as model:
        ideal = pm.Normal("ideal",0,1,shape=(N_SENATORS,2))
        discrimination = pm.Normal("discrimination",0,10,shape=(N_BILLS,2))
        difficulty = pm.Normal("difficulty",0,10,shape=N_BILLS)
        eta = pt.sum(ideal[PERSON]*discrimination[BILL],axis=1)-difficulty[BILL]
        pm.Bernoulli("votes",p=pm.math.invprobit(eta),observed=VOTE)
    return model
