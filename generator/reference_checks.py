"""Run deterministic catalogue reference calculations, without running samplers.

From a repository checkout with requirements.txt installed:
    python -m generator.reference_checks --case hexagon-matchings
    python -m generator.reference_checks --all
Exit status 1 means a checked value differs from its archived expectation.
"""
import argparse
from itertools import permutations, combinations
import json
from pathlib import Path
import numpy as np
from .improve_figures import pedigree, triangulations, hexagons, orientations, associations
from .enrich_figures import potts_marginal, ising, alias_mass

ROOT = Path(__file__).resolve().parents[1]


def latin_squares():
    rows = list(permutations(range(3)))
    squares = [(a, b, c) for a in rows for b in rows for c in rows
               if all(len({a[j], b[j], c[j]}) == 3 for j in range(3))]
    moves = sum(s[a][c] == s[b][d] and s[a][d] == s[b][c]
                for s in squares for a, b in combinations(range(3), 2)
                for c, d in combinations(range(3), 2))
    return {'states': len(squares), 'proper_intercalate_moves': moves,
            'state_probability': 1 / len(squares)}


def forbidden_diagonal():
    states = [p for p in permutations(range(3)) if all(i != p[i] for i in range(3))]
    moves = sum(sum(x != y for x, y in zip(a, b)) == 2
                for a, b in combinations(states, 2))
    return {'states': len(states), 'degree_two_connections': moves,
            'state_probability': 1 / len(states)}


def orientation_constraints(n=6):
    """Independent enumeration by outdegree constraints, with no cycle moves.

At each vertex choose which unresolved edges point outwards. Forced choices
are visited first. Every full orientation has exactly one recursion path.
"""
    edges = [('x0', 's'), ('x0', 'x1')]
    for i in range(1, n+1):
        for side in ('v', 'w'):
            bar = f'{side}bar{i}'
            edges.append((f'x{i}', bar))
            if i >= 2:
                edges.extend([(f'{side}{i}', bar), (f'{side}{i}', 'x0')])
            edges.extend([(bar, f'{side}{i+1}'), (bar, f'x{i+1}')]
                         if i < n else [(bar, 's'), (bar, 't')])
    vertices = sorted({v for e in edges for v in e})
    incident = {v: {i for i, e in enumerate(edges) if v in e} for v in vertices}
    target = {v: 0 if v in ('s', 't') else 2 for v in vertices}
    sectors = [0, 0, 0]

    def visit(pending, needed, reversed_edges):
        if not pending:
            if any(needed.values()):
                return
            left = any(i in reversed_edges for i, (a, b) in enumerate(edges)
                       if a.startswith('v') and b == 'x0')
            right = any(i in reversed_edges for i, (a, b) in enumerate(edges)
                        if a.startswith('w') and b == 'x0')
            assert not (left and right)
            sectors[0 if left else 2 if right else 1] += 1
            return
        candidates = []
        for v in vertices:
            active = incident[v] & pending
            if not 0 <= needed[v] <= len(active):
                return
            if active:
                candidates.append((min(needed[v], len(active)-needed[v]), len(active), v, active))
        _, _, v, active = min(candidates, key=lambda x: x[:3])
        for outgoing in combinations(sorted(active), needed[v]):
            outgoing = set(outgoing)
            new_needed = needed.copy()
            new_needed[v] = 0
            changed = set(reversed_edges)
            for i in active:
                a, b = edges[i]
                other = b if v == a else a
                if i not in outgoing:
                    new_needed[other] -= 1
                if (v == a) != (i in outgoing):
                    changed.add(i)
            visit(pending-active, new_needed, changed)
    visit(set(range(len(edges))), target, set())
    return sectors


def calculate(case):
    if case == 'aoki-forbidden-diagonal':
        return forbidden_diagonal()
    if case == 'latin-square-order-three':
        return latin_squares()
    if case == 'fernandez-nuclear-family-35':
        p = pedigree()
        return {'parent_AA': float(p[2].sum()), 'both_Aa': float(p[1, 1]),
                'joint_mass': p.tolist()}
    if case == 'hexagon-matchings':
        counts = hexagons()
        return {'sector_counts': counts.tolist(), 'states': int(counts.sum())}
    if case == 'quadrangulation-orientations':
        counts = orientation_constraints()
        if counts != orientations().tolist():
            raise ValueError('Constraint and cycle enumerations disagree')
        return {'sector_counts': counts, 'states': sum(counts)}
    if case == 'lattice-triangulations':
        h, p = triangulations()
        return {'midpoint_height': h, 'midpoint_mass': p.tolist(),
                'positive_midpoint': float(p[np.array(h) > 0].sum())}
    if case == 'jpda-five-by-sixteen':
        p = associations()
        return {'detected_count_mass': p.tolist(), 'all_five_detected': float(p[5])}
    if case == 'physics-potts-cw4':
        p, majority = potts_marginal()
        return {'any_strict_majority': majority, 'mean_named_count': float(p @ np.arange(577))}
    if case == 'physics-layden-10':
        m, p = ising()
        return {'state_480': float(p[480]), 'mean_magnetization': float(m @ p)}
    if case == 'hd73526-m1s':
        p, lo, hi = alias_mass()
        return {'conditional_mass': p.tolist(), 'sensitivity_lower': lo.tolist(),
                'sensitivity_upper': hi.tolist()}
    raise ValueError(case)


def verify(actual, expected):
    if actual.keys() != expected.keys():
        raise ValueError('Reference output fields changed')
    for key in expected:
        # Tight tolerance permits harmless floating-point library differences.
        if np.shape(actual[key]) != np.shape(expected[key]):
            raise ValueError(f'Reference output shape changed: {key}')
        np.testing.assert_allclose(actual[key], expected[key], rtol=1e-9, atol=0,
                                   err_msg=key)


def main():
    manifest = json.loads((ROOT/'generator/inputs/entry-audits.json').read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    choose = parser.add_mutually_exclusive_group(required=True)
    choose.add_argument('--case', choices=list(manifest))
    choose.add_argument('--all', action='store_true')
    parser.add_argument('--output', type=Path, help='Optional JSON report destination')
    args = parser.parse_args()
    reports = []
    for case in manifest if args.all else [args.case]:
        actual = calculate(case)
        verify(actual, manifest[case]['expected'])
        report = {'id': case, 'check': 'PASS', 'values': actual,
                  'reference_type': manifest[case]['reference_type'],
                  'limitations': manifest[case]['limitations'], 'seed': None}
        reports.append(report)
        print(f'PASS {case}: {manifest[case]["expected_summary"]}')
    if args.output:
        args.output.write_text(json.dumps(reports, indent=2)+'\n')
    print(f'{len(reports)} reference checks passed; no sampler runs.')


if __name__ == '__main__':
    main()
