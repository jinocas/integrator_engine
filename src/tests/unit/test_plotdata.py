#Test for plot data and scaling

import os
import pytest
from src.utils import run_request, plotdata

def test_plotdata_produces_figure(tmp_path):
    # Generate a run into tmp dir
    run_dir = tmp_path / "runs"
    manifest = run_request.main(
        N_steps=5,
        dN=0.1,
        output_dir=str(run_dir),
        run_name="unit_plot",
        save_fig=False,
    )
    csv_path = manifest["artifacts"]["csv"]
    fig_path = os.path.join(os.path.dirname(csv_path), "figure.png")

    # Plot and export
    plotdata.plot(csv_path, out_path=fig_path, title="Test plot")

    assert os.path.exists(fig_path), "Figure was not created by plotdata"
