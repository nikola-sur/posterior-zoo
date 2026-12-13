// Four unknown sensors and two fixed anchors. All fourteen observed/non-observed edges contribute.
// Independently written model. Source: https://doi.org/10.6084/m9.figshare.5727080.v2
// Observations: Tak, Meng and van Dyk, Figshare RAM supplement, CC BY 4.0.
data {
  int<lower=1> n_edges; array[n_edges] int<lower=1,upper=6> first, second;
  vector[n_edges] measured; matrix[2,2] anchors;
  real<lower=0> prior_sd; real<lower=0> detection_scale; real<lower=0> distance_sd;
}
parameters { matrix[4,2] coordinates; }
model {
  matrix[6,2] positions = append_row(coordinates,anchors);
  to_vector(coordinates) ~ normal(0,prior_sd);
  for (e in 1:n_edges) {
    real r2 = dot_self(positions[first[e]]-positions[second[e]]);
    real log_detect = -r2/(2*square(detection_scale));
    if (measured[e] > 0)
      target += log_detect + normal_lpdf(measured[e] | sqrt(r2),distance_sd);
    else target += log1m_exp(log_detect);
  }
}
