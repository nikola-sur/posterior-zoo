data { int<lower=1> D; }
parameters { vector[D] z; }
model {
  real u = z[1];
  real v = z[2];
  if (abs(v)>=3 || abs(u)>=3 + 0.2*square(v)) {
    target += -0.5*dot_self(z);
  } else {
    target += negative_infinity();
  }
}
