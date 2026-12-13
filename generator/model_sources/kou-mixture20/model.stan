functions {
  real physical_kernel(vector x, int model_id, vector dat) {
    int D = rows(x);
    vector[20] l;
    for (j in 1:20)
      l[j] = -50*(square(x[1]-dat[2*j-1])+square(x[2]-dat[2*j]));
    return log_sum_exp(l);
  }
}
data {
  int<lower=1> D;
  int<lower=12,upper=12> model_id;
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
