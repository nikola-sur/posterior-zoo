# Exact catalogue single-date reconstruction; uniform integer AD year prior.
# Calibration curve is fetched from its source, verified, and never executed.
import hashlib, io
from urllib.request import urlopen
import numpy as np
URL = 'https://intcal.org/curves/intcal20.14c'
SHA256 = '974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e'
with urlopen(URL, timeout=60) as response:
    raw = response.read()
if hashlib.sha256(raw).hexdigest() != SHA256:
    raise ValueError("Calibration source changed; review before use")
curve = np.loadtxt(io.BytesIO(raw), comments="#", delimiter=',')
curve = curve[np.argsort(curve[:, 0])]
LOW, HIGH = 1, 1950
YEAR = np.arange(LOW, HIGH + 1)
BP = 1950 - YEAR
MEAN = np.interp(BP, curve[:, 0], curve[:, 1])
SD = np.hypot(31, np.interp(BP, curve[:, 0], curve[:, 2]))
AGE = 691
