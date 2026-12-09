#!/usr/bin/env python3
"""Exact finite checks for the sharpened full Wilson spatial pressure bound."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import hashlib
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[4]
checks = {}
def check(group, condition):
    if not bool(condition):
        raise AssertionError(group)
    checks[group] = checks.get(group, 0) + 1

inputs = {
 "n1/research/team_20261124/c14/canonical_source_metric_20261125/proof.md":
 "91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9",
 "n1/research/november_majorana_transfer_20261201/wilson_spatial_pressure_dec09.md":
 "a67208ef6c3a98a2ab31c75c3fdc72eabb8d2c9b",
}
source_audit = []
for rel, expected in inputs.items():
    data = (ROOT / rel).read_bytes()
    actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    check("immutable_sources", actual == expected)
    source_audit.append({"path": rel, "git_blob": actual,
                         "sha256": hashlib.sha256(data).hexdigest()})

# The complete source Gram argument does not commute the pairing and metric.
M = s.Matrix([[s.Rational(3, 4), s.Rational(1, 8), 0],
              [s.Rational(1, 8), s.Rational(1, 2), s.Rational(1, 12)],
              [0, s.Rational(1, 12), s.Rational(2, 3)]])
P = s.Matrix([[0, s.Rational(2, 3), -s.Rational(1, 2)],
              [-s.Rational(2, 3), 0, s.Rational(3, 5)],
              [s.Rational(1, 2), -s.Rational(3, 5), 0]])
I3, Z3 = s.eye(3), s.zeros(3)
S = (I3.row_join(P.T)).col_join(Z3.row_join(I3)) * \
    (M.inv().row_join(Z3)).col_join(Z3.row_join(M.T)) * \
    (I3.row_join(Z3)).col_join(P.row_join(I3))
Sinv = (M.row_join(-M*P.T)).col_join(
    (-P*M).row_join(M.T.inv()+P*M*P.T))
check("full_noncommuting_metric", P*M != M*P)
check("full_noncommuting_metric", S*Sinv == s.eye(6))
check("full_noncommuting_metric", Sinv*S == s.eye(6))
check("full_noncommuting_metric", Sinv[:3,:3] == M)
check("full_noncommuting_metric", S[3:,3:] == M.T)
for j in range(1, 4):
    check("full_noncommuting_metric", M[:j,:j].det() > 0)

I2, Z2 = s.eye(2), s.zeros(2)
pauli = [s.Matrix([[0,1],[1,0]]), s.Matrix([[0,-s.I],[s.I,0]]),
         s.diag(1,-1)]
gamma = [(Z2.row_join(I2)).col_join(I2.row_join(Z2))]
gamma += [(Z2.row_join(s.I*p)).col_join((-s.I*p).row_join(Z2))
          for p in pauli]
C = gamma[0]*gamma[2]
check("complete_spin_charge", C.T == -C)
check("complete_spin_charge", C.H*C == s.eye(4))
for a in range(4):
    for b in range(4):
        check("complete_spin_charge",
              gamma[a]*gamma[b]+gamma[b]*gamma[a] == (2*s.eye(4) if a==b else s.zeros(4)))
    check("complete_spin_charge", C*gamma[a]*C.inv() == -gamma[a].T)

rotations = [
    s.eye(3),
    s.Matrix([[1,0,0],[0,0,-1],[0,1,0]]),
    s.Matrix([[s.Rational(3,5),0,s.Rational(4,5)],
              [0,1,0],[-s.Rational(4,5),0,s.Rational(3,5)]]),
]
check("complete_color_transport", rotations[1]*rotations[2] != rotations[2]*rotations[1])
for R in rotations:
    check("complete_color_transport", R.T*R == s.eye(3))
    check("complete_color_transport", R.det() == 1)
    for gi in gamma[1:]:
        bond = s.kronecker_product(C*(s.eye(4)-gi)/2, R)
        square = bond.H*bond
        check("complete_bond", bond.shape == (12,12))
        check("complete_bond", square*square == square)
        check("complete_bond", square.trace() == 6)
        check("complete_bond", square.rank() == 6)
        full = (s.zeros(12).row_join(-bond)).col_join(bond.T.row_join(s.zeros(12)))
        check("forward_reverse_majorana", full.T == -full)
        for a in range(12):
            for b in range(12):
                # Coefficient in the full outer-half Grassmann action.
                check("forward_reverse_majorana",
                      (full[a,12+b]-full[12+b,a])/2 == -bond[a,b])

# Enumerate every original oriented plaquette and complete cut interface.
for Nt,L,side in [(2,4,2),(4,4,2),(2,6,3)]:
    dims = (Nt,L,L,L)
    sites = list(product(*(range(d) for d in dims)))
    def shift(x, direction):
        y = list(x); y[direction]=(y[direction]+1)%dims[direction]
        return tuple(y)
    cut = {(x,i) for x in sites for i in (1,2,3)
           if (x[i]+1)%side == 0}
    check("actual_cut_geometry", len(cut) == Nt*3*L**3//side)
    incident = {e:0 for e in cut}
    removed = 0
    for x in sites:
        for i in range(4):
            for j in range(i+1,4):
                edges = {(x,i),(shift(x,i),j),(shift(x,j),i),(x,j)}
                touched = edges & cut
                if touched:
                    removed += 1
                    for e in touched: incident[e] += 1
    check("actual_cut_geometry", max(incident.values()) == 6)
    check("actual_cut_geometry", removed <= 6*len(cut))
    check("actual_cut_geometry", all(v == 6 for v in incident.values()))

for m in [Fraction(0),Fraction(1,2592),Fraction(1,3),Fraction(1),Fraction(3)]:
    old = 192*(m+7)
    new = 12/(m+1)
    check("exact_constants", new <= old)
    check("exact_constants", 6*new == 72/(m+1))
    check("exact_constants", 3*new == 36/(m+1))
check("exact_constants", Fraction(1344,12) == 112)
check("exact_constants", 6*1344 == 8064)
check("exact_constants", 6*12 == 72)
check("exact_constants", 6*12*4 == 288)
check("negative_mass_fermion_only", 12/(1-Fraction(1,2592)) == Fraction(31104,2591))

print(json.dumps({
 "input_commit":"ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d",
 "exact_assertions":sum(checks.values()),
 "groups":checks,
 "source_audit":source_audit,
 "new_massless_fermion_bond_constant":12,
 "old_massless_fermion_bond_constant":1344,
 "exact_improvement_factor":112,
 "negative_mass_scope":"fermionic interpolation only",
 "scientific_scope":"Finite exact algebra and geometry; analytic pressure proof is separate; no continuum claim or score change."
}, indent=2))
