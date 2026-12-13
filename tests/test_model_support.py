"""Original-coordinate support and energy checks for newly exposed model definitions."""
import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

@unittest.skipUnless(importlib.util.find_spec('pymc'), 'Optional PyMC dependency')
class ModelSupportTests(unittest.TestCase):
    def load(self, key):
        scope = {}
        directory = ROOT/'generator/model_sources'/key
        import types
        data = types.ModuleType('data_pymc')
        exec(compile((directory/'data_pymc.py').read_text(),str(directory/'data_pymc.py'),'exec'),data.__dict__)
        old = sys.modules.get('data_pymc')
        sys.modules['data_pymc'] = data
        try:
            exec(compile((directory/'model_pymc.py').read_text(),str(directory/'model_pymc.py'),'exec'),scope)
        finally:
            if old is None: sys.modules.pop('data_pymc',None)
            else: sys.modules['data_pymc'] = old
        return scope['build_model']()

    def test_four_branch_original_coordinates(self):
        import numpy as np
        logp = self.load('echard-four-branch-failure').compile_logp()
        for a,b in [(3,3),(3,-3),(4.5,0),(-3,-3),(0,0),(1,1),(0,4.5)]:
            g = [3+.1*(a-b)**2-(a+b)/np.sqrt(2),
                 3+.1*(a-b)**2+(a+b)/np.sqrt(2),
                 a-b+6/np.sqrt(2), b-a+6/np.sqrt(2)]
            expected = -.5*(a*a+b*b)-np.log(2*np.pi) if min(g)<=0 else -np.inf
            self.assertTrue(np.isclose(logp({'x':np.array([a,b],dtype=float)}),expected))

    def test_lj_pair_energy_wall_and_collisions(self):
        import numpy as np
        from scipy.spatial.distance import pdist
        from itertools import product
        logp = self.load('lj38-canonical').compile_logp()
        # Independently generated FCC lattice patch, not archived source coordinates.
        sites = sorted((p for p in product(range(-3,4),repeat=3) if sum(p)%2==0),key=lambda p:(sum(x*x for x in p),p))[:38]
        r = .8*np.array(sites,dtype=float)
        r -= r[-1]
        for scale in [1., 1.02]:
            point = r*scale
            self.assertLess(np.linalg.norm(point-point.mean(axis=0),axis=1).max(),2.25)
            distances = pdist(point)
            energy = 4*np.sum(distances**(-12)-distances**(-6))
            self.assertTrue(np.isclose(logp({'position':point[:-1]}),-energy/.14,rtol=1e-10))
        collision = r.copy(); collision[0]=collision[1]
        self.assertEqual(logp({'position':collision[:-1]}),-np.inf)
        self.assertEqual(logp({'position':(2*r)[:-1]}),-np.inf)
        # Particle relabeling, then restoring the fixed-last-atom gauge, preserves density.
        perm = r[np.arange(38)[::-1]]; perm -= perm[-1]
        self.assertTrue(np.isclose(logp({'position':perm[:-1]}),logp({'position':r[:-1]})))

if __name__ == '__main__': unittest.main()
