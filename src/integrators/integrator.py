from dataclasses import dataclass

@dataclass
class State:
    N: float
    H: float
    rho_m: float
    D: float

@dataclass
class Params:
    alpha: float
    mu: float

def step(state: State, params: Params, dN: float) -> State:
    """Simple toy evolution step."""
    return State(
        N=state.N + dN,
        H=state.H * (1 - 0.01),
        rho_m=state.rho_m * (1 - 0.25),
        D=state.D
    )

def integrate(init: State, params: Params, N_steps: int, dN: float):
    series = [init]
    current = init
    for _ in range(N_steps):
        current = step(current, params, dN)
        series.append(current)
    return series
