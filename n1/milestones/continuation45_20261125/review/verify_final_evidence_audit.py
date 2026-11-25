#!/usr/bin/env python3
"""Independent final audit of the frozen 693-record continuation ledger.

Uses the original ledgers, reviewer-fetched immutable trees, exact local
reviewed packet bytes, and the unchanged canonical manager. The author's
builder, build manifest, and integrity certificate are not audit inputs.
No scientific replay is rerun or relabeled by this accounting audit.
"""

from collections import Counter
import json
from pathlib import Path
import subprocess
import sys

from verify_preparatory_reconciliation import (
    SourceDocument, file_digest, indexed, object_digest, unique_pairs,
)


REVIEW = Path(__file__).resolve().parent
TASK = REVIEW.parent
WORKSPACE = TASK.parent
BASE_PATH = TASK / "candidate/n1/milestones/ledger.json"
FINAL_PATH = TASK / "evidence_stage/n1/milestones/ledger.json"
FINAL_BLOB = "cccaf8478f4964dc914879ff6bed8f3a2a506885"
ASSESSMENT_BLOB = "e28fe3f28260cc4fa3f0dbc7969bb96ac854e729"
PACKETS = {
    "curved": {
        "commit": "d9bc7376aa24865459402e47ce8b0dbdf3a12d56",
        "tree": "3946321d8a3240035ff9cfc62832a2aafc7c2493",
        "prefix": "n1/research/c15_axis_quartic_20261125/continuation/terminal_chart/",
        "local": "next45_curved", "count": 6, "pull_request": 71,
        "milestones": {"C14", "C15"},
    },
    "source": {
        "commit": "516545e0043bc70a6a720ed11916fa3a50a08417",
        "tree": "bff8f21aaecf6565c535d6170385e797dd724592",
        "prefix": "n1/research/team_20261124/c14/canonical_source_metric_20261125/continuation/bilocal_sources/",
        "local": "next45_sources", "count": 7, "pull_request": 80,
        "milestones": {"C14"},
    },
    "mass": {
        "commit": "a8af6b60d3882775820939d081c5f858db3c3177",
        "tree": "f0d207f1c52156d58b9b5800d9d9ba16f0000787",
        "prefix": "n1/research/team_20261124/c14/canonical_source_metric_20261125/continuation/physical_ward_compiler/",
        "local": "next45_mass", "count": 15, "pull_request": 80,
        "milestones": {"B08"},
    },
    "reference": {
        "commit": "c7f80152f689fd2fffa1a7f8cfecb77f6cdaa582",
        "tree": "ab0702b6ce12ad6c997710cfd9f5ebae0e97948b",
        "prefix": "n1/research/c15_axis_quartic_20261125/continuation/scale_history/",
        "local": "next45_reference", "count": 17, "pull_request": 71,
        "milestones": {"C15"},
    },
}


def source_kind(name):
    if name == "README.md":
        return "status_note"
    if name.endswith(".py"):
        return "verification_script"
    if name.endswith(".md"):
        return "scope_review" if "review" in name else "proof_note"
    assert name.endswith(".json"), name
    return "finite_certificate" if "certificate" in name else "verification_record"


def main():
    base = SourceDocument(BASE_PATH)
    final = SourceDocument(FINAL_PATH)
    assert file_digest(base.data)["git_blob"] == "d84e50650b93d9594a0d6471271e771fd9b3b4eb"
    assert file_digest(final.data)["git_blob"] == FINAL_BLOB
    old, current = base.value, final.value
    assert len(old["evidence"]) == 648 and len(current["evidence"]) == 693
    old_records, old_positions = indexed(old["evidence"])
    records, positions = indexed(current["evidence"])
    assert current["evidence"][:648] == old["evidence"]
    assert len(set(records) - set(old_records)) == 45
    for identifier, record in old_records.items():
        assert records[identifier] == record
        assert base.original_text(("evidence", old_positions[identifier])) == final.original_text(("evidence", positions[identifier]))
    additions = current["evidence"][648:]

    original_paths = {
        "common553": WORKSPACE / "continue45_publish/baseline_ledger.json",
        "preserved626": WORKSPACE / "continue45_publish/ledger_stage/n1/milestones/ledger.json",
        "canonical575": TASK / "canonical/n1/milestones/ledger.json",
    }
    originals = {label: SourceDocument(path) for label, path in original_paths.items()}
    preserved_original_counts = {}
    for label, source in originals.items():
        source_records, source_positions = indexed(source.value["evidence"])
        for identifier, record in source_records.items():
            assert records[identifier] == record
            assert source.original_text(("evidence", source_positions[identifier])) == final.original_text(("evidence", positions[identifier]))
        preserved_original_counts[label] = len(source_records)
    assert preserved_original_counts == {"common553": 553, "preserved626": 626, "canonical575": 575}

    assert set(old) == set(current)
    allowed = {"assessment_updates", "evidence_branches", "evidence", "milestones"}
    changed_top = [key for key in old if old[key] != current[key]]
    assert set(changed_top) == allowed
    for key in current:
        if key not in allowed:
            assert old[key] == current[key], key
    for key in ("assessment_updates", "evidence_branches"):
        assert current[key][:len(old[key])] == old[key]
        assert len(current[key]) - len(old[key]) == 4
        for index in range(len(old[key])):
            assert base.original_text((key, index)) == final.original_text((key, index))
    ordered_commits = [packet["commit"] for packet in PACKETS.values()]
    for update, commit in zip(current["assessment_updates"][len(old["assessment_updates"]):], ordered_commits, strict=True):
        assert update["commit"] == commit
        assert update["previous_assessment"] == "22fc7463f74da9aeb68d1882bbc27232365b4a8d"
        assert update["route_point_deltas"] == {"native_original": 0, "native_corners": 0, "wilson_majorana": 0}
    for branch, packet in zip(current["evidence_branches"][len(old["evidence_branches"]):], PACKETS.values(), strict=True):
        assert branch["commit"] == packet["commit"]
        assert branch["pull_request"] == packet["pull_request"]
        assert branch["state_at_assessment"] == "open"

    observations_path = REVIEW / "final_evidence_remote_observations.json"
    observations = json.loads(observations_path.read_text(), object_pairs_hook=unique_pairs)
    remote = {packet["key"]: packet for packet in observations["packets"]}
    assert set(remote) == set(PACKETS)
    assert {pr["number"]: (pr["state"], pr["merged"], pr["head"])
            for pr in observations["pull_requests"]} == {
                71: ("open", False, PACKETS["reference"]["commit"]),
                80: ("open", False, PACKETS["mass"]["commit"]),
            }
    packet_records = {}
    blob_checks = []
    for key, packet in PACKETS.items():
        observation = remote[key]
        assert observation["commit"] == packet["commit"]
        assert observation["tree"] == packet["tree"]
        assert observation["prefix"] == packet["prefix"]
        assert observation["truncated"] is False
        assert observation["all_eligible_blobs_equal_at_observed_current_pr_head"] is True
        eligible = {entry["path"]: entry for entry in observation["eligible_entries"]}
        group = [record for record in additions if record["commit"] == packet["commit"]]
        assert len(group) == len(eligible) == packet["count"]
        assert {record["path"] for record in group} == set(eligible)
        assert [record["path"] for record in group] == sorted(eligible)
        for record in group:
            path = record["path"]
            assert path.startswith(packet["prefix"])
            relative = path[len(packet["prefix"]):]
            assert all(part not in {"input", "inputs", ".", ".."} for part in Path(relative).parts)
            entry = eligible[path]
            assert entry["type"] == "blob"
            expected = {
                "id": packet["commit"] + ":" + path,
                "path": path,
                "commit": packet["commit"],
                "blob_sha": entry["sha"],
                "availability": "open_pull_request",
                "pull_request": packet["pull_request"],
                "kind": source_kind(Path(relative).name),
                "url": "https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/" + packet["commit"] + "/" + path,
            }
            assert record == expected, path
            local = WORKSPACE / packet["local"] / relative
            assert file_digest(local.read_bytes())["git_blob"] == entry["sha"], (key, relative, "reviewed local bytes differ")
            blob_checks.append({"packet": key, "id": record["id"], "git_blob": entry["sha"],
                                "local_reviewed_path": str(local.relative_to(WORKSPACE))})
        packet_records[key] = group
    assert additions == [record for key in PACKETS for record in packet_records[key]]
    assert len(blob_checks) == 45
    assert PACKETS["curved"]["commit"] in remote["reference"]["parents"]
    assert PACKETS["source"]["commit"] in remote["mass"]["parents"]

    route_ids = [route["id"] for route in current["routes"]]
    assert route_ids == ["native_original", "native_corners", "wilson_majorana"]
    criterion_checks = route_checks = 0
    changes = []
    frozen_milestones = []
    route_records = []
    assert len(current["milestones"]) == 75
    for index, (before, after) in enumerate(zip(old["milestones"], current["milestones"], strict=True)):
        assert before["id"] == after["id"] and set(before) == set(after)
        for key in after:
            if key in {"evidence", "input_notes"}:
                assert after[key][:len(before[key])] == before[key]
                for old_index in range(len(before[key])):
                    path = ("milestones", index, key, old_index)
                    assert base.original_text(path) == final.original_text(path)
                if after[key] != before[key]:
                    changes.append({"milestone": after["id"], "field": key,
                                    "added": len(after[key]) - len(before[key])})
            else:
                assert before[key] == after[key], (after["id"], key)
        acceptance_path = ("milestones", index, "acceptance")
        assert all(document.original_text(acceptance_path) == final.original_text(acceptance_path)
                   for document in [base, *originals.values()])
        criterion_checks += 1
        for route in route_ids:
            route_path = ("milestones", index, "routes", route)
            assert all(document.original_text(route_path) == final.original_text(route_path)
                       for document in [base, *originals.values()])
            route_records.append({"milestone": after["id"], "route": route, "record": after["routes"][route]})
            route_checks += 1
        new_references = after["evidence"][len(before["evidence"]):]
        expected_ids = [record["id"] for key, packet in PACKETS.items()
                        if after["id"] in packet["milestones"] for record in packet_records[key]]
        assert [reference["source"] for reference in new_references] == expected_ids, after["id"]
        assert len(after["input_notes"]) - len(before["input_notes"]) == sum(after["id"] in packet["milestones"] for packet in PACKETS.values())
        frozen_milestones.append({key: value for key, value in after.items() if key not in {"evidence", "input_notes"}})
    assert criterion_checks == 75 and route_checks == 225
    assert changes == [
        {"milestone": "B08", "field": "evidence", "added": 15},
        {"milestone": "B08", "field": "input_notes", "added": 1},
        {"milestone": "C14", "field": "evidence", "added": 13},
        {"milestone": "C14", "field": "input_notes", "added": 2},
        {"milestone": "C15", "field": "evidence", "added": 23},
        {"milestone": "C15", "field": "input_notes", "added": 2},
    ]
    statuses = {item["id"]: item["routes"]["wilson_majorana"]["status"]
                for item in current["milestones"] if item["id"] in {"B08", "C14", "C15"}}
    assert statuses == {"B08": "open", "C14": "partial", "C15": "open"}
    route_scores = {route: sum(item["weight"] for item in current["milestones"]
                               if item["routes"][route]["status"] == "complete") for route in route_ids}
    main_scores = {route: sum(item["weight"] for item in current["milestones"]
                              if item["routes"][route]["status"] == "complete"
                              and all(records[reference["source"]]["availability"] == "assessed_main"
                                      for reference in item["routes"][route]["closure_evidence"])) for route in route_ids}
    assert route_scores == {"native_original": 25, "native_corners": 26, "wilson_majorana": 40}
    assert main_scores == {"native_original": 20, "native_corners": 21, "wilson_majorana": 0}
    assert sum(item["weight"] for item in current["milestones"]) == 100

    assessment = FINAL_PATH.with_name("assessment.json").read_bytes()
    assert file_digest(assessment)["git_blob"] == ASSESSMENT_BLOB
    for path in [BASE_PATH, original_paths["preserved626"], original_paths["canonical575"]]:
        assert assessment == path.with_name("assessment.json").read_bytes()
    manager = FINAL_PATH.with_name("manage.py")
    assert manager.read_bytes() == (TASK / "canonical/n1/milestones/manage.py").read_bytes()
    assert file_digest(manager.read_bytes())["git_blob"] == "cc41678f81f75af08e8f921c6f98e110260cda5e"
    checked = subprocess.run([sys.executable, "-I", "-B", str(manager), "check"],
                             check=True, capture_output=True, text=True)
    assert file_digest(FINAL_PATH.read_bytes())["git_blob"] == FINAL_BLOB
    assert FINAL_PATH.with_name("assessment.json").read_bytes() == assessment

    composition = TASK / "c15_composition_assessment.md"
    assert file_digest(composition.read_bytes())["git_blob"] == "74b8731f12682025666623b0d323e221e29a99c2"
    report = {
        "status": "PASS",
        "human_operator": "Li Botao",
        "independent_ai_reviewer": "ChatGPT GPT-6 Astra Pro; quartic_full_space_review",
        "scope": "Final immutable-source, full-record-preservation and scope audit; mathematical reviews remain separately attributed.",
        "author_builder_manifest_or_certificate_used_as_input": False,
        "base_ledger": file_digest(base.data),
        "final_ledger": file_digest(final.data),
        "evidence_counts": {"preserved": 648, "added": 45, "final": 693},
        "old_original_record_text_checks": preserved_original_counts,
        "all_648_prior_complete_objects_and_original_record_text_preserved": True,
        "unchanged_acceptance_arrays_original_text": criterion_checks,
        "unchanged_entire_route_objects_original_text": route_checks,
        "all_other_noninput_milestone_fields_unchanged": True,
        "changed_top_level_fields": changed_top,
        "frozen_milestone_objects": object_digest(frozen_milestones),
        "entire_route_objects": object_digest(route_records),
        "milestone_append_counts": changes,
        "source_records_verified_against_independent_remote_trees_and_local_reviewed_bytes": blob_checks,
        "packet_counts": {key: packet["count"] for key, packet in PACKETS.items()},
        "observed_current_pr_heads_keep_every_registered_blob": True,
        "original_input_archives_registered_as_new_results": False,
        "route_scores_independently_recomputed": route_scores,
        "main_only_route_scores_independently_recomputed": main_scores,
        "wilson_B08_C14_C15_statuses": statuses,
        "assessment": {"byte_identical_to_all_three_prior_inputs": True, **file_digest(assessment)},
        "manager_check_command": "python -I -B next45_ledger/evidence_stage/n1/milestones/manage.py check",
        "manager_check_stdout": checked.stdout,
        "manager_check_stderr": checked.stderr,
        "composition_assessment": {**file_digest(composition.read_bytes()),
            "accepted_scope": "Source-composition boundary only: original chart and norm distinctions, common-width flat hypotheses, every-cut gap and full generated-source budgets remain explicit."},
        "remote_observations": file_digest(observations_path.read_bytes()),
        "reviewer_script": file_digest(Path(__file__).read_bytes()),
        "scientific_tests_rerun_in_accounting_audit": False,
        "remote_mutations": False,
        "scientific_completion_delta": 0,
    }
    destination = REVIEW / "final_evidence_audit_certificate.json"
    destination.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "evidence": 693, "new_immutable_sources": 45,
                      "preserved_full_records": 648, "criteria": 75, "entire_route_objects": 225,
                      "route_scores": route_scores, "final_ledger_blob": FINAL_BLOB,
                      "certificate": str(destination)}, indent=2))


if __name__ == "__main__":
    main()
