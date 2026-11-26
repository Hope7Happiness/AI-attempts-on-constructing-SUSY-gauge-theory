"""Offline stage inventory for the pinned October YM committee replay."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

from ym_replay_receipt import CONTROLS, TARGETS, verify

INTEGRITY = "09cd3d3c47072a9b63d61ad3a69ece2d01e581a3a846293ab45bc363dcc58b54"
PROGRESS = "aae4e368c7daa861c884c0fbb146b81da9be02c62ac3ba06bfe72f24a64c5f1a"
INPUTS = {
    "provenance/package-files.json": "dbfae791e08c90190d1e4d9f26ffb15ac6729ebe78ca59abaf72c4a51935b861",
    "provenance/review-imports.json": "f1045a64c01149afb0c0c9d97714ded36e725373ce0f127a3e477e0584860507",
    "provenance/october-import.json": "1ee2d290dfa6786ccd7888a4db7be48cbb55aad72a53e2533b2e1834b2ff1bb8",
}
LOGS = {
    "source_build": ("dependency-cache.log", "submission-build.log"),
    "review_and_axioms": ("review-<module>.log (43 records)",),
    "tool_builds": ("build-comparator.log", "build-lean4export.log"),
    "controls": tuple(f"control-{name}.log" for name in CONTROLS),
    **{f"comparator_{name}": (f"comparator-{name}.log",) for name in TARGETS},
    "closing_integrity": ("result.json",),
}
SAFE = re.compile(r"[A-Za-z0-9_.-]+[.]log")
SHA = re.compile(r"[0-9a-f]{64}")


def path_bytes(root, name):
    if name != "result.json" and not SAFE.fullmatch(name):
        raise ValueError(f"invalid relative log location: {name!r}")
    path = root / name
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"missing/linked evidence file: {name}")
    return path.read_bytes()


def status_map(snapshot, inventory=None):
    raw = snapshot.read_bytes()
    digest = sha256(raw).hexdigest()
    r = json.loads(raw)
    out = {"snapshot_sha256": digest, "final_replay": "not_evidenced",
           "gates": {k: {"status": "not_evidenced", "required_locations": v}
                     for k, v in LOGS.items()}}
    if digest == INTEGRITY:
        out.update(snapshot_type="pinned_standalone_integrity", os_correspondence="text_only",
                   submissions=r["integrity_before"]["submission_files"], review_sources=r["integrity_before"]["review_modules"])
        return out
    if digest == PROGRESS:
        out.update(snapshot_type="pinned_running_observation", observed_at=r["observed_at_utc"],
                   modules=r["fresh_completed_project_modules"], source_errors=r["error_lines"])
        out["gates"]["source_build"]["status"] = "running_at_observation"
        return out
    if inventory is None:
        out["snapshot_type"] = "unbound"
        return out
    if snapshot.name != "result.json":
        raise ValueError("the owner inventory must accompany original result.json basename")
    if r.get("input_manifest_hashes") != INPUTS:
        raise ValueError("mismatching pinned committee input manifests")
    root = snapshot.resolve().parent
    if snapshot.is_symlink():
        raise ValueError("linked result.json")
    expected = dict(inventory)
    if expected.get("result.json") != digest:
        raise ValueError("not bound to independently supplied inventory result digest")
    # All recorded commands, not just endpoints, must have their actual log
    # under the same original run directory. Extra inventory entries do not pass gates.
    names = [c["log"] for c in r["commands"]]
    if len(names) != len(set(names)) or any(n == "result.json" for n in names):
        raise ValueError("duplicate or invalid command log identity")
    for name in names:
        is_sha = isinstance(expected.get(name), str) and SHA.fullmatch(expected[name])
        if not is_sha or sha256(path_bytes(root, name)).hexdigest() != expected[name]:
            raise ValueError(f"missing or wrong independent digest: {name}")
    commands = {c["log"]: c for c in r["commands"]}
    for name in LOGS["tool_builds"]:
        if name not in commands:
            raise ValueError(f"missing tool build log: {name}")
        c = commands[name]
        tool = name.removeprefix("build-").removesuffix(".log")
        if (c.get("name") != "build-" + tool or type(c.get("exit_code")) is not int
                or c["exit_code"] != 0 or c.get("expected_behavior") is not True
                or not c.get("finished_utc") or c["command"][-2:] != ["build", tool]):
            raise ValueError(f"tool build record not successful: {name}")
    verify(root)
    for key, gate in out["gates"].items():
        paths = [n for n in names if n.startswith("review-")] if key == "review_and_axioms" else LOGS[key]
        gate.update(status="bound_structural_match", logs_sha256={n: expected[n] for n in paths})
    out.update(snapshot_type="final_candidate", final_replay="bound_structural_match_only")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("receipt", type=Path)
    ap.add_argument("--owner-inventory", type=Path,
                    help="Independently obtained JSON mapping relative filenames to SHA256")
    args = ap.parse_args()
    try:
        inventory = json.loads(args.owner_inventory.read_text()) if args.owner_inventory else None
        out = status_map(args.receipt, inventory)
    except (KeyError, OSError, TypeError, ValueError) as exc:
        ap.exit(1, f"REJECT: {exc}\n")
    print(json.dumps(out, indent=2))
