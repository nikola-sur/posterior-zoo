"""Independently generated synthetic observations for Brewer section 3.
Reproduces 1001 archived measurements exactly: NumPy legacy MT19937 seed123,
two sinusoids (amplitude,period,phase)=(7,30,0),(.155,2,1), noise sd .5.
Generator specification: https://github.com/eggplantbren/RJObject/blob/7450cbc708413b39e7d2d74e9df0c3a8c1d85536/Examples/SineWaves/generate_data.py
No upstream program is reproduced.
"""
import numpy as np

MAX_COUNT = 10
TIMES = np.linspace(0, 100, 1001)
_rng = np.random.RandomState(123)
OBSERVATIONS = (7*np.sin(2*np.pi*TIMES/30) + .155*np.sin(2*np.pi*TIMES/2+1)
                + .5*_rng.standard_normal(len(TIMES)))
LOG_SCALE_LOW = np.log(1e-3)
LOG_SCALE_HIGH = np.log(1e3)
LOG_PERIOD_LOW = -10.
LOG_PERIOD_HIGH = 10.
