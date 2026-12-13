# Multi-object tracking
# Source: https://people.eecs.berkeley.edu/~sastry/pubs/Pdfs%20of%202009/OhMarkov2009.pdf
# Complete joint assignment distribution. Row normalizers are constants; repeated positive assignments have zero probability.
import numpy as np
centers = np.array([(0,0),(0,1),(0,-1),(1,0),(-1,0)], dtype=float)
observations = np.array([(0.33,0.07),(-1.50,0.58),(-0.02,-0.77),(-0.01,-0.66),
    (-0.44,-1.19),(1.45,-1.30),(-0.87,-0.11),(1.49,-1.05),(-0.69,0.89),
    (-1.16,0.81),(-0.43,0.63),(-0.97,-0.30),(0.13,-0.26),(-1.43,0.95),
    (0.45,-0.40),(1.37,0.74)])
p_detection, clutter_intensity, gate_squared = 0.8, 0.5, 4.0
distance_squared = ((centers[:,None,:]-observations[None,:,:])**2).sum(axis=2)
weights = np.column_stack([np.full(5, 1-p_detection),
    (p_detection/clutter_intensity)*np.exp(-distance_squared/2)/(2*np.pi)
    * (distance_squared <= gate_squared)])
probabilities = weights/weights.sum(axis=1, keepdims=True)
