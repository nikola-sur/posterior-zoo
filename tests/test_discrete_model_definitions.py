"""Checks complete finite distributions in the Code/Data PPL examples."""
import ast
import importlib.util
from pathlib import Path
import unittest
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'generator/model_sources'
if not SOURCE.exists():
    SOURCE=ROOT/'dist/models'
COUNTS={'latin-square-order-three':12,'aoki-forbidden-diagonal':2,
        'hexagon-matchings':463,'quadrangulation-orientations':243,
        'schofield-band-errors-three':120,'fernandez-nuclear-family-35':7}


def data(case):
    spec=importlib.util.spec_from_file_location(case,SOURCE/case/'data_pymc.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


class FiniteModelDefinitions(unittest.TestCase):
    def test_complete_distributions(self):
        for case,n in COUNTS.items():
            m=data(case)
            self.assertEqual(len(m.states),n,case)
            self.assertEqual(len({tuple(s) for s in m.states}),n,case)
            self.assertEqual(m.probabilities.shape,(n,),case)
            self.assertTrue(np.all(m.probabilities>0),case)
            self.assertAlmostEqual(float(m.probabilities.sum()),1,places=14)
            if case!='fernandez-nuclear-family-35':
                np.testing.assert_allclose(m.probabilities,np.full(n,1/n),rtol=0,atol=0)

    def test_latin_full_squares(self):
        m=data('latin-square-order-three')
        for state in m.states:
            square=state.reshape(3,3)
            for i in range(3):
                self.assertEqual(set(square[i,:]),{0,1,2})
                self.assertEqual(set(square[:,i]),{0,1,2})
        self.assertAlmostEqual(m.probabilities[m.states[:,0]==0].sum(),1/3)

    def test_table_margins(self):
        for state in data('aoki-forbidden-diagonal').states:
            table=state.reshape(3,3)
            np.testing.assert_array_equal(table.sum(axis=0),[1,1,1])
            np.testing.assert_array_equal(table.sum(axis=1),[1,1,1])
            np.testing.assert_array_equal(table.diagonal(),[0,0,0])

    def test_matching_sectors(self):
        m=data('hexagon-matchings');sectors=[0,0,0]
        for state in m.states:
            degree=[0]*32
            for chosen,(a,b) in zip(state,m.graph()):
                degree[a]+=chosen;degree[b]+=chosen
            self.assertLessEqual(max(degree),1)
            holes=[i for i,d in enumerate(degree) if d==0]
            self.assertIn(len(holes),(0,2))
            sectors[0 if not holes else 1 if holes==[30,31] else 2]+=1
        self.assertEqual(sectors,[1,32,430])

    def test_orientation_degrees(self):
        m=data('quadrangulation-orientations')
        for state in m.states:
            out={v:0 for edge in m.graph() for v in edge}
            for reverse,(a,b) in zip(state,m.graph()):
                out[b if reverse else a]+=1
            self.assertEqual(out.pop('s'),0);self.assertEqual(out.pop('t'),0)
            self.assertEqual(set(out.values()),{2})

    def test_band_constraints(self):
        m=data('schofield-band-errors-three')
        histories=m.histories()
        observations={tuple(int(x in (1,3)) for x in h) for h in histories}
        for state in m.states:
            for observed in observations:
                self.assertEqual(sum(n for n,h in zip(state,histories)
                                     if tuple(int(x in (1,3)) for x in h)==observed),1)
            for t in range(3):
                self.assertEqual(sum(n*((h[t]==2)-(h[t]==3)) for n,h in zip(state,histories)),0)

    def test_pedigree_posterior(self):
        m=data('fernandez-nuclear-family-35')
        expected=[]
        founder=[0.25**2,2*0.75*0.25,0.75**2]
        for mother,father,child in m.states:
            a,b=mother/2,father/2
            transmission=[(1-a)*(1-b),a*(1-b)+(1-a)*b,a*b]
            expected.append(founder[mother]*founder[father]*transmission[child]
                            *transmission[2]**17*transmission[1]**17)
        expected=np.array(expected);expected/=expected.sum()
        np.testing.assert_allclose(m.probabilities,expected,rtol=1e-14)

    def test_code_is_model_not_runner(self):
        for case in COUNTS:
            for filename in ('model_pymc.py','data_pymc.py'):
                code=(SOURCE/case/filename).read_text()
                tree=ast.parse(code)
                calls=[node.func for node in ast.walk(tree) if isinstance(node,ast.Call)]
                self.assertFalse(any(isinstance(f,ast.Attribute) and f.attr in ('sample','to_csv','writer')
                                     for f in calls),filename)
                self.assertNotIn('argparse',code)
            for filename in ('model_turing.jl','data_turing.jl'):
                code=(SOURCE/case/filename).read_text()
                self.assertNotIn('sample(',code);self.assertNotIn('ARGS',code)
            self.assertIn('pm.Categorical', (SOURCE/case/'model_pymc.py').read_text())
            self.assertIn('configuration :=', (SOURCE/case/'model_turing.jl').read_text())


if __name__=='__main__':
    unittest.main()
