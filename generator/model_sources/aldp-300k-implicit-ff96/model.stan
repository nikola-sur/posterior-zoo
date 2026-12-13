// AMBER ff96/OBC1, 22-atom L-alanine dipeptide at 300 K.
// Coordinates and the SO(3)/chirality chart Jacobian are included below.
functions {
  vector cross3(vector a, vector b) {
    return [a[2]*b[3]-a[3]*b[2],a[3]*b[1]-a[1]*b[3],a[1]*b[2]-a[2]*b[1]]';
  }
}
data {
  int<lower=1> D;
  vector[66] center;
  array[D] int free_idx;
  array[3] int signed_idx;
  real<lower=0> scale;
  real<lower=0> kT;
  int<lower=1> P;
  array[P] int a, b;
  int<lower=1> Nbond, Nangle, Ntor;
  array[Nbond] int bond_a,bond_b;
  array[Nangle] int angle_a,angle_b,angle_c;
  array[Ntor] int tor_a,tor_b,tor_c,tor_d;
  vector[Nbond] bond_l,bond_k;
  vector[Nangle] angle_l,angle_k;
  vector[Ntor] tor_n,tor_phase,tor_k;
  vector[P] charge_prod,c6,c12;
  vector[22] charge, offset_radius, scaled_radius;
}
transformed data {
  array[22] int ix,iy,iz;
  array[22,21] int other, pair_index;
  array[22] int counts=rep_array(0,22);
  for (i in 1:22) {
    ix[i]=3*i-2; iy[i]=3*i-1; iz[i]=3*i;
  }
  for (p in 1:P) {
    int i=a[p], j=b[p];
    counts[i]+=1; counts[j]+=1;
    other[i,counts[i]]=j; other[j,counts[j]]=i;
    pair_index[i,counts[i]]=p; pair_index[j,counts[j]]=p;
  }
}
parameters {
  vector[D] z;
}
model {
  vector[66] flat=center;
  matrix[22,3] pos;
  vector[P] r2,r,ir6,bb,gbdist;
  vector[22] born;
  real U=0;
  real log_jac=0;
  real gb_k=138.935485*(1-1.0/78.5);
  for (i in 1:D) flat[free_idx[i]]+=scale*z[i];
  for (k in 1:3) {
    int i=signed_idx[k], j=free_idx[i];
    real t=scale*z[i]/abs(center[j]);
    flat[j]=center[j]*exp(t);
    log_jac+=t;
  }
  // Anchoring N to +x and carbonyl C to the xy plane gives SO(3) volume.
  log_jac+=2*log(flat[19])+log(flat[44]);
  pos[,1]=flat[ix]; pos[,2]=flat[iy]; pos[,3]=flat[iz];
  for (j in 1:Nbond) {
    real d=distance(pos[bond_a[j]],pos[bond_b[j]]);
    U+=0.5*bond_k[j]*square(d-bond_l[j]);
  }
  for (j in 1:Nangle) {
    vector[3] v=(pos[angle_a[j]]-pos[angle_b[j]])';
    vector[3] w=(pos[angle_c[j]]-pos[angle_b[j]])';
    real angle=atan2(norm2(cross3(v,w)),dot_product(v,w));
    U+=0.5*angle_k[j]*square(angle-angle_l[j]);
  }
  for (j in 1:Ntor) {
    vector[3] v=(pos[tor_b[j]]-pos[tor_a[j]])';
    vector[3] w=(pos[tor_c[j]]-pos[tor_b[j]])';
    vector[3] u=(pos[tor_d[j]]-pos[tor_c[j]])';
    vector[3] n1=cross3(v,w);
    vector[3] n2=cross3(w,u);
    real phi=atan2(norm2(w)*dot_product(v,n2),dot_product(n1,n2));
    U+=tor_k[j]*(1+cos(tor_n[j]*phi-tor_phase[j]));
  }
  r2=square(pos[a,1]-pos[b,1])+square(pos[a,2]-pos[b,2])+square(pos[a,3]-pos[b,3]);
  r=sqrt(r2);
  ir6=1.0 ./ (r2 .* r2 .* r2);
  U+=138.935457644382*sum(charge_prod ./ r)+dot_product(c12,square(ir6))-dot_product(c6,ir6);
  for (i in 1:22) {
    vector[21] rij=r[pair_index[i]];
    vector[21] sr=scaled_radius[other[i]];
    vector[21] low=fmax(offset_radius[i],abs(rij-sr));
    vector[21] up=fmax(offset_radius[i],rij+sr);
    vector[21] il=1.0 ./ low, iu=1.0 ./ up;
    real integral=0.5*sum(il-iu+0.25*(rij-square(sr) ./ rij) .* (square(iu)-square(il))+0.5*log(low ./ up) ./ rij);
    real psi=integral*offset_radius[i];
    real radius=offset_radius[i]+0.009;
    real rel;
    born[i]=1.0/(1.0/offset_radius[i]-tanh(0.8*psi+2.909125*psi^3)/radius);
    rel=radius/born[i];
    U+=-0.5*gb_k*square(charge[i])/born[i] + 28.3919551*square(radius+0.14)*rel^6;
  }
  bb=born[a] .* born[b];
  gbdist=sqrt(r2+bb .* exp(-r2 ./ (4*bb)));
  U+=-gb_k*sum((charge[a] .* charge[b]) ./ gbdist);
  target += -U/kT+log_jac;
}
