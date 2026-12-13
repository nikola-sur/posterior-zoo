# Exact catalogue single-date reconstruction; source-verified calibration curve.
using Downloads, SHA, DelimitedFiles
raw = read(Downloads.download("https://raw.githubusercontent.com/cran/IntCal/16fc81dbab5159fdd13fbf744cde0067e5bc4aed/inst/extdata/3Col_intcal04.14C"))
bytes2hex(sha256(raw)) == "68c149425b32ea22ef79ac6ce58ace2a853025361c45f76959a38672b79b73ff" || error("Calibration source changed")
lines = filter(s -> !isempty(strip(s)) && !startswith(strip(s), "#"), split(String(raw), '\n'))
curve = reduce(vcat, [permutedims(parse.(Float64, split(strip(s)))) for s in lines])
curve = curve[sortperm(curve[:,1]), :]
function interpolate(x, column)
    i = clamp(searchsortedlast(curve[:,1], x), 1, size(curve,1)-1)
    t = (x-curve[i,1])/(curve[i+1,1]-curve[i,1])
    (1-t)*curve[i,column] + t*curve[i+1,column]
end
LOW, HIGH, AGE = 0, 9999, 4381
YEARS = collect(LOW:HIGH)
BP = YEARS
MEAN = [interpolate(x, 2) for x in BP]
SD = [hypot(18, interpolate(x, 3)) for x in BP]
