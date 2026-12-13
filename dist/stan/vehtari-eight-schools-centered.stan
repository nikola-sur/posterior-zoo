functions {
  real physical_kernel(vector x, int model_id, vector dat) {
    int D = rows(x);
    real tau = exp(x[2]);
    vector[8] theta = tail(x,8);
    real lp = -0.5*square(x[1]/5) - log1p(square(tau/5)) + x[2];
    if (model_id == 5)
      lp += -8*x[2] - 0.5*dot_self((theta-x[1])/tau);
    else {
      lp += -0.5*dot_self(theta);
      theta = x[1] + tau * theta;
    }
    return lp - 0.5*dot_self((head(dat,8)-theta) ./ tail(dat,8));
  }
}
data {
  int<lower=1> D;
  int<lower=5,upper=5> model_id;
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
