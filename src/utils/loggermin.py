def log_state(step, state, run_meta):
    print(f"[Run {run_meta['timestamp']}] Step {step}: "
          f"N={state.N:.2f}, H={state.H:.3f}, rho_m={state.rho_m:.3f}, D={state.D:.3f}")
