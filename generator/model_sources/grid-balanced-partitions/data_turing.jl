# Najt, DeFord & Solomon: https://doi.org/10.1103/PhysRevE.104.064130
# Exact pinned Pop10 configuration, revision 4ead56ae187f32149f7e24ed3bdd459278b6f89f.
L = 40
MU = 2.63815853
LAMBDA = 1/(2*MU)
MIN_POP, MAX_POP = 720, 880  # relative to ideal population 800
EDGES = vcat([(i*L+j+1,i*L+j+2) for i in 0:L-1 for j in 0:L-2],
             [(i*L+j+1,(i+1)*L+j+1) for i in 0:L-2 for j in 0:L-1])
NEIGHBORS = [Int[] for _ in 1:L*L]
for (a,b) in EDGES
    push!(NEIGHBORS[a],b); push!(NEIGHBORS[b],a)
end
INITIAL = [Int(j >= L÷2) for i in 0:L-1 for j in 0:L-1]
