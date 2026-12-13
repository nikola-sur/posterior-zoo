"""Optional independent mathematical checks for the recovered Ballnus targets."""
import importlib.util
import unittest
from test_model_expansion_continuous import load_model

@unittest.skipUnless(importlib.util.find_spec('pymc'), 'Optional PyMC dependency')
class BallnusModelTests(unittest.TestCase):
    def test_mrna_response_and_equal_rate_limit(self):
        import numpy as np
        from scipy.integrate import quad
        from scipy.stats import norm
        d,m=load_model('ballnus-mrna-m1a');model=m.build_model();evaluate=model.compile_logp(jacobian=False)
        self.assertEqual(len(d.TIMES),150)
        points=[[-.4,1.,-.6,-1.3,0],[-.4,1.,-1.3,-.6,0],[-.4,1.,-.6,-.6,0],[.9,1.,-.6,-1.3,0],[-.4,1.,-.6,-.600000001,0]]
        actual=[];expected=[]
        for x in map(np.array,points):
            onset,amplitude,beta,delta,sigma=10**x
            prediction=[amplitude*quad(lambda s:np.exp(-delta*s-beta*(t-onset-s)),0,max(t-onset,0),epsabs=1e-11)[0] for t in d.TIMES]
            expected.append(norm.logpdf(d.OBSERVATIONS,prediction,sigma).sum())
            actual.append(float(evaluate({'log10_parameters_interval__':np.log((x-d.LOWER)/(d.UPPER-x))})))
        np.testing.assert_allclose(np.array(actual)-actual[0],np.array(expected)-expected[0],rtol=1e-10,atol=1e-7)
        x=np.array(points[2]);gradient=model.compile_dlogp()
        self.assertTrue(np.isfinite(gradient({'log10_parameters_interval__':np.log((x-d.LOWER)/(d.UPPER-x))})).all())

    def test_vdp_three_state_ode_reference(self):
        import numpy as np
        from scipy.integrate import solve_ivp
        from scipy.stats import norm
        d,m=load_model('ballnus-forced-vdp-m5')
        self.assertEqual(d.OBSERVATIONS.shape,(101,3))
        theta=np.array([5.,5.,2.464,0,0,1,.2,.8,.2])
        def rhs(time,q):
            return [q[1],-theta[1]*(q[0]**2-1)*q[1]-q[0]+theta[0]*np.cos(2*np.pi*q[2]),theta[2]/(2*np.pi)]
        full=solve_ivp(rhs,(0,200),theta[3:6],t_eval=d.TIMES,method='DOP853',rtol=3e-13,atol=3e-15)
        self.assertTrue(full.success)
        implementation=norm.logpdf(d.OBSERVATIONS,m.trajectory(theta),theta[6:9]).sum()
        reference=norm.logpdf(d.OBSERVATIONS,full.y.T,theta[6:9]).sum()
        self.assertLess(abs(implementation-reference),1e-3)
