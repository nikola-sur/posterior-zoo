"""Published-prior sensitivity variant of the600-chicken admixture posterior.
Alpha uniform(0,10), individual Dirichlet(alpha) ancestry and independent
Dirichlet(1) allele frequencies. No cluster ordering; allele labels integrated out.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import N,K,ALLELES,PERSON,ALLELE,WEIGHT

def build_model():
    with pm.Model() as model:
        alpha=pm.Uniform("alpha",0,10)
        ancestry=pm.Dirichlet("ancestry",a=pt.ones(K)*alpha,shape=(N,K))
        frequencies=[pm.Dirichlet(f"frequency_{l}",a=np.ones(j),shape=(K,j)) for l,j in enumerate(ALLELES)]
        probability=pt.dot(ancestry,pt.concatenate(frequencies,axis=1))
        pm.Potential("allele_likelihood",pt.sum(WEIGHT*pt.log(probability[PERSON,ALLELE])))
    return model
