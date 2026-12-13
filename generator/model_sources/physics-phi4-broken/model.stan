data {
  int<lower=1> D;
  int<lower=1> V;
  array[V] int<lower=1, upper=V> right;
  array[V] int<lower=1, upper=V> up;
}
transformed data {
  if (D != V) reject("One real field value per lattice site is required.");
}
parameters {
  vector[D] z;
}
model {
  // Hopping convention of Nicoli et al. (2023), counting each positive bond once.
  vector[D] z2 = square(z);
  target += dot_product(z, z[right]) + dot_product(z, z[up])
            - 0.956 * dot_self(z) - 0.022 * dot_self(z2);
}
