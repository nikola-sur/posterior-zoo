"""Gl229 pinned kernel-phase-only model, doi:10.5281/zenodo.13851639.
14 working coordinates preserve source priors, period conversion, fiber coupling
and uncertainty layout. Three RV-only parameters integrate to one and are omitted.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import D,H,W,DT,EPOCH_GROUP,U,V,KP_OBS,KP_ERR2,B,FIBER

def eccentric_anomaly(phase,e):
    m=2*np.pi*(phase-pt.floor(phase+.5));a=(1-e)/(4*e+.5);b=.5*pt.abs(m)/(4*e+.5)
    w=(b+pt.sqrt(b*b+a*a*a))**(1/3);s=w-a/w;s=pt.switch(m<0,-s,s)
    s-=.078*s**5/(1+e);E=m+e*(3*s-4*s**3)
    for _ in range(3):E-=(E-e*pt.sin(E)-m)/(1-e*pt.cos(E))
    return E

def build_model():
    with pm.Model() as model:
        z=pm.Flat("z",shape=14)
        prior_index=np.r_[np.arange(7),np.arange(9,14)]
        pm.Potential("prior_coordinates",pt.sum(-pt.softplus(-z[prior_index])-pt.softplus(z[prior_index]))+pm.logp(pm.Normal.dist(),z[7:9]).sum())
        un=pm.math.sigmoid(z[:7])
        e=pm.Deterministic("eccentricity",.999*un[0]);period=pm.Deterministic("period",5+15*un[1])
        cosi=pm.Deterministic("cos_inclination",2*un[2]-1)
        omega=pm.Deterministic("omega",2*np.pi*un[3]);node=pm.Deterministic("node",2*np.pi*un[4])
        ratio=pm.Deterministic("contrast",un[5]);pm.Deterministic("periastron_fraction",un[6])
        mass=pm.Deterministic("mass",.0009543*(71.4+.5*z[7]));parallax=pm.Deterministic("parallax",173.574+.017*z[8])
        jitter=pm.Deterministic("jitter",180*pm.math.sigmoid(z[9:14]))
        pm.Potential("physical_support",pt.switch((mass>.001)&(parallax>.0001),0.,-np.inf))
        year=365.2568983840419/365.25
        a=(pt.maximum(mass,.001)*(period*year/365.25)**2)**(1/3)*parallax
        E=eccentric_anomaly((DT-un[6]*period)/(period*year**2),e)
        X=pt.cos(E)-e;Y=pt.sqrt(1-e*e)*pt.sin(E)
        xw=pt.cos(omega)*X-pt.sin(omega)*Y;yw=pt.sin(omega)*X+pt.cos(omega)*Y
        ra=a*(pt.sin(node)*xw+pt.cos(node)*cosi*yw);dec=a*(pt.cos(node)*xw-pt.sin(node)*cosi*yw)
        sep=ratio*pt.sqrt(ra*ra+dec*dec)/(1+ratio)
        left=pt.cast(pt.clip(pt.floor(sep/2),0,49),'int64')
        fiber=pt.as_tensor_variable(FIBER)
        coupling=pt.switch(sep<=100,fiber[left]+(sep/2-left)*(fiber[left+1]-fiber[left]),0.)
        c=(ratio*coupling)[:,None,None]
        phase=-2*np.pi**2/(180*3600*1000)*(U*ra[:,None,None]+V*dec[:,None,None])
        visphase=180/np.pi*pt.arctan2(c*pt.sin(phase),1+c*pt.cos(phase))
        variance=KP_ERR2+jitter[EPOCH_GROUP-1,None,None]**2
        residual=KP_OBS-pt.matmul(B,visphase)
        pm.Potential("kernel_phase",-.5*pt.sum(pt.log(variance)+residual**2/variance))
    return model
