# Order-three Latin squares: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1002/(SICI)1520-6610(1996)4:6%3C405::AID-JCD3%3E3.0.CO;2-J
# Each configuration is the nine cells in row-major order, using symbols 0,1,2. All 12 labeled squares have equal probability.
function enumerate_states()
    rows = [(a,b,c) for a in 0:2 for b in 0:2 for c in 0:2 if length(Set((a,b,c))) == 3]
    states = [vcat(collect(a),collect(b),collect(c)) for a in rows for b in rows for c in rows
              if all(length(Set((a[j],b[j],c[j]))) == 3 for j in 1:3)]
    @assert length(states) == 12
    return states
end

states = enumerate_states()
probabilities = fill(1.0/length(states), length(states))
