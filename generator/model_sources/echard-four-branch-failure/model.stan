// Independent implementation of Echard et al. (2011), doi:10.1016/j.strusafe.2011.01.002.
// Standard Gaussian inputs conditioned on failure; x is in ORIGINAL coordinates.
// Hard support: initialize inside failure (e.g. x=[3,3]); local HMC may miss branches.
data {
  real<lower=0> threshold;
  real<lower=0> curvature;
}
parameters {
  vector[2] x;
}
transformed parameters {
  real u = (x[1] + x[2]) / sqrt(2.0);
  real v = (x[1] - x[2]) / sqrt(2.0);
}
model {
  x ~ std_normal();
  if (!(abs(v) >= threshold || abs(u) >= threshold + curvature * square(v)))
    target += negative_infinity();
}
