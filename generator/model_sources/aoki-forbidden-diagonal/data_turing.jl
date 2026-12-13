# Forbidden-diagonal tables: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1080/00949650410001690079
# Each configuration is a nine-cell count table in row-major order. Both unit-margin, diagonal-zero tables have equal probability.
function enumerate_states()
    permutations_ = [(a,b,c) for a in 0:2 for b in 0:2 for c in 0:2
                     if length(Set((a,b,c))) == 3 && a != 0 && b != 1 && c != 2]
    states = [[Int(p[i+1] == j) for i in 0:2 for j in 0:2] for p in permutations_]
    @assert length(states) == 2
    return states
end

states = enumerate_states()
probabilities = fill(1.0/length(states), length(states))
