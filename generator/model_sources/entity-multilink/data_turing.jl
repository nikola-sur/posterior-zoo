# Original multilink synthetic data; https://doi.org/10.1146/annurev-statistics-040522-114848
# Requires RData.jl. Pinned input fetched from its source, not redistributed here.
using Downloads, SHA, RData
URL = "https://raw.githubusercontent.com/aleshing/multilink/7e37317db6f39c7a2ac915f5242505134185a644/data/no_dup_data.RData"
EXPECTED_SHA256 = "a130ef8265040871a52fc6070213bc0552013bfdd34ae64841e0eaf27cb85b72"
path = joinpath(tempdir(),"posterior-zoo-no-dup-data.RData")
isfile(path) || Downloads.download(URL,path)
@assert bytes2hex(sha256(read(path))) == EXPECTED_SHA256
raw = load(path)["no_dup_data"]
RECORDS = Matrix(raw["records"])
SIZES = Int.(raw["file_sizes"])
FILES = vcat([fill(i,SIZES[i]) for i in 1:3]...)
N = length(FILES)
LEVELS = [2,4,4,4,4,2,2]
@assert SIZES == [251,244,235] && size(RECORDS) == (730,7)

function levenshtein(a,b)
    previous = collect(0:length(b))
    for (i,ca) in enumerate(a)
        current = [i]
        for (j,cb) in enumerate(b)
            push!(current,min(current[end]+1,previous[j+1]+1,previous[j]+(ca!=cb)))
        end
        previous = current
    end
    return previous[end]
end

CODE = zeros(Int,N,N)
TOTAL = zeros(Int,3,7,4)
for i in 1:N, j in i+1:N
    FILES[i] == FILES[j] && continue
    group = FILES[i]+FILES[j]-2
    code = 0
    for field in 1:7
        a,b = RECORDS[i,field],RECORDS[j,field]
        if ismissing(a) || ismissing(b)
            level = 0
        elseif LEVELS[field] == 2
            level = 1+Int(a!=b)
        else
            distance = levenshtein(a,b)
            len = max(length(a),length(b))
            level = distance == 0 ? 1 : 4*distance <= len ? 2 : 2*distance <= len ? 3 : 4
        end
        level > 0 && (TOTAL[group,field,level] += 1)
        code += level*5^(field-1)
    end
    CODE[i,j] = CODE[j,i] = code
end
LOG_FACTORIAL = vcat(0.,cumsum(log.(1:180000)))
