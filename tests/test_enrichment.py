import itertools
import unittest
import numpy as np
from generator.enrich_figures import potts_marginal, ising, alias_mass

class ProbabilityViews(unittest.TestCase):
    def test_potts_against_explicit_spin_configurations(self):
        # Independent 4**5-state reference, including multinomial multiplicity.
        n=5;beta=.7;weights=np.zeros(n+1);majority=total=0
        for spins in itertools.product(range(4),repeat=n):
            counts=np.bincount(spins,minlength=4)
            weight=np.exp(beta*sum(c*(c-1) for c in counts)/(n-1))
            weights[counts[0]]+=weight;total+=weight
            if counts.max()>n/2:majority+=weight
        p,tail=potts_marginal(n,beta)
        np.testing.assert_allclose(p,weights/total,rtol=1e-12)
        self.assertAlmostEqual(tail,majority/total,places=12)
    def test_ising_archived_reference(self):
        m,p=ising()
        self.assertAlmostEqual(p.sum(),1,places=14)
        self.assertAlmostEqual(p[480],.426344200323,places=10)
        self.assertAlmostEqual(m@p,.150261565272,places=10)
    def test_alias_envelope_contains_all_reported_corners(self):
        p,lo,hi=alias_mass()
        self.assertAlmostEqual(p.sum(),1)
        for signs in itertools.product([-1,1],repeat=3):
            z=np.array([1.2,1.1,26])+np.array(signs)*[.03,.01,3]
            mass=z/z.sum()
            self.assertTrue(np.all(mass>=lo-1e-15) and np.all(mass<=hi+1e-15))
        self.assertTrue(np.all(lo<=p) and np.all(p<=hi))

if __name__=='__main__':unittest.main()
