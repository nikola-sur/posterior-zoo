import unittest
from generator.independent_math import calculate


class IndependentTargetAudit(unittest.TestCase):
    def test_independently_reconstructed_reference_quantities(self):
        # Gaussian marginalization, adaptive quadrature and graph enumeration
        # are implemented separately from the plot generators and their tests.
        results=calculate()
        self.assertEqual(len(results),8)
        self.assertTrue(all(r['outcome']=='pass' for r in results.values()))
