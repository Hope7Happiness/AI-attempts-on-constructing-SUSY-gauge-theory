"""Replay the project's lattice calculations in isolated Python processes."""

from pathlib import Path
import subprocess
import sys


if __name__ == "__main__":
    project = Path(__file__).resolve().parent
    calculations = (
        "n1/measure_transport.py",
        "n1/ward_vertices.py",
        "n1/cubic_replay_claude.py",
        "n1/blocked_dirac.py",
        "n1/blocked_gauge.py",
        "n1/blocked_gauge_obstructions.py",
        "n1/mixed_ward_continuum.py",
        "n1/nonlinear_gauge_action.py",
        "n1/nonlinear_gauge_block.py",
        "n1/nonlinear_gauge_tail.py",
        "n1/mixed_ward_bridge.py",
        "n1/mixed_ward.py",
        "n1/local_quartic_completion.py",
        "n1/quartic_soft_factorization.py",
        "n1/quartic_pullback.py",
        "n1/quartic_gluino_matching.py",
        "n1/finite_range_error_bounds.py",
        "n1/finite_range_contact.py",
        "n1/stationary_residual_control.py",
        "n1/nonconstant_band_control.py",
        "n1/stationary_bv_residual.py",
        "n1/quantum_ward_control.py",
        "n1/quartic_ward.py",
        "n1/center_plaquettes.py",
        "n1/joint_bv.py",
        "n1/background_gap.py",
        "n1/joint_one_loop.py",
        "n1/zero_mode_quantum.py",
        "n1/reduced_quantum_error.py",
        "n1/reduced_ward_response.py",
        "n1/holonomy.py",
        "n1/su5_scalar_channels.py",
        "mssm/invariants.py",
        "mssm/higgs_mass.py",
        "n4/ward.py",
        "n4/exact_q_regulator.py",
        "n4/auxiliary_shift.py",
    )
    for calculation in calculations:
        print(f"\n{calculation}", flush=True)
        subprocess.run([sys.executable, "-I", "-B", str(project / calculation)], check=True)
    print(f"\n{len(calculations)} calculations passed.")
