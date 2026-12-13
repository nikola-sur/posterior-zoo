// Fixed sbibm observation 1, including 1e-6 covariance jitter and all scale-sign modes.
// Independently written model. Source: https://github.com/sbi-benchmark/sbibm/tree/f0bc44039e6b7e095c18d4e9e64819d75be76587/sbibm/tasks/slcp
// Fixed observations from sbibm (MIT); see THIRD_PARTY_NOTICES.md.
data { array[4] vector[2] observations; real<lower=0> jitter; }
parameters { vector<lower=-3,upper=3>[5] theta; }
model {
  matrix[2,2] covariance;
  real s1 = square(theta[3]); real s2 = square(theta[4]);
  covariance[1,1] = square(s1) + jitter;
  covariance[2,2] = square(s2) + jitter;
  covariance[1,2] = s1*s2*tanh(theta[5]);
  covariance[2,1] = covariance[1,2];
  observations ~ multi_normal(head(theta,2), covariance);
}
