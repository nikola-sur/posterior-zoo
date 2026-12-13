"""Exact105th Senate roll calls, retrieved directly from Voteview.
Requires internet access on first execution. Pinned bytes are verified before parsing.
Independent preparation: retain recorded yea/nay votes and bills with at least
three votes on each side. No upstream program is downloaded or executed.
Source: https://voteview.com/data
"""
import csv
import io
import hashlib
from urllib.request import urlopen
import numpy as np

def fetch_csv(url, digest):
    raw = urlopen(url, timeout=90).read()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError("Voteview snapshot changed; exact instance requires the pinned bytes")
    return list(csv.DictReader(io.StringIO(raw.decode())))
VOTES = fetch_csv('https://voteview.com/static/data/out/votes/S105_votes.csv','97544aaf4273c6e495e3bb9ca954396543b92e72207aafef866aeb5c3597e721')
MEMBERS = fetch_csv('https://voteview.com/static/data/out/members/S105_members.csv','57f9c3a080b36f88699b635f8d6114af38b58b9252ae23aafbbbd31998f25287')
SENATORS = sorted(int(row["icpsr"]) for row in MEMBERS if row["chamber"] == "Senate")
_index = {code:i for i,code in enumerate(SENATORS)}
_rows = [(int(row["icpsr"]),int(row["rollnumber"]),1 if row["cast_code"]=="1" else -1)
         for row in VOTES if row["cast_code"] in ("1","6") and int(row["icpsr"]) in _index]
_matrix = np.zeros((len(SENATORS),max(row[1] for row in _rows)),dtype=int)
for person,bill,vote in _rows:
    _matrix[_index[person],bill-1] = vote
_keep = ((_matrix==1).sum(0)>=3)&((_matrix==-1).sum(0)>=3)
_matrix = _matrix[:,_keep]
N_SENATORS, N_BILLS = _matrix.shape
assert (N_SENATORS,N_BILLS)==(100,486)
PERSON, BILL = np.nonzero(_matrix)
VOTE = (_matrix[PERSON,BILL]>0).astype(int)

STAN_DATA = dict(n=N_SENATORS,j=N_BILLS,m=len(VOTE),person=(PERSON+1).tolist(),bill=(BILL+1).tolist(),vote=VOTE.tolist())
