"""Brewer section4 GalaxyField posterior, exact pinned source target.
Count uniform0..100; first count atoms active. Eight shared prior hyperparameters,
eight coordinates per galaxy, log-uniform unknown noise1..1e6. Product-space
inactive atoms have normalized uniform priors. Two Gaussian profiles retain
source's five-radius truncation; no pixel integration or extra PSF added.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import IMAGE,PIXEL_SD,X,Y,MAX_COUNT

def build_model():
    with pm.Model() as model:
        h=pm.Uniform("hyper_u",0,1,shape=8)
        u=pm.Uniform("atom_u",0,1,shape=(MAX_COUNT,8))
        count=pm.DiscreteUniform("count",0,MAX_COUNT)
        log_sigma=pm.Uniform("log_sigma",0,np.log(1e6))
        flux_lower=1e-3*pt.exp(np.log(1e6)*h[0])
        width_lower=.002*pt.exp(np.log(1000)*h[2])
        b1=h[4];a1=b1*h[5];b2=h[6];a2=b2*h[7]
        xc=pm.Deterministic("x_center",-1+2*u[:,0])
        yc=pm.Deterministic("y_center",-1+2*u[:,1])
        flux=pm.Deterministic("flux",flux_lower*(1-u[:,2])**(-h[1]))
        width=pm.Deterministic("width",width_lower*(1-u[:,3])**(-h[3]))
        ratio=pm.Deterministic("axis_ratio",.2+.8*u[:,4])
        angle=pm.Deterministic("angle",np.pi*u[:,5])
        inner=pm.Deterministic("inner_ratio",a1+(b1-a1)*u[:,6])
        frac=pm.Deterministic("inner_flux_fraction",a2+(b2-a2)*u[:,7])
        dx=X.ravel()[None,:]-xc[:,None];dy=Y.ravel()[None,:]-yc[:,None]
        xx=dx*pt.cos(angle[:,None])+dy*pt.sin(angle[:,None])
        yy=-dx*pt.sin(angle[:,None])+dy*pt.cos(angle[:,None])
        r2=ratio[:,None]*xx**2+yy**2/ratio[:,None]
        w2=width[:,None]**2;i2=(width*inner)[:,None]**2
        outer=pt.switch(r2<25*w2,(1-frac[:,None])*flux[:,None]/(2*np.pi*w2)*pt.exp(-.5*r2/w2),0)
        core=pt.switch(r2<25*i2,frac[:,None]*flux[:,None]/(2*np.pi*i2)*pt.exp(-.5*r2/i2),0)
        prediction=pt.sum((outer+core)*(pt.arange(MAX_COUNT)<count)[:,None],axis=0)
        pm.Normal("pixels",prediction,pt.sqrt(pt.exp(2*log_sigma)+PIXEL_SD.ravel()**2),observed=IMAGE.ravel())
    return model
