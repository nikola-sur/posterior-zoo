"""Full-state support and exact-weight checks for standalone direct samplers."""
import csv
from collections import Counter
import importlib.util
from itertools import combinations
import json
import math
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT/'generator/sampling_sources'
if not SOURCES.exists():
    SOURCES = ROOT/'dist/sampling'
CASES = ('latin-square-order-three', 'aoki-forbidden-diagonal', 'hexagon-matchings',
         'quadrangulation-orientations', 'lattice-triangulations', 'echard-four-branch-failure',
         'fernandez-nuclear-family-35', 'jpda-five-by-sixteen', 'edge-triangle-seven',
         'schofield-band-errors-three','physics-layden-10','physics-potts-cw4','kou-hp20-square')


def load(case):
    spec = importlib.util.spec_from_file_location(case, SOURCES/case/'sample.py')
    module = importlib.util.module_from_spec(spec)
    exec(compile(Path(spec.origin).read_text(), spec.origin, 'exec'), module.__dict__)
    return module


class DirectSamplingChecks(unittest.TestCase):
    def test_latin_complete_support(self):
        states = load(CASES[0]).enumerate_states()
        self.assertEqual(len(set(states)), 12)
        for s in states:
            for i in range(3):
                self.assertEqual(set(s[3*i:3*i+3]), {0,1,2})
                self.assertEqual(set(s[i::3]), {0,1,2})
        self.assertEqual(sum(s[0] == 0 for s in states), 4)

    def test_table_complete_support(self):
        states = load(CASES[1]).enumerate_states()
        self.assertEqual(len(set(states)), 2)
        for s in states:
            self.assertEqual([s[0],s[4],s[8]], [0,0,0])
            for i in range(3):
                self.assertEqual(sum(s[3*i:3*i+3]),1)
                self.assertEqual(sum(s[i::3]),1)

    def test_matching_constraints_and_sector_counts(self):
        model = load(CASES[2])
        states,edges = model.enumerate_states(),model.graph()
        counts = [0,0,0]
        for s in states:
            degrees = [0]*32
            for chosen,(a,b) in zip(s,edges):
                if chosen:
                    degrees[a] += 1
                    degrees[b] += 1
            self.assertLessEqual(max(degrees),1)
            holes = [i for i,d in enumerate(degrees) if d == 0]
            self.assertIn(len(holes),(0,2))
            counts[0 if not holes else 1 if holes == [30,31] else 2] += 1
        self.assertEqual(counts,[1,32,430])

    def test_orientation_constraints_and_sector_counts(self):
        model = load(CASES[3])
        edges = model.graph()
        counts=[0,0,0]
        for state in model.enumerate_states():
            degree = {v:0 for edge in edges for v in edge}
            for reverse,(a,b) in zip(state,edges):
                degree[b if reverse else a] += 1
            self.assertEqual(degree.pop('s'),0)
            self.assertEqual(degree.pop('t'),0)
            self.assertEqual(set(degree.values()),{2})
            left = any(bit and a.startswith('v') and b == 'x0' for bit,(a,b) in zip(state,edges))
            right = any(bit and a.startswith('w') and b == 'x0' for bit,(a,b) in zip(state,edges))
            self.assertFalse(left and right)
            counts[0 if left else 2 if right else 1] += 1
        self.assertEqual(counts,[121,1,121])

    def test_strip_partition_against_direct_enumeration(self):
        model = load(CASES[4])
        # A smaller strip permits independent exhaustive summation of path weights.
        model.N=4
        total=0
        for up in combinations(range(8),4):
            up=set(up)
            h=area=0
            for i in range(8):
                h += 1 if i in up else -1
                area += abs(h)
            total += 2**area
        self.assertEqual(model.suffix_weights()[0][0],total)
        rng=random.Random(123)
        for _ in range(100):
            state=model.draw_state(rng,model.suffix_weights())
            pairs=list(zip(state[::2],state[1::2]))
            self.assertEqual(pairs[0],(0,0))
            self.assertEqual(pairs[-1],(4,4))
            for (i,j),(k,l) in zip(pairs,pairs[1:]):
                self.assertIn((k-i,l-j),((1,0),(0,1)))

    def test_failure_physical_coordinates(self):
        model=load(CASES[5])
        rng=random.Random(9)
        signs=set()
        for _ in range(1000):
            x1,x2,u,v=model.draw_state(rng)
            self.assertAlmostEqual(u,(x1+x2)/math.sqrt(2))
            self.assertAlmostEqual(v,(x1-x2)/math.sqrt(2))
            # Evaluate four original branches independently of the rotated support test.
            branches=[3+0.1*(x1-x2)**2-(x1+x2)/math.sqrt(2),
                      3+0.1*(x1-x2)**2+(x1+x2)/math.sqrt(2),
                      x1-x2+6/math.sqrt(2),x2-x1+6/math.sqrt(2)]
            self.assertLessEqual(min(branches),1e-12)
            signs.add((u>0,v>0))
        self.assertEqual(len(signs),4)

    def test_cli_and_seed_reproducibility(self):
        with tempfile.TemporaryDirectory() as tmp:
            for case in CASES:
                a,b=Path(tmp)/'a.csv',Path(tmp)/'b.csv'
                command=[sys.executable,str(SOURCES/case/'sample.py'),'--draws','20','--seed','19']
                for dest in (a,b):
                    subprocess.run(command+['--output',str(dest)],check=True,capture_output=True)
                self.assertEqual(a.read_bytes(),b.read_bytes(),case)
                with a.open() as f:
                    rows=list(csv.reader(f))
                self.assertEqual(len(rows),21,case)
                self.assertTrue(all(len(r)==len(rows[0]) for r in rows),case)

    def test_pedigree_full_joint_and_parental_marginal(self):
        model=load('fernandez-nuclear-family-35')
        states,weights=model.weighted_states()
        self.assertEqual(len(states),7)
        total=sum(weights)
        maternal_aa=sum(w for (m,f,u),w in zip(states,weights) if m == 2)/total
        self.assertAlmostEqual(maternal_aa,0.49999872843747856,places=14)
        # Marginalizing the untyped child recovers the parental likelihood exactly.
        for m,f,_ in states:
            child_mass=[w for (a,b,c),w in zip(states,weights) if a==m and b==f]
            founder=[1,6,9]
            expected=founder[m]*founder[f]*(m*(2-f)+(2-m)*f)**17*(m*f)**17*4
            self.assertEqual(sum(child_mass),expected)

    def test_jpda_partition_and_draw_constraints(self):
        model=load('jpda-five-by-sixteen')
        candidates,z=model.prepare_sampler()
        # Independent complete enumeration accumulates weights by detection count.
        counts=[0]*6;mass=[0.0]*6
        def visit(i,used,detected,weight):
            if i == 5:
                counts[detected] += 1;mass[detected] += weight;return
            visit(i+1,used,detected,weight)
            x,y=model.CENTERS[i]
            for j,(a,b) in enumerate(model.OBSERVED,1):
                d2=(a-x)**2+(b-y)**2
                if j not in used and d2 <= 4:
                    visit(i+1,used|{j},detected+1,weight*8*math.exp(-d2/2)/(2*math.pi))
        visit(0,set(),0,1.0)
        self.assertEqual(sum(counts),310294)
        self.assertAlmostEqual(z(0,0)/sum(mass),1.0,places=12)
        self.assertAlmostEqual(mass[5]/sum(mass),0.4896123900,places=9)
        rng=random.Random(123)
        for _ in range(100):
            sample=model.draw_state(rng,candidates,z)
            positive=[j for j in sample if j]
            self.assertEqual(len(positive),len(set(positive)))
            for i,j in enumerate(sample):
                self.assertIn(j,[c[0] for c in candidates[i]])

    def test_edge_triangle_enumeration(self):
        model=load('edge-triangle-seven')
        keys,groups,masses=model.prepare_sampler()
        self.assertEqual(sum(map(len,groups.values())),2**21)
        # Under uniform enumeration, the edge histogram must be binomial.
        for e in range(22):
            self.assertEqual(sum(len(v) for (m,t),v in groups.items() if m==e),math.comb(21,e))
        # Each of 35 possible triangles is present in exactly 1/8 of all graphs.
        self.assertEqual(sum(t*len(v) for (e,t),v in groups.items()),35*2**18)
        for key in keys:
            for mask in (groups[key][0],groups[key][-1]):
                edges={edge for i,edge in enumerate(model.EDGES) if mask & (1 << i)}
                triangles=sum((a,b) in edges and (a,c) in edges and (b,c) in edges
                              for a,b,c in combinations(range(7),3))
                self.assertEqual((len(edges),triangles),key)

    def test_band_error_support(self):
        model=load('schofield-band-errors-three')
        histories=model.histories()
        states=model.enumerate_states()
        self.assertEqual(len(states),120)
        high_error=0
        for state in states:
            observed=Counter()
            balance=[0,0,0]
            for count,history in zip(state,histories):
                observed[tuple(int(v in (1,3)) for v in history)] += count
                for i,v in enumerate(history):
                    balance[i] += count*((v==2)-(v==3))
            self.assertEqual(len(observed),7)
            self.assertEqual(set(observed.values()),{1})
            self.assertEqual(balance,[0,0,0])
            high_error += sum(n*h.count(2) for n,h in zip(state,histories)) >= 3
        self.assertEqual(high_error,60)

    def test_ising_against_frozen_full_mass(self):
        model=load('physics-layden-10')
        states,weights=model.prepare_sampler()
        values=json.loads((ROOT/'dist/figure-data/physics-layden-10.json').read_text())['values']
        self.assertEqual(len(states),1024)
        total=sum(weights)
        for actual,expected in zip(weights,values['state_mass']):
            self.assertAlmostEqual(actual/total,expected,places=12)

    def test_potts_reference_and_full_state(self):
        model=load('physics-potts-cw4')
        w,z=model.prepare_sampler()
        named=[math.exp(w[k]+z[3][576-k]-z[4][576]) for k in range(577)]
        self.assertAlmostEqual(sum(named),1.0,places=10)
        self.assertAlmostEqual(sum(k*p for k,p in enumerate(named)),144,places=7)
        self.assertAlmostEqual(4*sum(named[289:]),0.295004241561385,places=10)
        rng=random.Random(42)
        for _ in range(50):
            row=model.draw_state(rng,w,z)
            self.assertEqual(len(row),580)
            self.assertEqual(row[:4],[row[4:].count(c) for c in range(4)])
            self.assertEqual(sum(row[:4]),576)

    def test_hp20_support_and_proposal_reversibility(self):
        model=load('kou-hp20-square')
        rng=random.Random(19)
        state=tuple((i,0) for i in range(20))
        self.assertEqual(model.contacts(state),0)
        examples=[]
        for t in range(1000):
            state=model.step(rng,state)
            self.assertEqual(state[:2],((0,0),(1,0)))
            self.assertEqual(len(set(state)),20)
            self.assertTrue(all(abs(x-u)+abs(y-v)==1 for (x,y),(u,v) in zip(state,state[1:])))
            if t%250 == 0:
                examples.append(state)
        for state in examples:
            proposals=Counter(model.propose(state,p,s) for p in range(1,19) for s in model.SYMMETRIES)
            # Check exact proposal multiplicity and Metropolis detailed balance.
            for other,multiplicity in list(proposals.items())[:10]:
                reverse=sum(model.propose(other,p,s)==state for p in range(1,19) for s in model.SYMMETRIES)
                self.assertEqual(multiplicity,reverse)
                weight=math.exp(2*model.contacts(state));other_weight=math.exp(2*model.contacts(other))
                self.assertAlmostEqual(weight*multiplicity*min(1,other_weight/weight),
                                       other_weight*reverse*min(1,weight/other_weight),places=7)


if __name__ == '__main__':
    unittest.main()
