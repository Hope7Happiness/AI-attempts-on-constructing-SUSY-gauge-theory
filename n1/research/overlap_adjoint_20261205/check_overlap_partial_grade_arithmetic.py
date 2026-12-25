#!/usr/bin/env python3
"""Exact arithmetic audit of the six independently accepted grade proposals.
Run on the frozen Map 1.12.0 ledger; this writes no assessment.
"""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

LEDGER = "d0211bca7fc5ae5ad32ab665b30d654d1ef4fca1"
ACCEPTED = {
    "D04.2": F(4, 5), "D07.2": F(4, 5), "D10.2": F(8, 5),
    "E09": F(1), "E11": F(1), "F01": F(1),
}
REFUSED = {"D03.2.2": F(6, 5), "D09": F(2), "D12": F(1)}
DEFAULTS = {"complete": F(1), "partial": F(1, 2), "open": F(0), "blocked": F(0)}

def leaves(node, weight):
    if "credit_parts" not in node:
        yield node, weight
        return
    parts = node["credit_parts"]
    weights = [F(p["credit_units"], node["credit_divisor"]) for p in parts]
    assert sum(weights) == weight, node["id"]
    for part, w in zip(parts, weights):
        yield from leaves(part, w)

def tally(ledger, grades=None):
    assert ledger["map_version"] == "1.12.0"
    atoms = {n["id"]: (n, w) for m in ledger["milestones"] for n, w in leaves(m, F(m["weight"]))}
    assert len(atoms) == 103 and sum(w for _, w in atoms.values()) == 100
    for atom, w in (ACCEPTED | REFUSED).items():
        node, weight = atoms[atom]
        assert weight == w, atom
        state = node["routes"]["adjoint_overlap"]
        assert state["status"] == "partial" and "grade" not in state, atom
    result = {}
    for route in ledger["routes"]:
        rid = route["id"]
        graded = completed = F(0)
        for atom, (node, weight) in atoms.items():
            state = node["routes"][rid]
            grade = F(state.get("grade", DEFAULTS[state["status"]]))
            if rid == "adjoint_overlap" and grades and atom in grades:
                grade = grades[atom]
            graded += weight * grade
            completed += weight * (state["status"] == "complete")
        result[rid] = (graded, completed)
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    args = parser.parse_args()
    raw = args.ledger.read_bytes()
    digest = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    assert digest == LEDGER, "expected the immutable Map 1.12.0 ledger"
    ledger = json.loads(raw, parse_float=F)
    before = tally(ledger)
    after = tally(ledger, dict.fromkeys(ACCEPTED, F(3, 4)))
    assert before["adjoint_overlap"] == (F(797, 10), F(297, 5))
    assert after["adjoint_overlap"] == (F(325, 4), F(297, 5))
    assert after["adjoint_overlap"][0] - before["adjoint_overlap"][0] == F(31, 20)
    assert all(before[x] == after[x] for x in before if x != "adjoint_overlap")
    for atom, weight in ACCEPTED.items():
        print(f"{atom}: weight={weight}, grade 1/2 -> 3/4, increment={weight / 4}")
    for route in before:
        print(f"{route}: {before[route]} -> {after[route]}")
    print("Candidate only. No statuses, weights or ledger bytes changed.")

if __name__ == "__main__":
    main()
