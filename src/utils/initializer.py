from dataclasses import dataclass

@dataclass
class OmegaTargets:
    Omega_r: float
    Omega_m: float
    Omega_D: float
    Omega_L: float

def make_initial_state(integrator, omega: OmegaTargets, D0: float):
    """Construct initial state for integrator."""
    return integrator.State(
        N=-10.0,
        H=1.0,
        rho_m=omega.Omega_m,
        D=D0
    )
