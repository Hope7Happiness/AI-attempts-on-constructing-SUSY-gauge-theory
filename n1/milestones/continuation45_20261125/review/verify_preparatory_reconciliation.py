#!/usr/bin/env python3
"""Independent audit of the frozen 648-record reconciliation only.

Reads the four original ledger files and independent remote tree observations.
Does not import reconcile.py or consume its reconciliation certificate.
Checks complete parsed objects, original JSON object text, all route records,
criteria, immutable evidence blobs, scores, and generated products.
Writes only this review directory. New contribution evidence is outside scope.
"""

from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys


REVIEW = Path(__file__).resolve().parent
TASK = REVIEW.parent
WORKSPACE = TASK.parent
LEDGERS = {
    "common553": WORKSPACE / "continue45_publish/baseline_ledger.json",
    "preserved626": WORKSPACE / "continue45_publish/ledger_stage/n1/milestones/ledger.json",
    "canonical575": TASK / "canonical/n1/milestones/ledger.json",
    "candidate648": TASK / "candidate/n1/milestones/ledger.json",
}
EXPECTED_BLOBS = {
    "common553": "03127643a50d92eb1a24c614a22dd9025984aeef",
    "preserved626": "65dccee4725556a82cee7fa5c1392e81594d2c42",
    "canonical575": "fb699eba7cd7d666fb4fd6b575b505843ac87d52",
    "candidate648": "d84e50650b93d9594a0d6471271e771fd9b3b4eb",
}
CANONICAL_COMMIT = "22fc7463f74da9aeb68d1882bbc27232365b4a8d"
PRIOR_COMMIT = "6ff25ddf413ac4525122118588276d11563001b6"
PR95_COMMIT = "51eed26cea31f52bb42cce5756032b9149c377b2"


def file_digest(data):
    return {
        "bytes": len(data),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
        "sha256": hashlib.sha256(data).hexdigest(),
    }


def object_digest(value):
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return {"encoding": "UTF-8 canonical JSON, sorted keys, compact separators",
            **file_digest(data)}


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        assert key not in result, f"Duplicate JSON member: {key}"
        result[key] = value
    return result


class SourceDocument:
    """Parse independently and retain exact source spans of complete records."""

    def __init__(self, path):
        self.path = path
        self.data = path.read_bytes()
        self.text = self.data.decode("utf-8")
        self.value = json.loads(self.text, object_pairs_hook=unique_pairs)
        self.spans = {}
        self.decoder = json.JSONDecoder()
        end = self.scan(0, ())
        assert self.text[end:].strip() == ""

    def scan(self, offset, path):
        while offset < len(self.text) and self.text[offset].isspace():
            offset += 1
        start = offset
        char = self.text[offset]
        if char == "{":
            offset += 1
            while True:
                while self.text[offset].isspace():
                    offset += 1
                if self.text[offset] == "}":
                    offset += 1
                    break
                key, offset = self.decoder.raw_decode(self.text, offset)
                assert isinstance(key, str)
                while self.text[offset].isspace():
                    offset += 1
                assert self.text[offset] == ":"
                offset = self.scan(offset + 1, path + (key,))
                while self.text[offset].isspace():
                    offset += 1
                if self.text[offset] == ",":
                    offset += 1
                    continue
                assert self.text[offset] == "}"
                offset += 1
                break
        elif char == "[":
            offset += 1
            item = 0
            while True:
                while self.text[offset].isspace():
                    offset += 1
                if self.text[offset] == "]":
                    offset += 1
                    break
                offset = self.scan(offset, path + (item,))
                item += 1
                while self.text[offset].isspace():
                    offset += 1
                if self.text[offset] == ",":
                    offset += 1
                    continue
                assert self.text[offset] == "]"
                offset += 1
                break
        else:
            _, offset = self.decoder.raw_decode(self.text, offset)
        self.spans[path] = (start, offset)
        return offset

    def original_text(self, path):
        start, end = self.spans[path]
        return self.text[start:end].encode("utf-8")


def indexed(items):
    ids = [item["id"] for item in items]
    assert len(ids) == len(set(ids)), "Duplicate record identifier"
    return dict(zip(ids, items)), {identifier: index for index, identifier in enumerate(ids)}


def expected_ordered_union(old, incoming):
    """A complete-value set comparison, preserving all existing list order."""
    fingerprints = {json.dumps(value, sort_keys=True, ensure_ascii=False) for value in old}
    additions = []
    for value in incoming:
        fingerprint = json.dumps(value, sort_keys=True, ensure_ascii=False)
        if fingerprint not in fingerprints:
            additions.append(value)
            fingerprints.add(fingerprint)
    return old + additions


def main():
    documents = {name: SourceDocument(path) for name, path in LEDGERS.items()}
    for name, document in documents.items():
        assert file_digest(document.data)["git_blob"] == EXPECTED_BLOBS[name], name
    common, old, canonical, candidate = (
        documents[name].value for name in ("common553", "preserved626", "canonical575", "candidate648"))
    assert [len(value["evidence"]) for value in (common, old, canonical, candidate)] == [553, 626, 575, 648]
    indexes = {name: indexed(document.value["evidence"])[0] for name, document in documents.items()}
    positions = {name: indexed(document.value["evidence"])[1] for name, document in documents.items()}
    assert set(indexes["preserved626"]) & set(indexes["canonical575"]) == set(indexes["common553"])
    for identifier, record in indexes["common553"].items():
        assert record == indexes["preserved626"][identifier] == indexes["canonical575"][identifier]
    assert candidate["evidence"][:626] == old["evidence"]
    additions = [record for record in canonical["evidence"] if record["id"] not in indexes["preserved626"]]
    assert len(additions) == 22
    assert candidate["evidence"] == old["evidence"] + additions
    assert set(indexes["candidate648"]) == set(indexes["preserved626"]) | set(indexes["canonical575"])

    original_record_text_checks = {}
    for label in ("common553", "preserved626", "canonical575"):
        count = 0
        for identifier, record in indexes[label].items():
            assert indexes["candidate648"][identifier] == record
            before = documents[label].original_text(("evidence", positions[label][identifier]))
            after = documents["candidate648"].original_text(("evidence", positions["candidate648"][identifier]))
            assert before == after, (label, identifier, "original record text changed")
            count += 1
        original_record_text_checks[label] = count

    assert set(common) == set(old) == set(canonical) == set(candidate)
    appendable = {"assessment_updates", "evidence_branches", "evidence", "milestones"}
    for key in candidate:
        if key not in appendable:
            assert candidate[key] == old[key], (key, "existing top-level field changed")
            assert canonical[key] == common[key], (key, "unexpected canonical change")
    for key in ("assessment_updates", "evidence_branches"):
        assert candidate[key] == expected_ordered_union(old[key], canonical[key]), key

    route_ids = [route["id"] for route in candidate["routes"]]
    assert route_ids == ["native_original", "native_corners", "wilson_majorana"]
    assert len(candidate["milestones"]) == len(old["milestones"]) == len(canonical["milestones"]) == 75
    milestone_appends = []
    route_checks = 0
    criterion_checks = 0
    frozen_milestones = []
    entire_routes = []
    for index, after in enumerate(candidate["milestones"]):
        originals = [value["milestones"][index] for value in (common, old, canonical)]
        assert all(set(item) == set(after) for item in originals)
        assert all(item["id"] == after["id"] for item in originals)
        for key, value in after.items():
            if key in {"evidence", "input_notes"}:
                assert value == expected_ordered_union(originals[1][key], originals[2][key]), (after["id"], key)
                assert value[:len(originals[1][key])] == originals[1][key]
                assert originals[1][key][:len(originals[0][key])] == originals[0][key]
                assert originals[2][key][:len(originals[0][key])] == originals[0][key]
                if len(value) > len(originals[1][key]):
                    milestone_appends.append({"milestone": after["id"], "field": key,
                                              "count": len(value) - len(originals[1][key])})
            else:
                assert all(item[key] == value for item in originals), (after["id"], key)
        criterion_span = ("milestones", index, "acceptance")
        assert all(document.original_text(criterion_span) == documents["candidate648"].original_text(criterion_span)
                   for label, document in documents.items() if label != "candidate648")
        criterion_checks += 1
        assert set(after["routes"]) == set(route_ids)
        for route in route_ids:
            path = ("milestones", index, "routes", route)
            assert all(document.original_text(path) == documents["candidate648"].original_text(path)
                       for label, document in documents.items() if label != "candidate648")
            route_checks += 1
            entire_routes.append({"milestone": after["id"], "route": route, "record": after["routes"][route]})
        frozen_milestones.append({key: value for key, value in after.items()
                                  if key not in {"evidence", "input_notes"}})
    assert criterion_checks == 75 and route_checks == 225

    evidence = indexes["candidate648"]
    route_scores = {
        route: sum(item["weight"] for item in candidate["milestones"]
                   if item["routes"][route]["status"] == "complete")
        for route in route_ids
    }
    main_only_scores = {
        route: sum(item["weight"] for item in candidate["milestones"]
                   if item["routes"][route]["status"] == "complete"
                   and all(evidence[reference["source"]]["availability"] == "assessed_main"
                           for reference in item["routes"][route]["closure_evidence"]))
        for route in route_ids
    }
    assert route_scores == {"native_original": 25, "native_corners": 26, "wilson_majorana": 40}
    assert main_only_scores == {"native_original": 20, "native_corners": 21, "wilson_majorana": 0}
    assert sum(item["weight"] for item in candidate["milestones"]) == 100
    status_counts = {route: dict(sorted(Counter(item["routes"][route]["status"]
                                               for item in candidate["milestones"]).items()))
                     for route in route_ids}

    assessments = [LEDGERS[label].with_name("assessment.json").read_bytes()
                   for label in ("preserved626", "canonical575", "candidate648")]
    assert assessments[0] == assessments[1] == assessments[2]
    assert file_digest(assessments[0])["git_blob"] == "e28fe3f28260cc4fa3f0dbc7969bb96ac854e729"
    assessment = json.loads(assessments[0])
    assert assessment["route_scores"] == route_scores
    assert assessment["main_only_route_scores"] == main_only_scores
    assert assessment["milestone_count"] == 75 and assessment["total_points"] == 100
    for route, counts in status_counts.items():
        assert all(assessment["status_counts"][route][status] == count for status, count in counts.items())

    observations_path = REVIEW / "preparatory_remote_observations.json"
    observations = json.loads(observations_path.read_text(), object_pairs_hook=unique_pairs)
    assert observations["preserved_prior_published_input"] == {
        "commit": "a8af6b60d3882775820939d081c5f858db3c3177",
        "tree": "f0d207f1c52156d58b9b5800d9d9ba16f0000787",
        "path": "n1/milestones/ledger.json",
        "blob": EXPECTED_BLOBS["preserved626"],
        "url": "https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/a8af6b60d3882775820939d081c5f858db3c3177/n1/milestones/ledger.json",
    }
    trees = {item["queried_commit"]: item for item in observations["observations"]}
    assert all(not item["truncated"] for item in trees.values())
    assert trees[CANONICAL_COMMIT]["entries"]["n1/milestones/ledger.json"]["sha"] == EXPECTED_BLOBS["canonical575"]
    assert trees[PRIOR_COMMIT]["entries"]["n1/milestones/ledger.json"]["sha"] == EXPECTED_BLOBS["common553"]
    for commit in (CANONICAL_COMMIT, PRIOR_COMMIT):
        assert trees[commit]["entries"]["n1/milestones/assessment.json"]["sha"] == file_digest(assessments[0])["git_blob"]
    for record in additions:
        assert record["commit"] == PR95_COMMIT
        assert record["id"] == PR95_COMMIT + ":" + record["path"]
        assert re.fullmatch(r"[0-9a-f]{40}", record["blob_sha"])
        for commit in (CANONICAL_COMMIT, PR95_COMMIT):
            entry = trees[commit]["entries"][record["path"]]
            assert entry["type"] == "blob" and entry["sha"] == record["blob_sha"]

    manager = LEDGERS["candidate648"].with_name("manage.py")
    assert manager.read_bytes() == LEDGERS["canonical575"].with_name("manage.py").read_bytes()
    manager_blob = file_digest(manager.read_bytes())["git_blob"]
    assert manager_blob == trees[CANONICAL_COMMIT]["entries"]["n1/milestones/manage.py"]["sha"]
    assert manager_blob == "cc41678f81f75af08e8f921c6f98e110260cda5e"
    check = subprocess.run([sys.executable, "-I", "-B", str(manager), "check"],
                           check=True, capture_output=True, text=True)
    assert file_digest(LEDGERS["candidate648"].read_bytes())["git_blob"] == EXPECTED_BLOBS["candidate648"]
    assert manager.with_name("assessment.json").read_bytes() == assessments[0]

    report = {
        "status": "PASS",
        "human_operator": "Li Botao",
        "independent_ai_reviewer": "ChatGPT GPT-6 Astra Pro; quartic_full_space_review",
        "scope": "Preparatory 648-record reconciliation only; pending final contribution-evidence stage is excluded.",
        "author_certificate_used_as_input": False,
        "source_documents": {name: {"path": str(document.path.relative_to(WORKSPACE)),
                                     **file_digest(document.data)} for name, document in documents.items()},
        "evidence_counts": {"common_unchanged": 553, "preserved": 626, "canonical": 575,
                            "preserved_only": 73, "canonical_only_added": 22, "candidate": 648},
        "complete_record_original_text_checks": original_record_text_checks,
        "whole_old_record_prefix_preserved": True,
        "entire_criteria_arrays_original_text_unchanged": criterion_checks,
        "entire_route_objects_original_text_unchanged": route_checks,
        "all_other_noninput_milestone_fields_unchanged": True,
        "frozen_milestone_objects": object_digest(frozen_milestones),
        "entire_route_objects": object_digest(entire_routes),
        "metadata_changes": "Exact ordered union of whole assessment_updates and evidence_branches objects only.",
        "milestone_input_appends": milestone_appends,
        "route_scores_independently_recomputed": route_scores,
        "main_only_route_scores_independently_recomputed": main_only_scores,
        "assessment": {"byte_identical_to_preserved_and_canonical": True, **file_digest(assessments[0])},
        "new_canonical_records_verified_at_both_immutable_commits": len(additions),
        "canonical_commit": CANONICAL_COMMIT,
        "prior_canonical_commit": PRIOR_COMMIT,
        "preserved_prior_published_input": observations["preserved_prior_published_input"],
        "pr95_scientific_commit": PR95_COMMIT,
        "remote_observations_file": file_digest(observations_path.read_bytes()),
        "manager_git_blob": manager_blob,
        "manager_check_command": "python -I -B next45_ledger/candidate/n1/milestones/manage.py check",
        "manager_check_stdout": check.stdout,
        "manager_check_stderr": check.stderr,
        "script": file_digest(Path(__file__).read_bytes()),
        "remote_mutations": False,
        "scientific_completion_delta": 0,
    }
    target = REVIEW / "preparatory_reconciliation_certificate.json"
    target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "candidate_evidence": 648,
                      "whole_old_records": 626, "criteria": 75, "entire_route_objects": 225,
                      "route_scores": route_scores, "candidate_blob": EXPECTED_BLOBS["candidate648"],
                      "certificate": str(target)}, indent=2))


if __name__ == "__main__":
    main()
