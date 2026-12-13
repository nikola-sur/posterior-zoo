"""Full BPTI canonical target, with native OpenMM energies and force gradients.
Only translation is removed: atom 0 is fixed, rotations are retained.
2673 coordinates include three rotations (2670 internal degrees of freedom).
Each process owns its own OpenMM Context; do not share it between threads.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from pytensor.graph.op import Op
import openmm as mm
from openmm import unit
from data_pymc import SYSTEM, CENTER, SCALE, KT

context = mm.Context(SYSTEM, mm.VerletIntegrator(0.001), mm.Platform.getPlatformByName("Reference"))

def evaluate(z, forces=False):
    x = CENTER.copy()
    x[1:] += SCALE*z.reshape((-1,3))
    context.setPositions(x*unit.nanometer)
    state = context.getState(getEnergy=True, getForces=forces)
    if forces:
        force = state.getForces(asNumpy=True).value_in_unit(unit.kilojoule_per_mole/unit.nanometer)
        return -SCALE*force[1:].ravel()/KT
    return np.asarray(state.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole)/KT)

class EnergyGradient(Op):
    itypes, otypes = [pt.dvector], [pt.dvector]
    def perform(self, node, inputs, outputs):
        outputs[0][0] = evaluate(inputs[0], forces=True)

class Energy(Op):
    itypes, otypes = [pt.dvector], [pt.dscalar]
    def perform(self, node, inputs, outputs):
        outputs[0][0] = evaluate(inputs[0])
    def pullback(self, inputs, outputs, output_gradients):
        return [output_gradients[0]*EnergyGradient()(inputs[0])]

with pm.Model() as model:
    z = pm.Flat("z", shape=2673, initval=np.zeros(2673))
    # The linear Cartesian coordinate change has a constant Jacobian.
    pm.Potential("boltzmann", -Energy()(z))
