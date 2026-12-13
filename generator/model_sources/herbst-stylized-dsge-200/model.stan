// Stationary Kalman likelihood. Unit-square prior on the two structural parameters.
// Execute data_stan.py to obtain STAN_DATA from hash-verified original observations.
data { int<lower=1> n; vector[n] observations; }
parameters { vector<lower=0,upper=1>[2] theta; }
model {
 real a=square(theta[1]); real d=1-a; real c=d-theta[1]*theta[2];
 real p=1/(1-square(a)); real q=a*c*p/(1-a*d);
 real r=(square(c)*p+2*c*d*q)/(1-square(d)); real m1=0; real m2=0;
 for (i in 1:n) {
   real variance=p+2*q+r; real error=observations[i]-m1-m2;
   real filtered=m1+(p+q)*error/variance; real v=(p*r-square(q))/variance;
   target += -.5*(log(variance)+square(error)/variance);
   m1=a*filtered; m2=d*observations[i]+(c-d)*filtered;
   p=1+square(a)*v; q=a*(c-d)*v; r=square(c-d)*v;
 }
}
