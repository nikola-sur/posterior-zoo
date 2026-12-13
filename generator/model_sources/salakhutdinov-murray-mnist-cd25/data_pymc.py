# Original Salakhutdinov–Murray CD25(500) checkpoint, Table 1.
# https://www.cs.toronto.edu/~rsalakhu/rbm_ais.html
# Download from the author; checkpoint bytes are not bundled.
from pathlib import Path
import hashlib, tempfile, urllib.request
import numpy as np
from scipy.io import loadmat
URL = "https://www.cs.toronto.edu/~rsalakhu/code_AIS/mnistvh_CD25.mat"
SHA256 = "264d0e1b8b54162efc886ad596408316ded23664eb8858f8a3ff280d31fb491d"
path = Path(tempfile.gettempdir()) / "posterior-zoo-mnistvh-CD25.mat"
if not path.exists():
    path.write_bytes(urllib.request.urlopen(URL,timeout=60).read())
assert hashlib.sha256(path.read_bytes()).hexdigest() == SHA256
checkpoint = loadmat(path)
W = checkpoint["vishid"]
A = checkpoint["visbiases"].ravel()
B = checkpoint["hidbiases"].ravel()
assert W.shape == (784,500) and A.shape == (784,) and B.shape == (500,)
