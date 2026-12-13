# Yao et al., §6.5: https://jmlr.org/papers/v23/20-1426.html
# Exact saved 1000/2167 split; input pixels retain their original 0–255 scale.
# Requires rdata. Archived J=50 is explicitly replaced by the paper's J=40.
from pathlib import Path
import hashlib, tempfile, urllib.request
import numpy as np
import rdata
URL = "https://raw.githubusercontent.com/yao-yl/Multimodal-stacking-code/e698da0ccea048f526356822f423aebbacaf7c2f/code/Neural%20net/input.RData"
SHA256 = "5a227b538db8ac564099a2df307b29f12a7689dc12c19770ebb3183d992cf673"
path = Path(tempfile.gettempdir())/"posterior-zoo-mnist-input.RData"
if not path.exists():
    path.write_bytes(urllib.request.urlopen(URL,timeout=60).read())
assert hashlib.sha256(path.read_bytes()).hexdigest() == SHA256
raw = rdata.read_rda(path)["mnist_data"]
X = np.asarray(raw["x"],float)
Y = np.asarray(raw["y"],int)
N, M, J = 1000, 784, 40
assert X.shape == (N,M) and Y.shape == (N,) and int(raw["J"][0]) == 50

# Materialize the input JSON for the accompanying Stan definition.
import json
Path("data.json").write_text(json.dumps(dict(N=N,M=M,J=J,x=X.tolist(),y=Y.tolist())))
