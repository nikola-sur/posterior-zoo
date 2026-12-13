"""Independent physical-state checks for the next discrete model definitions."""
import importlib.util
import itertools
import json
from pathlib import Path
import unittest
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / 'generator/model_sources'
def data(name):
    spec = importlib.util.spec_from_file_location('case_data', SOURCES/name/'data_pymc.py')
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result

class NextDiscreteModels(unittest.TestCase):
    def test_auckland_full_integer_fiber(self):
        d=data('schofield-auckland-four-lists')
        np.testing.assert_array_equal(d.A@d.BASE,d.Y)
        np.testing.assert_array_equal(d.A@d.H,np.zeros((9,7),int))
        np.testing.assert_array_equal(d.H[d.FREE],np.eye(7,dtype=int))
        np.testing.assert_array_equal(d.BASE[d.FREE],np.zeros(7,int))
        dependent=[i for i in range(15) if i not in d.FREE]
        # Rank eight plus invertible dependent columns gives a unique completion.
        self.assertEqual(np.linalg.matrix_rank(d.A),8)
        self.assertEqual(np.linalg.matrix_rank(d.A[:,dependent]),8)
        for table in ([652,4865,794,253,18,234,62,260,26,221,67,19,0,32,4],
                      [684,4901,694,253,31,154,161,192,49,365,0,19,0,0,4]):
            np.testing.assert_array_equal(d.A@table,d.Y)
            np.testing.assert_array_equal(d.BASE+d.H@np.array(table)[d.FREE],table)
        self.assertEqual(d.TOTAL,7507)

    def test_six_vertex_free_boundary_support(self):
        d=data('physics-sixvertex-f')
        self.assertEqual((d.L,d.C_WEIGHT),(32,3))
        # At one vertex all four boundary arrows are free: exactly six states.
        valid=[]
        for left,right,bottom,top in itertools.product((0,1),repeat=4):
            if left+right+bottom+top==2:
                valid.append(3 if left==right and bottom==top else 1)
        self.assertEqual(sorted(valid),[1,1,1,1,3,3])
        self.assertEqual(sum(valid),10)
        self.assertEqual(2*d.L*(d.L+1),2112)

    def test_five_taxon_fixed_data_and_design(self):
        d=data('phylo-five-taxon-mixture')
        frozen = [388,4,4,14,10,0,0,21,3,18,0,0,0,24,0,2,4,0,11,0,1,0,17,2,20,0,0,12,29,6,5,405]
        np.testing.assert_array_equal(d.FREQUENCY,frozen)
        self.assertEqual(d.CHANGED.shape,(15,32,8,7))
        self.assertEqual(d.EDGES.shape,(15,7,2))
        self.assertEqual(len(set(d.TOPOLOGIES)),15)
        self.assertEqual(d.FREQUENCY.sum(),1000)
        self.assertEqual(d.RATE,10)
        for tree in d.TOPOLOGIES:
            self.assertEqual(len(set(tree[0]+tree[1])),4)

    def test_five_taxon_tiny_branch_stability(self):
        d=data('phylo-five-taxon-mixture')
        for length in [1e-15, 1e-10, 0.1, 100.0]:
            flip=-np.expm1(-2*np.full(7,length))/2
            for changed in d.CHANGED:
                terms=np.where(changed,np.log(flip),np.log1p(-flip)).sum(axis=2)
                largest=terms.max(axis=1)
                logp=largest+np.log(np.exp(terms-largest[:,None]).sum(axis=1))-np.log(2)
                self.assertTrue(np.all(np.isfinite(logp)))
                self.assertAlmostEqual(np.exp(logp).sum(),1.0,places=12)

    def test_definitions_are_not_sampling_runners(self):
        for id in ['schofield-auckland-four-lists','physics-sixvertex-f','phylo-five-taxon-mixture']:
            for filename in ['model_pymc.py','data_pymc.py','model_turing.jl','data_turing.jl']:
                code=(SOURCES/id/filename).read_text()
                for forbidden in ['pm.sample(', 'sample(model', 'argparse', '.csv', 'CSV.write']:
                    self.assertNotIn(forbidden,code)

if __name__=='__main__':unittest.main()
