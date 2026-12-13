"""Build sampling downloads from explicitly validated standalone programs.

Unvalidated files never become download buttons. Catalogue coverage is complete
as an inventory, not a claim that all targets have a runnable implementation.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from generator.model_specifications import fingerprint
from generator.publication import INDEPENDENT, LICENSED

ROOT = Path(__file__).resolve().parents[1]
FORMATS = {
    'sample_stan.py': ('Stan', 'Python + CmdStan', 'python sample_stan.py', 'NUTS', 'python -m pip install cmdstanpy==1.3.2\npython -c "import cmdstanpy; cmdstanpy.install_cmdstan(version=\'2.40.0\')"'),
    'sample_pymc.py': ('PyMC', 'Python', 'python sample_pymc.py', 'NUTS', 'python -m pip install pymc==6.5.0'),
    'sample_turing.jl': ('Turing', 'Julia', 'julia --project=. sample_turing.jl', 'NUTS', 'julia --project=. -e \'using Pkg; Pkg.add(PackageSpec(name="Turing", version="0.49.0"))\''),
    'sample.py': ('Python', 'Python standard library', 'python sample.py', 'Direct sampling', 'Python 3.11 or newer; no additional packages.'),
    'sample.jl': ('Julia', 'Julia standard library', 'julia sample.jl', 'Direct sampling', 'Julia 1.10 or newer; no additional packages.'),
}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def validate(folder, rows):
    manifest=json.loads((folder/'sampling.json').read_text())
    assert set(manifest)=={r['id'] for r in rows}
    files=['sampling.json']
    for r in rows:
        entry=manifest[r['id']]
        assert entry['target_fingerprint']==fingerprint(r), r['id']
        names=[]
        for program in entry['implementations']:
            assert r['id'] in (INDEPENDENT | LICENSED), r['id']
            path=program['path']
            assert path.startswith('sampling/'+r['id']+'/') and '..' not in Path(path).parts
            assert program['framework'] not in names
            names.append(program['framework'])
            assert digest(folder/path)==program['sha256'], path
            assert program['command'] and program['setup'] and program['outputs']
            files.append(path)
    return files

def build(out=ROOT/'dist'):
    rows=json.loads((out/'catalog.json').read_text())
    receipts_path=ROOT/'generator/inputs/sampling-validation.json'
    receipts=json.loads(receipts_path.read_text()) if receipts_path.exists() else {}
    metadata_path=ROOT/'generator/inputs/sampling-metadata.json'
    metadata=json.loads(metadata_path.read_text()) if metadata_path.exists() else {}
    manifest={};coverage=[]
    destination=out/'sampling'
    if destination.exists():shutil.rmtree(destination)
    destination.mkdir()
    for r in rows:
        programs=[]
        for filename,(framework,language,command,method,setup) in FORMATS.items():
            src=ROOT/'generator/sampling_sources'/r['id']/filename
            receipt=receipts.get(r['id']+'/'+filename,{})
            if r['id'] not in (INDEPENDENT | LICENSED):continue
            if not src.exists() or receipt.get('sha256')!=digest(src) or not receipt.get('passed'):continue
            assert receipt.get('target_fingerprint')==fingerprint(r), r['id']
            details=metadata.get(r['id']+'/'+filename,{})
            assert details.get('outputs'), src
            target=destination/r['id']/filename;target.parent.mkdir(exist_ok=True);shutil.copyfile(src,target)
            programs.append(dict(framework=framework,language=language,method=details.get('method',method),
                path=str(target.relative_to(out)),sha256=digest(src),
                command=command+' --draws 1000 --seed 42 --output samples.csv',
                setup=details.get('setup',setup),outputs=details['outputs'],
                note=details.get('note','MCMC draws may remain trapped or highly correlated. Inspect diagnostics and compare independent runs before drawing scientific conclusions.')))
        manifest[r['id']]=dict(target_fingerprint=fingerprint(r),implementations=programs)
        source=ROOT/'dist/stan'/f"{r['id']}.stan"
        if programs:reason='Runnable programs validated; additional frameworks require individual implementation and tests.'
        elif r.get('code')=='Stan exact sum':reason='Legacy file only calculates an observable from aggregated counts; full-state sampling must be implemented.'
        elif not r.get('code'):reason='No local target implementation. Recover exact source model, instance inputs and dependencies before writing samplers.'
        elif not r.get('data'):reason='Complete standalone input data or native dependencies are absent; recover and verify before porting.'
        else:reason='Existing local implementation has not passed standalone runtime, target-fidelity and redistribution checks.'
        coverage.append(dict(id=r['id'],title=r['title'],frameworks=[p['framework'] for p in programs],status='multiple implementations' if len(programs)>1 else 'one implementation' if programs else 'not yet available',reason=reason,source_urls=[s['url'] for s in r['sources']],legacy_code=r.get('code'),local_stan=source.exists(),local_data=bool(r.get('data'))))
    (out/'sampling.json').write_text(json.dumps(manifest,indent=2)+'\n')
    (ROOT/'docs/sampling-coverage.json').write_text(json.dumps(coverage,indent=2)+'\n')
    print(f'{len(rows)} entries inventoried; {sum(bool(x["implementations"]) for x in manifest.values())} have runnable downloads; {sum(len(x["implementations"]) for x in manifest.values())} programs.')
    validate(out, rows)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'dist');build(p.parse_args().output)
