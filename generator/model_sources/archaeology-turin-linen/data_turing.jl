# Exact catalogue single-date reconstruction; source-verified calibration curve.
using Downloads, SHA, DelimitedFiles
raw = read(Downloads.download("https://intcal.org/curves/intcal20.14c"))
bytes2hex(sha256(raw)) == "974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e" || error("Calibration source changed")
lines = filter(s -> !isempty(strip(s)) && !startswith(strip(s), "#"), split(String(raw), '\n'))
curve = reduce(vcat, [permutedims(parse.(Float64, split(strip(s), Char(44)))) for s in lines])
curve = curve[sortperm(curve[:,1]), :]
function interpolate(x, column)
    i = clamp(searchsortedlast(curve[:,1], x), 1, size(curve,1)-1)
    t = (x-curve[i,1])/(curve[i+1,1]-curve[i,1])
    (1-t)*curve[i,column] + t*curve[i+1,column]
end
LOW, HIGH, AGE = 1, 1950, 691
YEARS = collect(LOW:HIGH)
BP = 1950 .- YEARS
MEAN = [interpolate(x, 2) for x in BP]
SD = [hypot(31, interpolate(x, 3)) for x in BP]
