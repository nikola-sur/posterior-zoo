# Five-topic LDA, with token topic assignments marginalized exactly.
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import WORD, DOC, M, V, K

with pm.Model() as model:
    document_topic = pm.Dirichlet("document_topic",a=np.full(K,0.1),shape=(M,K))
    topic_word = pm.Dirichlet("topic_word",a=np.full(V,0.1),shape=(K,V))
    log_terms = pt.log(document_topic[DOC])+pt.log(topic_word[:,WORD].T)
    pm.Potential("tokens",pm.math.logsumexp(log_terms,axis=1).sum())
