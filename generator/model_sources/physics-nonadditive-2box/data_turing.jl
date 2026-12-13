# Buhot (2005), Fig. 1 top. Lengths in units of the like-particle diameter.
const N = 3200
const SPECIES = repeat([0,1], inner=1600)
const SIDE = sqrt(1600*pi*9/(4*1.03))
# A valid initial configuration; not posterior draws.
const INITIAL_BOX = copy(SPECIES)
const GRID = [(i+0.5)*SIDE/40 for i in 0:39, j in 0:39]
const INITIAL_POSITION = vcat(hcat(vec(GRID),vec(transpose(GRID))),hcat(vec(GRID),vec(transpose(GRID))))
