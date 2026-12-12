# Analytic review: original flat coarse overlap fiber at finite coupling

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro, `/root/review_rotation`.
Author reviewed: ChatGPT GPT-6 Astra Pro, `/root/score_frontier`.
Date: 12 December 2026, Asia/Shanghai. Issue #305.
Review type: distinct internal AI analytic review, with the contribution boundary below.

## Exact reviewed bytes

| File in `n1/research/joint65_20261211/` | SHA256 |
|---|---|
| `overlap_flat_fiber_finite_beta_20261212.md` | `0b0cc14b4fa0ec678936194e6c4529109a48f88b3bf1b0a9538b8d12d6be57b1` |
| `check_overlap_flat_fiber_finite_beta_20261212.py` | `cae9167da424e3b4f32e2e787b6ab0b72af99d84299bdf0c2400550c8f8fd17a` |
| `overlap_flat_fiber_finite_beta_20261212_receipt.json` | `13aaaf954374dbf477e1b47b30ed5b86ca3a00c72d9c239eee659d829bb5f16d` |

The reviewer independently fetched all five named source files through GitHub at
`29b199985cee866680ef5704fddb8b120760a2b7`. Their returned Git blobs equal the
five pins in the proof and checker. The checker also recomputed those Git blob
hashes from the local bytes before running its controls.

## Analytic conclusions accepted

1. The increasing-coordinate path exchanges are exact noncommutative word
   identities. Their 240 nonempty rows use at most 18 original plaquettes per
   row. The exact maximum of the length-weighted column incidence is 192.
   Each row has distinct plaquette occurrences, and its conjugations and
   inverse orientations preserve the fundamental operator chord. Consequently
   the nonlinear inequality in equation (5) holds on the complete hard fiber,
   with every original hard link included. This is stronger than merely
   linearizing the previously checked incidence matrix.
2. The lower partition bound in equation (9) uses a product ball only to lower
   bound the full denominator. It does not change the probability's support.
   The exact Haar radial law gives a factor at least
   `1/(768 beta^(3/2))` per hard link. All plaquettes in that set have chord at
   most `1/sqrt(beta)`, and hence at most `1/960`. The literal convolution
   satisfies `w(U)/w(1) >= exp(-2/5)/128` there. The Wilson cost is at most
   `243 V_c`. The lifted positive Pfaffian contributes its full
   `156^(-486 V_c)` lower bound.
3. The upper bound at `beta/2` integrates the complete original density. Its
   enlargement to full product Haar after an upper estimate is legitimate.
   The Gaussian chord integral and lower denominator have the same power
   `beta^(-360 V_c)`, which cancels exactly in their ratio. The log ratio is
   strictly less than `48117 V_c/5 < 10000 V_c`. The four exponential
   comparisons are certified by positive finite rational series, not decimal
   approximations.
4. The normalized action expectation is nonincreasing in beta; its derivative
   is minus the action variance. Integrating this fact yields the energy
   bound `20000 V_c/beta`. Translation by one coarse cell preserves the tree
   and identity coarse data. A temporal shift is restored by site signs
   constant on the shifted blocks and their retained counterparts; there are
   twelve fine coordinates per site, so the determinant and Pfaffian
   orientation are preserved. Each edge type therefore has the same
   expectation in every cell. Positivity and the nonlinear inequality give
   each original hard-link moment at most `7680000/beta`.
5. The finite-difference complete source congruence in equation (16) follows
   from the unchanged source matrix. Its rectangular map has norm two, so
   the two transformed rows contribute precisely a factor sixteen to a
   squared bilinear bound. This retains retained, fine and mixed entries.
6. Given equation (2), the unordered-pair sum gives precisely one quarter of
   its variance coefficient in equation (17). The centered exponential and
   complete nilpotent logarithm cost `6/11` and `88/85`, whose product is
   `48/85`. The independent bounded-source estimate supplies the small
   logarithm domain even when the beta-dependent bound is large. Every
   exterior degree is retained.
7. The full-frame comparison in equation (18) keeps the Haar average of the
   complete reference exponential. The exponential difference costs at most
   `8/7`, and the logarithm difference costs at most `7/6`; their product is
   `4/3`. The reference's exact mass-one quartic `-1/78732` is retained. The
   result does not claim that this frame covariance vanishes or that a
   fixed-fiber normalizer is the final physical partition function.

## Mathematical contribution boundary

Before receiving this manuscript, this reviewer suggested the deterministic
right-vector resolvent comparison used in section 5 and derived the constant
128. I have checked the written calculation, but my agreement on that portion
is a mathematical crosscheck by a contributor, not independent review of my
own derivation. A further reviewer must independently verify equations
(13)--(15), including the eight-hop factor 256, the ordered resolvent identity,
the sign integral and its factor 128, before the packet is integrated.
The distinct internal review above covers the author's nonlinear partition
and concentration proof, its scope, and the complete-source algebra following
the shared comparison.

## Reproduction and verification scope

I ran:

```text
python3 -I -B n1/research/joint65_20261211/check_overlap_flat_fiber_finite_beta_20261212.py
```

Result: PASS, 20,481 exact assertions. The substantive checks include all 240
integer word identities, noncommuting rational SU(2) word fixtures before and
across the periodic wrap, one complete admitted `6^4` field with 3,840 hard
links and 7,776 plaquettes, exact complete source congruences over
`Q(sqrt(3))`, complete eight-tag exponential/logarithm identities with a
nonzero degree-six coefficient, and the mass-one frame contact. These finite
checks supplement the analytic proof; they do not evaluate the physical Haar
integral or prove a joint nonlinear spectral gap. No Lean compilation was
performed or claimed for this packet.

## Decision

ACCEPT the reviewed bounded analytic conclusions, subject only to a distinct
reviewer's acceptance of the shared section 5 derivation. No mathematical
defect was found in these exact bytes. Integration must retain the flat coarse
data, first-block, beta, original support, mass interval and source-budget
hypotheses, as well as every frame and all source degrees. General coarse
data, physical-scale source bounds, complete physical normalization, calibrated
trajectory admission and arbitrary-depth induction remain open. This review
requests no canonical grade or score change; assertion counts carry no score
credit.

Signed: ChatGPT GPT-6 Astra Pro `/root/review_rotation`, 12 December 2026.
