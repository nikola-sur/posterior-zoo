// Sample rotated coordinates z = (U, V), not original inputs (x1, x2).
// U = (x1 + x2)/sqrt(2); V = (x1 - x2)/sqrt(2).
// Inverse: x1 = (U + V)/sqrt(2); x2 = (U - V)/sqrt(2).
// The rotation preserves squared norm and has absolute determinant 1.
data { int<lower=2,upper=2> D; }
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
