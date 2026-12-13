from PIL import Image
import json
from pathlib import Path
from collections import Counter
dist=Path(__import__('os').environ['ZOO_OUTPUT'])
items=json.loads((dist/'catalog.json').read_text())
assert len(items)==len(set(r['id'] for r in items))==160
counts=Counter();clip=[]
for r in items:
 k=r['id']
 assert r['fig'] and r['paper'] and r['sources'] and r['instance'] and r['evidence']
 for suf in (['','-alt'] if r['alt'] else ['']):
  im=Image.open(dist/'plots'/(k+suf+'.webp'));w,h=im.size
  x,y,X,Y=im.getbbox()
  if x<2 or y<2 or X>=w-1 or Y>=h-1:clip.append(k+suf)
  counts['figures']+=1
 if r['code']:
  txt=(dist/'stan'/(k+'.stan')).read_text()
  assert 'data' in txt and ('model' in txt or 'generated quantities' in txt)
  counts['stan']+=1
 if r['data']:
  d=json.loads((dist/'data'/(k+'.json')).read_text());counts['data']+=1
  if 'D' in d:assert d['D']==r['dim'],(k,d['D'],r['dim'])
print(counts,clip)
