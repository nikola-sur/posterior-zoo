// Drton–Richardson SUR profile-likelihood target, not a marginalized posterior.
// Sources: doi:10.1093/biomet/91.2.383 and doi:10.5281/zenodo.23136961.
// Density with respect to d beta1 d beta2: det(E' E)^(-n/2).
// This fixed input has gram > 0.2 I, which guarantees a finite normalizer.
data {
  int<lower=5> n;
  cov_matrix[4] gram; // Gram matrix of columns [y1,x1,y2,x2].
}
parameters {
  vector[2] beta;
}
model {
  matrix[4,2] coefficients = rep_matrix(0,4,2);
  coefficients[1,1] = 1;
  coefficients[2,1] = -beta[1];
  coefficients[3,2] = 1;
  coefficients[4,2] = -beta[2];
  target += -0.5*n*log_determinant(coefficients' * gram * coefficients);
}
