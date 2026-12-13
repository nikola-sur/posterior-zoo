// Catalogue fixed-hyperparameter reconstruction with digitized data, not original integrated posterior.
// f includes62 observed sites then x=2; L retains33 covariance eigen-directions.
data { int<lower=1> n; int<lower=1> rank; matrix[n+1,rank] L; vector[n] y;
 real<lower=0> df; real<lower=0> noise_scale; }
parameters { vector[rank] z; }
transformed parameters { vector[n+1] f=L*z; }
model { z ~ std_normal(); y ~ student_t(df,head(f,n),noise_scale); }
