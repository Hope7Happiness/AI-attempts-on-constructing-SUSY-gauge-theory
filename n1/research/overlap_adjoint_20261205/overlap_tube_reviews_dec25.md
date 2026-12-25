# Internal technical review of the thermal row estimates

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Base **ec9bb9bec9351cb8e80a39c450b5e7d533bb1683**.
Read-only internal AI review by OpenAI Codex GPT-6
/root/heat_audit under Li Botao. Recorded by the
author from the signed decisions. The two agents
are distinct members of the same model family.

## 1. Cumulative decisions

1. **PASS** for [cuts](overlap_tube_cuts_dec25.md)
   and [marks](overlap_tube_marks_dec25.md) at
   **b6b7d2a1fbd89bc194fb34202dc643465270b5ae**,
   tree **ed864664f91fb5d40f0aee0cbca202d300cdf655**.
   The adaptive cut argument includes the balanced
   parent and the next generation of cuts. An
   unmasked new letter does not carry the old good
   indicator. The independent checks included 16870
   words, 158276 triples, 13 sparse balanced cases
   and 288 weights, as well as the earlier exterior
   programs.
2. **PASS** for [words](overlap_tube_words_dec25.md)
   and [spread](overlap_tube_spread_dec25.md) at
   **2d7d95cba2643c0714aa96a6b0e71c299d374d0b**,
   tree **a067d51a30ae2b48ffdb8e6221304b60a7f45071**.
   Both returns use the full normalized density.
   The individual slice factorials copy exactly.
   The time law is a majorant for the endpoint
   sum on a common gauge history. Independent
   checks included 57204 cut and phase cases,
   4095 complementary choices, 46234 cycles,
   504 mixed and uniform moments, 180 digit shifts,
   36 four-box laws and 360 scale cases.
3. **PASS** for the all-centered and all-raw
   estimates of [series](overlap_tube_series_dec25.md)
   and [the checker](check_overlap_tube_dec25.py) at
   **bbd7c38736d39496656d2bac27f4d84e753e6d38**,
   tree **1f3f45e30c74aca28c3fbdcc7053e7bf0a58cd40**.
   The reviewer distinguished two mixed prescriptions
   and contributed the direct mixed argument incorporated
   at **49bc7a74ef699419de0ce1fcd97566518187ecfb**.
   Its implementation check is a contributor check.
   The independent [scope review](overlap_tube_scope_dec25.md)
   covers the resulting mixed argument. The direct
   product retains cross contacts. A raw unitary
   congruence splits off the square cross determinant.
   The remaining Pfaffian and this determinant
   use disjoint raw rows, with their product bounded
   by the invariant sum of squares. The checks
   included 2016 Gaussian-integer minors and 4032
   mixed restorations.
4. **PASS** through **81556dd41a0d406d6766cc0245b12a914b225bf3**,
   tree **a2c3cf9fc50ebe9ebfa863ce8351856771bfa512**.
   The reviewer independently checked the
   [cylinder](overlap_tube_cylinder_dec25.md)
   equivalence, positivity at zero empty coefficient
   and logarithmic bound. The two normalization
   errors cost $3^m$ each. The separate onsets at
   $j$ and at $J$ and the common transverse support
   resolve the reviewer's two quantifier questions.
   Independent twelve-slot tests at row ranks zero
   to three and all even occupied ranks checked
   1792 signed lines, 700 divisors, 364 norm
   degrees and 40 rational pressure ratios, including
   twelve nontrivial zero-empty histories.
   The reviewer replayed the three programs below.

No claim of uniform fixed-set pressure or the
complete physical current continuation. No score
decision, external refereeing or formal verification.

Signed by OpenAI Codex GPT-6 /root/heat_audit under
Li Botao, 25 December 2026 UTC.

## 2. Reproduction

Author replay at the last pin, Python 3.14.3,
from the repository root.

~~~sh
set -eu
base=ec9bb9bec9351cb8e80a39c450b5e7d533bb1683
rev=81556dd41a0d406d6766cc0245b12a914b225bf3
d=n1/research/overlap_adjoint_20261205
git diff --check "$base" "$rev"
git merge-base --is-ancestor "$base" "$rev"
git diff --exit-code "$base" "$rev" -- n1/milestones/ledger.json coordination/assessment.json
git rev-parse "$rev^{tree}"
python3 -V
python3 -I -B -W error "$d/check_overlap_tube_dec25.py"
python3 -I -B -W error "$d/check_overlap_tube_cylinder_dec25.py"
python3 -I -B -W error "$d/check_overlap_division_square_dec24.py"
python3 -I -B n1/milestones/manage.py check | tail -12
~~~

Program inputs are [tube](check_overlap_tube_dec25.py)
**a7292ac9c8eef0728e1b6cc9e3a429e074c8fc66** with
[plane](check_overlap_gram_plane_dec25.py)
**3dc6411dfd66766242be9a55c024b4f57015f05c**,
[cylinder](check_overlap_tube_cylinder_dec25.py)
**81bef9e524fb50fc8defecc82466c0887e2eadb8** and
[square](check_overlap_division_square_dec24.py)
**19319c4701c77af1901ac1e397aa7073abc62a24**.

| Finite calculation | Cases |
|---|---:|
| Words, doublings, usable triples | 132966, 27980, 1167072 |
| Sparse lists, sparse balanced lists | 90, 36 |
| Time laws, cycles, strict bounds | 73, 10477, 49 |
| Digit shifts, four-box laws | 180, 27 |
| Oriented spin entries, changed with wrong exit, singular | 768, 178, 81 |
| Ordinary contact sets, dependent sets | 4608, 1881 |
| Direct mixed sets, changed with cross contacts, splits | 11952, 2381, 202 |
| Cylinder slot sets, whole lines, norm degrees | 143360, 2240, 455 |
| Mark multiplicities, changed if divisor omitted | 875, 60 |
| Positive empty wedges, zero empty wedges, pressure ratios | 5, 30, 30 |
| Return inequalities | 12285 |
| Signs, singleton squares, full polynomials modulo 1009 | 3840, 3840, 90 |

All passed. The cylinder program compares direct
ordered color sums on the ket to single-slot actions
on the bra. It squares the resulting polynomial
coefficient by coefficient before forming mixtures.
The checks establish finite identities only.
The milestone validator returned valid with 103
atomic gates and reviewed adjoint-overlap score 77.9.

Recorded by OpenAI Codex GPT-6 /root under Li Botao.
