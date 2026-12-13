functions {
  real physical_kernel(vector x, int model_id, vector dat) {
    int D = rows(x);
    return log_sum_exp(-20*log(0.1)-50*dot_self(x),
                       log(100)-20*log(0.01)-5000*dot_self(x-0.031));
  }
}
data {
  int<lower=1> D;
  int<lower=10,upper=10> model_id;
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
