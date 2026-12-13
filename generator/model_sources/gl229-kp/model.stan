// Gl229 kernel-phase-only target; see physical transformations below.
// z1:7 logistic prior coordinates; z8:9 normal mass/parallax residuals;
// z10:14 logistic jitter coordinates. Three irrelevant RV priors integrated out.
functions {
  // Solve Kepler's elliptic equation with Mikkola's cubic seed, then Newton refinement.
  // The integer phase wrap leaves the smooth sine and cosine invariant.
  real kepler_E(real phase, real e) {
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
    return E;
  }
 }
data {
 int<lower=1> D; int<lower=1> H; int<lower=1> W; vector[H] dt;
 array[H] int<lower=1,upper=5> epoch_group;
 array[H] matrix[6,W] u; array[H] matrix[6,W] v;
 array[H] matrix[3,W] kp_obs;array[H] matrix[3,W] kp_err2;
 matrix[3,6] B; vector[51] fiber;
}
parameters {vector[D] z;}
model {
  // Uniform e, P (Julian days), cos i, omega, node, contrast, tau;
  // positive truncated mass and parallax normals; independent uniform jitters.
  vector[7] un=inv_logit(z[1:7]);
  real e=.999*un[1]; real period=5+15*un[2]; real cosi=2*un[3]-1;
  real omega=2*pi()*un[4];real node=2*pi()*un[5];real ratio=un[6];
  real mass=.0009543*(71.4+.5*z[8]); real parallax=173.574+.017*z[9];
  vector[5] jitter=180*inv_logit(z[10:14]);
  real year_conversion=365.2568983840419/365.25;
  real actual_period=period*square(year_conversion);
  real co=cos(omega);real so=sin(omega);real cn=cos(node);real sn=sin(node);
  target+=sum(log_inv_logit(z[1:7])+log1m_inv_logit(z[1:7]))+std_normal_lpdf(z[8:9])
        +sum(log_inv_logit(z[10:14])+log1m_inv_logit(z[10:14]));
  if (mass<=.001 || parallax<=.0001) target+=negative_infinity();
  else {
    real a=pow(mass*square(period*year_conversion/365.25),1.0/3)*parallax;
    for (h in 1:H) {
      real E=kepler_E((dt[h]-un[7]*period)/actual_period,e);
      real X=cos(E)-e; real Y=sqrt(1-square(e))*sin(E);
      real xw=co*X-so*Y;real yw=so*X+co*Y;
      real ra=a*(sn*xw+cn*cosi*yw);
      real dec=a*(cn*xw-sn*cosi*yw);
      real sep=ratio*hypot(ra,dec)/(1+ratio);
      real coupling=0;
      if (sep<=100) {
        int left=1; int right=51;
        while (right-left>1) {
          int mid=(left+right)%/%2;
          if (2*(mid-1)<=sep) left=mid; else right=mid;
        }
        coupling=fiber[left]+(sep/2-left+1)*(fiber[right]-fiber[left]);
      }
      {
        real c=ratio*coupling;
        matrix[6,W] phase=(-2*pi()*pi()/(180*3600*1000.0))*(u[h]*ra+v[h]*dec);
        matrix[6,W] visphase=(180/pi())*atan2(c*sin(phase),1+c*cos(phase));
        matrix[3,W] variance=kp_err2[h]+square(jitter[epoch_group[h]]);
        matrix[3,W] residual=kp_obs[h]-B*visphase;
        target+=-0.5*(sum(log(variance))+sum(square(residual)./variance));
      }
    }
  }
}