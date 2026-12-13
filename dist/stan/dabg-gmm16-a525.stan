functions {
  real physical_kernel(vector x, int model_id, vector dat) {
    int D = rows(x);
    vector[16] variance=linspaced_vector(16,0.01,0.20);
    return log_sum_exp(log(2)-0.5*sum(square(x+5.25) ./ variance),
                       -0.5*sum(square(x-5.25) ./ reverse(variance)));
  }
}
data {
  int<lower=1> D;
  int<lower=15,upper=15> model_id;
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
