// Five-topic LDA with marginalized per-token topic indicators.
data {
  int<lower=1> N;
  int<lower=1> M;
  int<lower=1> V;
  int<lower=1> K;
  array[N] int<lower=1,upper=V> word;
  array[N] int<lower=1,upper=M> doc;
}
parameters {
  array[M] simplex[K] document_topic;
  array[K] simplex[V] topic_word;
}
model {
  for(m in 1:M) document_topic[m] ~ dirichlet(rep_vector(0.1,K));
  for(k in 1:K) topic_word[k] ~ dirichlet(rep_vector(0.1,V));
  for(i in 1:N) {
    vector[K] terms;
    for(k in 1:K) terms[k] = log(document_topic[doc[i],k])+log(topic_word[k,word[i]]);
    target += log_sum_exp(terms);
  }
}
