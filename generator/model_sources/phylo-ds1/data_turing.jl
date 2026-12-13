# Original DS1 alignment; Whidden & Matsen: https://doi.org/10.1093/sysbio/syv006
# Fetch pinned data instead of redistributing the alignment. Downloads/SHA are standard libraries.
using Downloads, SHA
URL = "https://raw.githubusercontent.com/zcrabbit/vbpi-nf/ba68c5d3beba22c94aa79f68ee0631f6d222432b/data/hohna_datasets_fasta/DS1.fasta"
EXPECTED_SHA256 = "31f149698c7f5c5536db4f00b815affe5edf4a6eef3532206f5e42763ec3cc18"
path = joinpath(tempdir(), "posterior-zoo-DS1.fasta")
isfile(path) || Downloads.download(URL,path)
raw = read(path)
@assert bytes2hex(sha256(raw)) == EXPECTED_SHA256
records = [split(entry,'\n') for entry in split(String(raw),'>')[2:end]]
TAXA = [strip(entry[1]) for entry in records]
sequences = [join(strip.(entry[2:end])) for entry in records]
@assert length(sequences) == 27 && all(length(s) == 1949 for s in sequences)
# Non-ACGT symbols are unobserved, matching the archived catalogue instance.
patterns = Dict{String,Int}()
for site in 1:1949
    pattern = join(sequence[site] for sequence in sequences)
    patterns[pattern] = get(patterns,pattern,0)+1
end
pattern_order = collect(keys(patterns))
BASE = [something(findfirst(==(pattern[tip]), "ACGT"),0) for tip in 1:27, pattern in pattern_order]
FREQUENCY = [patterns[pattern] for pattern in pattern_order]
N = length(TAXA)
RATE = 10.0  # catalogue prior rate
