import json

def create_manifest(omega, params, N_steps, dN, timestamp):
    manifest = {
        "omega": vars(omega),
        "params": vars(params),
        "N_steps": N_steps,
        "dN": dN,
        "timestamp": str(timestamp)
    }
    return manifest

def save_manifest(manifest, path="src/results/runs/manifest.json"):
    with open(path, "w") as f:
        json.dump(manifest, f, indent=2)
