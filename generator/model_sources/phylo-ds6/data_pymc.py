# Original DS6 alignment; Whidden & Matsen: https://doi.org/10.1093/sysbio/syv006
# Fetch the pinned source rather than redistribute the alignment in this snippet.
from pathlib import Path
from collections import Counter
import hashlib, tempfile, urllib.request
import numpy as np
URL = "https://raw.githubusercontent.com/zcrabbit/vbpi-nf/ba68c5d3beba22c94aa79f68ee0631f6d222432b/data/hohna_datasets_fasta/DS6.fasta"
SHA256 = "8b2a81f2afeb75bf080138f1b84686d60324566aceb17481be166a9ddb83f8a7"
path = Path(tempfile.gettempdir()) / "posterior-zoo-DS6.fasta"
if not path.exists():
    path.write_bytes(urllib.request.urlopen(URL, timeout=60).read())
raw = path.read_bytes()
assert hashlib.sha256(raw).hexdigest() == SHA256
records = [entry.splitlines() for entry in raw.decode().split(">")[1:]]
TAXA = [entry[0].strip() for entry in records]
sequences = ["".join(entry[1:]).strip() for entry in records]
assert len(sequences) == 50 and all(len(s) == 1133 for s in sequences)
# As in the archived JC69 instance, any non-ACGT symbol is unobserved.
patterns = Counter(zip(*sequences))
BASE = np.array([["ACGT".find(c)+1 for c in pattern] for pattern in patterns]).T
FREQUENCY = np.array(list(patterns.values()))
N = len(TAXA)
RATE = 10.0  # catalogue branch-prior rate; topologies are uniform
