// Q0957 posterior, stationary OU source integrated exactly.
// Tak et al.RAM supplementv2, doi:10.6084/m9.figshare.5727080.v2.
data { int<lower=1> N; vector[N] time; vector[N] lca; vector[N] lcb; vector<lower=0>[N] sea; vector<lower=0>[N] seb; real<lower=0> width; }
transformed data { vector[2*N] observed=append_row(lca,lcb); vector[2*N] noise=append_row(square(sea),square(seb)); }
parameters {
 real<lower=-width,upper=width> delay;
 real<lower=-30,upper=30> mu;
 real<lower=-60,upper=60> brightness_offset;
 real<lower=0> diffusion_variance;
 real<lower=0> tau;
}
model {
 vector[2*N] times=append_row(time,time-rep_vector(delay,N));
 vector[2*N] predicted=append_row(rep_vector(mu,N),rep_vector(mu+brightness_offset,N));
 matrix[2*N,2*N] covariance;
 diffusion_variance ~ inv_gamma(1,2e-7);
 tau ~ inv_gamma(1,1);
 // The three bounded parameters have the original uniform priors.
 for(i in 1:(2*N)) for(j in 1:(2*N))
   covariance[i,j]=tau*diffusion_variance/2*exp(-abs(times[i]-times[j])/tau);
 for(i in 1:(2*N)) covariance[i,i]+=noise[i];
 observed ~ multi_normal(predicted,covariance);
}
