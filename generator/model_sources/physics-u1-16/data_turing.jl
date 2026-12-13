# Fixed inputs for Compact U(1) gauge field.
const SIDE = 16
const V = SIDE^2
const D = 512
# Row-major sites on a periodic square lattice.
const RIGHT = [div(i-1, SIDE)*SIDE + mod(i, SIDE) + 1 for i in 1:V]
const UP = [mod(i-1+SIDE, V) + 1 for i in 1:V]
const BETA = 7.0
