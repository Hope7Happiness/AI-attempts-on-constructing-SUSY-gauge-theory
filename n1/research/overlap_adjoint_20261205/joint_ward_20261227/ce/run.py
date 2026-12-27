"""Run from any directory. All generated matrices and Lean files go in a *new* output tree."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
TABLE = "check_overlap_ward_numbers_dec26.py"
MATRICES = {
    "minors.json": "884afa923efe6a92cf9a07f719cb82d964f34b69bf056afe7f578806d66885ee",
    "matrices/list.json": "ba5e0d7bafcafc603e292205de2d2348114fc8fe9578b5a0616606ba0c89a7e4",
    "complexes/list.json": "c0853b0688b14ca957734f68580aee99a44f4e91d853af86656278085ba79293",
    "singlets/list.json": "43bf7d4676fa1fce76645bc4608bcdff906ddc7cb3fb00851f4a82c7376a1936",
    "ambient/list.json": "a7cee4d2e82139753e748df408cd8d613dc698163196942018393741f3b19298",
}
GENERATE = (
    ("audit.py", "--write"),
    ("build_matrix.py",),
    ("homotopy.py",),
    ("singlets.py",),
    ("ambient.py",),
)
PROOFS = (
    ("generate_split.py", "reduced"),
    ("singlet_panel.py", "raises"),
    ("ambient_panel.py", "raw"),
    ("raw_field_panel.py", "fields"),
)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    if not __debug__ or sys.version_info < (3, 10) or sys.platform != "linux":
        raise SystemExit("requires Linux and Python 3.10+ with assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--jobs", type=int, default=1, help="upper bound on independent Lean processes"
    )
    parser.add_argument(
        "--mode", choices=("matrices", "sources", "std", "fields"), default="fields"
    )
    parser.add_argument("--table", type=Path, default=HERE.parent.parent / TABLE)
    args = parser.parse_args()
    if args.jobs < 1 or args.jobs > len(os.sched_getaffinity(0)):
        parser.error("choose a worker count within your process CPU allocation")
    if (
        sha(args.table)
        != "ede50ba1c52c38d6f13bdb38b5f5747b11834b08033d4275f8460036ffc80f28"
    ):
        parser.error("physical table mismatch")
    out = args.output.resolve()
    if out == HERE or HERE in out.parents:
        parser.error("use a new scratch directory outside the sources")
    out.mkdir(parents=True, exist_ok=False)
    env = dict(
        os.environ,
        CUDA_VISIBLE_DEVICES="",
        OMP_NUM_THREADS="1",
        OPENBLAS_NUM_THREADS="1",
    )
    # lake env may supply relative library paths. Resolve them before changing directory.
    env["LEAN_PATH"] = os.pathsep.join(
        str(Path(d).resolve()) for d in env.get("LEAN_PATH", "").split(os.pathsep) if d
    )
    if args.mode in ("std", "fields"):
        prefix = Path(
            subprocess.check_output(["lean", "--print-prefix"], text=True).strip()
        ).resolve()
        env["PATH"] = str(prefix / "bin") + os.pathsep + env["PATH"]
    paths = sorted(HERE.glob("*.py")) + sorted(HERE.glob("*.lean"))
    for p in paths:
        shutil.copyfile(p, out / p.name)
    shutil.copyfile(args.table, out / TABLE)
    inputs = {p.name: sha(out / p.name) for p in paths}
    inputs[TABLE] = sha(out / TABLE)
    (out / "sources.json").write_text(
        json.dumps(inputs, indent=2, sort_keys=True) + "\n"
    )
    print(sys.version, flush=True)

    def run(step):
        start = time.monotonic()
        log = out / (step[0] + ".log")
        print("starting", *step, flush=True)
        with log.open("xb") as stream:
            result = subprocess.run(
                [sys.executable, "-I", "-B", "-u", "-W", "error", *step],
                cwd=out,
                env=env,
                stdout=stream,
                stderr=subprocess.STDOUT,
            )
        if result.returncode:
            raise RuntimeError(f"{step} failed, see {log}\n" + log.read_text()[-1400:])
        print(
            "done",
            step[0],
            round(time.monotonic() - start, 2),
            "seconds",
            sha(log),
            flush=True,
        )

    for entry in GENERATE:
        run(entry)
    for name, h in MATRICES.items():
        assert sha(out / name) == h, name
        print(h, name, flush=True)
    if args.mode != "matrices":
        for entry in PROOFS:
            run(entry)
        sys.path.insert(0, str(HERE))
        from verify_lean import GRAPHS

        for group, (n, h) in GRAPHS.items():
            idx = out / group / "modules.json"
            assert sha(idx) == h, group
            data = json.loads(idx.read_text())
            assert len(data) == n and all(
                sha(out / group / (k + ".lean")) == r["sha256"] for k, r in data.items()
            )
            print(h, group, n, flush=True)
    if args.mode in ("std", "fields"):
        run(("verify_lean.py", str(args.jobs), args.mode))
        print((out / "proofs" / "verified.json").read_text(), flush=True)
    assert all(sha(out / f) == h for f, h in inputs.items())
    print("PASS", args.mode, flush=True)


if __name__ == "__main__":
    main()
