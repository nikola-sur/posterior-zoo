"""Optional independent density checks for the variable-count sine-wave model."""
import importlib.util
import json
from pathlib import Path
import unittest
from test_model_expansion_continuous import load_model

def fixtures():
    import numpy as np
    return [dict(log_sigma=np.log(.7),log_scale=np.log(2.),log_period=np.linspace(-1,4,10),amplitude=np.linspace(.01,.2,10),phase=np.linspace(.2,5.8,10)),
            dict(log_sigma=np.log(.9),log_scale=np.log(1.5),log_period=np.linspace(-2,3,10),amplitude=np.linspace(.02,.3,10),phase=np.linspace(.4,5.6,10))]

def reference(point,d):
    import numpy as np
    residual=d.OBSERVATIONS.copy();sigma=np.exp(point['log_sigma']);scale=np.exp(point['log_scale'])
    values=[-.5*np.sum((residual/sigma)**2)]
    for a,p,phase in zip(point['amplitude'],np.exp(point['log_period']),point['phase']):
        residual-=a*np.sin(2*np.pi*d.TIMES/p+phase)
        values.append(-.5*np.sum((residual/sigma)**2))
    return np.array(values)-len(residual)*point['log_sigma']-10*point['log_scale']-np.sum(point['amplitude'])/scale

def internal(point,d):
    import numpy as np
    transform=lambda x,l,h: np.log((x-l)/(h-x))
    return {'log_sigma_interval__':transform(point['log_sigma'],d.LOG_SCALE_LOW,d.LOG_SCALE_HIGH),
            'log_scale_interval__':transform(point['log_scale'],d.LOG_SCALE_LOW,d.LOG_SCALE_HIGH),
            'log_period_interval__':transform(point['log_period'],-10,10),
            'amplitude_log__':np.log(point['amplitude']),
            'phase_interval__':transform(point['phase'],0,2*np.pi)}

@unittest.skipUnless(importlib.util.find_spec('pymc'), 'Optional PyMC dependency')
class BrewerModelTests(unittest.TestCase):
    def test_joint_count_and_continuous_density(self):
        import numpy as np
        d,m=load_model('brewer-two-periods'); model=m.build_model();evaluate=model.compile_logp(jacobian=False)
        actual=[];expected=[]
        for point in fixtures():
            inp=internal(point,d)
            actual.extend(float(evaluate(dict(inp,count=k))) for k in range(11))
            expected.extend(reference(point,d))
        np.testing.assert_allclose(np.array(actual)-actual[0],np.array(expected)-expected[0],atol=1e-7,rtol=1e-10)
        self.assertTrue(np.isneginf(evaluate(dict(inp,count=11))))
        data_path=Path(__file__).resolve().parents[1]/'generator/model_sources/brewer-two-periods/data.json'
        np.testing.assert_array_equal(d.OBSERVATIONS,np.array(json.loads(data_path.read_text())['observations']))
