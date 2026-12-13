"""M5: three observed states and nine independent box-uniform parameters.
Order: forcing amplitude, damping, frequency, three initial states, three noise SDs.
SciPy DOP853 solves two states; phase is analytic. This PyTensor Op supplies no
gradients: use a gradient-free inference method. Chaotic trajectories require
checking solver tolerances at the states being investigated.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from pytensor import wrap_py
from scipy.integrate import solve_ivp
from data_pymc import TIMES, OBSERVATIONS, LOWER, UPPER, RTOL, ATOL


def trajectory(theta):
    amplitude, damping, omega = theta[:3]
    initial = theta[3:6]
    def rhs(time, state):
        x, velocity = state
        return [velocity, -damping*(x*x-1)*velocity-x+
                amplitude*np.cos(2*np.pi*initial[2]+omega*time)]
    solution = solve_ivp(rhs, (0., TIMES[-1]), initial[:2], t_eval=TIMES,
                         method="DOP853", rtol=RTOL, atol=ATOL)
    if not solution.success:
        raise RuntimeError("ODE integration failed: " + solution.message)
    return np.column_stack([solution.y.T, initial[2]+omega*TIMES/(2*np.pi)])


@wrap_py(itypes=[pt.dvector], otypes=[pt.dmatrix])
def ode_prediction(theta):
    return trajectory(theta)


def build_model():
    with pm.Model() as model:
        theta = pm.Uniform("theta", LOWER, UPPER, shape=9)
        prediction = ode_prediction(theta)
        pm.Normal("observations", prediction, theta[6:9], observed=OBSERVATIONS)
    return model
