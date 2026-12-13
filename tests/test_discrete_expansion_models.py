"""Structural and input checks for the expanded discrete PPL model definitions."""
import ast
import importlib.util
from pathlib import Path
import unittest
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'generator/model_sources'
CASES=('jpda-five-by-sixteen','edge-triangle-seven','lattice-triangulations',
       'kou-hp20-square','physics-faul-ising','physics-potts-square10')


def data(case):
    spec=importlib.util.spec_from_file_location(case,SOURCE/case/'data_pymc.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


class DiscreteExpansionModels(unittest.TestCase):
    def test_jpda_gated_weights(self):
        d=data('jpda-five-by-sixteen')
        self.assertEqual(d.probabilities.shape,(5,17))
        np.testing.assert_allclose(d.probabilities.sum(axis=1),np.ones(5))
        self.assertTrue(np.all(d.weights[:,0]==0.2) or np.allclose(d.weights[:,0],0.2))
        for i,center in enumerate(d.centers):
            for j,observed in enumerate(d.observations):
                square=float(np.dot(center-observed,center-observed))
                expected=1.6*np.exp(-square/2)/(2*np.pi) if square<=4 else 0
                self.assertAlmostEqual(d.weights[i,j+1],expected,places=14)

    def test_graph_encoding(self):
        d=data('edge-triangle-seven')
        self.assertEqual(len(set(d.edges)),21)
        self.assertEqual(d.triangles.shape,(35,3))
        for triangle in d.triangles:
            endpoints=[v for edge in triangle for v in d.edges[edge]]
            self.assertEqual(len(set(endpoints)),3)
            self.assertTrue(all(endpoints.count(v)==2 for v in set(endpoints)))
        self.assertAlmostEqual(21*d.edge_coefficient+35*d.triangle_coefficient,0)

    def test_balanced_path_support_size(self):
        d=data('lattice-triangulations')
        self.assertEqual(d.n,12)
        self.assertEqual(d.state_count,2704156)
        self.assertEqual(d.completion_counts[24,12],d.state_count)
        # Pascal recursion and endpoint constraints establish the unranking table.
        for t in range(1,25):
            for k in range(1,min(t,12)+1):
                self.assertEqual(d.completion_counts[t,k],d.completion_counts[t-1,k]+d.completion_counts[t-1,k-1])

    def test_polymer_encoding(self):
        d=data('kou-hp20-square')
        self.assertEqual(d.sequence,'HPHPPHHPHPPHPHHPPHPH')
        self.assertEqual(d.temperature,0.5)
        self.assertEqual({tuple(v) for v in d.steps},{(1,0),(0,1),(-1,0),(0,-1)})
        self.assertTrue(all(j>i+1 and d.sequence[i]==d.sequence[j]=='H' for i,j in d.hydrophobic_pairs))
        self.assertEqual(len(d.all_pairs),190)

    def test_periodic_bonds(self):
        for case,side in [('physics-faul-ising',64),('physics-potts-square10',20)]:
            d=data(case)
            self.assertEqual(d.side,side)
            self.assertEqual(len(d.bonds),2*side*side)
            self.assertEqual(len({tuple(sorted(e)) for e in d.bonds}),2*side*side)
            degree=np.bincount(d.bonds.ravel(),minlength=side*side)
            np.testing.assert_array_equal(degree,np.full(side*side,4))
            for a,b in d.bonds:
                r,c=divmod(int(a),side);s,t=divmod(int(b),side)
                self.assertTrue((r==s and (c-t)%side in (1,side-1)) or
                                (c==t and (r-s)%side in (1,side-1)))
        self.assertEqual(data('physics-faul-ising').beta,1)
        self.assertEqual(data('physics-potts-square10').coupling,1.42)
        self.assertEqual(data('physics-potts-square10').n_colors,10)

    def test_definitions_not_runners(self):
        for case in CASES:
            for name in ('model_pymc.py','data_pymc.py'):
                code=(SOURCE/case/name).read_text()
                tree=ast.parse(code)
                self.assertNotIn('argparse',code)
                self.assertFalse(any(isinstance(x,ast.Call) and isinstance(x.func,ast.Attribute)
                                     and x.func.attr in ('sample','writer','to_csv') for x in ast.walk(tree)))
            for name in ('model_turing.jl','data_turing.jl'):
                code=(SOURCE/case/name).read_text()
                self.assertNotIn('sample(',code);self.assertNotIn('ARGS',code)


if __name__=='__main__':
    unittest.main()
