# Mossel & Vigoda (2005): https://doi.org/10.1126/science.1115493
# Frozen catalogue reconstruction (seed 42319), NOT the historical alignment.
# 1000 CFN sites from equal trees (1,2)/(4,5) and (1,4)/(2,5), terminal .01, internal .1.
FREQUENCY = [388, 4, 4, 14, 10, 0, 0, 21, 3, 18, 0, 0, 0, 24, 0, 2, 4, 0, 11, 0, 1, 0, 17, 2, 20, 0, 0, 12, 29, 6, 5, 405]
RATE = 10.0  # catalogue-selected branch prior rate
TOPOLOGIES = Tuple{Tuple{Int,Int},Tuple{Int,Int}}[]
for single in 1:5
    choices = setdiff(collect(1:5), [single])
    for other in choices[2:end]
        first = (choices[1], other)
        second = Tuple(setdiff(choices, collect(first)))
        push!(TOPOLOGIES, (first, second))
    end
end
# Nodes 1:5 are tips, 6 and 7 are cherry centers, and 8 is the middle node.
# Branch order: five tip edges, then the two cherry-to-middle edges.
EDGES = [vcat([(tip, tip in tree[1] ? 6 : tip in tree[2] ? 7 : 8) for tip in 1:5],
              [(6,8), (7,8)]) for tree in TOPOLOGIES]
STATES = [node <= 5 ? (pattern >> (node-1)) & 1 : (internal >> (node-6)) & 1
          for pattern in 0:31, internal in 0:7, node in 1:8]
CHANGED = [[STATES[p,s,edges[e][1]] != STATES[p,s,edges[e][2]]
            for p in 1:32, s in 1:8, e in 1:7] for edges in EDGES]
