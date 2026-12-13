# Schofield & Bonner (2015), §4: https://arxiv.org/abs/1504.04566
# Histories are 0001, 0010, ..., 1111 in G/P/O/D order.
import numpy as np

Y = np.array([6030, 1312, 161, 4, 629, 622, 6279, 1623, 8680])
HISTORIES = np.array([[int(c) for c in f"{i:04b}"] for i in range(1, 16)])
# A records frequency of capture, list totals, and sum of marked-before counts.
A = np.array([[int(h.sum() == k) for h in HISTORIES] for k in range(1, 5)]
             + HISTORIES.T.tolist()
             + [[3 - np.flatnonzero(h)[0] for h in HISTORIES]])
FREE = np.array([4, 6, 8, 9, 11, 12, 13])  # zero-based cell indices
BASE = np.array([703, 4802, 755, 61, 0, 557, 0, 464, 0, 0, 161, 0, 0, 0, 4], dtype=int)
H = np.array([[0, 0, 0, 0, -1, -1, -1], [1, 0, 1, 0, 1, 1, 0], [-1, 0, -1, 0, 1, 1, 2], [-1, -1, 0, 1, 1, 0, 1], [1, 0, 0, 0, 0, 0, 0], [0, 0, 0, -1, -2, -1, -2], [0, 1, 0, 0, 0, 0, 0], [0, 1, -1, -1, -1, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, -1, 0, 0, 0, -1, -1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0]], dtype=int)
TOTAL = int(Y[:4].sum())
INITIAL_FREE = np.array([18, 62, 26, 221, 19, 0, 32])  # paper's first valid table
