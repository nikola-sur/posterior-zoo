"""Original600-chicken genotype table, fetched from the author's site.
Canonical table hash checks numeric records despite HTML changes. Missing allele
copies (-9) integrate out. Model uses the explicitly declared published-prior
sensitivity variant, not a claim about unspecified original STRUCTURE settings.
No upstream code is executed. Requires internet and NumPy.
"""
import re
import hashlib
from collections import Counter
from urllib.request import urlopen
import numpy as np
SOURCE_URL="https://rosenberglab.stanford.edu/poultry.html"
TABLE_SHA256="0f7607fd1c9f1273d04104caa6ea5299bb8e46c9f17b3ca908d6d4886e283109"
_raw=urlopen(SOURCE_URL,timeout=90).read()
_block=re.search(rb"<pre>(.*?)</pre>",_raw,re.S|re.I).group(1)
_rows=[line.split() for line in _block.splitlines() if line.strip()]
_canonical=b"\n".join(b" ".join(row) for row in _rows)
if hashlib.sha256(_canonical).hexdigest()!=TABLE_SHA256:
    raise ValueError("Genotype table differs from the exact catalogue instance")
_people=sorted({row[0].decode() for row in _rows},key=lambda x:tuple(map(int,x.split("_"))))
_loci=sorted({row[1].decode() for row in _rows})
_person={name:i for i,name in enumerate(_people)}
_locus={name:i for i,name in enumerate(_loci)}
_classes=[sorted({int(row[2]) for row in _rows if row[1].decode()==name and int(row[2])>0}) for name in _loci]
ALLELES=np.array(list(map(len,_classes)),dtype=int)
_offsets=np.r_[0,np.cumsum(ALLELES)[:-1]]
_allele={(l,a):int(offset+j) for l,(offset,values) in enumerate(zip(_offsets,_classes)) for j,a in enumerate(values)}
_counts=Counter()
for person,locus,raw_allele in _rows:
    value=int(raw_allele)
    if value>0:
        _counts[_person[person.decode()],_allele[_locus[locus.decode()],value]]+=1
_records=sorted(_counts.items())
PERSON=np.array([pair[0][0] for pair in _records],dtype=int)
ALLELE=np.array([pair[0][1] for pair in _records],dtype=int)
WEIGHT=np.array([pair[1] for pair in _records],dtype=int)
N=600
K=19
assert len(_people)==N and len(_loci)==27 and ALLELES.sum()==326 and WEIGHT.sum()==32126

STAN_DATA=dict(n=N,k=K,l=len(ALLELES),a=int(ALLELES.sum()),j=ALLELES.tolist(),m=len(WEIGHT),person=(PERSON+1).tolist(),allele=(ALLELE+1).tolist(),weight=WEIGHT.tolist(),n_allele_logits=int(K*np.sum(ALLELES-1)))
