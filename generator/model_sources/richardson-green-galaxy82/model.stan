// Richardson–Green1997, doi:10.1111/1467-9868.00095. Unknown count1..30.
// Count marginalized during inference and recovered conditionally below.
// First count components are active; normalize their raw weights. Unused
// components have normalized conditional priors; no ordering constraint.
data { int<lower=1> n; int<lower=1> max_count; vector[n] y; real<lower=0> span; real midpoint; }
parameters {
 real<lower=0> beta;
 vector[max_count] mean;
 vector<lower=0>[max_count] precision;
 vector<lower=0>[max_count] weight_raw;
}
transformed parameters {
 vector[max_count] count_log_weight;
 for(k in 1:max_count) {
   vector[k] log_weight=log(head(weight_raw,k));
   real total=log_sum_exp(log_weight);
   count_log_weight[k]=-log(max_count);
   for(i in 1:n) {
     vector[k] component;
     for(j in 1:k) component[j]=log_weight[j]-total+normal_lpdf(y[i]|mean[j],inv_sqrt(precision[j]));
     count_log_weight[k]+=log_sum_exp(component);
   }
 }
}
model {
 beta ~ gamma(.2,10/square(span));
 mean ~ normal(midpoint,span);
 precision ~ gamma(2,beta);
 weight_raw ~ exponential(1);
 target+=log_sum_exp(count_log_weight);
}
generated quantities {
 int<lower=1,upper=max_count> count=categorical_logit_rng(count_log_weight);
 simplex[max_count] count_probability=softmax(count_log_weight);
}
