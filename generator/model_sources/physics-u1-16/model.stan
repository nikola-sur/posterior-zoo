data {
  int<lower=1> D;
  int<lower=1> V;
  array[V] int<lower=1, upper=V> right;
  array[V] int<lower=1, upper=V> up;
}
transformed data {
  if (D != 2 * V) reject("Two links per lattice site are required.");
}
parameters {
  vector[D] z;
}
model {
  // Independent Gaussian coordinates push forward to uniform Haar link angles.
  vector[D] angle = 2 * pi() * Phi(z);
  vector[V] h = head(angle, V);
  vector[V] v = tail(angle, V);
  vector[V] plaquette = h + v[right] - h[up] - v;
  z ~ std_normal();
  target += 7 * sum(cos(plaquette));
}
