// Two-factor stochastic volatility, frozen original seed1 synthetic instance.
// Loading[1,2]=0; other loading signs are not constrained.
data { int<lower=2> t; matrix[t,10] y; real<lower=0> persistence_alpha; real<lower=0> persistence_beta; }
parameters {
 vector[19] loading_free; vector[10] levels;
 vector<lower=0,upper=1>[12] persistence; vector<lower=0>[12] sigma;
 matrix[t,12] h; matrix[t,2] factors;
}
transformed parameters {
 matrix[10,2] loading; vector[12] phi=2*persistence-rep_vector(1,12);
 loading[:,1]=head(loading_free,10); loading[1,2]=0; loading[2:10,2]=tail(loading_free,9);
}
model {
 vector[12] mu=append_row(levels,rep_vector(0,2));
 loading_free ~ std_normal(); levels ~ normal(0,10);
 persistence ~ beta(persistence_alpha,persistence_beta); sigma ~ normal(0,1);
 for (j in 1:12) {
   h[1,j] ~ normal(mu[j],sigma[j]/sqrt(1-square(phi[j])));
   h[2:t,j] ~ normal(mu[j]+phi[j]*(h[1:t-1,j]-mu[j]),sigma[j]);
 }
 for (i in 1:t) {
   factors[i] ~ normal(0,exp(.5*h[i,11:12]));
   y[i] ~ normal(factors[i]*loading',exp(.5*h[i,1:10]));
 }
}
