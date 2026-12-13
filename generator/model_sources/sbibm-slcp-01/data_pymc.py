"""Fixed inputs for sbibm-slcp-01.

Fixed sbibm observation 1, including 1e-6 covariance jitter and all scale-sign modes.
Source: https://github.com/sbi-benchmark/sbibm/tree/f0bc44039e6b7e095c18d4e9e64819d75be76587/sbibm/tasks/slcp
Fixed observations from sbibm (MIT). Copyright 2020 Jan-Matthis Lueckmann, Jan Boelts, David S. Greenberg, Pedro J. Gonçalves, Jakob H. Macke.
See THIRD_PARTY_NOTICES.md for the complete license.
"""
import numpy as np

OBSERVATIONS = np.array([[2.3718784, 0.49947417], [9.931435, 1.7136912], [-10.436423, -1.9067793], [-1.2343777, -0.09735]])
JITTER = 1e-06
