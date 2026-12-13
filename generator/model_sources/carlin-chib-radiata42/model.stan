// Radiata regression: two density covariates, model indicator marginalized.
// Carlin & Chib (1995), doi:10.1111/j.2517-6161.1995.tb02042.x.
// Coefficient priors are independent Normal(3000,1000), Normal(185,100).
// Residual variance prior is inverse-gamma(shape=3, scale=180000).
data {
  int<lower=1> n;
  real y_mean;
  real<lower=0> centered_yy;
  vector<lower=0>[2] centered_xx;
  vector[2] centered_xy;
}
parameters {
  // Standardized coefficients and log(variance/100000).
  vector[3] z;
}
transformed parameters {
  real alpha = 3000 + 1000*z[1];
  real slope = 185 + 100*z[2];
  real log_variance = log(100000) + z[3];
  real<lower=0> variance = exp(log_variance);
  vector[2] model_log_weight;
  for (k in 1:2) {
    real rss = centered_yy + n*square(y_mean-alpha)
               + square(slope)*centered_xx[k] - 2*slope*centered_xy[k];
    model_log_weight[k] = log(k == 1 ? 0.9995 : 0.0005) - 0.5*rss/variance;
  }
}
model {
  // Includes the log-variance change-of-variables Jacobian.
  target += -0.5*dot_self(head(z,2)) - (3+0.5*n)*log_variance
            - 180000/variance + log_sum_exp(model_log_weight);
}
generated quantities {
  real probability_model_2 = softmax(model_log_weight)[2];
}
