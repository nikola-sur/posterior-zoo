// Ballnus et al. (2017), https://doi.org/10.1186/s12918-017-0433-1.
// Original study data: https://ndownloader.figshare.com/files/8752465
// Archive SHA256 4360a76a1c612d89cf6d2998649c1fad7a340c36a6a68d19b09ac99b5784ab2b.
// Data CC0: https://creativecommons.org/publicdomain/zero/1.0/.
// Original MAT arrays converted in format only; no upstream program reproduced.
// Physical order: onset, amplitude, protein rate, mRNA rate, noise SD.
// Priors uniform in LOG10 coordinates; equal-rate limit retains amplitude.
data { int<lower=1> n; vector[n] times; vector[n] observations; vector[5] lower_bounds; vector[5] upper_bounds; }
parameters { vector<lower=lower_bounds,upper=upper_bounds>[5] log10_parameters; }
transformed parameters { vector[5] theta = exp(log(10.0)*log10_parameters); }
model {
  for (i in 1:n) {
    real elapsed = fmax(times[i]-theta[1],0);
    real gap = abs(theta[3]-theta[4]);
    real h = (theta[3]-theta[4])*elapsed/2;
    real response;
    if (abs(h)<1e-4)
      response = theta[2]*elapsed*exp(-(theta[3]+theta[4])*elapsed/2)*(1+square(h)/6+pow(h,4)/120);
    else
      response = theta[2]*exp(-fmin(theta[3],theta[4])*elapsed)*(-expm1(-gap*elapsed))/gap;
    observations[i] ~ normal(response,theta[5]);
  }
}
