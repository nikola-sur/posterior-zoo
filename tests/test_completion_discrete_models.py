"""Offline scientific regression checks for recovered model/data definitions."""
import ast
import base64
import hashlib
import importlib.util
import math
from pathlib import Path
import unittest
import numpy as np
from scipy.special import gammaln, multigammaln

ROOT=Path(__file__).resolve().parents[1]
SOURCES=ROOT/'generator/model_sources'
def data(id):
    spec=importlib.util.spec_from_file_location('fixed_case',SOURCES/id/'data_pymc.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

def literal(id,name):
    tree=ast.parse((SOURCES/id/'data_pymc.py').read_text())
    for node in tree.body:
        if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in node.targets):
            return ast.literal_eval(node.value)
    raise AssertionError(name)

class CompletionDiscreteModels(unittest.TestCase):
    def test_grid_exact_source_parameters(self):
        d=data('grid-balanced-partitions')
        self.assertEqual(d.MU,2.63815853)
        self.assertEqual((d.MIN_POP,d.MAX_POP),(720,880))
        self.assertEqual(len(d.EDGES),3120)
        self.assertEqual(len(set(d.EDGES)),3120)
        self.assertEqual(sum(d.INITIAL),800)
        self.assertEqual(sum(d.INITIAL[a]!=d.INITIAL[b] for a,b in d.EDGES),40)

    def test_neyman_count_normalizers_and_observation_shape(self):
        d=data('neymanscott-2d-seed1')
        self.assertEqual(d.X.shape,(178,2))
        # Original generator does not truncate Gaussian offspring at the parent window.
        self.assertEqual(int(np.any((d.X<0)|(d.X>1),axis=1).sum()),3)
        self.assertAlmostEqual(float(d.X[:,1].max()),1.01738432,places=7)
        alpha,beta,nu=100/9,10/9,5
        for m in range(1,179):
            h=(math.log(10)+alpha*math.log(beta/(1+beta))+gammaln(alpha+m)-gammaln(alpha)
               -(m-1)*math.log(math.pi)-math.log(m)+multigammaln((nu+m)/2,2)
               -multigammaln((nu+1)/2,2)+(nu+1)*math.log(.001))
            self.assertAlmostEqual(d.H[m],h,places=10)
        # Archived original Julia predictive increments for first source observations.
        expected=[8.179493580588963,2.9987577940871355,8.546858652083293,8.837883047432756,8.38028407374993]
        scores=[]
        for m in range(1,7):
            centered=d.X[:m]-d.X[:m].mean(0)
            scores.append(d.H[m]-(5+m)/2*np.linalg.slogdet(.001*np.eye(2)+centered.T@centered)[1])
        np.testing.assert_allclose(np.diff(scores),expected,atol=2e-10)

    def test_lda_frozen_training_membership(self):
        bits=base64.b64decode(literal('austen-lda-five-topics','TRAIN_BITS'))
        mask=np.unpackbits(np.frombuffer(bits,dtype=np.uint8))[:32877]
        self.assertEqual(int(mask.sum()),23014)
        # Original R-4 rejection-sampling membership, irrespective of token ordering.
        self.assertEqual(hashlib.sha256(bits).hexdigest(),'45845637c092569f287aac080b89b433cd32989bf972a52242f34d0c6b2827e8')

    def test_pinned_observation_checksums(self):
        expected={'phylo-ds1':'31f149698c7f5c5536db4f00b815affe5edf4a6eef3532206f5e42763ec3cc18',
                  'phylo-ds6':'8b2a81f2afeb75bf080138f1b84686d60324566aceb17481be166a9ddb83f8a7',
                  'salakhutdinov-murray-mnist-cd25':'264d0e1b8b54162efc886ad596408316ded23664eb8858f8a3ff280d31fb491d',
                  'entity-multilink':'a130ef8265040871a52fc6070213bc0552013bfdd34ae64841e0eaf27cb85b72',
                  'yao-mnist-tanh-40':'5a227b538db8ac564099a2df307b29f12a7689dc12c19770ebb3183d992cf673'}
        for id,sha in expected.items():self.assertEqual(literal(id,'SHA256'),sha)

if __name__=='__main__':unittest.main()
