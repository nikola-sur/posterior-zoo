// Stationary Gaussian AR path. data_stan.py defines source-verified STAN_DATA.
data { int<lower=1> t; int<lower=1> p; array[t,p] int<lower=0> counts;
 real<lower=-1,upper=1> phi; real<lower=0,upper=1> rho; real<lower=0> observation_scale; }
parameters { matrix[t,p] x; }
model {
 matrix[t,p] innovations;
 innovations[1]=sqrt(1-square(phi))*x[1];
 innovations[2:t]=x[2:t]-phi*x[1:t-1];
 for (i in 1:t) {
   target += -.5/(1-rho)*(dot_self(innovations[i])-rho/(1-rho+p*rho)*square(sum(innovations[i])));
   for (j in 1:p) counts[i,j] ~ poisson(observation_scale*abs(x[i,j]));
 }
}
