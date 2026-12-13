# Length-weighted lattice triangulations
# Source: https://doi.org/10.1214/14-AAP1033
# The 25 cross-edges (0,left_height[t])→(1,right_height[t]) plus fixed boundary edges specify the full triangulation.
n = 12
length_weight = 2.0
completion_counts = [k<=t ? binomial(t,k) : 0 for t in 0:2*n, k in 0:n]
state_count = binomial(2*n,n)
