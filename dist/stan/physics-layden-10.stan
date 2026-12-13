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
