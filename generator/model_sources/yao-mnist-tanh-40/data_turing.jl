# Exact archived MNIST split for Yao et al. §6.5; requires RData.jl.
# https://jmlr.org/papers/v23/20-1426.html
using Downloads, SHA, RData
URL = "https://raw.githubusercontent.com/yao-yl/Multimodal-stacking-code/e698da0ccea048f526356822f423aebbacaf7c2f/code/Neural%20net/input.RData"
EXPECTED_SHA256 = "5a227b538db8ac564099a2df307b29f12a7689dc12c19770ebb3183d992cf673"
path = joinpath(tempdir(),"posterior-zoo-mnist-input.RData")
isfile(path) || Downloads.download(URL,path)
@assert bytes2hex(sha256(read(path))) == EXPECTED_SHA256
raw = load(path)["mnist_data"]
X = Matrix{Float64}(raw["x"])
Y = Int.(raw["y"])
N, M, J = 1000, 784, 40
@assert size(X) == (N,M) && length(Y) == N && raw["J"][1] == 50
# Original integer pixels are not rescaled; paper J=40 overrides archived J=50.
