# Original multilink synthetic observations and published illustrative-example priors.
# https://doi.org/10.1146/annurev-statistics-040522-114848
# Requires rdata (RData reader); input fetched from immutable upstream source.
from pathlib import Path
import hashlib, tempfile, urllib.request
import numpy as np
import rdata
URL = "https://raw.githubusercontent.com/aleshing/multilink/7e37317db6f39c7a2ac915f5242505134185a644/data/no_dup_data.RData"
SHA256 = "a130ef8265040871a52fc6070213bc0552013bfdd34ae64841e0eaf27cb85b72"
path = Path(tempfile.gettempdir())/"posterior-zoo-no-dup-data.RData"
if not path.exists():
    path.write_bytes(urllib.request.urlopen(URL,timeout=60).read())
assert hashlib.sha256(path.read_bytes()).hexdigest() == SHA256
raw = rdata.read_rda(path)["no_dup_data"]
RECORDS = raw["records"].to_numpy(dtype=object,na_value=None)
SIZES = np.asarray(raw["file_sizes"],int)
FILES = np.repeat(np.arange(3),SIZES)
N = len(FILES)
LEVELS = [2,4,4,4,4,2,2]
assert SIZES.tolist() == [251,244,235] and RECORDS.shape == (730,7)

def levenshtein(a,b):
    previous = list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        current = [i]
        for j,cb in enumerate(b,1):
            current.append(min(current[-1]+1,previous[j]+1,previous[j-1]+(ca!=cb)))
        previous = current
    return previous[-1]

CODE = np.zeros((N,N),dtype=int)
TOTAL = np.zeros((3,7,4),dtype=int)
for i in range(N):
    for j in range(i+1,N):
        if FILES[i] == FILES[j]:
            continue
        group = FILES[i]+FILES[j]-1
        code = 0
        for field,levels in enumerate(LEVELS):
            a,b = RECORDS[i,field],RECORDS[j,field]
            if a is None or b is None:
                level = 0
            elif levels == 2:
                level = 1+int(a!=b)
            else:
                distance = levenshtein(a,b)
                length = max(len(a),len(b))
                level = 1 if distance==0 else 2 if 4*distance<=length else 3 if 2*distance<=length else 4
            if level:
                TOTAL[group,field,level-1] += 1
            code += level*5**field
        CODE[i,j] = CODE[j,i] = code
LOG_FACTORIAL = np.r_[0.,np.cumsum(np.log(np.arange(1,180001)))]
