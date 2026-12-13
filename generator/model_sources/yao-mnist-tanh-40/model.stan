// Yao et al. hierarchical MNIST 1-vs-2 network, original 0–255 pixels.
data {
  int<lower=1> N;
  int<lower=1> M;
  int<lower=2> J;
  matrix[N,M] x;
  array[N] int<lower=0,upper=1> y;
}
parameters {
  matrix[M,J] alpha_standard;
  ordered[J] beta_standard;
  real<lower=0> sigma_alpha;
  real<lower=0> sigma_beta;
  real intercept;
}
model {
  to_vector(alpha_standard) ~ std_normal();
  beta_standard ~ std_normal();
  sigma_alpha ~ normal(0,3);
  sigma_beta ~ normal(0,3);
  intercept ~ normal(0,3);
  y ~ bernoulli_logit(intercept + tanh(x*alpha_standard*sigma_alpha)*(beta_standard*sigma_beta));
}
