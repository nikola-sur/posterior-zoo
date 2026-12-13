from pathlib import Path
import sys, json, zipfile, os, shutil, subprocess, tempfile, re
root=Path(__file__).resolve().parent
d=root/'dist'
archive=root/'pigeons-stan-reproducibility.zip'
def check(folder, public=False):
 rows=json.loads((folder/'catalog.json').read_text(encoding='utf8'))
 assert len(rows)==len(set(r['id'] for r in rows))==160
 files=['index.html','app.js','style.css']
 for r in rows:
  key=r['id']
  files.append(f'plots/{key}.webp')
  if r['alt']:files.append(f'plots/{key}-alt.webp')
  if r.get('figure_data'):files.append(f'figure-data/{key}.json')
  for field,directory,suffix in [('code','stan','stan'),('data','data','json'),('support','support','zip')]:
   if r.get(field):files.append(f'{directory}/{key}.{suffix}')
 for name in files:
  path=folder/name
  assert path.stat().st_size>0,name
  if name.endswith('.zip'):
   with zipfile.ZipFile(path) as z:assert z.testzip() is None
 if archive.exists():
  with zipfile.ZipFile(archive) as z:assert z.testzip() is None
 if public:
  from generator.publication import INDEPENDENT
  assert not archive.exists(), 'Research archive must stay local'
  assert not list(folder.rglob('*.zip')), 'Support archives not cleared'
  assert all(not r['code'] or r['id'] in INDEPENDENT for r in rows)
  allowed=set(files)|{'catalog.json','.nojekyll','rights.html','figure-inventory.csv','figure-review.json','publication-review.json'}
  actual={str(p.relative_to(folder)) for p in folder.rglob('*') if p.is_file()}
  assert actual==allowed, (actual-allowed,allowed-actual)
 print(len(rows),'records and',len(files),'assets checked')
if __name__=='__main__':
 if sys.argv[1:] in [['check'],['check','--public']]:check(d,'--public' in sys.argv)
 elif sys.argv[1:]==['rebuild']:
  out=root/'regenerated'
  if out.exists():sys.exit('Move the previous regenerated folder before rebuilding.')
  out.mkdir()
  for name in ['index.html','app.js','style.css','rights.html','.nojekyll']:shutil.copy(d/name,out)
  with tempfile.TemporaryDirectory() as tmp:
   with zipfile.ZipFile(archive) as z:z.extractall(tmp)
   for p in (root/'generator').glob('*.py'):shutil.copy(p,tmp)
   for script in (root/'generator/rebuild.sh').read_text().split('for file in ')[1].splitlines()[0].split():
    subprocess.run([sys.executable,script],cwd=tmp,env=dict(os.environ,ZOO_OUTPUT=str(out),OPENBLAS_NUM_THREADS='1',PYTHONUTF8='1'),check=True)
  subprocess.run([sys.executable,str(root/'generator/improve_figures.py'),'--output',str(out)],check=True)
  check(out)
 else:sys.exit('Use python manage.py check or python manage.py rebuild')
