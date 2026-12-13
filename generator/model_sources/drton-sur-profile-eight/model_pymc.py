"""SUR profile-likelihood target, not a covariance-marginalized posterior.
Sources: doi:10.1093/biomet/91.2.383; doi:10.5281/zenodo.23136961.
Density on the two coefficients is det(E.T @ E)^(-4). The fixed Gram matrix
exceeds 0.2 I, giving integrable polynomial tails without an invented prior.
"""
import pymc as pm
import pytensor.tensor as pt
from data_pymc import N, GRAM


def build_model():
    with pm.Model() as model:
        beta = pm.Flat('beta', shape=2)
        c1 = pt.stack([1., -beta[0], 0., 0.])
        c2 = pt.stack([0., 0., 1., -beta[1]])
        a = c1 @ GRAM @ c1
        b = c2 @ GRAM @ c2
        c = c1 @ GRAM @ c2
        pm.Potential('profile_likelihood', -0.5*N*pt.log(a*b-c*c))
    return model
