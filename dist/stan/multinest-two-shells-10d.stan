functions {
  real physical_kernel(vector x, int model_id, vector dat) {
    int D = rows(x);
    real rest = dot_self(tail(x,D-1));
    real a = sqrt(square(x[1]+3.5)+rest);
    real b = sqrt(square(x[1]-3.5)+rest);
    return log_sum_exp(-50*square(a-2),-50*square(b-2));
  }
}
data {
  int<lower=1> D;
  int<lower=7,upper=7> model_id;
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
