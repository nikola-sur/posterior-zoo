# Exact catalogue single-date reconstruction; uniform integer calendar BP prior.
# Calibration curve is fetched from its source, verified, and never executed.
import hashlib, io
from urllib.request import urlopen
import numpy as np
URL = 'https://raw.githubusercontent.com/cran/IntCal/16fc81dbab5159fdd13fbf744cde0067e5bc4aed/inst/extdata/3Col_intcal04.14C'
SHA256 = '68c149425b32ea22ef79ac6ce58ace2a853025361c45f76959a38672b79b73ff'
with urlopen(URL, timeout=60) as response:
    raw = response.read()
if hashlib.sha256(raw).hexdigest() != SHA256:
    raise ValueError("Calibration source changed; review before use")
curve = np.loadtxt(io.BytesIO(raw), comments="#", delimiter=None)
curve = curve[np.argsort(curve[:, 0])]
LOW, HIGH = 0, 9999
YEAR = np.arange(LOW, HIGH + 1)
BP = YEAR
MEAN = np.interp(BP, curve[:, 0], curve[:, 1])
SD = np.hypot(18, np.interp(BP, curve[:, 0], curve[:, 2]))
AGE = 4381
