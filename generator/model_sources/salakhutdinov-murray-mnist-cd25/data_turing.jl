# Original Salakhutdinov–Murray CD25(500) checkpoint (Table 1).
# https://www.cs.toronto.edu/~rsalakhu/rbm_ais.html
# Requires MAT.jl in addition to Turing; checkpoint bytes remain at the author source.
using Downloads, SHA, MAT
URL = "https://www.cs.toronto.edu/~rsalakhu/code_AIS/mnistvh_CD25.mat"
EXPECTED_SHA256 = "264d0e1b8b54162efc886ad596408316ded23664eb8858f8a3ff280d31fb491d"
path = joinpath(tempdir(),"posterior-zoo-mnistvh-CD25.mat")
isfile(path) || Downloads.download(URL,path)
@assert bytes2hex(sha256(read(path))) == EXPECTED_SHA256
checkpoint = matread(path)
W = checkpoint["vishid"]
A = vec(checkpoint["visbiases"])
B = vec(checkpoint["hidbiases"])
@assert size(W) == (784,500) && length(A) == 784 && length(B) == 500
