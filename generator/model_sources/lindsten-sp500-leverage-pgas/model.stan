// Literal equation24 negative-log-volatility convention; observation SD exp(-x/2).
// Vendor data reconstruction is explicit; execute data_stan.py to obtain STAN_DATA.
data { int<lower=2> t; vector[t] y; }
parameters {
 real mu; real<lower=0,upper=1> persistence; real<lower=0> variance;
 real leverage; vector[t] x;
}
transformed parameters {
 real phi=2*persistence-1; real sigma=sqrt(variance+square(leverage)); real rho=leverage/sigma;
}
model {
 mu ~ normal(0,sqrt(10.)); persistence ~ beta(20,1.5);
 variance ~ inv_gamma(2.5,.025); leverage ~ normal(0,sqrt(variance/.05));
 x[1] ~ normal(mu,sigma/sqrt(1-square(phi)));
 x[2:t] ~ normal(mu+phi*(x[1:t-1]-mu)+leverage*(y[1:t-1].*exp(.5*x[1:t-1])),sqrt(variance));
 y ~ normal(0,exp(-.5*x));
}
