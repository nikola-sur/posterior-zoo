// Exact archived-code2m3v hierarchical VAR target, with named whitened coordinates.
// Within each mean regime,48 coefficient noises and a Bartlett factor generate
// matrix-normal / inverse-Wishart regression parameters through the dummy design.
// Log coordinates include their Jacobians explicitly. No label ordering is imposed.
// Qm/Qv are mean/variance transition matrices; six hidden regimes are summed exactly.
// data_stan.py fetches only hash-verified numeric data and defines STAN_DATA.
data {int<lower=1> T; matrix[T,3] Y; matrix[T,16] X;}
parameters {
 array[2] vector[48] coefficient_noise;
 array[2] vector[3] bartlett_offdiagonal;
 array[2] vector[3] log_bartlett_diagonal;
 array[2] vector[4] log_dummy_weights;
 array[2] vector[3] standardized_prior_means;
 array[2] vector[3] log_prior_scales;
 array[2] vector[3] log_precision_multipliers;
 vector[2] mean_transition_logits;
 array[3] vector[2] variance_transition_logits;
}
model {
 matrix[2,2] Qm; matrix[3,3] Qv; matrix[6,6] Q;
 matrix[6,T] log_omega;
 matrix[3,3] xi;
 vector[3] sbar0=[.00658,.009526,.007794]';
 xi[1,]=rep_row_vector(1,3);
 for (v in 2:3) {
   vector[3] logxi=log_precision_multipliers[v-1];
   xi[v,]=exp(logxi)';
   target+=sum(logxi-exp(logxi));
 }
 for (m in 1:2) {
   vector[2] alpha=rep_vector(1,2);
   real a=mean_transition_logits[m];
   Qm[m,1]=inv_logit(a); Qm[m,2]=inv_logit(-a);
   alpha[m]=5.667;
   target+=alpha[1]*log_inv_logit(a)+alpha[2]*log1m_inv_logit(a);
 }
 for (v in 1:3) {
   vector[3] a=append_row(variance_transition_logits[v],0);
   vector[3] log_q=log_softmax(a);
   vector[3] alpha=rep_vector(1,3); alpha[v]=5.667;
   Qv[v,]=exp(log_q)';target+=dot_product(alpha,log_q);
 }
 for (m in 1:2) for (mp in 1:2)
   Q[(m-1)*3+1:m*3,(mp-1)*3+1:mp*3]=Qm[m,mp]*Qv;
 for (m in 1:2) {
   vector[4] log_lam=log_dummy_weights[m];
   vector[4] lam=exp(log_lam);
   vector[3] ybar=.1*standardized_prior_means[m];
   vector[3] ls=log_prior_scales[m];
   vector[3] sbar=sbar0.*exp(ls);
   matrix[23,16] dx=rep_matrix(0,23,16);
   matrix[23,3] dy=rep_matrix(0,23,3);
   matrix[3,3] B=rep_matrix(0,3,3);
   matrix[16,16] precision_L; matrix[16,3] M;
   matrix[3,3] scale_L; matrix[3,3] root; matrix[3,3] cov_L;
   matrix[16,3] Phi;
   matrix[T,3] resid;
   target+=std_normal_lpdf(coefficient_noise[m])+std_normal_lpdf(bartlett_offdiagonal[m])+std_normal_lpdf(standardized_prior_means[m]);
   target+=sum(2.61*log_lam-lam/.61);
   target+=sum(-3*ls - 1.5*exp(-2*ls));
   B[2,1]=bartlett_offdiagonal[m,1];B[3,1]=bartlett_offdiagonal[m,2];B[3,2]=bartlett_offdiagonal[m,3];
   for (j in 1:3) {
     real ld=log_bartlett_diagonal[m,j]; real df=8-j;
     B[j,j]=exp(ld);
     target+=df*ld-.5*square(B[j,j]);
     dy[j,j]=lam[1]*sbar[j];
     dy[15+j,j]=sbar[j];
     dy[19,j]=lam[3]*ybar[j];
     dy[19+j,j]=lam[2]*ybar[j];
     for (l in 1:5) {
       int k=(l-1)*3+j;
       dx[k,k]=lam[1]*sbar[j]*pow(l,1.2);
       dx[19,k]=lam[3]*ybar[j];
       dx[19+j,k]=lam[2]*ybar[j];
     }
   }
   dx[19,16]=lam[3]; dx[23,16]=lam[1]/lam[4];
   precision_L=cholesky_decompose(crossprod(dx));
   M=mdivide_left_tri_low(precision_L,dx'*dy);
   M=mdivide_right_tri_low(M',precision_L)';
   scale_L=cholesky_decompose(crossprod(dy-dx*M));
   root=mdivide_left_tri_low(B,scale_L')';
   cov_L=cholesky_decompose(tcrossprod(root));
   Phi=M+mdivide_right_tri_low(to_matrix(coefficient_noise[m],16,3)',precision_L)'*cov_L';
   resid=mdivide_left_tri_low(cov_L,(Y-X*Phi)')';
   for (v in 1:3) {
     vector[T] energy=square(resid)*square(xi[v,])';
     log_omega[(m-1)*3+v,]=(sum(log(xi[v,]))-sum(log(diagonal(cov_L)))-.5*energy)';
   }
 }
 target+=hmm_marginal(log_omega,Q,Q'*rep_vector(1./6,6));
}
