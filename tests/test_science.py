import unittest
import itertools
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.stats import norm
from generator.improve_figures import pedigree, triangulations, hexagons, orientations, associations, inpainting

class ExactViews(unittest.TestCase):
    def test_triangulation_against_independent_paths(self):
        weights={}
        for up in itertools.combinations(range(6),3):
            height=area=mid=0
            for step in range(6):
                height += 1 if step in up else -1
                area += abs(height)
                if step==2: mid=height
            weights[mid]=weights.get(mid,0)+2**area
        heights,p=triangulations(3)
        np.testing.assert_allclose(p,[weights[h]/sum(weights.values()) for h in heights])
    def test_pedigree_symmetry_and_likelihood_ratio(self):
        p=pedigree()
        np.testing.assert_allclose(p,p.T)
        self.assertAlmostEqual(p.sum(),1)
        self.assertAlmostEqual(p[1,1]/p[2,1],2**-17/1.5)
    def test_finite_graph_counts(self):
        np.testing.assert_array_equal(hexagons(),[1,32,430])
        np.testing.assert_array_equal(orientations(),[121,1,121])
    def test_association_reference(self):
        p=associations()
        self.assertAlmostEqual(p.sum(),1)
        self.assertAlmostEqual(p[5],.4896123900,places=9)
    def test_gaussian_integrated_mass(self):
        w,m,s,tail=inpainting(Path('generator/inputs/crafts-inpainting-highnoise-0.json'))
        density=lambda x: float(w@norm.pdf(x,m,s))
        self.assertAlmostEqual(quad(density,-np.inf,np.inf)[0],1,places=8)
        self.assertAlmostEqual(quad(density,2.5,np.inf)[0],tail,places=9)

if __name__=='__main__':unittest.main()
