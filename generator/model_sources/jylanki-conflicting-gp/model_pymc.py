"""Fixed-hyperparameter, low-rank GP reconstruction; original paper integrates hyperparameters."""
import pymc as pm
import pytensor.tensor as pt
from data_pymc import L,Y,DF,NOISE_SCALE

def build_model():
    with pm.Model() as model:
        z=pm.Normal("z",0,1,shape=L.shape[1])
        f=pm.Deterministic("f",pt.dot(L,z))
        pm.StudentT("observations",nu=DF,mu=f[:-1],sigma=NOISE_SCALE,observed=Y)
    return model
