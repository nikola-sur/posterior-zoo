"""Optional independent source-formula check for EPRV3 dataset4."""
import importlib.util
import unittest
from test_model_expansion_continuous import load_model

def fixtures():
    import numpy as np
    return [np.array([.5,.25,.4,.2,.3,.3,.495]),np.array([.6,.2,.8,.7,.8,.2,.497])]

def reference(u,d):
    import numpy as np
    from scipy.optimize import brentq
    period=1.25*8000**u[0];k=1000**u[1]-1
    e=.2*np.sqrt(-2*np.log1p(-u[2]*(1-np.exp(-12.5))))
    omega=2*np.pi*u[3];jitter=100**u[5]-1;offset=2000*u[6]-1000
    mean=2*np.pi*(d.DT/period+u[4]);mean=(mean+np.pi)%(2*np.pi)-np.pi
    eccentric=np.array([brentq(lambda E:E-e*np.sin(E)-M,-np.pi,np.pi,xtol=1e-14) for M in mean])
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(eccentric/2),np.sqrt(1-e)*np.cos(eccentric/2))
    residual=d.VELOCITY-offset-k*(np.cos(nu+omega)+e*np.cos(omega))
    covariance=d.COVARIANCE+np.eye(len(residual))*jitter**2
    return -.5*(len(residual)*np.log(2*np.pi)+np.linalg.slogdet(covariance)[1]+residual@np.linalg.solve(covariance,residual))

@unittest.skipUnless(importlib.util.find_spec('pymc'),'Optional PyMC dependency')
class EprvModelTests(unittest.TestCase):
    def test_source_likelihood(self):
        import numpy as np
        d,m=load_model('eprv3-rv4-one');model=m.build_model();logp=model.compile_logp(jacobian=False)
        grad=model.compile_dlogp()
        for u in fixtures():
            state={'u_interval__':np.log(u/(1-u))}
            np.testing.assert_allclose(logp(state),reference(u,d),atol=1e-8,rtol=1e-10)
            self.assertTrue(np.isfinite(grad(state)).all())
        self.assertEqual(len(d.TIME),200)
        self.assertGreater(np.min(d.EIGENVALUE),0)
if __name__=='__main__':unittest.main()
