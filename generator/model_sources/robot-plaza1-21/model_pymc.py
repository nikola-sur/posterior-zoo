"""NSFG range-only SLAM, Plaza1 prefix X0–X21.
Source: doi:10.1109/LRA.2022.3189786. Whitened SE(2) innovations;
unbounded flat landmark coordinates. No artificial landmark prior.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import N_POSE, N_LMK, POSE_IDX, LMK_IDX, D, MOTION, CHOL, RANGE_Y, RANGE_SD, CENTER, SCALE_LMK

def compose(p,q):
    c,s=pt.cos(p[2]),pt.sin(p[2])
    return pt.stack([p[0]+c*q[0]-s*q[1],p[1]+s*q[0]+c*q[1],p[2]+q[2]])

def build_model():
    with pm.Model() as model:
        z=pm.Flat("z",shape=D,initval=np.full(D,.01))
        pm.Potential("innovation_prior",pm.logp(pm.Normal.dist(),z[:3*N_POSE]).sum())
        previous=pt.zeros(3)
        poses=[]
        for j in range(N_POSE):
            h=pt.dot(CHOL[j],z[3*j:3*j+3]); w=h[2]
            small=pt.abs(w)<1e-6
            denominator=pt.switch(small,1.,w)
            a=pt.switch(small,1-w*w/6,pt.sin(w)/denominator)
            b=pt.switch(small,w*(0.5-w*w/24),2*pt.sin(w/2)**2/denominator)
            pm.Potential(f"principal_rotation_{j}",pt.switch(pt.abs(w)<np.pi,0.,-np.inf))
            step=pt.stack([a*h[0]-b*h[1],b*h[0]+a*h[1],w])
            previous=compose(compose(previous,MOTION[j]),step)
            poses.append(previous)
        pm.Deterministic("poses",pt.stack(poses))
        landmark=pm.Deterministic("landmark",CENTER+SCALE_LMK*z[3*N_POSE:].reshape((N_LMK,2)))
        predicted=pt.stack([pt.sqrt(pt.sum((poses[i-1][:2]-landmark[j-1])**2)) for i,j in zip(POSE_IDX,LMK_IDX)])
        pm.Normal("ranges",mu=predicted,sigma=RANGE_SD,observed=RANGE_Y)
    return model
