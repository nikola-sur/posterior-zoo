"""Optional PyMC density checks for five independently implemented targets."""
import importlib.util
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
IDS = ['sbibm-two-moons-01', 'sbibm-slcp-01', 'noe-mueller-2d', 'tak-sensors-6', 'noe-dimer36-solvent']

def load_model(key):
    folder = ROOT/'generator/model_sources'/key
    modules=[]
    for name in ['data_pymc','model_pymc']:
        spec=importlib.util.spec_from_file_location(name,folder/(name+'.py'))
        module=importlib.util.module_from_spec(spec)
        sys.modules[name]=module
        spec.loader.exec_module(module)
        modules.append(module)
    return modules

def cases(key, d):
    import numpy as np
    if key == IDS[0]:
        points=[dict(theta=np.array([.8,.7])), dict(theta=np.array([-.9,-.7]))]
        def ref(p):
            a,b=p['theta']; u=d.OBSERVATION[0]+abs(a+b)/np.sqrt(2)-.25
            v=d.OBSERVATION[1]-(b-a)/np.sqrt(2)
            return -.5*((np.hypot(u,v)-.1)/.01)**2 if u>=0 else -np.inf
    elif key == IDS[1]:
        points=[dict(theta=np.array([.3,-.2,1.2,-1.4,.5])),dict(theta=np.array([-1.,.5,-1.1,1.8,-.4]))]
        def ref(p):
            x=p['theta']; cov=np.diag(x[2:4]**4+1e-6)
            cov[0,1]=cov[1,0]=x[2]**2*x[3]**2*np.tanh(x[4])
            residual=d.OBSERVATIONS-x[:2]
            return -2*np.linalg.slogdet(cov)[1]-.5*np.einsum('ni,ij,nj->',residual,np.linalg.inv(cov),residual)
    elif key == IDS[2]:
        points=[dict(x=np.array([-.5,1.4])),dict(x=np.array([.3,.1]))]
        def ref(p):
            x,y=p['x']; total=0.
            for amp,c,a,b,cc in zip(d.AMPLITUDES,d.CENTERS,d.A,d.B,d.C):
                total += amp*np.exp(a*(x-c[0])**2+b*(x-c[0])*(y-c[1])+cc*(y-c[1])**2)
            return -.1*total
    elif key == IDS[3]:
        points=[dict(coordinates=np.array([[.1,.2],[.4,.8],[.6,.4],[.9,.9]])),dict(coordinates=np.array([[.2,.3],[.5,.7],[.7,.5],[1.,.8]]))]
        def ref(p):
            positions=np.vstack([p['coordinates'],[[.5,.3],[.3,.7]]]); lp=-np.sum(p['coordinates']**2)/200
            for a,b,m in zip(d.FIRST,d.SECOND,d.MEASURED):
                r=np.linalg.norm(positions[a]-positions[b]); logdet=-r*r/.18
                lp+= logdet-.5*((m-r)/.02)**2 if m>0 else np.log(-np.expm1(logdet))
            return lp
    else:
        grid=np.array([(x,y) for x in np.linspace(-2.5,2.5,7) for y in np.linspace(-2.5,2.5,7)])[:38]
        points=[dict(positions=grid),dict(positions=grid*1.03+np.array([.03,-.02])),dict(positions=grid+np.array([1.,1.]))]
        def ref(p):
            x=p['positions']; energy=0.
            for j in range(38):
                for k in range(j+1,38):
                    if (j,k)!=(0,1): energy+=(1.1/np.linalg.norm(x[j]-x[k]))**12
            q=2*(np.linalg.norm(x[0]-x[1])-1.5)
            energy+=-.5*q-25*q*q+10*q**4
            energy+=20*((x[0,0]+x[1,0])**2+x[0,1]**2+x[1,1]**2)
            energy+=200*np.sum(np.maximum(abs(x)-3,0)**2)
            return -energy
    return points, ref

@unittest.skipUnless(importlib.util.find_spec('pymc'), 'Optional PyMC dependency')
class ExpandedContinuousTests(unittest.TestCase):
    def test_independent_densities(self):
        import numpy as np
        for key in IDS:
            with self.subTest(key=key):
                d,m=load_model(key); model=m.build_model(); evaluate=model.compile_logp(jacobian=False)
                points,ref=cases(key,d); values=[]
                for point in points:
                    internal=point
                    if key in IDS[:2]:
                        bound=1 if key==IDS[0] else 3
                        theta=point['theta']; internal={'theta_interval__':np.log((theta+bound)/(bound-theta))}
                    values.append(float(evaluate(internal)))
                for j in range(1,len(points)):
                    np.testing.assert_allclose(values[j]-values[0],ref(points[j])-ref(points[0]),rtol=1e-10,atol=1e-7)
                if key==IDS[0]: self.assertTrue(np.isneginf(evaluate({'theta_interval__':np.zeros(2)})))
                gradient=model.compile_dlogp(); self.assertTrue(np.isfinite(gradient(internal)).all())
if __name__=='__main__': unittest.main()
