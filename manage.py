from pathlib import Path
import sys, json, zipfile, os, shutil, subprocess, tempfile, re
root=Path(__file__).resolve().parent
d=root/'dist'
archive=root/'pigeons-stan-reproducibility.zip'
def check(folder, public=False):
 rows=json.loads((folder/'catalog.json').read_text(encoding='utf8'))
 assert len(rows)==len(set(r['id'] for r in rows))==160
 files=['citations.js','reporting.js','model-specifications.json','index.html','favicon.svg','app.js','benchmarks.js','benchmarks.json','benchmark-comparisons.csv','style.css']
 from generator.sampling import validate as validate_sampling
 if (folder/'sampling.json').exists():files.extend(validate_sampling(folder, rows))
 from generator.model_code import validate as validate_model_code
 files.extend(validate_model_code(folder, rows))
 from generator.model_specifications import fingerprint as spec_fingerprint
 specs=json.loads((folder/'model-specifications.json').read_text())
 assert set(specs)=={r['id'] for r in rows}
 for r in rows:
  assert specs[r['id']]['source_fingerprint']==spec_fingerprint(r), r['id']
  key=r['id']
  files.append(f'plots/{key}.webp')
  if r['alt']:files.append(f'plots/{key}-alt.webp')
  if r.get('reference_audit'):
   files.append(f'reference-checks/{key}.json')
   audit=json.loads((folder/f'reference-checks/{key}.json').read_text())
   assert audit['id']==key and audit['expected'] and audit['limitations']
   assert {k:v for k,v in audit.items() if k not in ('id','expected','sources')}==r['reference_audit']
  if r.get('figure_data'):
   files.append(f'figure-data/{key}.json')
   receipt=json.loads((folder/f'figure-data/{key}.json').read_text())
   assert receipt['id']==key and receipt['method']==r['figure_provenance']['method']
   assert receipt['uncertainty'] and receipt['source_urls']
  for field,directory,suffix in [('code','stan','stan'),('data','data','json'),('support','support','zip')]:
   if r.get(field):files.append(f'{directory}/{key}.{suffix}')
 for name in files:
  path=folder/name
  assert path.stat().st_size>0,name
  if name.endswith('.zip'):
   with zipfile.ZipFile(path) as z:assert z.testzip() is None
 if not public:
  from generator.catalogue_audit import fingerprint
  audit=json.loads((folder/'catalogue-audit.json').read_text())
  assert len(audit['entries'])==160
  audit_by_id={r['id']:r for r in audit['entries']}
  assert set(audit_by_id)=={r['id'] for r in rows}
  for row in rows:
   assert audit_by_id[row['id']]['content_sha256']==fingerprint(row), row['id']
 benchmarks=json.loads((folder/'benchmarks.json').read_text())
 assert len(benchmarks['comparisons'])==71
 for result in benchmarks['comparisons']:
  assert result['id'] in {r['id'] for r in rows}
  assert len(result['seeds'])==8
  assert abs(result['nuts_cpu']/result['pigeons_cpu']-result['cpu_ratio'])<1e-10
  if result['reference'] is None:assert result['pigeons_error'] is None and result['nuts_error'] is None
 if archive.exists():
  with zipfile.ZipFile(archive) as z:assert z.testzip() is None
 if public:
  from generator.publication import INDEPENDENT, LICENSED
  assert not archive.exists(), 'Research archive must stay local'
  assert not list(folder.rglob('*.zip')), 'Support archives not cleared'
  assert all(not r['code'] or r['id'] in (INDEPENDENT | LICENSED) for r in rows)
  assert all('catalogue_audit' not in r and 'reference_audit' not in r for r in rows), 'Internal reviews must not be published'
  for name in ['catalogue-audit.json','catalogue-audit.csv','figure-inventory.csv','figure-review.json','publication-review.json','reference-checks']:
   assert not (folder/name).exists(), f'Internal review export: {name}'
  files.extend(str(p.relative_to(folder)) for p in (folder/'vendor').rglob('*') if p.is_file())
  allowed=set(files)|{'catalog.json','.nojekyll','rights.html'}
  actual={str(p.relative_to(folder)) for p in folder.rglob('*') if p.is_file()}
  assert actual==allowed, (actual-allowed,allowed-actual)
 print(len(rows),'records and',len(files),'assets checked')
if __name__=='__main__':
 if sys.argv[1:] in [['check'],['check','--public']]:check(d,'--public' in sys.argv)
 elif sys.argv[1:]==['rebuild']:
  out=root/'regenerated'
  if out.exists():sys.exit('Move the previous regenerated folder before rebuilding.')
  out.mkdir()
  for name in ['citations.js','reporting.js','index.html','favicon.svg','app.js','benchmarks.js','style.css','rights.html','.nojekyll']:shutil.copy(d/name,out)
  with tempfile.TemporaryDirectory() as tmp:
   with zipfile.ZipFile(archive) as z:z.extractall(tmp)
   for p in (root/'generator').glob('*.py'):shutil.copy(p,tmp)
   for script in (root/'generator/rebuild.sh').read_text().split('for file in ')[1].splitlines()[0].split():
    subprocess.run([sys.executable,script],cwd=tmp,env=dict(os.environ,ZOO_OUTPUT=str(out),OPENBLAS_NUM_THREADS='1',PYTHONUTF8='1'),check=True)
  subprocess.run([sys.executable,str(root/'generator/improve_figures.py'),'--output',str(out)],check=True)
  subprocess.run([sys.executable,str(root/'generator/enrich_figures.py'),'--output',str(out)],check=True)
  from generator.audit_entries import build as audit_entries
  audit_entries(out)
  from generator.catalogue_audit import build as catalogue_audit
  catalogue_audit(out)
  from generator.model_specifications import build as model_specifications
  model_specifications(out)
  for source in (root/'generator/stan-overrides').glob('*.stan'):
   shutil.copy(source,out/'stan'/source.name)
  shutil.copytree(d/'vendor',out/'vendor')
  from generator.sampling import build as build_sampling
  build_sampling(out)
  from generator.model_code import build as build_model_code
  build_model_code(out)
  from generator.benchmarks import build
  build(out)
  from generator.publication import inventory
  inventory(json.loads((out/'catalog.json').read_text()),out)
  check(out)
 else:sys.exit('Use python manage.py check or python manage.py rebuild')
