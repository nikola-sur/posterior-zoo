"""Regression against independently evaluated native physical energies/support."""
import importlib.util
import json
from pathlib import Path
import sys
import unittest
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
HAS_PYMC = importlib.util.find_spec('pymc') is not None

def load_model(key):
    directory = ROOT/'generator/model_sources'/key
    previous = sys.modules.pop('data_pymc',None)
    sys.path.insert(0,str(directory))
    try:
        spec=importlib.util.spec_from_file_location('physical_model',directory/'model_pymc.py')
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        return module
    finally:
        sys.path.pop(0);sys.modules.pop('data_pymc',None)
        if previous is not None:sys.modules['data_pymc']=previous

@unittest.skipUnless(HAS_PYMC,'optional PyMC runtime')
class PhysicalDefinitions(unittest.TestCase):
    def test_alanine_native_energy_and_forces(self):
        m=load_model('aldp-300k-implicit-ff96')
        logp=m.model.compile_logp();grad=m.model.compile_dlogp()
        fixtures=json.loads((ROOT/'generator/inputs/alanine-density-fixtures.json').read_text())['fixtures']
        for f in fixtures:
            point={'z':np.array(f['z'])}
            np.testing.assert_allclose(logp(point),f['log_density'],rtol=1e-10,atol=1e-7)
            np.testing.assert_allclose(grad(point)@f['direction'],f['directional_derivative'],rtol=1e-8,atol=2e-6)

    def test_full_two_box_support(self):
        m=load_model('physics-nonadditive-2box');x=m.INITIAL_POSITION.copy();b=m.INITIAL_BOX.copy()
        self.assertEqual(len(b),3200)
        self.assertEqual(m.support(b,x),0)
        x[0,0]=.01;x[1]=[m.SIDE-.01,x[0,1]]
        self.assertEqual(m.support(b,x),-np.inf)
        b[1600]=0
        self.assertEqual(m.support(b,m.INITIAL_POSITION),-np.inf)

if __name__=='__main__':unittest.main()
