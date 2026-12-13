// Brewer unknown-count sine-wave posterior (paper section 3).
// Independent product-space model: N is uniform on 0,...,10. Only the first N
// labelled atoms are active; unused atoms retain normalized conditional priors.
// Use count together with the first count periods, amplitudes and phases to recover
// the variable-dimensional scientific state. Never interpret all ten as active.
// Source: https://arxiv.org/abs/1411.3921
// Target pin: RJObject 7450cbc708413b39e7d2d74e9df0c3a8c1d85536, Examples/SineWaves.
// Stan marginalizes count and draws it conditionally in generated quantities.
data {
  int<lower=1> n; vector[n] times; vector[n] observations;
  int<lower=1> max_count;
  real log_scale_low; real log_scale_high;
  real log_period_low; real log_period_high;
}
parameters {
  real<lower=log_scale_low,upper=log_scale_high> log_sigma;
  real<lower=log_scale_low,upper=log_scale_high> log_scale;
  vector<lower=log_period_low,upper=log_period_high>[max_count] log_period;
  vector<lower=0>[max_count] amplitude;
  vector<lower=0,upper=2*pi()>[max_count] phase;
}
transformed parameters {
  real sigma = exp(log_sigma); real scale = exp(log_scale);
  vector[max_count] period = exp(log_period);
  vector[max_count+1] count_log_likelihood;
  {
    vector[n] mean = rep_vector(0,n);
    count_log_likelihood[1] = normal_lpdf(observations | mean,sigma);
    for (k in 1:max_count) {
      mean += amplitude[k]*sin(2*pi()*times/period[k]+phase[k]);
      count_log_likelihood[k+1] = normal_lpdf(observations | mean,sigma);
    }
  }
}
model {
  amplitude ~ exponential(1/scale);
  target += log_sum_exp(count_log_likelihood)-log(max_count+1.0);
}
generated quantities {
  int<lower=0,upper=max_count> count = categorical_logit_rng(count_log_likelihood)-1;
}
