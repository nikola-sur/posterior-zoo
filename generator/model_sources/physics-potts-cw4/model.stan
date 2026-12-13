data {
  int<lower=3,upper=3> D;
  int<lower=2> N;
  real<lower=0> beta;
  matrix[4,D] Q;
}
parameters { vector[D] z; }
model {
  vector[4] field = sqrt(2*beta/(N-1))*(Q*z);
  target += std_normal_lpdf(z) + N*(log_sum_exp(field)-log(4));
}

generated quantities {
  array[N] int<lower=1,upper=4> color;
  vector[4] field = sqrt(2*beta/(N-1))*(Q*z);
  for (i in 1:N) color[i] = categorical_logit_rng(field);
}
