"""Exact propriety certificate for the SUR profile target."""
from fractions import Fraction
import json
from pathlib import Path
import unittest
DATA=Path(__file__).resolve().parents[1]/'generator/model_sources/drton-sur-profile-eight/data.json'
def det(a):
    if len(a)==1:return a[0][0]
    return sum((-1)**j*a[0][j]*det([r[:j]+r[j+1:] for r in a[1:]]) for j in range(len(a)))
class SURTargetTests(unittest.TestCase):
    def test_exact_propriety_bound(self):
        g=json.loads(DATA.read_text())['gram']
        a=[[Fraction(str(v))-(Fraction(1,5) if i==j else 0) for j,v in enumerate(r)] for i,r in enumerate(g)]
        for n in range(1,5):self.assertGreater(det([r[:n] for r in a[:n]]),0)
        # Sylvester: G > 0.2 I. C'C=diag(1+b1²,1+b2²), hence
        # det(C'GC) >= .04*(1+b1²)*(1+b2²); inverse fourth power is integrable.
if __name__=='__main__':unittest.main()
