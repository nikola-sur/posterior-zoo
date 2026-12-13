"""Pinned author-code reconstruction: two mean regimes, three variance regimes.
188 original three-variable observations yield183 conditional observations with
five VAR lags. The archived refactored-code hyperpriors are used; they differ from
one prior-mode value discussed in the article. Fetch only; no author code runs.
"""
import io
import hashlib
from urllib.request import urlopen
import numpy as np
SOURCE_URL='https://raw.githubusercontent.com/eph/smc-msvar/f7b41b80703d5561a70d1edb5c545ce96398e513/smc_msvar/sz_2008_joe_data.csv'
SOURCE_SHA256='8c841153878ef4918c85c7a40f646bd5d81fab9d2fad3db6f8c96de4d4744630'
_raw=urlopen(SOURCE_URL,timeout=90).read()
if hashlib.sha256(_raw).hexdigest()!=SOURCE_SHA256:
    raise ValueError("Historical macroeconomic data changed")
_values=np.loadtxt(io.BytesIO(_raw),delimiter=",")
assert _values.shape==(188,3)
Y=_values[5:]
X=np.column_stack([_values[5-lag:188-lag] for lag in range(1,6)]+[np.ones(183)])
STAN_DATA=dict(T=len(Y),Y=Y.tolist(),X=X.tolist())
