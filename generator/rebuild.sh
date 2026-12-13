set -eu
export OPENBLAS_NUM_THREADS=1
for file in build.py more.py extra.py finalplots.py science.py moreviews.py targeted.py remainder.py catalog.py support.py verify.py
do
 python "$file"
done
