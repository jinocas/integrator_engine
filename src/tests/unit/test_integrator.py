import os
import pandas as pd
import numpy as np
import pytest

from src.utils import run_request

def test_run_request_creates_csv():
    """
    Verify that run_request.main() produces a CSV file with expected structure and behavior.
    """

    # Run the orchestrator
    run_request.main()

    # Path where run_request writes
    csv_path = "src/results/runs/log.csv"

    # Check file exists
    assert os.path.exists(csv_path), "CSV log file was not created"

    # Load CSV
    df = pd.read_csv(csv_path)

    # Check columns
    expected_cols = ["step", "N", "H", "rho_m", "D"]
    assert list(df.columns) == expected_cols, "CSV columns mismatch"

    # Check monotonic behavior: rho_m should decrease, H should stay positive
    assert np.all(df["rho_m"].diff().dropna() <= 0), "rho_m is not monotonically decreasing"
    assert np.all(df["H"] > 0), "H became non-positive"

    # Check number of rows matches N_steps+1 (5 steps + initial state)
    assert len(df) == 6, f"Unexpected number of steps in CSV: {len(df)}"
