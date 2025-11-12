#Parametersweep

from .run_request import main

def run_sweep(
    alphas=(0.05, 0.1, 0.2),
    mus=(0.02, 0.05),
    N_steps=50,
    dN=0.1,
    output_dir="src/results/runs",
    save_fig=True,
):
    manifests = []
    for a in alphas:
        for m in mus:
            run_name = f"sweep_alpha{a}_mu{m}"
            manifest = main(
                N_steps=N_steps,
                dN=dN,
                alpha=a,
                mu=m,
                output_dir=output_dir,
                run_name=run_name,
                save_fig=save_fig,
            )
            manifests.append(manifest)
    return manifests

if __name__ == "__main__":
    run_sweep()
