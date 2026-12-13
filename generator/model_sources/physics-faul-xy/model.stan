data {
  int<lower=1> D;
  int<lower=1> V;
  array[V] int<lower=1, upper=V> right;
  array[V] int<lower=1, upper=V> up;
}
transformed data {
  if (D != V) reject("One planar spin per lattice site is required.");
}
parameters {
  vector[D] z;
}
model {
  vector[D] theta = 2 * pi() * Phi(z);
  z ~ std_normal();
  target += (sum(cos(theta - theta[right])) + sum(cos(theta - theta[up]))) / 0.84265;
}
