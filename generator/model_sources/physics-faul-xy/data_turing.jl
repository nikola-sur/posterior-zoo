# Fixed inputs for XY spin windings.
const SIDE = 64
const V = SIDE^2
const D = 4096
# Row-major sites on a periodic square lattice.
const RIGHT = [div(i-1, SIDE)*SIDE + mod(i, SIDE) + 1 for i in 1:V]
const UP = [mod(i-1+SIDE, V) + 1 for i in 1:V]
const TEMPERATURE = 0.84265
