def create_manifest(omega, params, N_steps, dN, timestamp):
    return {
        "omega": omega,
        "params": params,
        "N_steps": N_steps,
        "dN": dN,
        "timestamp": timestamp
    }
