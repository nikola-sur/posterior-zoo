"""Leverage stochastic volatility, literal equation24 negative-log-volatility convention.
Observation SD=exp(-x/2); hence innovations use y*exp(+x/2). Appendix sign typo is
not followed. The displayed market inputs are an explicitly labeled reconstruction.
"""
import pymc as pm
import pytensor.tensor as pt
from data_pymc import RETURNS

def build_model():
    with pm.Model() as model:
        mu=pm.Normal("mu",0,10**.5)
        persistence=pm.Beta("persistence",20,1.5)
        phi=pm.Deterministic("phi",2*persistence-1)
        variance=pm.InverseGamma("variance",2.5,.025)
        leverage=pm.Normal("leverage",0,pt.sqrt(variance/.05))
        sigma=pm.Deterministic("sigma",pt.sqrt(variance+leverage**2))
        pm.Deterministic("rho",leverage/sigma)
        x=pm.Flat("x",shape=len(RETURNS))
        pm.Potential("stationary_initial",pm.logp(pm.Normal.dist(mu,sigma/pt.sqrt(1-phi**2)),x[0]))
        innovations=RETURNS[:-1]*pt.exp(x[:-1]/2)
        mean=mu+phi*(x[:-1]-mu)+leverage*innovations
        pm.Potential("latent_transitions",pm.logp(pm.Normal.dist(mean,pt.sqrt(variance)),x[1:]).sum())
        pm.Normal("returns",0,pt.exp(-x/2),observed=RETURNS)
    return model
