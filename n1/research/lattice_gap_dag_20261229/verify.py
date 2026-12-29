"""Compile the nodes of the lattice gap theorem split into leaves.  Python >= 3.9, Lean 4.19.0.

    python3 n1/research/lattice_gap_dag_20261229/verify.py --map --objects DIR [--jobs 8]

DIR as in `lattice_gap_statement_20261229/verify.py`, which does the work. This script adds the modules in `LatticeDag/`,
the upstream modules listed in `modules.txt`, and the theorems listed in `theorems.txt`.
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("statement", HERE.parent / "lattice_gap_statement_20261229" / "verify.py")
statement = importlib.util.module_from_spec(spec)
spec.loader.exec_module(statement)

if __name__ == "__main__":
    files = {".".join(p.relative_to(HERE).with_suffix("").parts): p for p in (HERE / "LatticeDag").rglob("*.lean")}
    top = {"CommonRing": "CommonRing.", "overlap_stress_translation_20261230": "",
           "overlap_current_conservation_20261230": "", "overlap_spinor_trace_recovery_20261230": ""}  # other upstream modules are XuGap.*
    for x in (HERE / "modules.txt").read_text().split():
        files[top.get(Path(x).parent.name, "XuGap.") + Path(x).stem] = HERE.parent / x
    statement.main(__doc__, (files, ["LatticeDag." + t for t in (HERE / "theorems.txt").read_text().split()]))
