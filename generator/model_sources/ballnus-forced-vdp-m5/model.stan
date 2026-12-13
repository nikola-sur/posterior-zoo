// Ballnus et al. (2017), https://doi.org/10.1186/s12918-017-0433-1.
// Original study data: https://ndownloader.figshare.com/files/8752465
// Archive SHA256 4360a76a1c612d89cf6d2998649c1fad7a340c36a6a68d19b09ac99b5784ab2b.
// Data CC0: https://creativecommons.org/publicdomain/zero/1.0/.
// Original MAT arrays converted in format only; no upstream program reproduced.
// Order: amplitude, damping, frequency, initial states1:3, noise SDs1:3.
// Chaotic trajectories are solver-sensitive; check tolerances at points of interest.
functions {
  vector velocity_rhs(real time, vector state, real amplitude, real damping, real omega, real phase0) {
    return [state[2], -damping*(square(state[1])-1)*state[2]-state[1]+
            amplitude*cos(2*pi()*phase0+omega*time)]';
  }
}
data {
  int<lower=2> n; array[n] real times; array[n] vector[3] observations;
  vector[9] lower_bounds; vector[9] upper_bounds;
  real<lower=0> rtol; real<lower=0> atol; int<lower=1> max_steps;
}
parameters { vector<lower=lower_bounds,upper=upper_bounds>[9] theta; }
model {
  vector[3] initial = segment(theta,4,3);
  vector[3] sigma = tail(theta,3);
  array[n-1] vector[2] state = ode_rk45_tol(velocity_rhs,head(initial,2),times[1],
    times[2:n],rtol,atol,max_steps,theta[1],theta[2],theta[3],initial[3]);
  observations[1] ~ normal(initial,sigma);
  for (i in 2:n) {
    vector[3] prediction = [state[i-1][1],state[i-1][2],initial[3]+theta[3]*times[i]/(2*pi())]';
    observations[i] ~ normal(prediction,sigma);
  }
}
