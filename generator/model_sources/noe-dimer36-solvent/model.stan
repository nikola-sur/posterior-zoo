// Executable NumPy/Monte-Carlo potential from the archived instance, including wall coefficient 200, with no permutation-label energy. Coordinates alternate x,y by particle; coincident particles have zero density.
// Independently written model. Source: https://zenodo.org/records/3242635
// Constants: Noe et al. archived target, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/
data {
  int<lower=1> n_pairs; array[n_pairs,2] int<lower=1,upper=38> pairs;
  real<lower=0> sigma; real dimer_distance; real<lower=0> box_half_width;
}
parameters { matrix[38,2] positions; }
model {
  real d = distance(positions[1],positions[2]);
  real q = 2*(d-dimer_distance);
  target += 0.5*q + 25*square(q) - 10*pow(q,4);
  target += -20*(square(positions[1,1]+positions[2,1])+square(positions[1,2])+square(positions[2,2]));
  for (p in 1:n_pairs) {
    real r2 = squared_distance(positions[pairs[p,1]],positions[pairs[p,2]]);
    target += -pow(square(sigma)/r2,6);
  }
  for (p in 1:38) for (axis in 1:2)
    target += -200*square(fmax(abs(positions[p,axis])-box_half_width,0));
}
