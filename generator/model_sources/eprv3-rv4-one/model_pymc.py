"""EPRV3 dataset4 one-planet posterior, primary broad priors.
Independent prior-CDF coordinates preserve the exact truncated priors.
A uniform mean phase at the first observation is equivalent to a uniform phase
at any fixed epoch. Fixed activity GP plus measurement errors and sampled jitter.
Source: Inputs commit88c9bbb18737f8a029cb900a190e8b7b7e3e7fb7/model/model.tex.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import DT, VELOCITY, EIGENVALUE, QT

def rv_unit(phase,e,omega):
    m=2*np.pi*(phase-pt.floor(phase+0.5))
    a=(1-e)/(4*e+0.5); b=0.5*pt.abs(m)/(4*e+0.5)
    w=(b+pt.sqrt(b*b+a*a*a))**(1/3)
    s=w-a/w; s=pt.switch(m<0,-s,s)
    s=s-0.078*s**5/(1+e)
    E=m+e*(3*s-4*s**3)
    for _ in range(3): E=E-(E-e*pt.sin(E)-m)/(1-e*pt.cos(E))
    return (pt.cos(omega)*(1-e*e)*pt.cos(E)-pt.sin(omega)*pt.sqrt(1-e*e)*pt.sin(E))/(1-e*pt.cos(E))

def build_model():
    with pm.Model() as model:
        u=pm.Uniform("u",0,1,shape=7)
        period=pm.Deterministic("period",1.25*pt.exp(np.log(8000)*u[0]))
        amplitude=pm.Deterministic("amplitude",pt.expm1(np.log(1000)*u[1]))
        eccentricity=pm.Deterministic("eccentricity",.2*pt.sqrt(-2*pt.log1p(-u[2]*(1-np.exp(-12.5)))))
        omega=pm.Deterministic("omega",2*np.pi*u[3])
        pm.Deterministic("mean_phase",2*np.pi*u[4])
        jitter=pm.Deterministic("jitter",pt.expm1(np.log(100)*u[5]))
        offset=pm.Deterministic("offset",2000*u[6]-1000)
        residual=VELOCITY-offset-amplitude*rv_unit(DT/period+u[4],eccentricity,omega)
        variance=EIGENVALUE+jitter**2
        pm.Potential("rv_likelihood",-.5*(len(DT)*np.log(2*np.pi)+pt.sum(pt.log(variance))+
                       pt.sum(pt.dot(QT,residual)**2/variance)))
    return model
