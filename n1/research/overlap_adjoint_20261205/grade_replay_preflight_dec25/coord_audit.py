"""Independent arithmetic and noninterference audit, NOT a publication validator.

Requires an exact separately verified source/pin review for production.
No Git writes; parse all numbers exactly. Used only for local candidate review.
"""
from collections import Counter
from fractions import Fraction
import copy
import hashlib
import json
import re
import sys
from pathlib import Path

ROUTE = "adjoint_overlap"
ACTIVE = {"wilson_majorana", ROUTE}
BASE_SHA = "d0211bca7fc5ae5ad32ab665b30d654d1ef4fca1"
SOURCE_MAIN = "aa3ffa85dedf351b1167d06c0daf5efcbe367cdf"
CORRECTION_MAIN = "22f2540e8a02c5f8868e7d11b88dc50c0c5981b6"
CORRECTION_COMMIT = "4ffee1326fb4a59217c26d1ec7b4366bc2b9249d"
TARGET = {
    "D04.2": Fraction(4, 5), "D07.2": Fraction(4, 5),
    "D10.2": Fraction(8, 5), "E09": Fraction(1),
    "E11": Fraction(1), "F01": Fraction(1),
}
PREFIX = "n1/research/overlap_adjoint_20261205/"
SCOPE = {
    "F01": (PREFIX+"overlap_f01_grade_scope_dec25.md", "5188a4f10b4b762c89a96c88ad98c75cf4d60602"),
    **{atom: (PREFIX+"overlap_grade_proposals_review_dec25.md", "4f2816cf00936054a933e7304755b861a9bdd1c4")
       for atom in TARGET if atom != "F01"},
}
CORRECTION = (PREFIX+"overlap_partial_grade_arithmetic_dec25.md", "9def15040d4dd579dc5a7e806c7afb8d0fd011ec")
PROOF_PINS = {
    "overlap_composite_products_dec25.md": "cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6",
    "overlap_antiperiodic_tags_dec25.md": "fdafd97543cebdd16c0a437fedc72612c0d62d51",
    "overlap_antiperiodic_common_dec25.md": "7b906167516995dad0b39bbe0d74309ae5ea4eb4",
    "overlap_supercurrent_separated_dec25.md": "c7243f773b7215c5e43a3654569860108ad099b8",
    "overlap_supercharge_action_dec25.md": "407b0cef3ceed85256150d3a01715276e270ec4a",
    "overlap_physical_charges_dec25.md": "3748d6370edb846beba2f360eb611057151418b2",
    "overlap_energy_bounds_dec25.md": "e5ce1550d18b6510a95680b5c2920a2690c8e831",
    "overlap_clustered_sectors_dec25.md": "ae5e9fe1fcda522f1bd1a6995dfafc151b35fb0b",
}
SCOPE_PROOFS = {'D04.2': {'overlap_antiperiodic_common_dec25.md',
           'overlap_antiperiodic_tags_dec25.md',
           'overlap_composite_products_dec25.md'},
 'D07.2': {'overlap_antiperiodic_common_dec25.md',
           'overlap_antiperiodic_tags_dec25.md',
           'overlap_composite_products_dec25.md'},
 'D10.2': {'overlap_antiperiodic_common_dec25.md',
           'overlap_antiperiodic_tags_dec25.md',
           'overlap_composite_products_dec25.md'},
 'E09': {'overlap_antiperiodic_common_dec25.md',
         'overlap_antiperiodic_tags_dec25.md',
         'overlap_clustered_sectors_dec25.md',
         'overlap_composite_products_dec25.md',
         'overlap_physical_charges_dec25.md',
         'overlap_supercharge_action_dec25.md',
         'overlap_supercurrent_separated_dec25.md'},
 'E11': {'overlap_antiperiodic_common_dec25.md',
         'overlap_antiperiodic_tags_dec25.md',
         'overlap_composite_products_dec25.md',
         'overlap_physical_charges_dec25.md',
         'overlap_supercharge_action_dec25.md',
         'overlap_supercurrent_separated_dec25.md'},
 'F01': {'overlap_clustered_sectors_dec25.md',
         'overlap_energy_bounds_dec25.md',
         'overlap_physical_charges_dec25.md',
         'overlap_supercharge_action_dec25.md',
         'overlap_supercurrent_separated_dec25.md'}}
SOURCE_METADATA = {'overlap_f01_grade_scope_dec25.md': ('9ebdb522cdbed9669ac6eb08b26de63341f2816b', 'scope_review', 861),
 'overlap_grade_proposals_review_dec25.md': ('e4bd443dadd3df3fb5262e729c81dfd3927c8756', 'scope_review', 865),
 'overlap_grade_proposals_dec25.md': ('eb31b338f9a3bb7162aa52580717d29ab44a8308', 'status_note', 864),
 'overlap_composite_products_dec25.md': ('20b96172608e8e1ce1cf03703aea381bd8edd60a', 'proof_note', 847),
 'overlap_antiperiodic_tags_dec25.md': ('ae488a8fc812ecec4a2e87af6e2953581db3f38d', 'proof_note', 841),
 'overlap_antiperiodic_common_dec25.md': ('d4dac36ccdb8453e8123b686bc9684f890570bc7', 'proof_note', 843),
 'overlap_supercurrent_separated_dec25.md': ('1b669e297f793aa9afc4bbd810b945f99fa73ff4', 'proof_note', 846),
 'overlap_supercharge_action_dec25.md': ('5219d6453d85ed6855b4ff0f6ca7b1b7e3eb97b9', 'proof_note', 858),
 'overlap_physical_charges_dec25.md': ('e09ae8e862953590afd4a5c878bf5398370aa3f0', 'proof_note', 860),
 'overlap_energy_bounds_dec25.md': ('8a3cf416a3a101d532e90445cf1188f8c853f99e', 'proof_note', 859),
 'overlap_clustered_sectors_dec25.md': ('defd8722c2924c89c5baad0d43fa6a69f801e01b', 'proof_note', 857),
 'overlap_partial_grade_arithmetic_dec25.md': ('4ffee1326fb4a59217c26d1ec7b4366bc2b9249d', 'status_note', 866)}
GRADE_BASIS = {'D04.2': 'A single physical massless AP fitted cutoff/volume subsequence supplies the admitted through-dim4 product '
          'and joint family at each fixed degree, with C5 extension, multilinearity and list consistency, adjoints in '
          'prescribed placements. Full higher-generating hierarchy, arbitrary source/EOM contacts and all-axis '
          'auxiliary adjoints remain open.',
 'D07.2': 'Actual fitted normalized AP hierarchy gives PSD of arbitrary finite combinations at each fixed degree, both '
          'parities and within-half coincidences, undivided all-rank coefficients on admitted coordinate grid planes. '
          'Higher generating family, unsupported planes and auxiliary buffers remain open; elementary/measured marks '
          'time-only.',
 'D10.2': 'Common x* Ward fit and one cutoff subsequence for selected physical periods; fixed-degree compact joint '
          'tests have continuum volume-uniform C5 estimates, with cutoff then volume. Full generating hierarchy and '
          'broader source/sector identification not proved; trivial center background only, undivided index sectors.',
 'E09': 'Actual fitted AP current mixing line and exact finite-distance transformation identity normalize a>0 on two '
        'scalars, independent of spectator and chosen sector. Admitted product/joint through-dim4 correlations '
        'converge. Higher observables, arbitrary mixing/improvements and contact-scheme/flux match remain open.',
 'E11': 'Both chiral separated divergence identities for arbitrary fixed word degree of admitted massless AP '
        'hierarchy, both parity and coincident spectator slots, C4/C5 cut then volume continuity; exact positive '
        'action-normalized current. Higher generators and loops outside joint list, full physical source sector and '
        'normalization dependencies remain partial.',
 'F01': 'Exact two-scalar current normalization a>0 and reflected partner in selected extremal component; four '
        'localized charges with explicit smooth finite smearings R>=1,tau>0 on invariant dense D0 graph core of cyclic '
        '30-field H0. H0 may be proper; full E supplier, D09 locality and D12 physical domain still open.'}
PROPOSAL_PIN = (PREFIX+"overlap_grade_proposals_dec25.md","3736cccbc8797f8a3953a8fa66711822f9e79d74")
DEFAULT = {"complete": Fraction(1), "partial": Fraction(1, 2),
           "open": Fraction(0), "blocked": Fraction(0)}
SHA = re.compile(r"[0-9a-f]{40}\Z")

class AuditError(ValueError):
    pass

def require(cond, msg):
    if not cond:
        raise AuditError(msg)

def same(a,b):
    """Strict JSON semantic equality: booleans cannot stand for numeric values."""
    if type(a) in (int,Fraction) and type(b) in (int,Fraction):
        return a==b
    if type(a) is not type(b):
        return False
    if isinstance(a,dict):
        return set(a)==set(b) and all(same(a[k],b[k]) for k in a)
    if isinstance(a,list):
        return len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
    return a==b

def git_blob(raw):
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()

def frozen(path):
    raw = Path(path).read_bytes()
    require(git_blob(raw) == BASE_SHA, "not the exact frozen Map 1.12.0 ledger")
    return json.loads(raw, parse_float=Fraction)

def leaf_frontier(ledger):
    leaves = {}
    routes = [r["id"] for r in ledger["routes"]]
    def walk(node, w, parent=None):
        key = node["id"]
        require(set(node["routes"]) == set(routes), "route mismatch on "+key)
        if "credit_parts" in node:
            p = node["credit_parts"]
            require(type(node["credit_divisor"]) is int and node["credit_divisor"] > 0,
                    "nonpositive divisor on "+key)
            ws = [Fraction(c["credit_units"], node["credit_divisor"]) for c in p]
            require(all(v > 0 for v in ws) and sum(ws) == w, "part weights not conserved: "+key)
            for child, cw in zip(p, ws):
                walk(child, cw, key)
        else:
            require(key not in leaves, "duplicate atomic id: "+key)
            leaves[key] = node, w
    for node in ledger["milestones"]:
        walk(node, Fraction(node["weight"]))
    require(len(leaves) == 103 and sum(w for _, w in leaves.values()) == 100,
            "wrong frontier or total weight")
    return leaves

def grade(s):
    require(s["status"] in DEFAULT, "bad status")
    raw = s.get("grade", DEFAULT[s["status"]])
    require(type(raw) in (int, Fraction), "nonexact grade")
    g = Fraction(raw)
    require(g in {0, Fraction(1,4), Fraction(1,2), Fraction(3,4), 1}, "invalid grade")
    require(g == DEFAULT[s["status"]] or (s["status"] == "partial" and g in {Fraction(1,4), Fraction(3,4)})
            or (s["status"] in {"open","blocked"} and g == Fraction(1,4)), "status/grade mismatch")
    return g

def index_sources(ledger):
    result = {}
    for src in ledger["evidence"]:
        k = src["id"]
        require(k not in result, "duplicate evidence "+k)
        result[k] = src
    return result

def refs(state, sources):
    recs = state["closure_evidence"]
    require(isinstance(recs,list), "invalid closure evidence")
    for ref in recs:
        require(isinstance(ref,dict) and ref.get("source") in sources,"missing closure evidence")
    return [sources[r["source"]] for r in recs]

def independently_recount(data):
    leaves = leaf_frontier(data)
    sources = index_sources(data)
    routes = [r["id"] for r in data["routes"]]
    totals = {r:Fraction(0) for r in routes}
    main = dict(totals); completed = dict(totals)
    counts = {r:Counter() for r in routes}
    statuses = {r:Counter() for r in routes}
    categories = {cat["id"]: dict(totals) for cat in data["categories"]}
    coverage = main_coverage = Fraction(0)
    explicit = 0
    for atom,(node,weight) in leaves.items():
        best = best_main = Fraction(0)
        for r in routes:
            st = node["routes"][r]
            g = grade(st)
            explicit += "grade" in st
            counts[r][g] += 1; statuses[r][st["status"]] += 1
            total = weight*g
            totals[r] += total
            categories[atom[0]][r] += total
            if st["status"] == "complete":
                completed[r] += weight
            evidence = refs(st,sources)
            on_main = all(e["availability"] == "assessed_main" for e in evidence)
            if r in ACTIVE:
                # No vacuous all([]) on active routes.
                on_main &= bool(evidence)
                if total:
                    require(any(e["kind"] == "proof_note" for e in evidence),
                            atom+"/"+r+": positive active credit without proof")
            if on_main:
                main[r] += total
                best_main = max(best_main,g)
            best = max(best,g)
        coverage += weight*best
        main_coverage += weight*best_main
    refined = {}
    def walk_group(n):
        if "credit_parts" not in n:
            atom=n["id"]
            w=leaves[atom][1]
            return {r:w*grade(n["routes"][r]) for r in routes}
        c=dict.fromkeys(routes,Fraction(0))
        for child in n["credit_parts"]:
            child_c=walk_group(child)
            for r in routes:
                c[r]+=child_c[r]
        refined[n["id"]]=c.copy()
        return c
    for parent in data["milestones"]:
        walk_group(parent)
    return dict(scores=totals, main=main, completed=completed, counts=counts,
                statuses=statuses, categories=categories, coverage=coverage,
                main_coverage=main_coverage, explicit=explicit, refined=refined)

def validate_pair(before, candidate):
    require(before["map_version"] == "1.12.0" and candidate["map_version"] == "1.13.0-local-prototype",
            "not the local grade-only successor")
    require(before["assessment_date"] == candidate["assessment_date"], "unexpected date mutation")
    require(set(before) == set(candidate), "top-level field structure changed")
    mutable = {"map_version","scoring_revision","scoring_revision_history","evidence","milestones",
               "assessed_main","assessed_main_tree","main_evidence_commits"}
    for key in before.keys()-mutable:
        require(same(before[key],candidate[key]), "changed frozen metadata: "+key)
    require(candidate["assessed_main"] == before["assessed_main"]
            and candidate["assessed_main_tree"] == before["assessed_main_tree"],
            "local candidate must preserve old published main/tree")
    old_main, new_main = before["main_evidence_commits"],candidate["main_evidence_commits"]
    require(new_main[:len(old_main)] == old_main and len(set(new_main))==len(new_main),
            "main evidence history changed")
    require(same(candidate["scoring_revision_history"],before["scoring_revision_history"]+[before["scoring_revision"]]),
            "old scoring revision not preserved verbatim")
    rev = candidate["scoring_revision"]
    require(rev["kind"] == "graded_scope_reassessment_prototype"
            and rev["from_map_version"] == before["map_version"]
            and rev["to_map_version"] == candidate["map_version"]
            and rev["review_status"] == rev["distinct_code_review"] == "pending"
            and "implementation_review" not in rev, "candidate claims premature implementation review")
    decisions = rev["proof_decisions"]
    require(len(decisions) == len(TARGET) and len({r["atom"] for r in decisions}) == len(TARGET)
            and {r["atom"] for r in decisions} == set(TARGET), "incorrect decision frontier")
    decisions = {r["atom"]:r for r in decisions}
    old_sources = index_sources(before); new_sources = index_sources(candidate)
    prefix=before["evidence"]
    require(same(candidate["evidence"][:len(prefix)],prefix), "historical evidence not preserved verbatim")
    new_ids = set(new_sources)-set(old_sources)
    correction_id = CORRECTION_COMMIT+":"+CORRECTION[0]
    require(correction_id in new_ids, "missing arithmetic correction")
    for k in new_ids:
        s = new_sources[k]
        expected_meta=SOURCE_METADATA.get(s["path"].removeprefix(PREFIX))
        require(expected_meta==(s["commit"],s["kind"],s["pull_request"])
                and k == s["commit"]+":"+s["path"]
                and s["url"]==f'https://github.com/{before["repository"]}/blob/{s["commit"]}/{s["path"]}'
                and s["availability"] == "assessed_main"
                and s["kind"] in {"proof_note","scope_review","status_note"}
                and SHA.fullmatch(s["blob_sha"])
                and s["path"].startswith(PREFIX),
                "bad appended evidence metadata: "+k)
        if k==correction_id:
            require(s["kind"]=="status_note" and s["blob_sha"]==CORRECTION[1],
                    "wrong arithmetic correction pin")
        elif s["kind"]=="proof_note":
            require(PROOF_PINS.get(s["path"].removeprefix(PREFIX))==s["blob_sha"],
                    "proof source outside reviewed scope")
        elif s["kind"]=="scope_review":
            require((s["path"], s["blob_sha"]) in set(SCOPE.values()), "unapproved scope review")
        elif s["kind"]=="status_note":
            require((s["path"],s["blob_sha"])==PROPOSAL_PIN,"unapproved proposal")
        else:
            require(False,"unapproved evidence kind")
    require(set(new_main[len(old_main):]) == {new_sources[k]["commit"] for k in new_ids} - set(old_main),
            "unregistered or unneeded main evidence commits")
    front = leaf_frontier(before); successor = leaf_frontier(candidate)
    require(list(front) == list(successor), "changed leaf ordering")
    restored=copy.deepcopy(candidate["milestones"])
    used_new = set()
    def visit(x):
        if "credit_parts" in x:
            for c in x["credit_parts"]:
                visit(c)
            return
        atom=x["id"]
        if atom not in TARGET:
            return
        old, w=front[atom]
        new, w2=successor[atom]
        p=old["routes"][ROUTE]; s=new["routes"][ROUTE]
        require(w == w2 == TARGET[atom], atom+": incorrect weight")
        require(p["status"] == s["status"] == "partial" and "grade" not in p and grade(s) == Fraction(3,4),
                atom+": grade or status differs")
        require(set(s) == set(p)|{"grade","grade_basis","grade_review"}, atom+": altered state fields")
        require(all(same(s[k],p[k]) for k in p if k!="closure_evidence"),
                atom+": prior scientific scope or hypothesis changed")
        require(s["grade_basis"]==GRADE_BASIS[atom], atom+": unreviewed grade basis")
        gr=s["grade_review"]
        require(isinstance(gr,dict) and set(gr) == {"reviewer","reviewer_family","author_family","evidence"}
                and gr["reviewer"]=="OpenAI Dot (GPT-6 family)" and gr["reviewer_family"]=="OpenAI GPT-6"
                and gr["author_family"]=="Anthropic Claude Opus 5.6", atom+": invalid independent review")
        path,blob=SCOPE[atom]
        sid=SOURCE_METADATA[path.removeprefix(PREFIX)][0]+":"+path
        require(sid in new_ids and new_sources[sid]["kind"]=="scope_review" and new_sources[sid]["blob_sha"]==blob,
                atom+": scope review pin mismatch")
        req=gr["evidence"]
        require(isinstance(req,list) and req and all(isinstance(r,dict) and r.get("source") in new_sources for r in req)
                and {sid, correction_id} <= {r["source"] for r in req},atom+": specific scope or arithmetic review not referenced")
        used_new.update(r["source"] for r in req if r["source"] in new_ids)
        old_refs=p["closure_evidence"]; new_refs=s["closure_evidence"]
        require(same(new_refs[:len(old_refs)], old_refs),atom+": historical closure evidence changed")
        extra = new_refs[len(old_refs):]
        eids = {r["source"] for r in extra}
        require(eids and eids <= set(new_sources) and sid in eids
                and all(new_sources[k]["availability"]=="assessed_main" and
                        new_sources[k]["kind"] in {"proof_note","scope_review"} for k in eids),

                atom+": missing newly reviewed proof or scope reference")
        required = {(PREFIX+name, PROOF_PINS[name]) for name in SCOPE_PROOFS[atom]}
        supplied = {(r["path"],r["blob_sha"]) for r in refs(s,new_sources)
                    if r["kind"]=="proof_note" and r["availability"]=="assessed_main"}
        require(required <= supplied, atom+": required proof source missing or replaced")
        allowed = required|{SCOPE[atom]}
        require(all((new_sources[k]["path"],new_sources[k]["blob_sha"]) in allowed for k in eids),
                atom+": appended source not in signed scope")
        used_new.update(eids & new_ids)
        d=decisions[atom]
        require(d["route"]==ROUTE and same(d["weight"],w) and same(d["prior_grade"],Fraction(1,2))
                and same(d["grade"],Fraction(3,4)) and d["scope_review"]==sid,
                atom+": decision record mismatch")
        x["routes"][ROUTE]=copy.deepcopy(p)
    for n in restored:
        visit(n)
    require(same(restored,before["milestones"]),"changed weights, statuses, clauses, untouched route or leaf")
    # Proposal may be preserved as audit provenance even when not cited in closure evidence.
    require(not (new_ids-used_new),"unused appended evidentiary records")
    a=independently_recount(before); b=independently_recount(candidate)
    require(a["scores"][ROUTE] == Fraction("79.70") and a["completed"][ROUTE] == Fraction("59.40"),
            "old scores not the frozen baseline")
    gain=sum(TARGET.values(),Fraction())/4
    require(gain==Fraction(31,20),"incorrect independently derived gain")
    for r in a["scores"]:
        delta=gain if r==ROUTE else 0
        require(b["scores"][r]==a["scores"][r]+delta and b["main"][r]==a["main"][r]+delta,
                "unexpected route or main-only delta: "+r)
        require(set(a["refined"])==set(b["refined"]),"refined parent list changed")
        for parent, values in a["refined"].items():
            increase=sum((w for k,w in TARGET.items() if k.startswith(parent+".")),Fraction())/4 if r==ROUTE else 0
            require(b["refined"][parent][r]==values[r]+increase,
                    "unexpected refined parent credit delta: "+parent+"/"+r)
        require(b["completed"][r]==a["completed"][r] and b["statuses"][r]==a["statuses"][r],
                "completion or status counts changed: "+r)
        expected=a["counts"][r].copy()
        if r==ROUTE:
            expected[Fraction(1,2)]-=6
            expected[Fraction(3,4)]+=6
        require(b["counts"][r]==expected,"grade counts changed: "+r)
        for cat in a["categories"]:
            change=sum((w for k,w in TARGET.items() if k[0]==cat),Fraction())/4 if r==ROUTE else 0
            require(b["categories"][cat][r]==a["categories"][cat][r]+change,"wrong category gain "+cat+"/"+r)
    require(b["explicit"]==a["explicit"]+6 and b["coverage"]==a["coverage"]+gain
            and b["main_coverage"]==a["main_coverage"]+gain,"unexpected coverage or explicit count")
    return b

def validate_rendered(ledger, rendered):
    """Check canonical-form score claims against independent leaf recount.

    Prototype has no publication rights. This helper only compares arithmetic;
    it does not establish acceptance receipts or canonical metadata.
    """
    rec=independently_recount(ledger)
    for k, v in (("route_scores",rec["scores"]),("main_only_route_scores",rec["main"]),
                 ("headline_score",max(rec["scores"].values())),
                 ("main_only_headline_score",max(rec["main"].values())),
                 ("cross_route_coverage",rec["coverage"]),
                 ("main_only_cross_route_coverage",rec["main_coverage"]),
                 ("explicit_grade_count",rec["explicit"]),("atomic_gate_count",103)):
        require(same(rendered[k],v),"rendered arithmetic mismatch: "+k)
    for k,v in (("route_scores_rational",rec["scores"]),("main_only_route_scores_rational",rec["main"])):
        exact={r:{"numerator":f.numerator,"denominator":f.denominator} for r,f in v.items()}
        require(same(rendered[k],exact),"rendered rational mismatch: "+k)
    complete=rendered["route_credit_breakdown"]
    require(set(complete)==set(rec["scores"]),"rendered completed route mismatch")
    for r,credit in complete.items():
        require(same(credit,{"completed_weight":rec["completed"][r],
                            "graded_incomplete_credit":rec["scores"][r]-rec["completed"][r]}),
                "rendered completed/incomplete mismatch: "+r)
    for r,counts in rec["counts"].items():
        expected={str(f):counts[f] for f in (Fraction(0),Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(1))}
        require(same(rendered["grade_counts"][r],expected),"rendered grade counts mismatch: "+r)
    for c in rendered["categories"]:
        require(same(c["scores"],rec["categories"][c["id"]]),"rendered category mismatch: "+c["id"])
    for parent, record in rendered["refined_milestones"].items():
        require(same(record["route_credit"],rec["refined"][parent]),"rendered parent credit mismatch: "+parent)
    return rec

def jsonable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(k):jsonable(v) for k,v in value.items()}
    return value

if __name__=="__main__":
    if len(sys.argv)!=3:
        raise SystemExit("usage: coord_audit.py frozen-ledger.json candidate-ledger.json")
    try:
        result=validate_pair(frozen(sys.argv[1]),json.loads(Path(sys.argv[2]).read_bytes(),parse_float=Fraction))
        print("LOCAL ARITHMETIC + NONINTERFERENCE AUDIT PASSED; NO PUBLICATION RECEIPT")
        print(json.dumps(jsonable(result),indent=2))
    except (AuditError,ValueError,TypeError,KeyError) as exc:
        raise SystemExit("REJECTED: "+str(exc)) from exc

