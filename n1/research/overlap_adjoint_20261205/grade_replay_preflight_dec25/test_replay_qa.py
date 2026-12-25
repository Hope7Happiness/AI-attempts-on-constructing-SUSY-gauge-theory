"""Read-only fixtures for the six reviewed partial-grade decisions.

This standalone suite writes no repository files; it tests the local prototype.
"""
from copy import deepcopy
from fractions import Fraction as F
from importlib import util
import hashlib
import json
from pathlib import Path
from unittest.mock import patch
import unittest
import sys

ROOT = Path(__file__).resolve().parent
FROZEN = ROOT / "archive"
SOURCES = ROOT / "source_bytes"

def module(name):
    spec = util.spec_from_file_location(name, ROOT / (name + ".py"))
    mod = util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

r = module("replay")
c = module("coord_audit")
TARGET = {"F01":F(1), "D04.2":F(4,5), "D07.2":F(4,5), "D10.2":F(8,5), "E09":F(1), "E11":F(1)}
REFUSED = {"D03.2.2", "D09", "D12"}
ROUTE = "adjoint_overlap"
DEFAULT = {"complete":F(1), "partial":F(1,2), "open":F(0), "blocked":F(0)}
EXPECTED = {"native_original":(F("39.8"),F(25)), "native_corners":(F("37.8"),F(26)), "wilson_majorana":(F("72.7"),F("45.68")), ROUTE:(F("81.25"),F("59.4"))}

def read(p):
    return json.loads(p.read_bytes(),parse_float=F)

def blob(p):
    b=p.read_bytes()
    return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()

def atoms(data):
    out={}
    def walk(node,w):
        if "credit_parts" not in node:
            assert node["id"] not in out
            out[node["id"]]=node,w
        else:
            weights=[F(ch["credit_units"],node["credit_divisor"]) for ch in node["credit_parts"]]
            assert sum(weights)==w
            for ch,v in zip(node["credit_parts"],weights):
                walk(ch,v)
    for node in data["milestones"]:
        walk(node,F(node["weight"]))
    return out

def state(data,atom,route=ROUTE):
    return atoms(data)[atom][0]["routes"][route]

def tally(data):
    output={x["id"]:[F(0),F(0)] for x in data["routes"]}
    for node,w in atoms(data).values():
        for route,s in node["routes"].items():
            g=F(s.get("grade",DEFAULT[s["status"]]))
            output[route][0]+=w*g
            output[route][1]+=w*(s["status"]=="complete")
    return {k:tuple(v) for k,v in output.items()}

class ReplayQA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.before=read(FROZEN/"ledger.json")
        cls.plan=read(ROOT/"plan.json")
        cls.candidate=r.replay(cls.before,cls.plan,SOURCES)
        cls.old=read(FROZEN/"ledger.json")

    def test_frozen_bytes_and_no_input_mutation(self):
        self.assertEqual(blob(FROZEN/"ledger.json"),"d0211bca7fc5ae5ad32ab665b30d654d1ef4fca1")
        self.assertEqual(blob(FROZEN/"assessment.json"),"e7e0b1e3f188b5c5e3974c470a75c2c2e62566a5")
        self.assertEqual(self.before,self.old)
        self.assertEqual(self.candidate,r.replay(self.before,self.plan,SOURCES))

    def test_archive_exact_all_files(self):
        pinned = {
            "README.md": "b88815b494700e4a176033ded821dc47d446852a",
            "assessment.json": "e7e0b1e3f188b5c5e3974c470a75c2c2e62566a5",
            "catalog.md": "ab5ea6f6c2ba71d0b051288cb1b9d9f09b4eaf76",
            "ledger.json": "d0211bca7fc5ae5ad32ab665b30d654d1ef4fca1",
            "obstructions.md": "4e008553e54a4c08b4bd954c8d611ed60b26c4ab",
            "project.json": "e83a75a60854c588eeda91c6d50073b834923ee1",
            "revisions.md": "21787f70124db5b1acd94a5e85bb19163abbac7e",
            "scope_audit.md": "60abec1e5d9c2cded2b44fb6f3363892da8b632f",
            "workflow.md": "2a5297782c2dd7e4f6e10f8c86378d41e49f15dc",
            "programs/coordination/manage.py": "bca93d831287504b07772d726c8fee1229037381",
            "programs/n1/milestones/manage.py": "774a1280ce14ae405a22aaa0e8b43c4e37902038",
            "programs/n1/milestones/published_pin.py": "cf0ad2edb03450f5b0f0a7ff5c170e5cdf2cd065",
            "programs/n1/milestones/test_overlap_spin.py": "89f144f8d960844e7fdd6b92cbda98908fc24cac",
        }
        for path,sha in pinned.items():
            with self.subTest(path=path):
                self.assertEqual(blob(ROOT/"archive"/path),sha)
    def test_independent_exact_recount(self):
        aa=atoms(self.before); bb=atoms(self.candidate)
        self.assertEqual(len(bb),103)
        self.assertEqual(sum(w for _,w in bb.values()),100)
        self.assertEqual({k:v[1] for k,v in aa.items()},{k:v[1] for k,v in bb.items()})
        self.assertEqual(tally(self.candidate),EXPECTED)
        self.assertEqual(tally(self.candidate)[ROUTE][0]-tally(self.before)[ROUTE][0],F(31,20))
        self.assertEqual({atom for atom in bb if "grade" in state(self.candidate,atom)},set(TARGET))
        for atom in TARGET:
            self.assertEqual(bb[atom][1],TARGET[atom])
            self.assertEqual(F(state(self.candidate,atom)["grade"]),F(3,4))
        for atom in REFUSED:
            self.assertEqual(state(self.candidate,atom),state(self.before,atom))
        for atom in aa:
            for route in aa[atom][0]["routes"]:
                self.assertEqual(state(self.candidate,atom,route)["status"],state(self.before,atom,route)["status"])

    def test_valid_both_paths(self):
        r.validate_candidate(self.before,self.candidate,self.plan,SOURCES)
        before=c.independently_recount(self.before)
        after=c.validate_pair(self.before,self.candidate)
        self.assertEqual(after["scores"][ROUTE],F("81.25"))
        self.assertEqual(after["main"][ROUTE],F("81.25"))
        self.assertEqual(after["completed"][ROUTE],F("59.4"))
        self.assertEqual(after["explicit"],6)
        self.assertEqual(after["statuses"],before["statuses"])
        for category,delta in {"D":F(4,5),"E":F(1,2),"F":F(1,4)}.items():
            self.assertEqual(after["categories"][category][ROUTE]-before["categories"][category][ROUTE],delta)

    def reject_candidate(self,adjust):
        bad=deepcopy(self.candidate)
        adjust(bad)
        with self.assertRaises((ValueError,AssertionError,KeyError,TypeError)):
            r.validate_candidate(self.before,bad,self.plan,SOURCES)
        with self.assertRaises((ValueError,AssertionError,KeyError,TypeError)):
            c.validate_pair(self.before,bad)

    def test_bad_grade(self):
        self.reject_candidate(lambda x: state(x,"E09").update(grade=F(1)))
    def test_status_mutation(self):
        self.reject_candidate(lambda x: state(x,"D04.2").update(status="complete"))
    def test_refused_leaf(self):
        self.reject_candidate(lambda x: state(x,"D03.2.2").update(grade=F(3,4)))
    def test_other_route(self):
        self.reject_candidate(lambda x: state(x,"F01","wilson_majorana").update(grade=F(3,4)))
    def test_wrong_weight(self):
        self.reject_candidate(lambda x: atoms(x)["D04.2"][0].update(credit_units=5))
    def test_missing_grade_review(self):
        self.reject_candidate(lambda x: state(x,"F01").pop("grade_review"))
    def test_missing_basis(self):
        self.reject_candidate(lambda x: state(x,"F01").pop("grade_basis"))
    def test_missing_review_evidence(self):
        self.reject_candidate(lambda x: state(x,"F01")["grade_review"].update(evidence=[]))
    def test_same_model_family(self):
        self.reject_candidate(lambda x: state(x,"F01")["grade_review"].update(reviewer_family=state(x,"F01")["grade_review"]["author_family"]))
    def test_missing_proof(self):
        self.reject_candidate(lambda x: state(x,"F01").update(closure_evidence=[]))
    def test_changed_old_evidence_bytes(self):
        self.reject_candidate(lambda x: x["evidence"][0].update(blob_sha="0"*40))
    def test_scope_review_pin_tamper(self):
        def alter(x):
            src=next(s for s in x["evidence"] if s["path"].endswith("overlap_f01_grade_scope_dec25.md"))
            src["blob_sha"]="0"*40
        self.reject_candidate(alter)
    def test_candidate_review_claim(self):
        self.reject_candidate(lambda x: x["scoring_revision"].update(review_status="reviewed"))
    def test_duplicate_evidence(self):
        self.reject_candidate(lambda x: x["evidence"].append(deepcopy(x["evidence"][-1])))
    def test_changed_original_scope(self):
        self.reject_candidate(lambda x: state(x,"E11").update(closure_note="silent rewrite of original scope"))
    def test_plan_duplicate_decision(self):
        bad=deepcopy(self.plan)
        bad["decisions"].append(deepcopy(bad["decisions"][0]))
        with self.assertRaises((ValueError,AssertionError,KeyError,TypeError)):
            r.replay(self.before,bad,SOURCES)
    def test_plan_wrong_weight(self):
        bad=deepcopy(self.plan)
        bad["decisions"][0]["weight"]="2"
        with self.assertRaises((ValueError,AssertionError,KeyError,TypeError)):
            r.replay(self.before,bad,SOURCES)
    def test_plan_missing_review(self):
        bad=deepcopy(self.plan)
        bad["decisions"][0]["review"]="missing"
        with self.assertRaises((ValueError,AssertionError,KeyError,TypeError)):
            r.replay(self.before,bad,SOURCES)
    def test_plan_missing_proof(self):
        bad=deepcopy(self.plan)
        bad["decisions"][0]["proofs"]=[]
        with self.assertRaises((ValueError,AssertionError,KeyError,TypeError)):
            r.replay(self.before,bad,SOURCES)
    def test_frozen_bytes_reject_even_whitespace(self):
        real=Path.read_bytes
        def altered(path):
            data=real(path)
            if path==FROZEN/"ledger.json":
                return data+b" "
            return data
        with patch.object(Path,"read_bytes",altered):
            with self.assertRaises(ValueError):
                c.frozen(FROZEN/"ledger.json")
    def test_source_bytes_tampered(self):
        real=Path.read_bytes
        def altered(path):
            data=real(path)
            if path.name=="overlap_f01_grade_scope_dec25.md":
                return data+b" "
            return data
        with patch.object(Path,"read_bytes",altered):
            with self.assertRaises((ValueError,AssertionError,KeyError,TypeError)):
                r.replay(self.before,self.plan,SOURCES)
    def test_old_archive_tampered(self):
        bad=deepcopy(self.before)
        state(bad,"F01").update(status="complete")
        with self.assertRaises((ValueError,AssertionError,KeyError,TypeError)):
            r.replay(bad,self.plan,SOURCES)
        with self.assertRaises((ValueError,AssertionError,KeyError,TypeError)):
            c.validate_pair(bad,self.candidate)

if __name__=="__main__":
    unittest.main(verbosity=2)
