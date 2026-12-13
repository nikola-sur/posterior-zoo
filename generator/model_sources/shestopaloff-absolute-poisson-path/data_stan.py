"""Source-pinned observations fetched from the authors; no upstream code is run.
Requires internet and NumPy. R data additionally requires rdata==1.1.0 (pure Python).
"""
import io
import hashlib
from urllib.request import urlopen
import numpy as np
SOURCE_URL = 'https://export.arxiv.org/e-print/1602.06030v2'
SOURCE_SHA256 = '76759ef1af0276435d4acdaaca2cc43641bfd0b888de812b5976a895d6623c76'
_raw = urlopen(SOURCE_URL,timeout=90).read()
if hashlib.sha256(_raw).hexdigest()!=SOURCE_SHA256:
    raise ValueError("Source changed; exact benchmark requires pinned bytes")
import tarfile
from scipy.io import loadmat
with tarfile.open(fileobj=io.BytesIO(_raw),mode="r:gz") as _archive:
    _mat = _archive.extractfile("anc/abs_15_500.mat").read()
if hashlib.sha256(_mat).hexdigest()!="da978dcaed381051d9b3f8d45babf746c193001f0f10793355d9c18d1f7f5191":
    raise ValueError("Ancillary observation file changed")
_table=loadmat(io.BytesIO(_mat))
COUNTS = np.asarray(_table["y"].T,dtype=int)
assert COUNTS.shape==(500,15)
np.testing.assert_allclose(_table["phi_vec"],.9)
np.testing.assert_allclose(_table["sig_vec"],.8)
np.testing.assert_allclose(_table["C"],.7*np.ones((15,15))+.3*np.eye(15))
PHI=.9
RHO=.7
OBSERVATION_SCALE=.8

STAN_DATA = dict(t=500,p=15,counts=COUNTS.tolist(),phi=PHI,rho=RHO,observation_scale=OBSERVATION_SCALE)
