// Independent formula implementation: Neirotti et al. (2000), doi:10.1063/1.481671.
// Reduced units sigma=epsilon=1. All pairs, no cutoff. Last atom fixed at origin;
// translation is removed with constant Jacobian; rotations and labels remain.
// Supply distinct, confined initial positions. The hard wall is difficult for HMC.
data {
  int<lower=2> N;
  real<lower=0> temperature;
  real<lower=0> radius;
}
parameters {
  matrix[N-1,3] position;
}
model {
  matrix[N,3] r = append_row(position, rep_row_vector(0,3));
  row_vector[3] center;
  real energy = 0;
  for (k in 1:3) center[k] = mean(col(r,k));
  for (i in 1:N)
    if (squared_distance(r[i],center) > square(radius))
      target += negative_infinity();
  for (i in 1:(N-1)) {
    for (j in (i+1):N) {
      real d2 = squared_distance(r[i],r[j]);
      if (d2 == 0) {
        target += negative_infinity();
      } else {
        real inv6 = pow(d2,-3);
        energy += 4*(square(inv6)-inv6);
      }
    }
  }
  target += -energy/temperature;
}
