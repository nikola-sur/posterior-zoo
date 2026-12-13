functions {
  real physical_kernel(vector x, int model_id, vector dat) {
    int D = rows(x);
    real k=29.7e6; real m1=16500; real m2=16100;
    real t=k/m1*(exp(x[1])+(1+m1/m2)*exp(x[2]));
    real d=square(k)/(m1*m2)*exp(sum(x));
    real high=(t+sqrt(square(t)-4*d))/2;
    real low=d/high;
    return -128*(square(low/square(2*pi()*3.13)-1)+square(high/square(2*pi()*9.83)-1))
           -0.5*(square((x[1]-dat[1])/dat[2])+square((x[2]-dat[3])/dat[4]));
  }
}
data {
  int<lower=1> D;
  int<lower=18,upper=18> model_id;
  int<lower=0> N;
  vector[N] dat;
  int<lower=0,upper=1> bounded;
  vector[D] lower_box;
  vector[D] upper_box;
}
parameters { vector[D] z; }
model {
  vector[D] x=z;
  if (bounded) {
    x=lower_box+(upper_box-lower_box) .* inv_logit(z);
    target += sum(log(upper_box-lower_box)+log_inv_logit(z)+log1m_inv_logit(z));
  }
  target += physical_kernel(x,model_id,dat);
}
