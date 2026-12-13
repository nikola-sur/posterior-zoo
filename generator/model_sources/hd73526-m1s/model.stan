// Gregory2005 M1s, Table2. Explicit systemic velocity restores the full7D state.
// Its original improper flat prior is retained; the posterior is proper.
functions {
  // Solve Kepler's elliptic equation with Mikkola's cubic seed, then Newton refinement.
  // The integer phase wrap leaves the smooth sine and cosine invariant.
  real rv_unit(real phase, real e, real omega) {
    real m = 2*pi()*(phase - floor(phase + 0.5));
    real a = (1-e)/(4*e+0.5);
    real b = 0.5*abs(m)/(4*e+0.5);
    real w = pow(b+sqrt(b*b+a*a*a), 1.0/3.0);
    real s = w-a/w;
    real E;
    if (m<0) s=-s;
    s -= 0.078*pow(s,5)/(1+e);
    E=m+e*(3*s-4*pow(s,3));
    for (n in 1:3) E -= (E-e*sin(E)-m)/(1-e*cos(E));
    return (cos(omega)*(1-square(e))*cos(E) - sin(omega)*sqrt(1-square(e))*sin(E))/(1-e*cos(E));
  }
}
data { int<lower=1> N; vector[N] dt; vector[N] y; vector<lower=0>[N] error; }
parameters { vector<lower=0,upper=1>[6] u; real velocity_offset; }
transformed parameters {
 real period=.5*exp(log(3732.0/.5)*u[1]);
 real amplitude=expm1(log(401.0)*u[2]);
 real eccentricity=u[3];
 real phase=2*pi()*u[4];
 real omega=2*pi()*u[5];
 real jitter=expm1(log(101.0)*u[6]);
}
model {
 u ~ uniform(0,1);
 for(j in 1:N)
   y[j] ~ normal(velocity_offset+amplitude*rv_unit(dt[j]/period+u[4],eccentricity,omega),sqrt(square(error[j])+square(jitter)));
}
