// Catalogue reconstruction, not original raw-data posterior replication.
// Counts reconstructed from Fasiolo et al. Fig1; catalogue supplies bounded prior.
data { int<lower=1> t; array[t] int<lower=0> counts; real<lower=0> observation_scale;
 real<lower=0> initial_population; real log_r_low; real log_r_high; }
parameters { real<lower=log_r_low,upper=log_r_high> log_r; }
model {
 real log_n=log(initial_population);
 for (i in 1:t) {
   log_n+=log_r-exp(log_n);
   counts[i] ~ poisson_log(log(observation_scale)+log_n);
 }
}
