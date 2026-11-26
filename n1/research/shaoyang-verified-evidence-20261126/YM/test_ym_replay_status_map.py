"""Synthetic hash-inventory regressions; not a run of the physical project."""
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest

import test_ym_replay_receipt as base_tests
from ym_replay_status_map import INPUTS, status_map


class StatusMapTests(unittest.TestCase):
    def make_bundle(self, root):
        base_tests.ReplayReceiptTests().write_run(root)
        path = root / "result.json"
        data = json.loads(path.read_text())
        data["input_manifest_hashes"] = INPUTS
        for tool in ("comparator", "lean4export"):
            name = "build-" + tool
            log = name + ".log"
            (root / log).write_text("synthetic receipt")
            data["commands"].append({
                "name": name, "log": log, "command": ["lake", "build", tool],
                "exit_code": 0, "expected_behavior": True, "finished_utc": data["finished_utc"],
            })
        path.write_text(json.dumps(data))
        return path, {p.name: sha256(p.read_bytes()).hexdigest() for p in root.iterdir()}

    def test_unbound_candidate_has_no_final_credit(self):
        with tempfile.TemporaryDirectory() as d:
            path, _ = self.make_bundle(Path(d))
            self.assertEqual(status_map(path)["final_replay"], "not_evidenced")

    def test_bound_coverage_and_mutation(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            path, inventory = self.make_bundle(root)
            self.assertEqual(status_map(path, inventory)["final_replay"], "bound_structural_match_only")
            with (root / "comparator-ope.log").open("a") as f:
                f.write("tampered but diagnostic still there")
            with self.assertRaisesRegex(ValueError, "wrong independent digest: comparator-ope.log"):
                status_map(path, inventory)

    def test_wrong_result_binding(self):
        with tempfile.TemporaryDirectory() as d:
            path, inventory = self.make_bundle(Path(d))
            inventory["result.json"] = "0" * 64
            with self.assertRaisesRegex(ValueError, "independently supplied inventory result"):
                status_map(path, inventory)


if __name__ == "__main__":
    unittest.main()
