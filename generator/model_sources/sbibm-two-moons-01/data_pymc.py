"""Fixed inputs for sbibm-two-moons-01.

The sbibm packaged log-potential, including half-plane support; it is not the simulator likelihood with a radial Jacobian. The origin has zero density; choose an in-support initialization when sampling.
Source: https://github.com/sbi-benchmark/sbibm/tree/f0bc44039e6b7e095c18d4e9e64819d75be76587/sbibm/tasks/two_moons
Fixed observations from sbibm (MIT). Copyright 2020 Jan-Matthis Lueckmann, Jan Boelts, David S. Greenberg, Pedro J. Gonçalves, Jakob H. Macke.
See THIRD_PARTY_NOTICES.md for the complete license.
"""
import numpy as np

OBSERVATION = np.array([-0.6396706, 0.16234657])
OFFSET = 0.25
RADIUS_MEAN = 0.1
RADIUS_SD = 0.01
