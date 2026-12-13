"""Green's191 event dates fetched from the original author archive.
The archive's author code is not executed or redistributed. This bounded catalogue
instance uses Poisson(3) count prior truncated at30 changepoints, in days.
"""
import io
import zipfile
import hashlib
from urllib.request import urlopen
import numpy as np
SOURCE_URL='https://people.maths.bris.ac.uk/~mapjg/Cpt/Cpt.zip'
SOURCE_SHA256='d9354e2e7bc0aaa179cab603b00fb4f21ec9428835335342912f014b985a4e36'
_raw=urlopen(SOURCE_URL,timeout=90).read()
if hashlib.sha256(_raw).hexdigest()!=SOURCE_SHA256:
    raise ValueError("Unexpected original archive")
with zipfile.ZipFile(io.BytesIO(_raw)) as _archive:
    _values=np.array(list(map(float,_archive.read("coal.dat").split())))
EVENTS=_values[1:-1]
LAST_DAY=float(_values[-1])
assert len(EVENTS)==int(_values[0])==191 and LAST_DAY==40907
MAX_CHANGEPOINTS=30
COUNT_MEAN=3.
RATE_PRIOR=200.

STAN_DATA=dict(n=len(EVENTS),events=EVENTS.tolist(),last_day=LAST_DAY,max_changepoints=MAX_CHANGEPOINTS,count_mean=COUNT_MEAN,rate_prior=RATE_PRIOR)
