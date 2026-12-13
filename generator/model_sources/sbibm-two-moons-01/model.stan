// The sbibm packaged log-potential, including half-plane support; it is not the simulator likelihood with a radial Jacobian. The origin has zero density; choose an in-support initialization when sampling.
// Independently written model. Source: https://github.com/sbi-benchmark/sbibm/tree/f0bc44039e6b7e095c18d4e9e64819d75be76587/sbibm/tasks/two_moons
// Fixed observations from sbibm (MIT); see THIRD_PARTY_NOTICES.md.
data { vector[2] observation; real horizontal_offset; real radius_mean; real<lower=0> radius_sd; }
parameters { vector<lower=-1,upper=1>[2] theta; }
model {
  real u = observation[1] + abs(sum(theta))/sqrt(2.0) - horizontal_offset;
  real v = observation[2] - (theta[2]-theta[1])/sqrt(2.0);
  if (u < 0) target += negative_infinity();
  else target += normal_lpdf(hypot(u,v) | radius_mean, radius_sd);
}
