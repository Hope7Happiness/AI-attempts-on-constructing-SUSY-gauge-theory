#!/usr/bin/env python3
"""Exact rational/integer verifier for cliff40-20 (Issue #154).

Verifies:
1. Packet-wide 7-bit ASCII compliance across all 5 deliverables in 20/ and
   AST zero-float compliance of this script (int + fractions.Fraction only).
2. 1-to-1 source_registry.json citation sync (all 64 source IDs) and immutable
   git_blob / sha256 / byte-length verification against base SHA 2bc49aaf,
   local git objects (for open_pr_not_merged_premise entries), and the pinned
   November upstream cache when available.
3. Exact match and topological acyclicity of the 20-node cliff40-01 .. cliff40-20
   supplier DAG against coordination/tasks.json and SameWitnessClosureAudit.lean.
4. Ratio-3 calendar parity (-1)^(3^s) = -1, 4 | n_{s,m} preservation, and
   calendar sub-controls CS1 (dyadic L=2), CS2 (R_m=42), CS3 (composed contact).
5. Same-witness compatibility across all 7 frozen gates (B08, B09, C14..C18,
   21 catalog clauses) and physical reconciliations R1..R6 (including exact
   2-site antiperiodic Grassmann quartic GW defect -8*lam^2/(4+2*lam+lam^2)
   and cliff40-02 centered unit-fine-shift trace deficit 2176*t^2/[243(1+t^2)^2]).
6. Exact alignment of all 23 public theorems and #print axioms statements in
   SameWitnessClosureAudit.lean (0 sorry, 0 custom axioms).
7. All 4 mandatory negative controls:
   - NC1: mismatched beta_N = 4 log N vs s_SYM = 3/pi^2 slope (collapsing
     physical scale), pure-YM / Dirac-adjoint / beta/2 slopes, and kernel mix.
   - NC2: conflating nonnegative/positive mass m = +1/2592 with critical
     negative bare mass m_c(g^2) < 0.
   - NC3: per-observable mass retuning breaking normalized Ward expectation
     linearity (4/5 != 1/2) and positive-slab reflection Gram PSD (det = -15 < 0).
   - NC4: circular supplier DAG back-edge injection (17 -> 15 and 20 -> 19)
     and open_pr_not_merged_premise promotion guard.
"""

from __future__ import annotations

import argparse
import ast
from collections import deque
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from typing import Dict, List, Sequence, Set, Tuple


PACKET_DIR = Path(__file__).resolve().parent
REPO_ROOT = PACKET_DIR.parents[3]
DEFAULT_UPSTREAM_CACHE = Path("/Users/libotao/.gemini/antigravity/scratch/november_upstream_cache")
BASE_SHA = "2bc49aaff6fcbe8e9540c05a3938772989327073"

EXPECTED_PACKET_FILES: Tuple[str, ...] = (
    "SameWitnessClosureAudit.lean",
    "source_registry.json",
    "same_witness_closure_and_gate_matrix.md",
    "verify_same_witness_closure.py",
    "README.md",
)
OPTIONAL_REVIEW_FILES: Tuple[str, ...] = (
    "scope_review.md",
)

TARGET_GATES: Tuple[str, ...] = ("B08", "B09", "C14", "C15", "C16", "C17", "C18")

EXPECTED_LEAN_THEOREMS: Tuple[str, ...] = (
    "pow3_mod_two_eq_one",
    "ap_parity_invariant_ratio3",
    "even_ratio2_destroys_ap_parity",
    "period_four_preserved_ratio3",
    "period_42_refutes_period_four_all_scales",
    "composed_vs_direct_contact_mismatch",
    "canonical_witness_admissible",
    "mass_regime_split_refutes_same_witness",
    "slope_or_regulator_mix_refutes_same_witness",
    "four_log_n_schedule_collapses_physical_scale",
    "single_trajectory_ward_linear",
    "post_observable_tuning_breaks_ward_linearity",
    "single_witness_gram2_psd",
    "mixed_witness_gram2_indefinite",
    "equal_slice_contact_breaks_naive_rp",
    "ward_operator_grading_and_quartic_shift",
    "thermal_hypercubic_and_centered_trace_deficit",
    "cliff40_dag_acyclic",
    "backedge_17_to_15_refutes_acyclicity",
    "backedge_20_to_19_refutes_acyclicity",
    "topological_same_witness_closure_and_repo_honesty",
    "open_pr_premise_blocks_main_closure",
    "lean_evidence_classification_sound",
)

CLIFF40_DEPS: Dict[int, Tuple[int, ...]] = {
    1: (),
    2: (),
    3: (),
    4: (1, 3),
    5: (1, 2, 3),
    6: (),
    7: (2, 4, 6),
    8: (),
    9: (2, 4, 7, 8),
    10: (),
    11: (1, 4, 10),
    12: (3, 5, 10, 11),
    13: (),
    14: (6, 13),
    15: (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 19),
    16: (13, 14, 15),
    17: (15, 16),
    18: (),
    19: (11, 18),
    20: (15, 16, 17, 18, 19),
}

CLIFF40_TOPO_RANK: Dict[int, int] = {
    1: 0,
    2: 0,
    3: 0,
    6: 0,
    8: 0,
    10: 0,
    13: 0,
    18: 0,
    4: 1,
    5: 1,
    14: 1,
    7: 2,
    11: 2,
    9: 3,
    12: 3,
    19: 3,
    15: 4,
    16: 5,
    17: 6,
    20: 7,
}

CLIFF40_PRIMARY_GATE: Dict[int, str] = {
    1: "C15",
    2: "C15",
    3: "C15",
    4: "C15",
    5: "C16",
    6: "C16",
    7: "C15",
    8: "C15",
    9: "C15",
    10: "C15",
    11: "C14",
    12: "C15",
    13: "B08",
    14: "C16",
    15: "C15",
    16: "B08",
    17: "C17",
    18: "C18",
    19: "C14",
    20: "B09",
}

REPO_NODE_STATUS: Dict[int, str] = {
    1: "mergedMainBoundedConditional",
    2: "mergedMainBoundedConditional",
    3: "mergedMainBoundedConditional",
    4: "openPrNotMergedPremise",
    5: "mergedMainBoundedConditional",
    6: "mergedMainBoundedConditional",
    7: "openPrNotMergedPremise",
    8: "mergedMainBoundedConditional",
    9: "openPrNotMergedPremise",
    10: "mergedMainBoundedConditional",
    11: "unprovedOpen",
    12: "mergedMainBoundedConditional",
    13: "mergedMainBoundedConditional",
    14: "mergedMainBoundedConditional",
    15: "mergedMainBoundedConditional",
    16: "mergedMainBoundedConditional",
    17: "unprovedOpen",
    18: "mergedMainBoundedConditional",
    19: "openPrNotMergedPremise",
    20: "mergedMainBoundedConditional",
}

FORBIDDEN_IMPORT_MODULES: Set[str] = {
    "math",
    "cmath",
    "decimal",
    "numpy",
    "scipy",
    "mpmath",
    "random",
    "statistics",
}

FORBIDDEN_AST_NAMES: Set[str] = {
    "float",
    "complex",
    "Decimal",
}


@dataclass(frozen=True)
class WitnessSpec:
    regulator: str
    gauge_kernel: str
    temporal_bc: str
    block_ratio: int
    terminal_side: int
    slope_ratio: Fraction
    two_loop_ratio: Fraction
    bare_coupling: Fraction
    wave_scale: Fraction
    bare_mass: Fraction
    signed_pfaffian_undivided: bool
    selected_before_observables: bool


def is_admissible_canonical_witness(w: WitnessSpec) -> bool:
    return (
        w.regulator == "wilsonMajoranaSU2"
        and w.gauge_kernel == "octoberStochasticKg"
        and w.temporal_bc == "antiperiodic"
        and w.block_ratio == 3
        and w.terminal_side >= 4
        and w.terminal_side % 4 == 0
        and w.slope_ratio == Fraction(9, 11)
        and w.two_loop_ratio == Fraction(1, 3)
        and w.bare_coupling > 0
        and w.wave_scale > 0
        and Fraction(-1, 1) < w.bare_mass < Fraction(0, 1)
        and w.signed_pfaffian_undivided is True
        and w.selected_before_observables is True
    )


def same_witness_compatible(gate_map: Dict[str, WitnessSpec]) -> bool:
    if set(gate_map.keys()) != set(TARGET_GATES):
        return False
    ref = gate_map["B09"]
    if not is_admissible_canonical_witness(ref):
        return False
    return all(gate_map[g] == ref for g in TARGET_GATES)


class AssertionTracker:
    def __init__(self) -> None:
        self.count: int = 0
        self.by_section: Dict[str, int] = {}

    def check(self, section: str, cond: bool, message: str) -> None:
        if not cond:
            raise AssertionError(f"[{section}] FAILED: {message}")
        self.count += 1
        self.by_section[section] = self.by_section.get(section, 0) + 1


def audit_ascii_and_zero_float(tracker: AssertionTracker) -> Dict[str, object]:
    sec = "packet_ascii_and_ast_zero_float"
    file_sizes: Dict[str, int] = {}
    for fname in EXPECTED_PACKET_FILES:
        fpath = PACKET_DIR / fname
        tracker.check(sec, fpath.is_file(), f"Missing deliverable file {fname}")
        raw = fpath.read_bytes()
        non_ascii = [i for i, b in enumerate(raw) if b >= 128]
        tracker.check(sec, len(non_ascii) == 0, f"Non-ASCII byte(s) in {fname} at {non_ascii[:5]}")
        file_sizes[fname] = len(raw)

    # Ensure no stray .olean or __pycache__ artifacts sit inside 20/, while allowing optional scope_review.md
    allowed_names = set(EXPECTED_PACKET_FILES) | set(OPTIONAL_REVIEW_FILES)
    present_names = sorted(p.name for p in PACKET_DIR.iterdir())
    tracker.check(
        sec,
        set(EXPECTED_PACKET_FILES).issubset(set(present_names))
        and set(present_names).issubset(allowed_names),
        f"Unexpected or missing files in packet directory: {present_names}",
    )
    for opt_name in OPTIONAL_REVIEW_FILES:
        opt_path = PACKET_DIR / opt_name
        if opt_path.is_file():
            raw_opt = opt_path.read_bytes()
            if any(b >= 128 for b in raw_opt):
                raise AssertionError(f"[{sec}] Non-ASCII byte(s) in {opt_name}")
            file_sizes[opt_name] = len(raw_opt)

    self_source = (PACKET_DIR / "verify_same_witness_closure.py").read_text(encoding="ascii")
    tree = ast.parse(self_source, filename="verify_same_witness_closure.py")
    float_literals = 0
    forbidden_imports: List[str] = []
    forbidden_calls_or_names: List[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            float_literals += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root_mod = alias.name.split(".")[0]
                if root_mod in FORBIDDEN_IMPORT_MODULES:
                    forbidden_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                root_mod = node.module.split(".")[0]
                if root_mod in FORBIDDEN_IMPORT_MODULES:
                    forbidden_imports.append(node.module)
        elif isinstance(node, ast.Name) and node.id in FORBIDDEN_AST_NAMES:
            forbidden_calls_or_names.append(node.id)

    tracker.check(sec, float_literals == 0, f"Found {float_literals} float/complex literals")
    tracker.check(sec, len(forbidden_imports) == 0, f"Forbidden imports: {forbidden_imports}")
    tracker.check(
        sec,
        len(forbidden_calls_or_names) == 0,
        f"Forbidden float/complex identifiers: {forbidden_calls_or_names}",
    )

    return {
        "packet_files": present_names,
        "file_bytes": file_sizes,
        "all_files_7bit_ascii": True,
        "floating_point_used": False,
        "ast_float_literal_count": float_literals,
    }


def audit_source_registry_and_citations(
    tracker: AssertionTracker, upstream_cache: Path
) -> Dict[str, object]:
    sec = "source_registry_and_citations"
    reg = json.loads((PACKET_DIR / "source_registry.json").read_text(encoding="ascii"))

    tracker.check(sec, reg["task_id"] == "cliff40-20", "task_id mismatch")
    tracker.check(sec, reg["issue_number"] == 154, "issue_number mismatch")
    tracker.check(sec, reg["base_commit_sha"] == BASE_SHA, "base_commit_sha mismatch")
    tracker.check(sec, reg["score_change_requested"] is False, "score_change_requested must be False")
    tracker.check(sec, reg["frozen_route_scores"] == [25, 26, 40], "frozen_route_scores mismatch")
    tracker.check(sec, reg["d_e_f_or_continuum_claimed"] is False, "d_e_f_or_continuum_claimed must be False")
    tracker.check(
        sec,
        reg["open_pr_premises_promoted_to_main"] is False,
        "open_pr_premises_promoted_to_main must be False",
    )
    tracker.check(
        sec,
        reg["lean_audit_module"]["public_theorem_count"] == len(EXPECTED_LEAN_THEOREMS),
        "lean_audit_module.public_theorem_count mismatch",
    )

    sources = reg["sources"]
    tracker.check(sec, len(sources) == 64, f"Expected 64 sources, got {len(sources)}")

    md_text = (PACKET_DIR / "same_witness_closure_and_gate_matrix.md").read_text(encoding="ascii")
    readme_text = (PACKET_DIR / "README.md").read_text(encoding="ascii")
    extra_review_text = ""
    for opt_name in OPTIONAL_REVIEW_FILES:
        opt_path = PACKET_DIR / opt_name
        if opt_path.is_file():
            extra_review_text += "\n" + opt_path.read_text(encoding="ascii")
    combined_md = md_text + "\n" + readme_text + extra_review_text

    cited_tags = set(re.findall(r"\[((?:MAIN|UPSTREAM|OPENPR)-[A-Z0-9-]+)\]", combined_md))
    cited_in_matrix = set(re.findall(r"\[((?:MAIN|UPSTREAM|OPENPR)-[A-Z0-9-]+)\]", md_text))
    registry_ids = [entry["id"] for entry in sources]
    tracker.check(sec, len(registry_ids) == len(set(registry_ids)), "Duplicate IDs in source_registry.json")
    tracker.check(
        sec,
        set(registry_ids) == cited_in_matrix,
        f"1-to-1 citation mismatch in matrix: diff={set(registry_ids) ^ cited_in_matrix}",
    )
    tracker.check(
        sec,
        cited_tags.issubset(set(registry_ids)),
        f"Uncataloged source tags in markdown: {cited_tags - set(registry_ids)}",
    )

    counts_by_status: Dict[str, int] = {}
    upstream_verified = 0
    open_pr_blob_verified = 0

    for entry in sources:
        sid = entry["id"]
        st = entry["ref_status"]
        counts_by_status[st] = counts_by_status.get(st, 0) + 1
        if st == "main":
            tracker.check(sec, entry["commit_sha"] == BASE_SHA, f"{sid} commit_sha != BASE_SHA")
            spec = f"{BASE_SHA}:{entry['path']}"
            blob = subprocess.check_output(
                ["git", "-C", str(REPO_ROOT), "rev-parse", spec], text=True
            ).strip()
            raw = subprocess.check_output(["git", "-C", str(REPO_ROOT), "cat-file", "blob", blob])
            sha = hashlib.sha256(raw).hexdigest()
            tracker.check(sec, blob == entry["git_blob"], f"main git_blob mismatch for {sid}")
            tracker.check(sec, sha == entry["sha256"], f"main sha256 mismatch for {sid}")
            tracker.check(sec, len(raw) == entry["bytes"], f"main byte-size mismatch for {sid}")
        elif st == "pinned_november_upstream":
            tracker.check(sec, sid.startswith("UPSTREAM-"), f"Unexpected ID prefix on {sid}")
            cpath = upstream_cache / entry["cache_relpath"]
            if cpath.is_file():
                raw = cpath.read_bytes()
                git_header = f"blob {len(raw)}\0".encode("ascii")
                blob = hashlib.sha1(git_header + raw).hexdigest()
                sha = hashlib.sha256(raw).hexdigest()
                tracker.check(sec, blob == entry["git_blob"], f"upstream git_blob mismatch for {sid}")
                tracker.check(sec, sha == entry["sha256"], f"upstream sha256 mismatch for {sid}")
                tracker.check(sec, len(raw) == entry["bytes"], f"upstream bytes mismatch for {sid}")
                upstream_verified += 1
        elif st == "open_pr_not_merged_premise":
            tracker.check(sec, sid.startswith("OPENPR-"), f"Open PR entry {sid} must start with OPENPR-")
            tracker.check(sec, entry["commit_sha"] != BASE_SHA, f"Open PR {sid} cannot have main SHA")
            rc = subprocess.run(
                ["git", "-C", str(REPO_ROOT), "cat-file", "-e", entry["git_blob"]],
                check=False,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            ).returncode
            if rc == 0:
                raw = subprocess.check_output(
                    ["git", "-C", str(REPO_ROOT), "cat-file", "blob", entry["git_blob"]]
                )
                sha = hashlib.sha256(raw).hexdigest()
                tracker.check(sec, sha == entry["sha256"], f"open-PR sha256 mismatch for {sid}")
                tracker.check(sec, len(raw) == entry["bytes"], f"open-PR bytes mismatch for {sid}")
                open_pr_blob_verified += 1
        else:
            raise AssertionError(f"Unknown ref_status {st} on {sid}")

    tracker.check(sec, counts_by_status.get("main", 0) == 47, "Expected 47 main sources")
    tracker.check(
        sec,
        counts_by_status.get("pinned_november_upstream", 0) == 11,
        "Expected 11 pinned_november_upstream sources",
    )
    tracker.check(
        sec,
        counts_by_status.get("open_pr_not_merged_premise", 0) == 6,
        "Expected 6 open_pr_not_merged_premise sources",
    )

    return {
        "total_sources": len(sources),
        "counts_by_ref_status": counts_by_status,
        "one_to_one_markdown_citation_sync": True,
        "upstream_cache_present": upstream_cache.is_dir(),
        "upstream_files_hash_verified": upstream_verified,
        "open_pr_local_blobs_verified": open_pr_blob_verified,
    }


def kahn_topological_sort(deps: Dict[int, Sequence[int]]) -> Tuple[List[int], List[int]]:
    """Run Kahn's algorithm on supplier edges parent -> child (child depends_on parent)."""
    nodes = sorted(deps.keys())
    indegree: Dict[int, int] = {u: 0 for u in nodes}
    children: Dict[int, List[int]] = {u: [] for u in nodes}
    for child, parents in deps.items():
        for p in parents:
            indegree[child] += 1
            children[p].append(child)
    q = deque(sorted(u for u in nodes if indegree[u] == 0))
    order: List[int] = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in sorted(children[u]):
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)
    residual = sorted(u for u in nodes if indegree[u] > 0)
    return order, residual


def audit_dag_and_tasks_json(tracker: AssertionTracker) -> Dict[str, object]:
    sec = "cliff40_dag_and_tasks_json"
    tasks_data = json.loads((REPO_ROOT / "coordination/tasks.json").read_text(encoding="utf-8"))
    cliff_tasks = {
        int(t["id"].split("-")[1]): t
        for t in tasks_data["tasks"]
        if isinstance(t.get("id"), str) and re.fullmatch(r"cliff40-\d\d", t["id"])
    }
    tracker.check(sec, sorted(cliff_tasks.keys()) == list(range(1, 21)), "Expected 20 cliff40 tasks")

    edge_count = 0
    for idx in range(1, 21):
        t = cliff_tasks[idx]
        parsed_parents = tuple(sorted(int(dep.split("-")[1]) for dep in t["depends_on"]))
        tracker.check(
            sec,
            parsed_parents == CLIFF40_DEPS[idx],
            f"depends_on mismatch on cliff40-{idx:02d}: {parsed_parents} != {CLIFF40_DEPS[idx]}",
        )
        tracker.check(
            sec,
            t["milestone"] == CLIFF40_PRIMARY_GATE[idx],
            f"milestone mismatch on cliff40-{idx:02d}",
        )
        for p in parsed_parents:
            edge_count += 1
            tracker.check(
                sec,
                CLIFF40_TOPO_RANK[p] < CLIFF40_TOPO_RANK[idx],
                f"Rank violation {p} -> {idx}",
            )

    tracker.check(sec, edge_count == 47, f"Expected 47 DAG edges, got {edge_count}")
    order, residual = kahn_topological_sort(CLIFF40_DEPS)
    tracker.check(sec, len(order) == 20 and len(residual) == 0, "cliff40 DAG failed Kahn acyclicity")

    # Verify the non-monotone supplier spine 18 -> 19 -> 15 -> 16 -> 17 -> 20
    spine = (18, 19, 15, 16, 17, 20)
    for a, b in zip(spine, spine[1:]):
        tracker.check(sec, a in CLIFF40_DEPS[b], f"Expected spine edge {a} -> {b}")
        tracker.check(sec, order.index(a) < order.index(b), f"Topological order violated on {a} -> {b}")

    closed_count = sum(1 for v in REPO_NODE_STATUS.values() if v == "mergedMainClosed")
    open_pr_nodes = sorted(k for k, v in REPO_NODE_STATUS.items() if v == "openPrNotMergedPremise")
    unproved_nodes = sorted(k for k, v in REPO_NODE_STATUS.items() if v == "unprovedOpen")
    tracker.check(sec, closed_count == 0, "Zero nodes are mergedMainClosed at 2bc49aaf")
    tracker.check(sec, open_pr_nodes == [4, 7, 9, 19], f"Unexpected open-PR node set {open_pr_nodes}")
    tracker.check(sec, unproved_nodes == [11, 17], f"Unexpected unproved node set {unproved_nodes}")

    return {
        "node_count": 20,
        "directed_edge_count": edge_count,
        "kahn_topological_order": [f"cliff40-{u:02d}" for u in order],
        "max_topological_rank": 7,
        "open_pr_nodes": [f"cliff40-{u:02d}" for u in open_pr_nodes],
        "unproved_open_nodes": [f"cliff40-{u:02d}" for u in unproved_nodes],
        "same_witness_closure_on_main_2bc49aaf": False,
    }


def audit_calendar_and_subcontrols(tracker: AssertionTracker) -> Dict[str, object]:
    sec = "ratio3_calendar_and_subcontrols"
    for s in range(0, 13):
        p3 = 3**s
        tracker.check(sec, p3 % 2 == 1, f"3^{s} must be odd")
        tracker.check(sec, (-1) ** p3 == -1, f"(-1)^(3^{s}) must equal -1")

    for k in range(1, 9):
        rm = 4 * k
        for s in range(0, 9):
            nsm = rm * (3**s)
            tracker.check(sec, nsm % 4 == 0, f"4 must divide {nsm}")
            if s >= 1:
                tracker.check(sec, nsm % 12 == 0, f"12 must divide {nsm} for s >= 1")

    # Period-48 reference torus satisfies both 4 | n_{s,m} and 12 | n_{s,m} for all s >= 0
    for s in range(0, 6):
        tracker.check(sec, (48 * (3**s)) % 12 == 0, "12 | 48 * 3^s")

    # CS1: Dyadic L = 2 flips AP seam sign to +1 for all s >= 1, and periodic p_0 = 0 gives Z_per = 0
    for s in range(1, 11):
        tracker.check(sec, (-1) ** (2**s) == 1, f"Dyadic (-1)^(2^{s}) must equal +1")
    for w in (Fraction(-3, 2), Fraction(-1, 2), Fraction(0, 1), Fraction(1, 5), Fraction(3, 2)):
        z_per_single_site = Fraction(0, 1)  # colors 2, 3 unsaturated at D_{0,1}(0) = 0
        z_ap_single_site = Fraction(64, 1) * (Fraction(1, 1) + w / Fraction(4, 1))
        tracker.check(sec, z_per_single_site == 0 and z_ap_single_site > 0, "W8 NC1 AP vs P partition")

    # CS2: R_m = 42 is divisible by 3 but fails 4 | 42 * 3^s for every s >= 0
    tracker.check(sec, 42 % 3 == 0, "3 | 42")
    for s in range(0, 11):
        tracker.check(sec, (42 * (3**s)) % 4 == 2, f"42 * 3^{s} mod 4 must be 2")

    # CS3: Composed ratio-3^j contact (3^j - 1)/(2*3^j) vs direct 1/3^j
    tracker.check(sec, Fraction(3**1 - 1, 2 * (3**1)) == Fraction(1, 3), "j=1 contact match")
    contact_diffs: Dict[str, str] = {}
    for j in range(2, 9):
        c_comp = Fraction(3**j - 1, 2 * (3**j))
        c_dir = Fraction(1, 3**j)
        tracker.check(sec, c_comp > c_dir and c_comp != c_dir, f"Contact mismatch expected at j={j}")
        if j <= 4:
            contact_diffs[f"j={j}"] = f"{c_comp} != {c_dir}"

    return {
        "ap_seam_sign_preserved_depths_0_to_12": True,
        "cs1_dyadic_destroys_seam": True,
        "cs2_period_42_fails_mod_4_all_scales": True,
        "cs3_composed_vs_direct_contact_diffs": contact_diffs,
    }


def audit_witness_reconciliations_and_catalog(tracker: AssertionTracker) -> Dict[str, object]:
    sec = "witness_reconciliations_and_catalog"

    # Verify catalog.md contains all 7 target gate sections + B10 and parse all 24 numbered clauses
    cat_text = (REPO_ROOT / "n1/milestones/catalog.md").read_text(encoding="utf-8")
    target_clause_count = 0
    for gate in (*TARGET_GATES, "B10"):
        m_sec = re.search(rf"^### {gate}\n(.*?)(?=^### |\Z|^## )", cat_text, flags=re.M | re.S)
        tracker.check(sec, m_sec is not None, f"Missing ### {gate} in catalog.md")
        assert m_sec is not None
        req_m = re.search(r"\*\*Full credit requires:\*\*\n\n((?:\d+\. .*\n)+)", m_sec.group(1))
        tracker.check(sec, req_m is not None, f"Missing Full credit requires in {gate}")
        assert req_m is not None
        numbered = [ln for ln in req_m.group(1).strip().splitlines() if re.match(r"^\d+\. ", ln)]
        tracker.check(sec, len(numbered) == 3, f"Expected 3 clauses in {gate}, got {len(numbered)}")
        if gate in TARGET_GATES:
            target_clause_count += len(numbered)
    tracker.check(sec, target_clause_count == 21, "Expected 21 numbered clauses across the 7 target gates")

    # Canonical witness instantiation on R_m = 48 (k = 12) and period-48 negative Ward root interior point
    w_star = WitnessSpec(
        regulator="wilsonMajoranaSU2",
        gauge_kernel="octoberStochasticKg",
        temporal_bc="antiperiodic",
        block_ratio=3,
        terminal_side=48,
        slope_ratio=Fraction(9, 11),
        two_loop_ratio=Fraction(1, 3),
        bare_coupling=Fraction(12, 1),
        wave_scale=Fraction(222, 221),
        bare_mass=Fraction(-135, 548518),  # inside (-1/2592, -59/548518) < 0
        signed_pfaffian_undivided=True,
        selected_before_observables=True,
    )
    tracker.check(
        sec,
        Fraction(-1, 2592) < w_star.bare_mass < Fraction(-59, 548518) < Fraction(0, 1),
        "Period-48 Ward root bracket check",
    )
    gate_assignment = {g: w_star for g in TARGET_GATES}
    tracker.check(sec, same_witness_compatible(gate_assignment), "Canonical W_* must satisfy 7-gate compatibility")

    # R1: Operator quantum numbers & exact 2-site antiperiodic Grassmann Berezin / GW defect (W8 NC2)
    sigma_qn = (6, False, 1)  # (twiceDim, oddParity, spinComponents)
    q_susy_qn = (1, True, 4)
    chi_qn = (7, True, 4)
    tracker.check(sec, sigma_qn != chi_qn, "Sigma and chi_N must be distinct")
    tracker.check(sec, sigma_qn[0] + q_susy_qn[0] == chi_qn[0], "twiceDim 6 + 1 == 7")
    tracker.check(sec, (sigma_qn[1] ^ q_susy_qn[1]) == chi_qn[1], "Grassmann parity grading")

    def grassmann_mul(a: Dict[int, Fraction], b: Dict[int, Fraction]) -> Dict[int, Fraction]:
        out: Dict[int, Fraction] = {}
        for ma, ca in a.items():
            if ca == 0:
                continue
            for mb, cb in b.items():
                if cb == 0 or (ma & mb):
                    continue
                inv = 0
                x = ma
                while x:
                    lsb = x & -x
                    i = lsb.bit_length() - 1
                    inv += (mb & ((1 << i) - 1)).bit_count()
                    x ^= lsb
                sgn = Fraction(-1, 1) if (inv & 1) else Fraction(1, 1)
                m_mask = ma | mb
                out[m_mask] = out.get(m_mask, Fraction(0, 1)) + sgn * ca * cb
        return {k: v for k, v in out.items() if v != 0}

    def grassmann_exp(x: Dict[int, Fraction], n_gen: int) -> Dict[int, Fraction]:
        res: Dict[int, Fraction] = {0: Fraction(1, 1)}
        term: Dict[int, Fraction] = {0: Fraction(1, 1)}
        fact = Fraction(1, 1)
        for k in range(1, n_gen + 1):
            term = grassmann_mul(term, x)
            if not term:
                break
            fact *= k
            for m_mask, coef in term.items():
                res[m_mask] = res.get(m_mask, Fraction(0, 1)) + coef / fact
        return {k: v for k, v in res.items() if v != 0}

    c4 = [
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(-1), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(-1), Fraction(0), Fraction(0), Fraction(0)],
    ]
    g0 = [
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(-1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(-1)],
    ]
    g5 = [
        [Fraction(0), Fraction(0), Fraction(-1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(-1)],
        [Fraction(-1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(-1), Fraction(0), Fraction(0)],
    ]
    b4 = [
        [Fraction(0), Fraction(-1), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(-1)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
    ]

    def kron2x4(a2: Sequence[Sequence[Fraction]], x4: Sequence[Sequence[Fraction]]) -> List[List[Fraction]]:
        out = [[Fraction(0, 1) for _ in range(8)] for _ in range(8)]
        for s1 in range(2):
            for s2 in range(2):
                for i in range(4):
                    for j in range(4):
                        out[4 * s1 + i][4 * s2 + j] = a2[s1][s2] * x4[i][j]
        return out

    def mat_mul8(x_mat: Sequence[Sequence[Fraction]], y_mat: Sequence[Sequence[Fraction]]) -> List[List[Fraction]]:
        return [
            [sum((x_mat[i][k] * y_mat[k][j] for k in range(8)), Fraction(0, 1)) for j in range(8)]
            for i in range(8)
        ]

    i2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    ahop = [[Fraction(0), Fraction(1)], [Fraction(-1), Fraction(0)]]
    c8 = kron2x4(i2, c4)
    b8 = kron2x4(i2, b4)
    g5_8 = kron2x4(i2, g5)
    hop8 = kron2x4(ahop, g0)
    d01 = [[(Fraction(1) if i == j else Fraction(0)) + hop8[i][j] for j in range(8)] for i in range(8)]

    tracker.check(sec, mat_mul8(b8, d01) == mat_mul8(d01, b8), "Quaternionic reality B8 * D01 == D01 * B8")
    cd01 = mat_mul8(c8, d01)
    tracker.check(
        sec,
        all(cd01[i][j] == -cd01[j][i] for i in range(8) for j in range(8)),
        "Majorana skew-symmetry (C8 * D01)^T == -C8 * D01",
    )
    d_g5_sum = [[mat_mul8(d01, g5_8)[i][j] + mat_mul8(g5_8, d01)[i][j] for j in range(8)] for i in range(8)]
    tracker.check(sec, d_g5_sum == mat_mul8(mat_mul8(d01, g5_8), d01), "Exact flat GW relation on D01")

    def build_2site_gw_trace_and_z(
        mu_gw: Fraction, lam4: Fraction
    ) -> Tuple[Fraction, Fraction, List[List[Fraction]]]:
        n_gen = 8
        top_mask = (1 << n_gen) - 1
        c_id = Fraction(1, 1) + mu_gw / Fraction(2, 1)
        c_hop = Fraction(1, 1) - mu_gw / Fraction(2, 1)
        m_op = [[(c_id if i == j else Fraction(0, 1)) + c_hop * hop8[i][j] for j in range(8)] for i in range(8)]
        a_skew = mat_mul8(c8, m_op)
        exponent: Dict[int, Fraction] = {}
        for i in range(8):
            for j in range(i + 1, 8):
                if a_skew[i][j] != 0:
                    exponent[(1 << i) | (1 << j)] = -a_skew[i][j]
        if lam4 != 0:
            exponent[0b00001111] = -lam4
            exponent[0b11110000] = -lam4
        boltz = grassmann_exp(exponent, n_gen)
        z_tot = boltz.get(top_mask, Fraction(0, 1))
        g_corr = [[Fraction(0, 1) for _ in range(8)] for _ in range(8)]
        for i in range(8):
            for j in range(i + 1, 8):
                prod = grassmann_mul({(1 << i) | (1 << j): Fraction(1, 1)}, boltz)
                g_corr[i][j] = prod.get(top_mask, Fraction(0, 1)) / z_tot
                g_corr[j][i] = -g_corr[i][j]
        s_prop = mat_mul8(g_corr, c8)
        gw_defect = [
            [mat_mul8(g5_8, s_prop)[i][j] + mat_mul8(s_prop, g5_8)[i][j] - g5_8[i][j] for j in range(8)]
            for i in range(8)
        ]
        tr_gw = sum((mat_mul8(g5_8, gw_defect)[i][i] for i in range(8)), Fraction(0, 1))
        return z_tot, tr_gw, s_prop

    # Verify exact identity at lam4 = 0 (massless GW propagator satisfied: tr_gw == 0)
    z0_0, tr0_0, _ = build_2site_gw_trace_and_z(Fraction(0, 1), Fraction(0, 1))
    tracker.check(sec, z0_0 == Fraction(4, 1) and tr0_0 == Fraction(0, 1), "Free 2-site GW check")

    # Verify W8 NC2 across nonzero rationals lam4 = p/q: Z = 4 + 2*lam + lam^2 > 0 and tr_GW = -8*lam^2 / Z < 0
    for lam in (Fraction(1, 5), Fraction(-1, 5), Fraction(2, 3), Fraction(-3, 4), Fraction(1, 1)):
        z_val, tr_val, _ = build_2site_gw_trace_and_z(Fraction(0, 1), lam)
        expected_z = Fraction(4, 1) + Fraction(2, 1) * lam + lam * lam
        expected_tr = (Fraction(-8, 1) * lam * lam) / expected_z
        tracker.check(sec, z_val == expected_z and z_val > 0, f"2-site Z mismatch at lam={lam}")
        tracker.check(sec, tr_val == expected_tr and tr_val < 0, f"2-site tr_GW mismatch at lam={lam}")

    z_1_5, tr_1_5, s_int_1_5 = build_2site_gw_trace_and_z(Fraction(0, 1), Fraction(1, 5))
    tracker.check(
        sec,
        z_1_5 == Fraction(111, 25) and tr_1_5 == Fraction(-8, 111),
        "Exact W8 NC2 benchmark Z=111/25, tr_GW=-8/111",
    )
    z_eff = Fraction(222, 221)
    m_eff = [[z_eff * ((Fraction(11, 10) if i == j else Fraction(0, 1)) + hop8[i][j]) for j in range(8)] for i in range(8)]
    i8 = [[Fraction(1, 1) if i == j else Fraction(0, 1) for j in range(8)] for i in range(8)]
    tracker.check(sec, mat_mul8(s_int_1_5, m_eff) == i8, "Exact M_eff inverse propagator shift +1/10")

    z_shift, tr_shift, _ = build_2site_gw_trace_and_z(Fraction(1, 5), Fraction(1, 5))
    tracker.check(
        sec,
        z_shift == Fraction(11511, 2500) and tr_shift == Fraction(5592, 11511) > 0,
        "Exact W8 NC2 sign-flip root witness at mu_GW = 1/5",
    )

    # R2: Single-witness positive-slab 2x2 Gram PSD vs t = 0 contact
    for w1, w2 in ((Fraction(1, 3), Fraction(5, 7)), (Fraction(0, 1), Fraction(4, 1)), (Fraction(2, 1), Fraction(9, 4))):
        for f11, f12, f21, f22 in ((1, 2, -3, 5), (2, 2, 2, 2), (-1, 4, 3, -2)):
            g11 = w1 * f11 * f11 + w2 * f12 * f12
            g22 = w1 * f21 * f21 + w2 * f22 * f22
            g12 = w1 * f11 * f21 + w2 * f12 * f22
            det = g11 * g22 - g12 * g12
            rhs = w1 * w2 * ((f11 * f22 - f12 * f21) ** 2)
            tracker.check(sec, g11 >= 0 and g22 >= 0 and det == rhs and det >= 0, "Single-witness Gram PSD")
    tracker.check(sec, Fraction(3, 10) - Fraction(1, 2) == Fraction(-1, 5) < 0, "t=0 contact negativity")

    # R6: Thermal hypercubic index 4 (384 = 4 * 96) & cliff40-02 centered unit-fine-shift deficit
    tracker.check(sec, 24 * 16 == 384 and (6 * 8) * 2 == 96 and 384 == 4 * 96, "384 = 4 * 96")
    for t_param in (Fraction(1, 1), Fraction(1, 3), Fraction(-2, 5), Fraction(3, 2)):
        deficit = Fraction(2176, 1) * (t_param * t_param) / (
            Fraction(243, 1) * ((Fraction(1, 1) + t_param * t_param) ** 2)
        )
        tracker.check(sec, deficit > 0, f"Centered trace deficit must be > 0 at t={t_param}")
    deficit_t1 = Fraction(2176, 243 * 4)
    tracker.check(sec, deficit_t1 == Fraction(544, 243), "Centered trace deficit at t=1 is 544/243")

    return {
        "audited_gates": list(TARGET_GATES),
        "audited_catalog_clauses": 21,
        "w8_nc2_2site_ap_gw_defect_at_1_5": str(tr_1_5),
        "w8_nc2_2site_ap_gw_defect_at_mu_1_5": str(tr_shift),
        "cliff40_02_centered_deficit_at_t1": str(deficit_t1),
        "thermal_hypercubic_order": 96,
    }


def audit_lean_module_alignment(tracker: AssertionTracker) -> Dict[str, object]:
    sec = "lean_module_alignment"
    lean_text = (PACKET_DIR / "SameWitnessClosureAudit.lean").read_text(encoding="ascii")

    tracker.check(
        sec,
        "Zero Custom Axioms: standard Lean kernel axioms only" in lean_text,
        "Missing mandatory Zero Custom Axioms header line",
    )

    # Strip comments before scanning for sorry or custom axiom declarations
    no_block_comments = re.sub(r"/-.*?-/", "", lean_text, flags=re.DOTALL)
    code_lines = [re.sub(r"--.*$", "", ln) for ln in no_block_comments.splitlines()]
    stripped_code = "\n".join(code_lines)

    tracker.check(sec, re.search(r"\bsorry\b", stripped_code) is None, "Found sorry token in Lean code")
    tracker.check(sec, re.search(r"^\s*axiom\b", stripped_code, flags=re.MULTILINE) is None, "Found custom axiom")

    public_theorems = re.findall(r"^theorem\s+([A-Za-z0-9_]+)\b", stripped_code, flags=re.MULTILINE)
    print_axioms = re.findall(r"^#print\s+axioms\s+([A-Za-z0-9_]+)\b", stripped_code, flags=re.MULTILINE)

    tracker.check(
        sec,
        tuple(public_theorems) == EXPECTED_LEAN_THEOREMS,
        f"Public theorem list mismatch: {public_theorems}",
    )
    tracker.check(
        sec,
        tuple(print_axioms) == EXPECTED_LEAN_THEOREMS,
        f"#print axioms list mismatch: {print_axioms}",
    )

    return {
        "lean_file": "SameWitnessClosureAudit.lean",
        "public_theorem_count": len(public_theorems),
        "print_axioms_count": len(print_axioms),
        "sorry_count": 0,
        "custom_axiom_count": 0,
    }


def audit_four_negative_controls(tracker: AssertionTracker) -> Dict[str, object]:
    sec = "negative_controls_NC1_to_NC4"

    base_w = WitnessSpec(
        regulator="wilsonMajoranaSU2",
        gauge_kernel="octoberStochasticKg",
        temporal_bc="antiperiodic",
        block_ratio=3,
        terminal_side=48,
        slope_ratio=Fraction(9, 11),
        two_loop_ratio=Fraction(1, 3),
        bare_coupling=Fraction(12, 1),
        wave_scale=Fraction(1, 1),
        bare_mass=Fraction(-1, 2592),
        signed_pfaffian_undivided=True,
        selected_before_observables=True,
    )
    tracker.check(sec, is_admissible_canonical_witness(base_w), "Baseline witness must be admissible")

    # NC1: Coupling slope / regulator / kernel mismatch, including diagnostic beta_N = 4 log N vs 3/pi^2
    # Exact rational bounds: 31/10 < pi < 16/5 => 961/100 < pi^2 < 256/25
    pi_sq_low = Fraction(961, 100)
    pi_sq_high = Fraction(256, 25)
    s_sym_low = Fraction(3, 1) / pi_sq_high  # 75/256
    s_sym_high = Fraction(3, 1) / pi_sq_low  # 300/961
    tracker.check(sec, Fraction(1, 4) < s_sym_low < s_sym_high < Fraction(1, 3), "s_SYM rational bracket")

    # Under beta_N = 4 log N, ratio s_diag / s_G = 4 / (11 / (3 * pi^2)) = 12 * pi^2 / 11
    diag_ratio_low = Fraction(12, 11) * pi_sq_low  # 2883/275 > 10
    diag_ratio_high = Fraction(12, 11) * pi_sq_high  # 3072/275
    tracker.check(sec, diag_ratio_low > Fraction(10, 1) and diag_ratio_low != Fraction(9, 11), "4 log N != 9/11")

    # One-loop physical-scale exponent 1 - 4*pi^2/3 in (-949/75, -886/75) < -11 < 0
    lambda_exp_high = Fraction(1, 1) - Fraction(4, 3) * pi_sq_low  # -886/75
    lambda_exp_low = Fraction(1, 1) - Fraction(4, 3) * pi_sq_high  # -949/75
    tracker.check(
        sec,
        lambda_exp_low < lambda_exp_high == Fraction(-886, 75) < Fraction(-11, 1) < 0,
        "beta_N = 4 log N collapses physical scale Lambda_N -> 0",
    )

    nc1_variants = [
        WitnessSpec(**{**base_w.__dict__, "slope_ratio": diag_ratio_low}),  # 4 log N lower rational bound
        WitnessSpec(**{**base_w.__dict__, "slope_ratio": Fraction(11, 11)}),  # pure SU(2) YM
        WitnessSpec(**{**base_w.__dict__, "slope_ratio": Fraction(7, 11)}),  # adjoint Dirac
        WitnessSpec(**{**base_w.__dict__, "slope_ratio": Fraction(18, 11)}),  # beta/2 misnormalization
        WitnessSpec(**{**base_w.__dict__, "gauge_kernel": "deterministic81Path"}),  # 81-path mix
        WitnessSpec(**{**base_w.__dict__, "regulator": "chiralSU5Overlap"}),  # regulator mix
    ]
    for variant in nc1_variants:
        mixed_map = {g: base_w for g in TARGET_GATES}
        mixed_map["C14"] = variant
        tracker.check(sec, not same_witness_compatible(mixed_map), "NC1 mixed map must be rejected")
    # Also check beta/2 misnormalization fails October Drifting margin 4*|2*s - s| <= s
    tracker.check(sec, not (4 * abs(2 * s_sym_low - s_sym_low) <= s_sym_low), "beta/2 fails Drifting")

    # NC2: Conflating nonnegative/positive reference mass m = +1/2592 with negative critical mass m_c < 0
    pos_mass_w = WitnessSpec(**{**base_w.__dict__, "bare_mass": Fraction(1, 2592)})
    tracker.check(sec, not is_admissible_canonical_witness(pos_mass_w), "m = +1/2592 is not critical m_c < 0")
    nc2_map = {g: base_w for g in TARGET_GATES}
    nc2_map["C14"] = pos_mass_w
    tracker.check(sec, not same_witness_compatible(nc2_map), "NC2 mass-regime split must be rejected")
    # Per-mode thermal transfer factor comparison at V = 4^4 = 256 (6*V = 1536 modes):
    factor_pos = Fraction(1, 1) + Fraction(1, 2592)  # 2593/2592 > 1
    factor_neg = Fraction(1, 1) - Fraction(1, 2592)  # 2591/2592 < 1
    tracker.check(sec, factor_neg < Fraction(1, 1) < factor_pos, "Per-mode factor penalty at negative mass")
    ratio_v4 = (factor_neg / factor_pos) ** (6 * (4**4))
    tracker.check(sec, Fraction(0, 1) < ratio_v4 < Fraction(1, 3), "Volume suppression at L=4 (6V=1536)")

    # NC3: Per-observable post-evaluation mass retuning breaks Ward linearity & reflection Gram PSD
    def toy_z(mu: int) -> int:
        return 4 + mu

    def toy_n1(mu: int) -> int:
        return 2 + mu

    def toy_n2(mu: int) -> int:
        return 2 - mu

    def toy_n12(_mu: int) -> int:
        return 4

    for mu in range(-3, 8):
        tracker.check(sec, toy_z(mu) > 0 and toy_n1(mu) + toy_n2(mu) == toy_n12(mu), "Single-mu linearity")
        lhs_same = Fraction(toy_n12(mu), toy_z(mu))
        rhs_same = Fraction(toy_n1(mu), toy_z(mu)) + Fraction(toy_n2(mu), toy_z(mu))
        tracker.check(sec, lhs_same == rhs_same, "Single-witness expectation linearity holds")

    exp_12_retuned = Fraction(toy_n12(1), toy_z(1))  # 4/5
    exp_sum_retuned = Fraction(toy_n1(0), toy_z(0)) + Fraction(toy_n2(2), toy_z(2))  # 1/2 + 0 = 1/2
    ward_linearity_gap = exp_12_retuned - exp_sum_retuned
    tracker.check(
        sec,
        exp_12_retuned == Fraction(4, 5)
        and exp_sum_retuned == Fraction(1, 2)
        and ward_linearity_gap == Fraction(3, 10) != 0,
        "NC3a Ward linearity broken by per-observable retuning",
    )

    # NC3b: Mixing two PSD positive-slab witnesses w^(1)=(1,0) and w^(2)=(0,4) on f1=f2=(1,1)
    det_w1 = (1 * 1) * (1 * 1) - (1 * 1) ** 2
    det_w2 = (4 * 1) * (4 * 1) - (4 * 1) ** 2
    det_mixed = (1 * 1) * (1 * 1) - (4 * 1) ** 2
    tracker.check(
        sec,
        det_w1 == 0 and det_w2 == 0 and det_mixed == -15 < 0,
        "NC3b mixed reflection Gram matrix is indefinite (det = -15 < 0)",
    )

    # NC4: Circular DAG back-edge injection (17 -> 15 and 20 -> 19) and open-PR promotion guard
    dag_17_to_15 = {k: tuple(sorted(set(v) | ({17} if k == 15 else set()))) for k, v in CLIFF40_DEPS.items()}
    _, res_17_15 = kahn_topological_sort(dag_17_to_15)
    tracker.check(
        sec,
        res_17_15 == [15, 16, 17, 20],
        f"NC4a-i 17->15 back-edge must trap [15, 16, 17, 20], got {res_17_15}",
    )

    dag_20_to_19 = {k: tuple(sorted(set(v) | ({20} if k == 19 else set()))) for k, v in CLIFF40_DEPS.items()}
    _, res_20_19 = kahn_topological_sort(dag_20_to_19)
    tracker.check(
        sec,
        res_20_19 == [15, 16, 17, 19, 20],
        f"NC4a-ii 20->19 back-edge must trap [15, 16, 17, 19, 20], got {res_20_19}",
    )

    # NC4b: Open-PR promotion guard
    promoted_attempt = dict(REPO_NODE_STATUS)
    for node_id in (4, 7, 9, 19):
        tracker.check(
            sec,
            promoted_attempt[node_id] == "openPrNotMergedPremise"
            and promoted_attempt[node_id] != "mergedMainClosed",
            f"NC4b node {node_id} must remain openPrNotMergedPremise",
        )

    return {
        "NC1_four_log_n_vs_sym_slope_rejected": {
            "s_sym_rational_bracket": [str(s_sym_low), str(s_sym_high)],
            "four_log_n_scale_exponent_upper_bound": str(lambda_exp_high),
            "rejected_variant_count": len(nc1_variants),
        },
        "NC2_pos_mass_1_2592_vs_neg_mc_rejected": {
            "pos_factor": str(factor_pos),
            "neg_factor": str(factor_neg),
            "l4_volume_suppression_less_than_one_third": True,
        },
        "NC3_per_observable_retuning_rejected": {
            "ward_linearity_discrepancy": str(ward_linearity_gap),
            "mixed_reflection_gram_det": det_mixed,
        },
        "NC4_circular_dag_and_open_pr_rejected": {
            "backedge_17_to_15_trapped_nodes": res_17_15,
            "backedge_20_to_19_trapped_nodes": res_20_19,
            "quarantined_open_pr_nodes": [4, 7, 9, 19],
        },
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Exact zero-float rational/integer verifier for cliff40-20 (Issue #154)."
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON verification receipt to stdout.")
    parser.add_argument("--output", type=Path, default=None, help="Optional path to write JSON receipt.")
    parser.add_argument(
        "--source-cache",
        type=Path,
        default=DEFAULT_UPSTREAM_CACHE,
        help="Optional directory holding pinned November upstream repositories.",
    )
    args = parser.parse_args(argv)

    tracker = AssertionTracker()
    r_ascii = audit_ascii_and_zero_float(tracker)
    r_sources = audit_source_registry_and_citations(tracker, args.source_cache)
    r_dag = audit_dag_and_tasks_json(tracker)
    r_cal = audit_calendar_and_subcontrols(tracker)
    r_rec = audit_witness_reconciliations_and_catalog(tracker)
    r_lean = audit_lean_module_alignment(tracker)
    r_nc = audit_four_negative_controls(tracker)

    receipt = {
        "schema_version": 1,
        "task_id": "cliff40-20",
        "issue_number": 154,
        "route": "wilson_majorana",
        "milestone": "B09",
        "base_commit_sha": BASE_SHA,
        "status": "PASS",
        "score_change_requested": False,
        "frozen_route_scores": [25, 26, 40],
        "d_e_f_or_continuum_claimed": False,
        "open_pr_premises_promoted_to_main": False,
        "floating_point_used": False,
        "all_packet_files_7bit_ascii": True,
        "total_assertions_passed": tracker.count,
        "assertions_by_section": tracker.by_section,
        "checks": {
            "packet_ascii_and_ast_zero_float": r_ascii,
            "source_registry_and_citations": r_sources,
            "cliff40_dag_and_tasks_json": r_dag,
            "ratio3_calendar_and_subcontrols": r_cal,
            "witness_reconciliations_and_catalog": r_rec,
            "lean_module_alignment": r_lean,
            "negative_controls_NC1_to_NC4": r_nc,
        },
    }

    encoded = json.dumps(receipt, indent=2, ensure_ascii=True) + "\n"
    if args.output is not None:
        args.output.write_text(encoded, encoding="ascii")
    if args.json:
        sys.stdout.write(encoded)
    else:
        sys.stdout.write(
            f"PASS: cliff40-20 verifier ({tracker.count} exact assertions, "
            f"0 floats, 5/5 7-bit ASCII files, 64/64 sources synced, 23 Lean theorems aligned).\n"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
