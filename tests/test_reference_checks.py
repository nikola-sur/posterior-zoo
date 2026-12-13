import itertools
import unittest
from generator.reference_checks import orientation_constraints, verify


class ReferenceChecks(unittest.TestCase):
    def test_degree_constraints_against_all_binary_orientations(self):
        # Q1, written independently as an undirected edge list. Try every
        # direction assignment instead of the production constraint search.
        edges = [('x0','s'), ('x0','x1'), ('x1','v'), ('x1','w'),
                 ('v','s'), ('v','t'), ('w','s'), ('w','t')]
        vertices = {v for e in edges for v in e}
        count = 0
        for directions in itertools.product((0, 1), repeat=len(edges)):
            degrees = {v: 0 for v in vertices}
            for edge, direction in zip(edges, directions):
                degrees[edge[direction]] += 1
            count += all(degrees[v] == (0 if v in ('s', 't') else 2) for v in vertices)
        self.assertEqual(sum(orientation_constraints(1)), count)
        self.assertEqual(count, 1)

    def test_a_lost_rare_state_is_not_hidden_by_absolute_tolerance(self):
        with self.assertRaises(AssertionError):
            verify({'mass': [1., 0.]}, {'mass': [1., 6.167593998390139e-22]})

    def test_incompatible_shapes_and_missing_fields_fail(self):
        with self.assertRaises(ValueError):
            verify({'mass': 1.}, {'mass': [1.]})
        with self.assertRaises(ValueError):
            verify({}, {'mass': 1.})
