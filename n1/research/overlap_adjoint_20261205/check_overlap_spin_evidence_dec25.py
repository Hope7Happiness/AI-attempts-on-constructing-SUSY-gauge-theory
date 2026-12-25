"""Replay the frozen map 1.11.0 overlap citation inventory in a full clone.

Read-only. This checks provenance and accounting, never scientific adequacy.
"""
from collections import Counter, defaultdict
from hashlib import sha256
import io
import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[3]
BASE = "ae488a8fc812ecec4a2e87af6e2953581db3f38d"
LEDGER = "n1/milestones/ledger.json"
DIGESTS = {
    "ABC": "1780853e3e04cbbb5fd1c5afcbc0b6c148e595181f609347ab8c326952efb8ae",
    "D": "075296de23959a0f327641c5c0d88e8528ddd9948c1a8e19c354a8324062fed1",
    "EF": "2049bd0294c26fc55c02cdbb186be414dce2995ba3c828df71d59d785740d3fc",
    "ABCDEF": "8a2a1a73a2544dab7095667b564eaed2251b2121827372933e834c698d96ee79",
}


def git(*args, data=None):
    return subprocess.check_output(["git", *args], cwd=ROOT, input=data)


def records(items):
    for item in items:
        yield item
        yield from records(item.get("credit_parts", ()))


def verify(value, expected):
    if value != expected:
        raise ValueError((value, expected))


def main():
    verify(git("rev-parse", BASE + ":" + LEDGER).strip(),
           b"49c1b7b4a53fee34f25610a498d6141cf4ab53c0")
    ledger = json.loads(git("show", BASE + ":" + LEDGER))
    refs = defaultdict(list)
    counts = Counter()
    evidence = {row["id"]: row for row in ledger["evidence"]}
    for item in records(ledger["milestones"]):
        result = item["routes"]["adjoint_overlap"]
        if not item.get("credit_parts"):
            counts[result["status"]] += 1
        for entry in result["closure_evidence"]:
            refs[entry["source"]].append(item["id"])
    verify(counts, Counter(complete=70, partial=33))
    queries = [evidence[k]["commit"] + ":" + evidence[k]["path"] for k in refs]
    stream = io.BytesIO(git("cat-file", "--batch",
                            data=("\n".join(queries) + "\n").encode()))
    inventory = []
    for number, (key, ids) in enumerate(refs.items()):
        source = evidence[key]
        header = stream.readline().decode().split()
        if len(header) != 3 or header[1] != "blob":
            raise ValueError(("need historical object", queries[number]))
        sha, _, length = header
        verify(sha, source["blob_sha"])
        payload = stream.read(int(length))
        verify(len(payload), int(length))
        verify(stream.read(1), b"\n")
        inventory.append((f"{number:03d}", sha, source["path"], ",".join(ids),
                          source["commit"], length))
    verify(stream.read(), b"")
    for groups, expected in DIGESTS.items():
        selection = [row for row in inventory if any(
            rid[0] in groups for rid in row[3].split(","))]
        digest = sha256("".join("\t".join(row) + "\n"
                                 for row in selection).encode()).hexdigest()
        verify(digest, expected)
        incidence = sum(rid[0] in groups for row in selection
                        for rid in row[3].split(","))
        print(groups, len(selection), len({row[1] for row in selection}),
              sum(int(row[5]) for row in selection), incidence, digest)
    names = [row[2] for row in inventory]
    at_base = git("cat-file", "--batch-check=%(objectname)",
                  data="".join(BASE + ":" + path + "\n" for path in names).encode())
    ids = at_base.decode().splitlines()
    verify(len(ids), len(inventory))
    changed = [row[0] for row, sha in zip(inventory, ids) if row[1] != sha]
    verify(changed, ["000", "040", "041", "071"])
    print("PASS", counts, "historical differences at base", *changed)


if __name__ == "__main__":
    main()
