"""Inventory every figure and build a publication snapshot without private history.

python generator/publication.py --inventory
python generator/publication.py --stage public-release

The allowlist applies to downloadable implementations and their inputs, not to
the entire upstream project. Raw research bundles are never copied. New entries
default to source links until reviewed. The snapshot is a separate Git root.
"""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]

# These generated implementations evaluate independently written mathematical
# specifications. Their small inputs are formulas, synthetic values or printed
# aggregate counts. No upstream software or measured-data archive is included.
INDEPENDENT = set('''yao-flower-six neal-funnel-ten multinest-two-shells-10d
kou-mixture20 pavliotis-square-difference-42297 physics-potts-cw4
vehtari-eight-schools-centered fab-manywell-32 ardizzone-red-conditional
multinest-eggbox polychord-rosenbrock-4 polychord-rastrigin physics-phi4-broken
yao-cauchy-location-100 kou-hp20-square dabg-gmm16-a525 echard-four-branch-failure
dnest-spike-slab-20 edge-triangle-seven aoki-forbidden-diagonal
fernandez-nuclear-family-35 jpda-five-by-sixteen hexagon-matchings
quadrangulation-orientations lattice-triangulations latin-square-order-three
schofield-band-errors-three'''.split())


LICENSED = {'physics-layden-10'}

def decision(row):
    allowed = row['id'] in (INDEPENDENT | LICENSED) and bool(row.get('code'))
    return dict(code=allowed, data=allowed and bool(row.get('data')), support=False,
                basis=('Independent implementation; numeric coefficients attributed to David Layden, Zenodo v1, CC BY 4.0. See THIRD_PARTY_NOTICES.md.' if row['id'] in LICENSED else 'Independent mathematical implementation; inputs are synthetic or printed finite specifications. Original source software is not redistributed.' if allowed else
                       'Source links only in the public release. Implementation, input or dependency redistribution has not been cleared for this snapshot.'),
                original_rights_note=row['rights'])


def figure_followup(row):
    if row.get('figure_upgrade'):
        return 'Completed', 'Reviewed probability view with machine-readable values and uncertainty labels; useful earlier views retained where applicable.'
    kind = row['fig'][0]
    if row['view'] == 'Diagnostics':
        domain = row['areas'][0]
        action = {'Astronomy':'Recover a matched-target period/alias or joint marginal from validated reference samples.',
                  'Phylogenetics':'Recover split frequencies and topology-island masses with independent-run uncertainty.',
                  'Chemistry & molecules':'Recover an order-parameter or conformational marginal under the identical Hamiltonian.',
                  'Physics':'Compute an order-parameter distribution with finite-size and reference-quality checks.'}.get(domain, 'Recover a scientific-quantity marginal using exact calculation or independently validated reference draws.')
        return 'High', action+' Do not substitute the archived benchmark chains without global validation.'
    if row['view'] == 'Structure & inputs':
        return 'High', 'Replace the lead with distributional evidence when available; retain this input/geometry view as context. '+('An initialization does not establish topology support.' if kind == 'Starting tree' else 'Current figure does not quantify posterior mass.')
    if 'slice' in kind.lower() or kind in ['Profile','Component density']:
        return 'Medium', 'Add an integrated marginal or validated projected draws. Preserve explicit fixed-coordinate and transformation labels.'
    if row['view'] == 'Published summaries':
        return 'Medium', 'Recover underlying probabilities and uncertainty; published modes, counts and point estimates alone do not define a posterior.'
    return 'Review', 'Retain this distributional view; check normalization, target fidelity and reference uncertainty before further expansion.'


def inventory(rows, destination):
    destination.mkdir(parents=True, exist_ok=True)
    baseline=json.loads((ROOT/'generator/figure_baseline.json').read_text())
    entries=[]
    for r in rows:
        priority, action=figure_followup(r)
        entries.append(dict(id=r['id'],title=r['title'],research_area='; '.join(r['areas']),
            evidence_status=r['status'],baseline_view=baseline[r['id']]['view'],current_view=r['view'],
            lead_figure=r['fig'][0],alternate=r['alt'][0] if r['alt'] else '',priority=priority,
            next_action=action,reference=r['reference'],limitations=r['caveat'],
            paper=r['paper'],doi=r['doi'],public_stan=decision(r)['code'],rights=r['rights']))
    with (destination/'figure-inventory.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=entries[0],lineterminator='\n');writer.writeheader();writer.writerows(entries)
    report=dict(records=len(rows),views=sum(1+bool(r['alt']) for r in rows),
                baseline_leads=dict(Counter(v['view'] for v in baseline.values())),
                current_leads=dict(Counter(r['view'] for r in rows)),
                priorities=dict(Counter(r['priority'] for r in entries)),
                improved=[r['id'] for r in rows if r.get('figure_upgrade')],
                scope='Editorial and reproducibility inventory of all 160 records. This does not independently recertify all papers or archived experiments.')
    (destination/'figure-review.json').write_text(json.dumps(report,indent=2)+'\n')
    policy={r['id']:decision(r) for r in rows}
    (destination/'publication-review.json').write_text(json.dumps(policy,ensure_ascii=False,indent=2)+'\n')
    return report


def stage(destination):
    destination=destination.resolve()
    if destination.exists():
        raise SystemExit('Use a fresh staging directory; existing snapshots are not overwritten.')
    if destination == ROOT or ROOT.is_relative_to(destination):
        raise SystemExit('Staging must not replace the workspace or an ancestor.')
    destination.mkdir(parents=True)
    rows=json.loads((ROOT/'dist/catalog.json').read_text())
    for name in ['reporting.js','model-specifications.json','index.html','favicon.svg','app.js','benchmarks.js','benchmarks.json','benchmark-comparisons.csv','style.css','.nojekyll','rights.html']:
        target=destination/'dist'/name;target.parent.mkdir(exist_ok=True)
        shutil.copyfile(ROOT/'dist'/name,target)
    for directory in ['plots','figure-data','vendor']:
        shutil.copytree(ROOT/'dist'/directory,destination/'dist'/directory)
    for r in rows:
        r.pop('catalogue_audit', None)
        r.pop('reference_audit', None)
        r['reference'] = r['reference'].replace(' Recomputed by the reference recipe below.', '')
        review=decision(r)
        original_code=r['code']
        for field, folder, suffix in [('code','stan','stan'),('data','data','json'),('support','support','zip')]:
            if review[field]:
                target=destination/'dist'/folder/f"{r['id']}.{suffix}"
                target.parent.mkdir(exist_ok=True)
                shutil.copyfile(ROOT/'dist'/folder/target.name,target)
            elif field == 'code':
                r['code']=''
            else:r[field]=False
        if original_code and not r['code']:
            r['upstream_implementation']=original_code
            r['publication_note']='This public release links to the original implementation and data sources. Local benchmark files are withheld pending component-level redistribution review.'
    (destination/'dist/catalog.json').write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')))
    for name in ['README.md','AGENTS.md','manage.py','requirements.txt','RIGHTS.md','THIRD_PARTY_NOTICES.md']:
        shutil.copyfile(ROOT/name,destination/name)
    for directory in ['generator','docs','.github','tests']:
        shutil.copytree(ROOT/directory,destination/directory,ignore=shutil.ignore_patterns('__pycache__'))
    (destination/'.gitignore').write_text('.venv/\n__pycache__/\nregenerated/\npublic-release/\nresearch/\n.DS_Store\n')
    # Internal editorial records never enter the public snapshot.
    private_files = [
        'AGENTS.md', 'docs/figure-inventory.csv', 'docs/figure-review.json',
        'docs/publication-review.json', 'docs/independent-audit.md',
        'docs/reference-audit.md', 'docs/scientific-review.md', 'docs/validation.md',
        'generator/catalogue_audit.py', 'generator/audit_entries.py',
        'generator/inputs/catalogue-review-notes.json',
        'generator/inputs/citation-audit.json', 'generator/inputs/catalogue-corrections.json',
    ]
    for name in private_files:
        (destination/name).unlink(missing_ok=True)
    # Keep numerical regression fixtures, excluding editorial audit fields.
    fixture_path=destination/'generator/inputs/entry-audits.json'
    fixtures=json.loads(fixture_path.read_text())
    fixture_path.write_text(json.dumps({key:{field:value[field] for field in
        ('expected','expected_summary','reference_type','limitations')} for key,value in fixtures.items()},indent=2)+'\n')
    (destination/'README.md').write_text("""# Posterior Zoo

A paper-backed visual catalogue of challenging distributions.

Website: https://nikola-sur.github.io/posterior-zoo/

## Local preview

Run `python3 manage.py check --public`, then
`python3 -m http.server 8000 --bind 127.0.0.1 --directory dist`.

## Reproducible calculations

Install `requirements.txt`, then run `python -m unittest discover -s tests`
and `python -m generator.reference_checks --all`.
These finite reference calculations are not sampler benchmarks.

## Model explanations

Each model page includes an introduction and rendered equations. Some complex models retain explicitly identified source-defined ingredients. Run `python generator/model_specifications.py` to rebuild the explanations and `node tests/check_math.cjs` to validate every equation.

## Publication

GitHub Actions validates this snapshot and deploys `dist/` to GitHub Pages.
Read RIGHTS.md and THIRD_PARTY_NOTICES.md for reuse information.
""")
    receipts={str(p.relative_to(destination)):hashlib.sha256(p.read_bytes()).hexdigest()
              for p in sorted(destination.rglob('*')) if p.is_file()}
    (destination/'docs/release-files.json').write_text(json.dumps(receipts,indent=2)+'\n')
    assert not list(destination.rglob('*.zip'))
    assert not (destination/'research').exists()
    print(f'Public snapshot: {len(rows)} records, {sum(bool(r["code"]) for r in rows)} Stan files, {sum(r["data"] for r in rows)} inputs, no support bundles.')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inventory',action='store_true')
    parser.add_argument('--stage',type=Path)
    args=parser.parse_args()
    if args.inventory:
        rows=json.loads((ROOT/'dist/catalog.json').read_text())
        print(json.dumps(inventory(rows,ROOT/'docs'),indent=2))
        inventory(rows,ROOT/'dist')
    if args.stage:stage(args.stage)
    if not args.inventory and not args.stage:parser.error('Choose --inventory or --stage')
