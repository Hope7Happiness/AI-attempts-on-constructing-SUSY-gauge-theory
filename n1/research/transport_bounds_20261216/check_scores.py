"""Independent read-only audit of the 16 December 2026 research input.

Run from this directory with a positional argument pointing to the input
checkout if the surrounding checkout no longer carries the cited snapshot.
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha1
import json
from pathlib import Path
import sys


def atoms(node, weight):
    if "credit_parts" not in node:
        yield node, weight
        return
    children = node["credit_parts"]
    shares = [Fraction(child["credit_units"], node["credit_divisor"])
              for child in children]
    assert sum(shares) == weight, node["id"]
    for child, share in zip(children, shares):
        yield from atoms(child, share)


def verify(root):
    def read(name, object_id):
        raw = (root / name).read_bytes()
        actual = sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
        assert actual == object_id, (name, actual)
        return json.loads(raw, parse_float=Fraction)

    ledger = read("n1/milestones/ledger.json", "f0cdf8ab520c34c9612c20eecc07db6262ac2d47")
    pin = read("coordination/project.json", "ede89efeb58483f534f42d2a971370462706c76d")["milestone_source"]
    assert pin["commit"] == "a27d59e129ade989a510a1cdc81da44b5cf7fc2b"
    raw = (root / pin["assessment_path"]).read_bytes()
    assert raw == (root / "coordination/assessment.json").read_bytes()
    report = read(pin["assessment_path"], pin["assessment_blob"])
    assert ledger["map_version"] == report["map_version"] == "1.7.0"
    assert len(ledger["milestones"]) == report["milestone_count"] == 75
    leaves = [item for m in ledger["milestones"]
              for item in atoms(m, Fraction(m["weight"]))]
    assert len(leaves) == len({n["id"] for n, _ in leaves}) == 86
    assert len(leaves) == report["atomic_gate_count"]
    assert sum(w for _, w in leaves) == report["total_points"] == 100
    print("75 milestones, 86 atomic gates, total weight 100")
    for route in ("wilson_majorana", "adjoint_overlap"):
        weight = Counter()
        count = Counter()
        earned = {}
        by_category = Counter()
        missing = {}
        for node, w in leaves:
            record = node["routes"][route]
            assert "grade" not in record
            name = node["id"]
            status = record["status"]
            count[status] += 1
            weight[status] += w
            earned[name] = w * {"complete": 1, "partial": Fraction(1, 2),
                                "open": 0, "blocked": 0}[status]
            by_category[name[0]] += earned[name]
            missing[name] = w - earned[name]
        assert count == Counter(report["atomic_status_counts"][route])
        assert by_category == Counter({c["id"]: c["scores"][route]
                                       for c in report["categories"]})
        assert weight["blocked"] == 0
        expected_open = ({"B08.3.5", "B08.4"} if route == "wilson_majorana"
                         else set())
        assert {key for key, val in earned.items() if val == 0} == expected_open
        subtotal = report["route_credit_breakdown"][route]
        assert weight["complete"] == subtotal["completed_weight"]
        assert weight["partial"] / 2 == subtotal["graded_incomplete_credit"]
        score = sum(earned.values())
        assert score == Fraction(**report["route_scores_rational"][route])
        assert score == report["route_scores"][route]
        assert score == report["main_only_route_scores"][route]
        uv = sum(missing[f"C{i}"] for i in range(14, 19))
        mass = {key: val for key, val in missing.items()
                if key.startswith("B08.") and val}
        expected_mass = {"B08.5": Fraction(1, 10)}
        if route == "wilson_majorana":
            expected_mass.update({"B08.3.3": Fraction(1, 50),
                                  "B08.3.5": Fraction(2, 25),
                                  "B08.4": Fraction(1, 5)})
        assert mass == expected_mass
        assert uv == Fraction(9, 2)
        assert score + uv + sum(mass.values()) == 75
        assert max(missing.values()) == 1 and 4 < 75 - score < 5
        print(route, "complete", weight["complete"], "partial credit",
              weight["partial"] / 2, "score", score, "to 75", 75 - score,
              "after hypothetical C14-C18 completions", 75 - score - uv,
              "with B08 also completed", score + uv + sum(mass.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required.")
    verify(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3])
