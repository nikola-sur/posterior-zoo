"""Three-regime piecewise-linear state-space posterior, with native discrete regimes.
Three variances have IG(2,3) priors. Latent levels/slopes and Dirichlet transition
rows are integrated out. Kalman Op is gradient-free; use mixed discrete/continuous
inference. This is the explicitly reconstructed catalogue instance.
"""
import numpy as np
from scipy.special import gammaln
import pymc as pm
import pytensor.tensor as pt
from pytensor.compile.ops import as_op
from data_pymc import OBSERVATIONS,DELTA,INITIAL_VARIANCE

def collapsed_log_likelihood(variances,regimes):
    level_var,slope_var,noise_var=variances
    mean=np.zeros(2);cov=np.eye(2)*INITIAL_VARIANCE;value=0.
    for observation,regime in zip(OBSERVATIONS,regimes):
        if regime==0:
            transition=np.array([[1.,DELTA],[0.,1.]])
            innovation=np.zeros((2,2))
        elif regime==1:
            transition=np.array([[1.,DELTA],[0.,0.]])
            innovation=np.diag([0.,slope_var])
        else:
            transition=np.zeros((2,2))
            innovation=np.diag([level_var,slope_var])
        mean=transition@mean;cov=transition@cov@transition.T+innovation
        variance=cov[0,0]+noise_var;error=observation-mean[0]
        value-=.5*(np.log(variance)+error*error/variance)
        gain=cov[:,0]/variance
        mean=mean+gain*error;cov=cov-np.outer(gain,cov[0,:])
    counts=np.zeros((3,3),int)
    np.add.at(counts,(regimes[:-1],regimes[1:]),1)
    value+=np.sum(gammaln(counts+1))+3*gammaln(3)-np.sum(gammaln(counts.sum(axis=1)+3))
    return np.array(value)

@as_op(itypes=[pt.dvector,pt.lvector],otypes=[pt.dscalar])
def integrated_likelihood(variances,regimes):
    return collapsed_log_likelihood(variances,regimes)

def build_model():
    with pm.Model() as model:
        variances=pm.InverseGamma("variances",alpha=2,beta=3,shape=3)
        # Uniform base probabilities contribute only a path-independent constant.
        regimes=pm.Categorical("regimes",p=np.ones(3)/3,shape=len(OBSERVATIONS))
        pm.Potential("kalman_and_transition_likelihood",integrated_likelihood(variances,regimes))
    return model

def recover_transition_matrix(regimes,rng):
    counts=np.ones((3,3))
    np.add.at(counts,(regimes[:-1],regimes[1:]),1)
    return np.stack([rng.dirichlet(row) for row in counts])
