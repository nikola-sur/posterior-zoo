"""Additional audit calculations, implemented separately from plot generators.

Checks selected stated targets, not fidelity of every upstream experiment.
Run: python -m generator.independent_math
"""
import ast
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import i0
from scipy.stats import norm

ROOT = Path(__file__).resolve().parents[1]


def calculate():
    results = {}
    def record(key, quantity, computed, expected, tolerance, scope):
        if not abs(computed-expected) <= tolerance:
            raise AssertionError((key, quantity, computed, expected))
        results[key] = dict(quantity=quantity, computed=float(computed), expected=expected,
                            absolute_tolerance=tolerance, scope=scope, outcome='pass')
    angular = quad(lambda t: math.exp(3*math.cos(6*t)), 0, 2*math.pi, epsabs=1e-10)[0]
    radial = quad(lambda r: r*math.exp(-r/2), 0, np.inf)[0]
    record('yao-flower-six','Cartesian normalizer',math.exp(5)*angular*radial,
           8*math.pi*math.exp(5)*i0(3),1e-7,'Polar Jacobian included; verifies the stated linear-radius target.')
    record('neal-funnel-ten','Expected count v < -5 in 2000 independent draws',
           2000*norm.cdf(-5/3),95.5807045456294,1e-10,'Normal marginal only; no mixing or source replay claim.')
    z = quad(lambda x: math.exp(-x**4+6*x*x+.5*x-10),-np.inf,np.inf,epsabs=1e-12)[0]
    record('fab-manywell-32','log Z for 16 independent pairs',16*(math.log(z)+10+.5*math.log(2*math.pi)),
           164.69567531318,1e-9,'One-dimensional quadrature of each pair; checks the tilt and normalization.')
    prior_linear=2*norm.sf(3)
    prior_curved=quad(lambda v:2*norm.sf(3+.2*v*v)*norm.pdf(v),-3,3,epsabs=1e-13)[0]
    record('echard-four-branch-failure','Conditional linear-tail mass',prior_linear/(prior_linear+prior_curved),
           .6056978416,1e-10,'Independent normal-coordinate integration; curved-only region excludes linear tails.')
    p=np.array([8,7,6,5,4])/17
    record('cityscapes-mask-flips','Smallest mask probability',float(np.prod(p)),.0047328709863,1e-13,
           'All five classes assumed present; label masks then have 32 distinct outcomes.')
    y=np.array([28,8,-3,7,-1,1,18,12]);se=np.array([15,10,16,11,9,11,10,18])
    def logkernel(tau):
        covariance=np.diag(se**2+tau**2)+25*np.ones((8,8))
        return -.5*(np.linalg.slogdet(covariance)[1]+y@np.linalg.solve(covariance,y))-math.log1p((tau/5)**2)
    shift=logkernel(0)
    density=lambda tau:math.exp(logkernel(tau)-shift)
    denominator=quad(density,0,np.inf,epsabs=1e-11)[0]
    record('vehtari-eight-schools-centered','P(tau < 1)',quad(density,0,1,epsabs=1e-11)[0]/denominator,
           .1999008490,1e-10,'Direct Gaussian covariance marginalization with N(0,5) mean and half-Cauchy(0,5) scale prior.')
    data_path=ROOT/'dist/data/yao-cauchy-location-100.json'
    if data_path.exists():
        observations=json.loads(data_path.read_text())['dat']
    else:
        # Public downloads embed their inputs. Read the literal without importing
        # CmdStanPy or executing the sampler, keeping this reference check lightweight.
        program=ROOT/'dist/sampling/yao-cauchy-location-100/sample_stan.py'
        tree=ast.parse(program.read_text())
        assignment=next(node for node in tree.body if isinstance(node,ast.Assign)
                        and any(isinstance(t,ast.Name) and t.id=='DATA' for t in node.targets))
        observations=ast.literal_eval(assignment.value)['dat']
    y=np.array(observations)
    shift=-np.log1p((y-10)**2).sum()
    density=lambda mu:np.exp(-np.log1p((y-mu)**2).sum()-shift)
    breaks=[-np.inf,-100,-20,-12,-10,-8,0,8,10,12,20,100,np.inf]
    masses=[quad(density,a,b,epsabs=1e-14,epsrel=1e-10)[0] for a,b in zip(breaks,breaks[1:])]
    record('yao-cauchy-location-100','P(location < 0)',sum(masses[:6])/sum(masses),
           .00000170652414878024,1e-14,'Fresh piecewise full-line quadrature of the frozen observations; data-generation fidelity not re-established.')
    # Enumerate graphs from edge triples, independently of stored graph masks.
    edges=[(i,j) for i in range(7) for j in range(i+1,7)]
    index={e:k for k,e in enumerate(edges)}
    state=np.arange(2**21,dtype=np.uint32)
    edge_count=np.zeros(len(state),dtype=np.uint8);triangles=np.zeros(len(state),dtype=np.uint8)
    for k in range(21):edge_count+=(state>>k)&1
    for i in range(7):
        for j in range(i+1,7):
            for k in range(j+1,7):
                mask=sum(1<<index[e] for e in [(i,j),(i,k),(j,k)])
                triangles+=(state&mask)==mask
    weights=np.exp((-40*edge_count.astype(float)+24*triangles.astype(float))/7)
    assert weights[0] == weights[-1] == 1, 'Empty and complete graph weights must agree'
    record('edge-triangle-seven','P(edge count >= 11)',weights[edge_count>=11].sum()/weights.sum(),
           .482766146868,1e-10,'Enumerates all 2^21 labeled graphs; validates the selected finite law, not asymptotic mixing.')
    return results


if __name__ == '__main__':
    print(json.dumps(calculate(),indent=2))
