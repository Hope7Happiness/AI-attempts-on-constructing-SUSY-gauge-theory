"""Rebuild the pinned one-loop source and check the shell corollaries in private scratch."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

PIN = "b379615f559643d30b49fb2e05e1efb83d755fc8"
DIRECTORY = Path("YM/Next/STATIONARY/OneLoop")
UNITS = ("Lattice", "WilsonVertices", "Leading", "Weights", "Propagators", "Bubbles", "MomentumIntegral")
TARGETS = {"pure_shell", "shell_error", "double_shell_error", "pure_records",
           "combined_integrand", "combined_shell_at_one", "sphere_error", "record_shell_integrable",
           "record_shell_difference", "pure_record_integrals", "hessian_sample",
           "grid_windings", "axial_mode", "hessian_alias", "pole_test_alias",
           "common_hessian_supplier", "pole_opposite_sample", "alpha_stock_derivative"}
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run(command, cwd, env=None):
    result = subprocess.run(command, cwd=cwd, env=env, text=True, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(result.stdout)
    return result.stdout.strip()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dependency_overlay(build, scratch):
    # Lean selects a search root by the first module component. Make the rest
    # of that namespace visible when replacing one object in a private root.
    current = build
    destination = scratch
    destination.mkdir()
    for component in DIRECTORY.parts:
        for item in current.iterdir():
            if item.name != component:
                (destination/item.name).symlink_to(item)
        current = current/component
        destination = destination/component
        destination.mkdir()
    for item in current.iterdir():
        if item.name.split(".")[0] not in UNITS:
            (destination/item.name).symlink_to(item)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path, help="committee submissions/openai-20261028")
    parser.add_argument("bin", type=Path, help="pinned toolchain bin directory")
    args = parser.parse_args()
    package = args.package.resolve()
    source = package/"submission"
    packet = Path(__file__).resolve().parent
    binary = args.bin.resolve()
    env = dict(os.environ, PATH=str(binary)+os.pathsep+os.environ["PATH"], LEAN_NUM_THREADS="1")
    if run(["git", "rev-parse", "HEAD"], package) != PIN:
        raise ValueError("October checkout differs from the committee pin")
    version = run([binary/"lean", "--version"], source)
    if "version 4.32.0," not in version:
        raise ValueError(version)
    with tempfile.TemporaryDirectory(prefix="october-shell-") as tmp:
        tmp = Path(tmp)
        run([sys.executable, package/"scripts/verify.py", "integrity", "--run-dir", tmp/"integrity"], package)
        integrity = json.loads((tmp/"integrity/result.json").read_text())
        if integrity["status"] != "passed":
            raise ValueError(integrity["status"])
        dependencies = []
        for entry in json.loads((source/"lake-manifest.json").read_text())["packages"]:
            dep = source/".lake/packages"/entry["name"]
            if (run(["git", "rev-parse", "HEAD"], dep) != entry["rev"]
                    or run(["git", "status", "--porcelain", "--untracked-files=no"], dep)):
                raise ValueError(f"Dependency differs from pin: {entry['name']}")
            dependencies.append(entry["name"])
        base = run([binary/"lake", "env", "printenv", "LEAN_PATH"], source, env)
        objects = tmp/"objects"
        dependency_overlay(source/".lake/build/lib/lean", objects)
        env["LEAN_PATH"] = str(objects)+os.pathsep+base
        rebuilt = []
        for stem in UNITS:
            unit = DIRECTORY/(stem+".lean")
            print(f"Rebuilding {unit}", file=sys.stderr, flush=True)
            log = run([binary/"lean", "-j1", "--root="+str(source), "-o",
                       objects/unit.with_suffix(".olean"), source/unit], source, env)
            rebuilt.append({"unit": str(unit), "source_sha256": digest(source/unit),
                            "warnings": [line.split("warning: ", 1)[1] for line in log.splitlines()
                                         if "warning: " in line]})
        project_units = ("OctoberShell", "OctoberPhysicalShell", "OctoberHessianGrid")
        review = ""
        for stem in project_units:
            review += run([binary/"lean", "-j1", "--root="+str(packet), "-o",
                           objects/(stem+".olean"), packet/(stem+".lean")], source, env)+"\n"
        matches = re.findall(r"'YM\.OctoberShell\.(\w+)' depends on axioms: \[([^\]]*)\]", review)
        if {name for name, _ in matches} != TARGETS or len(matches) != len(TARGETS):
            raise ValueError(review)
        if any(set(axioms.split(", ")) != AXIOMS for _, axioms in matches):
            raise ValueError(review)
        trace = run([sys.executable, "-I", "-B", packet/"check_wilson_trace.py"], packet)
        grid = run([sys.executable, "-I", "-B", packet/"check_hessian_grid.py"], packet)
        return {"committee_commit": PIN, "toolchain": version, "dependency_pins_checked": dependencies,
                "official_integrity": integrity["integrity_before"],
                "upstream_modules": rebuilt,
                "project_sources": {stem: digest(packet/(stem+".lean")) for stem in project_units},
                "axioms": {name: axioms.split(", ") for name, axioms in matches},
                "wilson_spin_check": trace, "finite_hessian_grid_check": grid,
                "scope": "Seven unchanged October one-loop modules and three project modules freshly compiled; other imports cached."}


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
