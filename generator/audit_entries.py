"""Publish reviewed reference recipes without changing evidence classifications."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build(out):
    audits = json.loads((ROOT/'generator/inputs/entry-audits.json').read_text())
    rows = json.loads((out/'catalog.json').read_text())
    destination = out/'reference-checks'
    destination.mkdir(exist_ok=True)
    for row in rows:
        if row['id'] not in audits:
            continue
        audit = audits[row['id']]
        row['reference_audit'] = {k: v for k, v in audit.items() if k not in ('expected', 'sources')}
        # Remove obsolete implementation tasks, preserving unresolved science.
        if row['id'] in ('hexagon-matchings', 'quadrangulation-orientations', 'lattice-triangulations'):
            row['caveat'] = audit['limitations']
        if row['id'] in ('hexagon-matchings', 'quadrangulation-orientations', 'lattice-triangulations'):
            row['reference'] = audit['expected_summary'] + ' Recomputed by the reference recipe below.'
        (destination/f"{row['id']}.json").write_text(json.dumps(dict(id=row['id'], **audit), ensure_ascii=False, indent=2)+'\n')
    (out/'catalog.json').write_text(json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
    print(f'Published {len(audits)} scoped reference audits and expected results.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'dist')
    build(parser.parse_args().output.resolve())
