// Unbounded two-coordinate Boltzmann target at temperature 1, with the negative third y-quadratic coefficient.
// Independently written model. Source: https://zenodo.org/records/3242635
// Constants: Noe et al. archived target, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/
data { vector[4] amplitudes; matrix[4,2] centers; vector[4] a; vector[4] b; vector[4] c; real<lower=0> scale; }
parameters { vector[2] x; }
model {
  for (j in 1:4) {
    real dx = x[1]-centers[j,1]; real dy = x[2]-centers[j,2];
    target += -scale*amplitudes[j]*exp(a[j]*square(dx)+b[j]*dx*dy+c[j]*square(dy));
  }
}
