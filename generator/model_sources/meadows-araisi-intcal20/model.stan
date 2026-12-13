// Continuous-year catalogue reconstruction, uniform AD 1..1950.
data { int D; int M; vector[M] gap; vector[M] r_mean; vector[M] r_sd;
            int N; vector[N] cal_mu; vector[N] cal_sd; }
parameters { vector[D] z; }
model {
 real year = 1+1949*inv_logit(z[1]);
 target+=log_inv_logit(z[1])+log1m_inv_logit(z[1]);
 for (j in 1:M) {
   real age=1950-year+gap[j];
   int lo=0; int hi=N-2;
   while (lo<hi) {
     int mid=(lo+hi+1) %/% 2;
     if (mid<=age) lo=mid; else hi=mid-1;
   }
   {
      real weight=age-lo;
      real mu=cal_mu[lo+1]+weight*(cal_mu[lo+2]-cal_mu[lo+1]);
      real sd=cal_sd[lo+1]+weight*(cal_sd[lo+2]-cal_sd[lo+1]);
      target+=normal_lpdf(r_mean[j]|mu,hypot(sd,r_sd[j]));
   }
 }
}
