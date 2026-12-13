"""Source-pinned observations fetched from the authors; no upstream code is run.
Requires internet and NumPy. R data additionally requires rdata==1.1.0 (pure Python).
"""
import io
import hashlib
from urllib.request import urlopen
import numpy as np
SOURCE_URL = 'https://raw.githubusercontent.com/paul-vdb/latentIDPaper/c679eb10d426e19ee84e9bcd2e1de0c8cb2116c5/data/FisherData.Rda'
SOURCE_SHA256 = '806bc09e5c6cc08c418d900365c4f6d44176595d6d79c6bd0504c229465f0761'
_raw = urlopen(SOURCE_URL,timeout=90).read()
if hashlib.sha256(_raw).hexdigest()!=SOURCE_SHA256:
    raise ValueError("Source changed; exact benchmark requires pinned bytes")
import rdata
_table=rdata.read_rda(io.BytesIO(_raw))["fisher.data"]
_traps=np.asarray(_table["traps"],dtype=float)
TRAPS=_traps-_traps.min(axis=0)+6
UPPER=TRAPS.max(axis=0)+6
_observations=_table["observations"]
_days=np.asarray(_observations["DateTime"],dtype=float)//86400
_start=np.datetime64("2016-01-01").astype(int)
_end=np.datetime64("2016-03-05").astype(int)
_selected=np.asarray(_observations["TrapNumber"],dtype=int)[(_days>=_start)&(_days<_end)]
COUNTS=np.bincount(_selected-1,minlength=len(TRAPS))
assert len(COUNTS)==64 and COUNTS.sum()==207
M=400
DAYS=64
