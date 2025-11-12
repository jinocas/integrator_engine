#Test scaling

import os
import pandas as pd
from src.utils import run_request

def test_rho_m_monotonic_and_H_positive_long_run(tmp_path):
    # Longer run to catch drift
    run_dir = tmp_path / "runs"
    manifest = run_request.main(
        N_steps=100,
        dN=0.05,
        output_dir=str(run_dir),
        run_name="regression_long",
        save_fig=False,
    )
    csv_path = manifest["artifacts"]["csv"]

    df = pd.read_csv(csv_path)
    rho_m = df["rho_m"]
    H = df["H"]

    # Monotonic decrease (non-increasing)
    diffs = rho_m.diff().dropna()
    assert (diffs <= 0).all(), "rho_m should be non-increasing over steps"

    # Positivity of H
    assert (H > 0).all(), "H must remain positive"
