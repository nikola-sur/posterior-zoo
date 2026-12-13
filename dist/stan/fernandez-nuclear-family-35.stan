data {
  int<lower=0,upper=1> potts_counts;
  int<lower=1> n_strata;
  vector[n_strata] log_count;
  vector[n_strata] log_kernel;
  vector[n_strata] observable;
}
generated quantities {
  real estimate;
  real log_total_weight;
  if (potts_counts) {
    array[2] real log_Z;
    int N=576;
    vector[N+1] log_single;
    for(k in 0:N) log_single[k+1]=1.64*k*(k-1.0)/(N-1)-lgamma(k+1);
    for(pass in 1:2) {
      int cap = pass == 1 ? N : N %/% 2;
      vector[N+1] prev=rep_vector(negative_infinity(),N+1);
      prev[1]=0;
      for(color in 1:4) {
        vector[N+1] next;
        for(total in 0:N) {
          int K=min(total,cap);
          vector[K+1] terms;
          for(k in 0:K) terms[k+1]=prev[total-k+1]+log_single[k+1];
          next[total+1]=log_sum_exp(terms);
        }
        prev=next;
      }
      log_Z[pass]=lgamma(N+1)+prev[N+1];
    }
    log_total_weight=log_Z[1];
    estimate=-expm1(log_Z[2]-log_Z[1]);
  } else {
    estimate=dot_product(softmax(log_count+log_kernel),observable);
    log_total_weight=log_sum_exp(log_count+log_kernel);
  }
}
