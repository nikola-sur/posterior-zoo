from pathlib import Path
import json,zipfile
dest=Path(__import__('os').environ['ZOO_OUTPUT'])
(dest/'support').mkdir(exist_ok=True)
cat=dest/'catalog.json'
items=json.loads(cat.read_text())
for r in items:
 base=Path('extension/cases')/r['id']
 if not base.exists() or not r['code']:continue
 files=[p for p in base.iterdir() if p.is_file() and (p.name.startswith(('prepare','fetch','build','generate','regenerate','restore')) or p.suffix in ['.hpp','.cpp','.f90'] or p.name in ['tree.py','historical_gw.py','harmonic.py'])]
 if not files:continue
 with zipfile.ZipFile(dest/'support'/(r['id']+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
  for p in files+[base/'model.stan',base/'metadata.json']:
   z.write(p,p.name)
  z.writestr('NOTES.txt','Selected files from the benchmark case directory. Preparation may require additional packages, upstream sources, data files or the full benchmark repository. Inspect scripts and paths before use.')
 r['support']=True
cat.write_text(json.dumps(items,ensure_ascii=False,separators=(',',':')))
print(sum(bool(r.get('support')) for r in items),'support files')
