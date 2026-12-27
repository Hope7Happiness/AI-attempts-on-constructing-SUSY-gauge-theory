"""Build all generated exactness proofs. Python schedules Lean, never supplies an axiom."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from check_core import audit, compiler, lean_env

GRAPHS = {
    "reduced": (
        2224,
        "6caa49fc2e8417cdb5c1f33d3a2e6ca7a65934ac25ddec353e74afc6fd6a879f",
    ),
    "raises": (
        1609,
        "14a6fcc817c6a9cb67ccd55bd43ea8e1743eb76ef915224ef9bc74299a19805d",
    ),
    "raw": (2252, "c67551122860479c6d17a287425a4e9c18386ffab954040316e12fed68a9712f"),
    "fields": (2, "86e2a8cd00559e35a58644c78043aa8689bb8ed2caf3579f64f9f1a8e593fcca"),
}
FINAL = ("Direct", "Kernels", "WordExact", "FullComplex")
MATH = {"RawFields", "Fields", "Chart", "FullComplex"}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def available():
    kib = int(re.search(r"MemAvailable:\s+(\d+)", Path("/proc/meminfo").read_text())[1])
    root = Path("/sys/fs/cgroup")
    for row in Path("/proc/self/cgroup").read_text().splitlines():
        if not row.startswith("0::"):
            continue
        leaf = root / row[3:].lstrip("/")
        for d in [leaf, *leaf.parents]:
            if d != root and root not in d.parents:
                break
            if (d / "memory.max").exists() and (d / "memory.current").exists():
                cap = (d / "memory.max").read_text().strip()
                if cap.isdigit():
                    kib = min(
                        kib,
                        (int(cap) - int((d / "memory.current").read_text())) // 1024,
                    )
    return kib // 1024


def prepare(out, fields):
    out.mkdir()
    modules = {}

    def put(path, attrs):
        name = path.stem
        assert name not in modules and re.fullmatch(r"[a-zA-Z][0-9a-zA-Z]*", name)
        copy = out / (name + ".lean")
        shutil.copyfile(path, copy)
        text = copy.read_text()
        assert not re.search(
            r"\b(?:axiom|sorry|admit|unsafe|implemented_by|native_decide)\b", text
        )
        deps = re.findall(r"^import (\S+)$", text, re.M)
        assert sha(copy) == attrs["sha256"] and deps == attrs["imports"]
        modules[name] = attrs

    for name in ["SparseInverse", "CharZero"] + (["Fields", "Chart"] if fields else []):
        path = ROOT / (name + ".lean")
        put(
            path,
            dict(
                sha256=sha(path),
                imports=re.findall(r"^import (\S+)$", path.read_text(), re.M),
            ),
        )
    for group, (count, digest) in GRAPHS.items():
        if group == "fields" and not fields:
            continue
        p = ROOT / group
        idx = p / "modules.json"
        assert sha(idx) == digest, (group, sha(idx))
        src = json.loads(idx.read_bytes())
        assert len(src) == count and set(src) == {f.stem for f in p.glob("*.lean")}
        for name, attrs in src.items():
            put(p / (name + ".lean"), attrs)
    (out / "inputs.json").write_text(json.dumps(modules, sort_keys=True) + "\n")
    return modules


def run(jobs, fields):
    if not __debug__ or not sys.platform.startswith("linux"):
        raise RuntimeError("use Linux with assertions enabled")
    if not 1 <= jobs <= len(os.sched_getaffinity(0)):
        raise ValueError("worker count outside available CPU set")
    exe = compiler()
    out = ROOT / "proofs"
    start = time.monotonic()
    modules = prepare(out, fields)
    env = {flag: lean_env(out, flag) for flag in (False, True)}
    done = {"Std", "Mathlib.Data.Complex.Basic"} if fields else {"Std"}
    for item in modules.values():
        assert set(item["imports"]) <= set(modules) | done

    def build(name):
        src = out / (name + ".lean")
        log = out / (name + ".log")
        assert sha(src) == modules[name]["sha256"]
        cmd = [
            "/usr/bin/time",
            "-f",
            "%e %U %S %M",
            "-o",
            name + ".time",
            "timeout",
            "900",
            "nice",
            "-n",
            "12",
            "prlimit",
            "--as=25769803776:25769803776",
            "--",
            exe,
            "-j1",
            "-s65536",
            "--trust=0",
            "-o",
            name + ".olean",
            name + ".lean",
        ]
        with log.open("wb") as fp:
            code = subprocess.run(
                cmd, cwd=out, env=env[name in MATH], stdout=fp, stderr=subprocess.STDOUT
            ).returncode
        text = log.read_text()
        if code:
            raise ValueError((name, code, text[:1200]))
        reports = audit(src.read_text(), text)
        if name not in MATH and re.search(r"Classical.choice|Quot.sound", text):
            raise ValueError((name, "additional axiom"))
        wall, user, kernel, kib = (out / (name + ".time")).read_text().split()
        return dict(
            lean=sha(src),
            olean=sha(out / (name + ".olean")),
            log=sha(log),
            reports=reports,
            seconds=float(wall),
            cpu=float(user) + float(kernel),
            peakKiB=int(kib),
        )

    stats = {}
    pending = set(modules)
    layer = 0
    with (out / "records.jsonl").open("x") as receipt:
        while pending:
            layer += 1
            rows = sorted(
                (k for k in pending if set(modules[k]["imports"]) <= done),
                key=lambda k: (-modules[k].get("work", 0), k),
            )
            if not rows:
                raise RuntimeError("cycle in Lean import graph")
            free = available()
            width = min(jobs, len(rows), (free - 2048) // 4096)
            if width < 1:
                raise MemoryError(f"need at least 6144 MiB available, found {free}")
            print(
                "layer",
                layer,
                len(rows),
                "modules",
                width,
                "workers",
                free,
                "MiB free",
                flush=True,
            )
            with ThreadPoolExecutor(max_workers=width) as pool:
                futures = {pool.submit(build, k): k for k in rows}
                try:
                    for idx, res in enumerate(as_completed(futures), 1):
                        k = futures[res]
                        stats[k] = res.result()
                        receipt.write(json.dumps([k, stats[k]], sort_keys=True) + "\n")
                        if idx % 250 == 0:
                            receipt.flush()
                            print("built", idx, "of", len(rows), flush=True)
                except BaseException:
                    for item in futures:
                        item.cancel()
                    raise
            pending.difference_update(rows)
            done.update(rows)
            receipt.flush()
    assert set(stats) == set(modules)
    for k, r in stats.items():
        assert r["olean"] == sha(out / (k + ".olean"))
    final = FINAL if fields else FINAL[:-1]
    result = dict(
        modules=len(stats),
        seconds=round(time.monotonic() - start, 3),
        inputs=sha(out / "inputs.json"),
        cpu=round(sum(r["cpu"] for r in stats.values()), 3),
        peakJobKiB=max(r["peakKiB"] for r in stats.values()),
        reports=sum(r["reports"] for r in stats.values()),
        records=sha(out / "records.jsonl"),
        statements={k: (out / (k + ".log")).read_text().strip() for k in final},
    )
    print("PASS", json.dumps(result, sort_keys=True), flush=True)
    (out / "verified.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[2] not in ("std", "fields"):
        raise SystemExit("verify_lean.py WORKERS std|fields")
    run(int(sys.argv[1]), sys.argv[2] == "fields")
