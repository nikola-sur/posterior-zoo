functions {
  real physical_kernel(vector x, int model_id, vector dat) {
    int D = rows(x);
    return -0.5*square(x[1]/3) - 4.5*x[1] - 0.5*exp(-x[1])*dot_self(tail(x,9));
  }
}
data {
  int<lower=1> D;
  int<lower=3,upper=3> model_id;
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
