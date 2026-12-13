// EPRV3 primary-prior one-planet posterior, synthetic dataset4.
// u are independent prior CDF coordinates. Full physical state appears below.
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
data {
  int<lower=1> N;
  vector[N] time;
  vector[N] velocity;
  vector<lower=0>[N] error;
}
transformed data {
  matrix[N,N] covariance;
  matrix[N,N] Qt;
  vector[N] eigenvalue;
  for (i in 1:N) for (j in 1:N) {
    real lag=time[i]-time[j];
    covariance[i,j]=3*exp(-0.5*(square(sin(pi()*lag/20)/0.5)+square(lag/50)));
  }
  for (i in 1:N) covariance[i,i]+=square(error[i]);
  Qt=eigenvectors_sym(covariance)';
  eigenvalue=eigenvalues_sym(covariance);
}
parameters { vector<lower=0,upper=1>[7] u; }
transformed parameters {
  real period=1.25*exp(log(8000.0)*u[1]);
  real amplitude=expm1(log(1000.0)*u[2]);
  real eccentricity=0.2*sqrt(-2*log1m(u[3]*(1-exp(-12.5))));
  real omega=2*pi()*u[4];
  real mean_phase=2*pi()*u[5]; // epoch is the first observation
  real jitter=expm1(log(100.0)*u[6]);
  real velocity_offset=2000*u[7]-1000;
}
model {
  vector[N] residual;
  vector[N] variance=eigenvalue+square(jitter);
  // Uniform u implements the specified normalized priors, not flat physical priors.
  u ~ uniform(0,1);
  for (j in 1:N)
    residual[j]=velocity[j]-velocity_offset-amplitude*rv_unit((time[j]-time[1])/period+u[5],eccentricity,omega);
  target += -0.5*(N*log(2*pi())+sum(log(variance))+sum(square(Qt*residual)./variance));
}
