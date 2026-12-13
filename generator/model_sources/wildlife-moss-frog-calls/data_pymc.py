"""Source-pinned observations fetched from the authors; no upstream code is run.
Requires internet and NumPy. R data additionally requires rdata==1.1.0 (pure Python).
"""
import io
import hashlib
from urllib.request import urlopen
import numpy as np
SOURCE_URL = 'https://raw.githubusercontent.com/paul-vdb/latentIDPaper/c679eb10d426e19ee84e9bcd2e1de0c8cb2116c5/data/stacked-lightfooti.RData'
SOURCE_SHA256 = 'a76bf4c71f22ce5a77c9172d4a24ea616fb6e1e8ca00490a58b49477cd85f4b1'
_raw = urlopen(SOURCE_URL,timeout=90).read()
if hashlib.sha256(_raw).hexdigest()!=SOURCE_SHA256:
    raise ValueError("Source changed; exact benchmark requires pinned bytes")
import rdata
_table=rdata.read_rda(io.BytesIO(_raw))
_traps=np.asarray(_table["traps"],dtype=float)
_x=np.arange(_traps[:,0].min()-15+.1,_traps[:,0].max()+15+.00001,.2)
_y=np.arange(_traps[:,1].min()-15+.1,_traps[:,1].max()+15+.00001,.2)
_grid=np.stack(np.meshgrid(_x,_y),axis=-1).reshape(-1,2)
_keep=np.any(np.sum((_grid[:,None,:]-_traps[None,:,:])**2,axis=2)<=225,axis=1)
_lower=_grid[_keep].min(axis=0)
UPPER=_grid[_keep].max(axis=0)-_lower
TRAPS=_traps-_lower
CAPTURE=np.asarray(_table["capt.all"]["bincapt"],dtype=int)[:,:6]
_raw_arrival=np.asarray(_table["capt.all"]["toa"],dtype=float)
OCCASION=(_raw_arrival.max(axis=1)>1200).astype(int)
ARRIVAL=(_raw_arrival-((_raw_arrival*CAPTURE).sum(axis=1)/CAPTURE.sum(axis=1))[:,None])*CAPTURE
assert CAPTURE.shape==(184,6) and np.bincount(OCCASION).tolist()==[98,86]
M=200
EXPOSURE=30.
SOUND_SPEED=330.
