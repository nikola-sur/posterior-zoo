"""Exact pinned200x200 synthetic image, fetched and SHA256 checked at load time.
Original data remain hosted by the authors; no upstream program reproduced.
Source: Brewer section4, https://arxiv.org/abs/1411.3921.
"""
import hashlib,io
from urllib.request import urlopen
import numpy as np
BASE = 'https://raw.githubusercontent.com/eggplantbren/RJObject/7450cbc708413b39e7d2d74e9df0c3a8c1d85536/Examples/GalaxyField/Data/'
def load_array(filename, expected_sha256):
    with urlopen(BASE+filename, timeout=60) as response:
        raw=response.read()
    if hashlib.sha256(raw).hexdigest()!=expected_sha256:
        raise ValueError("Upstream input does not match the pinned image")
    result=np.loadtxt(io.BytesIO(raw))
    if result.shape!=(200,200): raise ValueError("Unexpected image shape")
    return result
IMAGE=load_array("test_image.txt",'38cc67fbc68eb4df967a97a1b2fd30f6d348b02a1f2624fe23c53c16a526fa00')
PIXEL_SD=load_array("test_sigma.txt",'061e983f30c601c103602c55e0a7217517173a53addf50e911c78a0ffc93784e')
# Source ray centers: x increases left-to-right, y decreases top-to-bottom.
X,Y=np.meshgrid(-1+(np.arange(200)+.5)*.01,1-(np.arange(200)+.5)*.01)
MAX_COUNT=100
