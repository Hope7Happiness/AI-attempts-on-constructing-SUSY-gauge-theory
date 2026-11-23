"""Replay the project's exact lattice calculations in isolated Python processes."""

from pathlib import Path
import subprocess
import sys


if __name__ == "__main__":
    project = Path(__file__).resolve().parent
    calculations = (
        "n1/measure_transport.py",
        "n1/ward_vertices.py",
        "n1/blocked_dirac.py",
        "n1/blocked_gauge.py",
        "n1/blocked_gauge_obstructions.py",
        "n1/mixed_ward_continuum.py",
        "n1/holonomy.py",
        "n1/su5_scalar_channels.py",
        "mssm/invariants.py",
        "mssm/higgs_mass.py",
        "n4/ward.py",
    )
    for calculation in calculations:
        print(f"\n{calculation}", flush=True)
        subprocess.run([sys.executable, "-I", "-B", str(project / calculation)], check=True)
    print(f"\n{len(calculations)} calculations passed.")
