"""Gregory2005 Table2 M1s priors. Full seven-parameter state.
Systemic velocity has the original improper flat prior. Six unit-CDF
coordinates represent the bounded original priors; no extra Gaussian prior.
Source: doi:10.1086/432594.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import DT,Y,ERROR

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
        u=pm.Uniform("u",0,1,shape=6)
        velocity_offset=pm.Flat("velocity_offset")
        period=pm.Deterministic("period",.5*pt.exp(np.log(3732/.5)*u[0]))
        amplitude=pm.Deterministic("amplitude",pt.expm1(np.log(401)*u[1]))
        eccentricity=pm.Deterministic("eccentricity",u[2])
        pm.Deterministic("phase",2*np.pi*u[3])
        omega=pm.Deterministic("omega",2*np.pi*u[4])
        jitter=pm.Deterministic("jitter",pt.expm1(np.log(101)*u[5]))
        mean=velocity_offset+amplitude*rv_unit(DT/period+u[3],eccentricity,omega)
        pm.Normal("velocity",mean,pt.sqrt(ERROR**2+jitter**2),observed=Y)
    return model
