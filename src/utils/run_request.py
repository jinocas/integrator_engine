import datetime
import csv
import os
import json
from .initializer import OmegaTargets, make_initial_state
from ..integrators import integrator
from . import loggermin as logger

def ensure_dirs(path):
    os.makedirs(path, exist_ok=True)

def save_manifest(manifest, path):
    with open(path, "w") as f:
        json.dump(manifest, f, indent=2)

def main(
    N_steps=5,
    dN=0.1,
    alpha=0.1,
    mu=0.05,
    omega=None,
    output_dir="src/results/runs",
    run_name=None,
    output_csv=None,
    save_fig=False,
):
    # Defaults
    if omega is None:
        omega = OmegaTargets(Omega_r=1e-4, Omega_m=0.2999, Omega_D=0.0, Omega_L=0.7)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    run_id = run_name or f"run_{timestamp}"
    run_dir = os.path.join(output_dir, run_id)
    ensure_dirs(run_dir)

    # Paths
    csv_path = output_csv or os.path.join(run_dir, "log.csv")
    manifest_path = os.path.join(run_dir, "manifest.json")
    fig_path = os.path.join(run_dir, "figure.png") if save_fig else None

    # Params and state
    params = integrator.Params(alpha=alpha, mu=mu)
    init = make_initial_state(integrator, omega, D0=1e-4)

    # Integrate
    series = integrator.integrate(init, params, N_steps=N_steps, dN=dN)

    # Manifest
    manifest = {
        "run_id": run_id,
        "timestamp": timestamp,
        "N_steps": N_steps,
        "dN": dN,
        "params": {"alpha": alpha, "mu": mu},
        "omega": {
            "Omega_r": omega.Omega_r,
            "Omega_m": omega.Omega_m,
            "Omega_D": omega.Omega_D,
            "Omega_L": omega.Omega_L,
        },
        "artifacts": {
            "csv": csv_path,
            "figure": fig_path,
            "run_dir": run_dir,
        },
    }
    save_manifest(manifest, manifest_path)

    # Console logs
    for i, state in enumerate(series):
        logger.log_state(i, state, {"timestamp": timestamp})

    # CSV
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["step", "N", "H", "rho_m", "D"])
        for step, state in enumerate(series):
            writer.writerow([step, state.N, state.H, state.rho_m, state.D])

    # Optional figure export via plotdata (keeps concerns separate)
    if save_fig:
        try:
            from . import plotdata
            plotdata.plot(csv_path, out_path=fig_path, title=f"{run_id} evolution")
        except Exception as e:
            print(f"[WARN] Figure export failed: {e}")

    return manifest
