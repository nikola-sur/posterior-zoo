"""Original standalone MATLAB example's first200 observations.
Unit-square prior, not the separate Fortran example's0.99 upper bound.
Requires internet. Downloads only the pinned archive and reads its numeric data;
no upstream MATLAB code is executed or redistributed.
"""
import io
import zipfile
import hashlib
from urllib.request import urlopen
import numpy as np
ARCHIVE_URL = 'https://edherbst.net/code/ss-example.zip'
ARCHIVE_SHA256 = 'ac1e40838e3e1eecc3722bd6a973b3f3153739e5d6a1d5b3f49abb971b4bab0f'
_raw = urlopen(ARCHIVE_URL,timeout=90).read()
if hashlib.sha256(_raw).hexdigest()!=ARCHIVE_SHA256:
    raise ValueError("Unexpected source archive; exact instance requires pinned bytes")
with zipfile.ZipFile(io.BytesIO(_raw)) as _archive:
    OBSERVATIONS = np.loadtxt(io.BytesIO(_archive.read("ss-example/libex/data.txt")))[:200].reshape(-1)
assert OBSERVATIONS.shape==(200,)

STAN_DATA = dict(n=len(OBSERVATIONS),observations=OBSERVATIONS.tolist())
