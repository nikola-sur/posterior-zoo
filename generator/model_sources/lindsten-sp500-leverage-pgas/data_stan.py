"""Catalogue market-data reconstruction for Lindsten et al. section7.1.
The paper's original vendor file was not released. Fetch103 daily closes from
2013-10-31 to2014-03-31, verify both rounded-price and full-precision numeric hashes,
and compute102 raw log returns. No vendor observations are rehosted here.
"""
import datetime
import hashlib
import json
from urllib.request import Request,urlopen
import numpy as np
SOURCE_URL="https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?period1=1383177600&period2=1396310400&interval=1d"
_result=json.load(urlopen(Request(SOURCE_URL,headers={"User-Agent":"Mozilla/5.0"}),timeout=90))["chart"]["result"][0]
_prices=_result["indicators"]["quote"][0]["close"]
_dates=[str(datetime.datetime.fromtimestamp(t,datetime.timezone.utc).date()) for t in _result["timestamp"]]
_rounded="".join(f"{date},{price:.2f}\n" for date,price in zip(_dates,_prices))
_exact="".join(f"{date},{price:.17g}\n" for date,price in zip(_dates,_prices))
if hashlib.sha256(_rounded.encode()).hexdigest()!="41969d7c67e1eae822dd3367bb681b13f5a99863499e8045e8a4fdf339c2d109":
    raise ValueError("Historical price/date reconstruction differs")
if hashlib.sha256(_exact.encode()).hexdigest()!="bc048736528b0e4da87184ec8bfe6a26583fc34beb44c02a23fc2e285065b1fc":
    raise ValueError("Sub-cent vendor values changed; exact frozen reconstruction required")
RETURNS=np.diff(np.log(np.array(_prices,dtype=float)))
assert RETURNS.shape==(102,)

STAN_DATA=dict(t=len(RETURNS),y=RETURNS.tolist())
