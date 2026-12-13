# Exact pinned200x200 synthetic image; fetched with SHA256 validation.
# Original data remain upstream. Brewer section4, https://arxiv.org/abs/1411.3921.
using Downloads,SHA,DelimitedFiles
const BASE = "https://raw.githubusercontent.com/eggplantbren/RJObject/7450cbc708413b39e7d2d74e9df0c3a8c1d85536/Examples/GalaxyField/Data/"
function load_array(filename, expected_sha256)
    raw=mktemp() do path,io
        close(io)
        Downloads.download(BASE*filename,path)
        read(path)
    end
    bytes2hex(sha256(raw))==expected_sha256 || error("Pinned image checksum mismatch")
    a=readdlm(IOBuffer(raw),Float64)
    size(a)==(200,200) || error("Unexpected image shape")
    a
end
const IMAGE=load_array("test_image.txt","38cc67fbc68eb4df967a97a1b2fd30f6d348b02a1f2624fe23c53c16a526fa00")
const PIXEL_SD=load_array("test_sigma.txt","061e983f30c601c103602c55e0a7217517173a53addf50e911c78a0ffc93784e")
const X=[-1+(j-.5)*.01 for i in 1:200,j in 1:200]
const Y=[1-(i-.5)*.01 for i in 1:200,j in 1:200]
const MAX_COUNT=100
