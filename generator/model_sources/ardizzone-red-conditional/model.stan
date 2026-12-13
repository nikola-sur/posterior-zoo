data {
  int<lower=2,upper=2> D;
  array[4] vector[D] centers;
}
parameters { vector[D] z; }
model {
  vector[4] log_components;
  for (j in 1:4)
    log_components[j] = -0.5 * squared_distance(z, centers[j]) / square(0.2);
  target += log_sum_exp(log_components);
}
