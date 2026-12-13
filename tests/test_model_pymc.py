"""Scientific checks for the separate PyMC model/data snippets.
Install pymc==6.5.0 to run these optional tests.

Checks target log-density differences at multiple physical states. These are implementation checks, not convergence tests.
"""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / 'generator/model_sources'
HAS_PYMC = importlib.util.find_spec('pymc') is not None


@unittest.skipUnless(HAS_PYMC, 'Optional PyMC sampling dependencies are not installed')
class PyMCModelCodeTests(unittest.TestCase):
    def test_density_differences(self):
        import numpy as np
        from scipy.special import logsumexp, ndtr
        def mixture(x, centers, variance):
            return logsumexp(-0.5*np.sum((x-centers)**2/variance, axis=-1))
        cases = {
            'neal-funnel-ten': ([{'v': -1., 'x': np.linspace(-1, 1, 9)}, {'v': 2., 'x': np.ones(9)}], lambda p,m: -p['v']**2/18-4.5*p['v']-0.5*np.exp(-p['v'])*np.sum(p['x']**2)),
            'vehtari-eight-schools-centered': ([{'mu': -1., 'tau': 2., 'theta': np.arange(8.)}, {'mu': 2., 'tau': 5., 'theta': np.zeros(8)}], lambda p,m: -0.5*(p['mu']/5)**2-np.log1p((p['tau']/5)**2)-8*np.log(p['tau'])-0.5*np.sum(((p['theta']-p['mu'])/p['tau'])**2)-0.5*np.sum(((np.array([28,8,-3,7,-1,1,18,12])-p['theta'])/np.array([15,10,16,11,9,11,10,18]))**2)),
            'kou-mixture20': ([{'x': np.array([2.18,5.76])}, {'x': np.array([4.,5.])}],lambda p,m: mixture(p['x'],m.CENTERS,0.01)),
            'fab-manywell-32': ([{'x': np.linspace(-2,2,32)}, {'x': np.full(32,0.3)}],lambda p,m: np.sum(-p['x'][::2]**4+6*p['x'][::2]**2+0.5*p['x'][::2]-0.5*p['x'][1::2]**2)),
            'dnest-spike-slab-20': ([{'x': np.linspace(-.2,.2,20)}, {'x': np.full(20,.031)}], lambda p,m: logsumexp([-20*np.log(.1)-50*np.sum(p['x']**2),np.log(100)-20*np.log(.01)-5000*np.sum((p['x']-.031)**2)])),
            'dabg-gmm16-a525': ([{'x': np.full(16,-5.2)}, {'x': np.full(16,5.3)}],lambda p,m: logsumexp([np.log(2)-.5*np.sum((p['x']+5.25)**2/np.linspace(.01,.2,16)),-.5*np.sum((p['x']-5.25)**2/np.linspace(.2,.01,16))])),
            'yao-flower-six': ([{'x': np.array([1.,2.])}, {'x': np.array([-3.,1.])}],lambda p,m: -.5*np.linalg.norm(p['x'])+3*np.cos(6*np.arctan2(p['x'][1],p['x'][0]))),
            'multinest-two-shells-10d': ([{'x': np.array([-3.5,2.,*([0.]*8)])}, {'x': np.linspace(-1,1,10)}], lambda p,m: logsumexp([-50*(np.linalg.norm(p['x']+np.array([3.5,*([0.]*9)]))-2)**2,-50*(np.linalg.norm(p['x']-np.array([3.5,*([0.]*9)]))-2)**2])),
            'pavliotis-square-difference-42297': ([{'x': np.array([1.,-1.])}, {'x': np.array([.1,.2])}],lambda p,m: -.5*(np.sum(p['x']**2)+(4.2297-(p['x'][0]-p['x'][1])**2)**2)),
            'ardizzone-red-conditional': ([{'x': np.array([1.,2.])}, {'x': np.array([-1.,.1])}],lambda p,m: mixture(p['x'],m.CENTERS,.04)),
            'multinest-eggbox': ([{'x': np.array([1.,2.])}, {'x': np.array([5.,6.])}],lambda p,m: (2+np.cos(p['x'][0]/2)*np.cos(p['x'][1]/2))**5),
            'polychord-rosenbrock-4': ([{'x': np.array([.1,.2,.3,.4])}, {'x': np.ones(4)}],lambda p,m: -np.sum((1-p['x'][:-1])**2)-100*np.sum((p['x'][1:]-p['x'][:-1]**2)**2)),
            'polychord-rastrigin': ([{'x': np.array([.1,.2])}, {'x': np.array([1.,-1.])}],lambda p,m: -np.sum(p['x']**2)+10*np.sum(np.cos(2*np.pi*p['x']))),
            'physics-phi4-broken': ([{'x': np.linspace(-2.,2.,128)}, {'x': np.ones(128)}],lambda p,m: np.dot(p['x'],p['x'][m.RIGHT])+np.dot(p['x'],p['x'][m.UP])-.956*np.sum(p['x']**2)-.022*np.sum(p['x']**4)),
            'yao-cauchy-location-100': ([{'theta': -10.}, {'theta': 9.}], lambda p,m: -np.sum(np.log1p((m.OBSERVATIONS-p['theta'])**2))),
            'physics-potts-cw4': ([{'z': np.array([1.,2.,3.])}, {'z': np.array([-1.,0.,1.])}],lambda p,m: -.5*np.sum(p['z']**2)+m.N*(logsumexp(np.sqrt(2*m.BETA/(m.N-1))*m.Q@p['z'])-np.log(4))),
            'physics-layden-10': ([{'z': np.linspace(-1,1,10)}, {'z': np.ones(10)}],lambda p,m: -.5*np.sum(p['z']**2)+np.sum(np.logaddexp(m.B+m.L@p['z'],-m.B-m.L@p['z']))),
        }
        def shear_reference(p,m):
            x=p['x'];k=29.7e6;mass=np.diag([16500.,16100.])
            stiffness=k*np.array([[x[0]+x[1],-x[1]],[-x[1],x[1]]])
            inverse_root=np.diag(1/np.sqrt(np.diag(mass)))
            eigenvalues=np.linalg.eigvalsh(inverse_root@stiffness@inverse_root)
            return -128*np.sum((eigenvalues/(2*np.pi*np.array([3.13,9.83]))**2-1)**2)-.5*np.sum(((np.log(x)-m.MU)/m.SIGMA)**2)-np.log(x).sum()
        def crafts_reference(p,m):
            x=p['x'];parts=[np.log(m.WEIGHTS[k])-.5*m.LOGDET[k]-.5*(x-m.MEANS[k])@m.PRECISION[k]@(x-m.MEANS[k]) for k in range(3)]
            return logsumexp(parts)-.5*np.sum(((m.Y-x[m.IDX])/5)**2)
        def u1_reference(p,m):
            angles=2*np.pi*ndtr(p['z']);h=angles[:256].reshape(16,16);v=angles[256:].reshape(16,16)
            plaquette=h+np.roll(v,-1,axis=1)-np.roll(h,-1,axis=0)-v
            return -.5*np.sum(p['z']**2)+7*np.cos(plaquette).sum()
        def xy_reference(p,m):
            a=(2*np.pi*ndtr(p['z'])).reshape(64,64)
            return -.5*np.sum(p['z']**2)+(np.cos(a-np.roll(a,-1,axis=0)).sum()+np.cos(a-np.roll(a,-1,axis=1)).sum())/.84265
        cases.update({
            'beck-au-shear-2dof':([{'x':np.array([1.3,.8])},{'x':np.array([.8,1.3])}],shear_reference),
            'crafts-inpainting-highnoise-0':([{'x':np.linspace(-5,5,10)},{'x':np.full(10,-2.)}],crafts_reference),
            'physics-u1-16':([{'z':np.linspace(-1,1,512)},{'z':np.sin(np.arange(512))}],u1_reference),
            'physics-faul-xy':([{'z':np.linspace(-1,1,4096)},{'z':np.sin(np.arange(4096))}],xy_reference),
        })
        boxes={'dnest-spike-slab-20':(-.5,.5), 'multinest-two-shells-10d':(-6,6), 'multinest-eggbox':(0,10*np.pi), 'polychord-rosenbrock-4':(-5,5), 'polychord-rastrigin':(-5.12,5.12)}
        for name,(points,reference) in cases.items():
            with self.subTest(model=name):
                path=SOURCES/name/'model_pymc.py'
                import sys
                data_spec=importlib.util.spec_from_file_location('data_pymc',SOURCES/name/'data_pymc.py')
                data_module=importlib.util.module_from_spec(data_spec)
                data_spec.loader.exec_module(data_module)
                sys.modules['data_pymc']=data_module
                spec=importlib.util.spec_from_file_location('sampling_'+name.replace('-','_'),path)
                module=importlib.util.module_from_spec(spec);exec(compile(Path(spec.origin).read_text(), spec.origin, 'exec'), module.__dict__)
                model=module.build_model()
                evaluate=model.compile_logp(jacobian=False)
                actual=[];expected=[]
                for point in points:
                    internal=dict(point)
                    if name=='beck-au-shear-2dof':internal['x_log__']=np.log(internal.pop('x'))
                    if 'tau' in internal:internal['tau_log__']=np.log(internal.pop('tau'))
                    if name in boxes:
                        lo,hi=boxes[name];x=internal.pop('x')
                        internal['x_interval__']=np.log((x-lo)/(hi-x))
                    actual.append(float(evaluate(internal)))
                    expected.append(float(reference(point,module)))
                self.assertTrue(np.isfinite(actual).all())
                self.assertAlmostEqual(actual[1]-actual[0],expected[1]-expected[0],places=8)


if __name__=='__main__':unittest.main()
