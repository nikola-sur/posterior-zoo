// Coefficients: David Layden (2023), Zenodo v1, doi:10.5281/zenodo.7799889.
// CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
// Changes: transcribed coefficients and auxiliary Gaussian transformation.
data {
  int<lower=10,upper=10> D;
  vector[D] b;
  matrix[D,D] L;
}
parameters { vector[D] z; }
model {
  vector[D] eta=b+L*z;
  target+=std_normal_lpdf(z);
  for(i in 1:D) target+=log_sum_exp(eta[i],-eta[i]);
}

generated quantities {
  array[D] int spin;
  vector[D] eta = b + L*z;
  for (i in 1:D) spin[i] = 2*bernoulli_logit_rng(2*eta[i])-1;
}
