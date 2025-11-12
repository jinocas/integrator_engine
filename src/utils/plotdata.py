import pandas as pd
import matplotlib.pyplot as plt
import os

def plot(csv_path, out_path=None, title="Integrator evolution"):
    df = pd.read_csv(csv_path)

    plt.figure(figsize=(8,6))
    plt.plot(df["step"], df["N"], label="N")
    plt.plot(df["step"], df["H"], label="H")
    plt.plot(df["step"], df["rho_m"], label="rho_m")
    plt.plot(df["step"], df["D"], label="D")

    plt.xlabel("Step")
    plt.ylabel("Value")
    plt.title(title)
    plt.legend()
    plt.grid(True)

    if out_path:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        plt.savefig(out_path, dpi=150, bbox_inches="tight")
        plt.close()
    else:
        plt.show()
