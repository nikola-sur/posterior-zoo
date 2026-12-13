"""22-atom L-alanine dipeptide, AMBER ff96/OBC1 at 300 K.
60-dimensional chart removes translation/rotation and fixes native chirality.
The coordinate Jacobian is essential. Energies: kJ/mol, lengths: nm.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import DATA as d


def cross(a, b):
    return pt.stack([a[:,1]*b[:,2]-a[:,2]*b[:,1],
                     a[:,2]*b[:,0]-a[:,0]*b[:,2],
                     a[:,0]*b[:,1]-a[:,1]*b[:,0]], axis=1)


def length(a):
    return pt.sqrt(pt.sum(a*a, axis=1))


def indices(name):
    return np.asarray(d[name], dtype=int)-1


with pm.Model() as model:
    z = pm.Flat("z", shape=60, initval=np.zeros(60))
    center = np.asarray(d["center"])
    free, signed = indices("free_idx"), indices("signed_idx")
    flat = pt.set_subtensor(pt.as_tensor_variable(center)[free], center[free]+d["scale"]*z)
    t = d["scale"]*z[signed]/np.abs(center[free[signed]])
    flat = pt.set_subtensor(flat[free[signed]], center[free[signed]]*pt.exp(t))
    log_jacobian = pt.sum(t)+2*pt.log(flat[18])+pt.log(flat[43])
    pos = flat.reshape((22,3))
    bond = length(pos[indices("bond_a")]-pos[indices("bond_b")])
    energy = pt.sum(0.5*np.asarray(d["bond_k"])*(bond-d["bond_l"])**2)
    v = pos[indices("angle_a")]-pos[indices("angle_b")]
    w = pos[indices("angle_c")]-pos[indices("angle_b")]
    angle = pt.arctan2(length(cross(v,w)), pt.sum(v*w,axis=1))
    energy += pt.sum(0.5*np.asarray(d["angle_k"])*(angle-d["angle_l"])**2)
    v = pos[indices("tor_b")]-pos[indices("tor_a")]
    w = pos[indices("tor_c")]-pos[indices("tor_b")]
    u = pos[indices("tor_d")]-pos[indices("tor_c")]
    n1,n2 = cross(v,w),cross(w,u)
    phi = pt.arctan2(length(w)*pt.sum(v*n2,axis=1),pt.sum(n1*n2,axis=1))
    energy += pt.sum(np.asarray(d["tor_k"])*(1+pt.cos(np.asarray(d["tor_n"])*phi-d["tor_phase"])))
    a,b = indices("a"),indices("b")
    distance = length(pos[a]-pos[b]); r2=distance**2; ir6=distance**-6
    energy += 138.935457644382*pt.sum(np.asarray(d["charge_prod"])/distance)
    energy += pt.sum(np.asarray(d["c12"])*ir6**2-np.asarray(d["c6"])*ir6)
    born=[]; offset=np.asarray(d["offset_radius"]);scaled=np.asarray(d["scaled_radius"])
    charge=np.asarray(d["charge"]); gb_k=138.935485*(1-1/78.5)
    for i in range(22):
        pairs=np.flatnonzero((a==i)|(b==i)); other=np.where(a[pairs]==i,b[pairs],a[pairs])
        rij=distance[pairs];sr=scaled[other]
        low=pt.maximum(offset[i],pt.abs(rij-sr));up=pt.maximum(offset[i],rij+sr)
        il,iu=1/low,1/up
        integral=0.5*pt.sum(il-iu+0.25*(rij-sr**2/rij)*(iu**2-il**2)+0.5*pt.log(low/up)/rij)
        psi=integral*offset[i];radius=offset[i]+0.009
        born_i=1/(1/offset[i]-pt.tanh(0.8*psi+2.909125*psi**3)/radius)
        born.append(born_i)
        energy += -0.5*gb_k*charge[i]**2/born_i + 28.3919551*(radius+0.14)**2*(radius/born_i)**6
    born=pt.stack(born);bb=born[a]*born[b]
    energy += -gb_k*pt.sum(charge[a]*charge[b]/pt.sqrt(r2+bb*pt.exp(-r2/(4*bb))))
    pm.Potential("boltzmann", -energy/d["kT"]+log_jacobian)
