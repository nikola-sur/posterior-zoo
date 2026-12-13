data {
  int<lower=10,upper=10> D;
  vector[8] y;
  array[8] int<lower=1,upper=D> idx;
  simplex[3] weights;
  array[3] vector[D] means;
  array[3] matrix[D,D] precision;
  vector[3] logdet;
}
parameters { vector[D] z; }
model {
  vector[3] log_parts = log(weights) - 0.5 * logdet;
  for (j in 1:3)
    log_parts[j] -= 0.5*quad_form(precision[j], z-means[j]);
  target += log_sum_exp(log_parts) + normal_lpdf(y | z[idx], 5);
}
