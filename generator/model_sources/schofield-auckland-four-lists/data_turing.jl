# Schofield & Bonner (2015), §4: https://arxiv.org/abs/1504.04566
# Histories are 0001, 0010, ..., 1111 in G/P/O/D order.
Y = [6030, 1312, 161, 4, 629, 622, 6279, 1623, 8680]
HISTORIES = [Int((i >> (4-j)) & 1) for i in 1:15, j in 1:4]
A = vcat([Int(sum(HISTORIES[i,:]) == k) for k in 1:4, i in 1:15],
         permutedims(HISTORIES),
         reshape([4-findfirst(==(1), HISTORIES[i,:]) for i in 1:15], 1, :))
FREE = [5, 7, 9, 10, 12, 13, 14]
BASE = [703, 4802, 755, 61, 0, 557, 0, 464, 0, 0, 161, 0, 0, 0, 4]
H = [0 0 0 0 -1 -1 -1; 1 0 1 0 1 1 0; -1 0 -1 0 1 1 2; -1 -1 0 1 1 0 1; 1 0 0 0 0 0 0; 0 0 0 -1 -2 -1 -2; 0 1 0 0 0 0 0; 0 1 -1 -1 -1 0 0; 0 0 1 0 0 0 0; 0 0 0 1 0 0 0; 0 -1 0 0 0 -1 -1; 0 0 0 0 1 0 0; 0 0 0 0 0 1 0; 0 0 0 0 0 0 1; 0 0 0 0 0 0 0]
TOTAL = sum(Y[1:4])
INITIAL_FREE = [18, 62, 26, 221, 19, 0, 32]
LOG_FACTORIAL = vcat(0.0, cumsum(log.(1:TOTAL)))
