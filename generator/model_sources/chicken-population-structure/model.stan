// Explicit published-prior sensitivity variant, not unspecified original STRUCTURE defaults.
// data_stan.py fetches the canonical hash-verified genotype table and creates STAN_DATA.
data { int<lower=1> n; int<lower=2> k; int<lower=1> l; int<lower=1> a;
 array[l] int<lower=2> j; int<lower=1> m; array[m] int<lower=1,upper=n> person;
 array[m] int<lower=1,upper=a> allele; vector<lower=1>[m] weight;
 int<lower=1> n_allele_logits; }
parameters { real<lower=0,upper=10> alpha; array[n] simplex[k] ancestry; vector[n_allele_logits] allele_logits; }
transformed parameters {
 matrix[k,a] frequency;
 {
   int cursor=1; int column=1;
   for (locus in 1:l) {
     for (cluster in 1:k) {
       frequency[cluster,column:column+j[locus]-1]=softmax(append_row(segment(allele_logits,cursor,j[locus]-1),0))';
       cursor+=j[locus]-1;
     }
     column+=j[locus];
   }
 }
}
model {
 matrix[n,k] q;
 for (i in 1:n) { ancestry[i] ~ dirichlet(rep_vector(alpha,k)); q[i]=ancestry[i]'; }
 // Dirichlet(1) densities are constant; each ALR transformation adds prod(frequency).
 target+=sum(log(to_vector(frequency)));
 {
   matrix[n,a] probability=q*frequency;
   for(i in 1:m) target+=weight[i]*log(probability[person[i],allele[i]]);
 }
}
