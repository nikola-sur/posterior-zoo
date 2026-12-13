// NSFG synthetic seed1 prefix X0–X2: three poses and one landmark.
// Whitened SE(2) innovations occupy z[1:9]; last two coordinates
// map to landmark=center+scale_lmk*z[10:11], with a flat planar prior.
// Source: doi:10.1109/LRA.2022.3189786.
functions {
 vector compose_pose(vector p, vector q) {
   real c=cos(p[3]); real s=sin(p[3]);
   return [p[1]+c*q[1]-s*q[2],p[2]+s*q[1]+c*q[2],p[3]+q[3]]';
 }
 vector exp_pose(vector h) {
   real w=h[3];
   real a=abs(w)<1e-6 ? 1-square(w)/6 : sin(w)/w;
   real b=abs(w)<1e-6 ? w*(0.5-square(w)/24) : 2*square(sin(0.5*w))/w;
   return [a*h[1]-b*h[2],b*h[1]+a*h[2],w]';
 }
}
data {
 int<lower=1> D; int<lower=1> n_pose; int<lower=1> n_lmk; int<lower=1> n_range;
 array[n_pose] vector[3] motion; array[n_pose] matrix[3,3] chol;
 array[n_range] int<lower=1,upper=n_pose> pose_idx;
 array[n_range] int<lower=1,upper=n_lmk> lmk_idx;
 vector[n_range] range_y; vector[n_range] range_sd; vector[2] center; real scale_lmk;
}
parameters { vector[D] z; }
model {
 array[n_pose] vector[3] pose;
 vector[3] previous=rep_vector(0.,3);
 target+=std_normal_lpdf(head(z,3*n_pose));
 for (j in 1:n_pose) {
   vector[3] h=chol[j]*segment(z,3*j-2,3);
   if(abs(h[3])>=pi()) target+=negative_infinity();
   pose[j]=compose_pose(compose_pose(previous,motion[j]),exp_pose(h));
   previous=pose[j];
 }
 for (i in 1:n_range) {
   vector[2] landmark=center+scale_lmk*segment(z,3*n_pose+2*lmk_idx[i]-1,2);
   real predicted=distance(head(pose[pose_idx[i]],2),landmark);
   target+=normal_lpdf(range_y[i] | predicted,range_sd[i]);
 }
}
