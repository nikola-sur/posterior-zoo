// Two-dimensional probit model, preserving rotation/reflection symmetry.
// Execute data_stan.py; STAN_DATA supplies the exact hash-verified Voteview inputs.
data { int<lower=1> n; int<lower=1> j; int<lower=1> m;
 array[m] int<lower=1,upper=n> person; array[m] int<lower=1,upper=j> bill;
 array[m] int<lower=0,upper=1> vote; }
parameters { matrix[n,2] ideal; matrix[j,2] discrimination; vector[j] difficulty; }
model {
 to_vector(ideal) ~ std_normal(); to_vector(discrimination) ~ normal(0,10);
 difficulty ~ normal(0,10);
 for (i in 1:m) {
   real eta=dot_product(ideal[person[i]],discrimination[bill[i]])-difficulty[bill[i]];
   target += std_normal_lcdf((2*vote[i]-1)*eta);
 }
}
