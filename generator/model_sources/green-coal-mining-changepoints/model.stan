// Count truncated at30 in catalogue instance. Rates integrated out, recovered below.
// Data preparation: execute data_stan.py, pass STAN_DATA. Locations have event-time jumps.
functions {
 real segment_weight(real width,int count,real last_day,real prior_rate) {
   if (width<=0) return negative_infinity();
   return log(width)+log(prior_rate)+lgamma(count+1.)-(count+1.)*log(prior_rate+width*last_day);
 }
}
data { int<lower=1> n; vector[n] events; real<lower=0> last_day;
 int<lower=1> max_changepoints; real<lower=0> count_mean; real<lower=0> rate_prior; }
parameters { vector<lower=0,upper=1>[max_changepoints] location_fraction; }
transformed parameters {
 vector[max_changepoints+1] log_weights;
 for (k in 0:max_changepoints) {
   vector[k+2] edges; int previous=0; real value=0;
   edges[1]=0; edges[k+2]=1;
   if(k>0) edges[2:k+1]=sort_asc(head(location_fraction,k));
   for (j in 1:k+1) {
     int cumulative=0;
     for (i in 1:n) if(events[i]<last_day*edges[j+1]) cumulative+=1;
     if(j==k+1) cumulative=n;
     value+=segment_weight(edges[j+1]-edges[j],cumulative-previous,last_day,rate_prior);
     previous=cumulative;
   }
   log_weights[k+1]=value+poisson_lpmf(k|count_mean)+lgamma(2.*k+2.)-lgamma(k+1.);
 }
}
model { target+=log_sum_exp(log_weights); }
generated quantities {
 int<lower=0,upper=max_changepoints> count=categorical_logit_rng(log_weights)-1;
 vector[max_changepoints] changepoints=rep_vector(0,max_changepoints);
 vector[max_changepoints+1] intensities=rep_vector(0,max_changepoints+1);
 // Only first count changepoints and first count+1 intensities are active.
 {
   vector[count+2] edges; int previous=0;
   edges[1]=0;edges[count+2]=last_day;
   if(count>0) { changepoints[1:count]=last_day*sort_asc(head(location_fraction,count)); edges[2:count+1]=head(changepoints,count); }
   for(j in 1:count+1) {
     int cumulative=0;
     for(i in 1:n) if(events[i]<edges[j+1]) cumulative+=1;
     if(j==count+1) cumulative=n;
     intensities[j]=gamma_rng(1+cumulative-previous,rate_prior+edges[j+1]-edges[j]);
     previous=cumulative;
   }
 }
}
