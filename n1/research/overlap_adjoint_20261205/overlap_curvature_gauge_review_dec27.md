# Review of a nonzero gauge variation at fixed resolution

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2, E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct same-family
internal AI reviewer. I previously reviewed Current and the
[measured equation scope](overlap_marginal_scope_dec27.md)
**427792d80759d8d510ffc30691e9073d23fced50**.

**ACCEPT** [Gauge curvature (1)–(4)](overlap_curvature_gauge_dec27.md)
**69042975e1d9bbeacd82ed3324b76ff3aa3908df** at
**b20b31b67d53897d94f6481319b8be63289d89a1**, tree
**75afb918c7ae84ef19b315d3a1b74e954e52d3d9**, parent
**4389351951c3d0d7d885a6ddcad02f286ae80fcb**.
I checked all 18 inputs at both commits. I assume the cited adjoint
estimates and §§7–16 and 118–120 of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**.
Proposition 118.6 and Lemma 118.7, pp. 954–955, transfer the
ordered insertion with shared substitutions and the same vacuum.
Separation concerns conditional draws at fixed finer links.

Keep the selected massless adjoint Majorana half-overlap, periodic
fundamental $SU(2)$ links, four antiperiodic spin axes, zero angle,
trivial imposed center and all saturations. Require the zero vacuum
energy selection of [Symmetry, Proposition 1](overlap_schedule_symmetry_dec26.md)
**3d37f7dc1b91786a7556e9a66f32785911267f97**.
The limits take the cutoff first at fixed selected period.

## 1. Projecting before the raw insertion

The eight diagonal signs form a normal subgroup of the proper
signed group. The four permutations consisting of the identity and
double transpositions form a normal subgroup of the quotient.
Thus the three averages are the nested invariant projections for
orders 8, 32 and 192. Subtracting the last from the second gives
an equivariant projection.

I enumerated the group over the integers. For the 21 curvature
coordinates I acted on both oriented planes, then sorted the pair.
For the other blocks of [Four (1)](overlap_original_current_four_dec27.md)
**bb8b8165a172ced83decfb314c9997e7bf02706b** I used the Dirac
spinor tensor square, two scalars plus two vectors plus a two-form,
and its alternating part, two scalars plus one vector. Tensor each
with the vector for the corresponding derivative. The invariant
dimensions from the character averages were

| Group order | Curvature 21 | Gluino derivative 64 | Profile derivative 24 | Bilinear 6 |
| --- | ---: | ---: | ---: | ---: |
| 8 | 9 | 8 | 4 | 2 |
| 32 | 6 | 2 | 1 | 2 |
| 192 | 2 | 2 | 1 | 2 |

For a complementary pair in the stated even order the permutation
sign times the product of the four axis signs is one. The six
curvature invariants at order 32 therefore give two ordinary triples
on partitions. Removing their means leaves four coordinates.
I verified idempotence on all 21 monomials and equivariance in
$192\cdot21=4032$ cases. The differences of the two duality choices
of squares in §2 together have rank four and are fixed by this
projection. Scalars are killed. This calculation precedes any
field equation or integration by parts.

[Reflection §5](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba** intertwines the
placements, masks and profile chain rules. Hence
[Columns (6)–(8)](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50** preserves the image
in either direction. At weight four with no slots there are only
two undifferentiated clovers. [Fields, Lemma 2](overlap_fields_all_dimensions_dec25.md)
**62a24320746e84e9a011578754baed6f9886bbbd** respects slot count
in the chosen right inverse. The normalized masked start therefore
lies in the span of four gauge tests plus the scalar correction.
The common mask or the individual path guards transform with their
paths. The scale factors of [Step §1](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8** and inverse bounds
are finite at fixed level $t$. By [Birth §1](overlap_division_birth_dec25.md)
**170603305e81144c98941902622042c53fb9ad61** and
[Products (11)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**, the enlarged physical
radius is at most $(C_I+1)b_t a_t$ for this list $I$.
This allows a plateau of the spin test covering every argument,
including the guard. The integrated array may contain spinors.

## 2. The witness survives passage to the quotient

In [Short (6)–(8)](overlap_schedule_short_distance_dec26.md)
**405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2** the only internal
pairing of the two curvatures would leave the omitted constant.
The common free stencil map, readings and inverse are equivariant.
Consequently the change $I_q$ of Symmetry, Theorem 3, maps the
four-dimensional space into itself at each interior level $q$.

For fixed undotted component $\alpha$ the Weyl equation leaves the
three symmetric dotted components of
$\partial_{\alpha\dot\beta}\bar X_{\dot\gamma}$ independent.
Set the other undotted slice to zero. In the same unit color
direction take constant dotted curvature of first component one
and second component zero. Give the first derivative component
an odd generator. Symmetry (6) gives twice the nonzero coefficient
$k_2$ times that generator on the difference of squares.
Constant curvature satisfies both Maxwell equations.
By [Equations §1 and (15)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**, the resulting
polynomial on solutions is nonzero modulo the free null space.
The mirror calculation uses the other duality.

If the physical image vanished for arbitrarily large interior
levels, its phase-adjusted rescaling in Symmetry, Theorem 3(b),
would vanish along that subsequence in the converging quotient.
This contradicts the jet evaluation. Fix a sufficiently large
level before selecting the separated profile and word in the
definition of the physical quotient. Symmetry (1)–(3) removes
the vacuum term, and conservation kills the shell paired with
the word alone. [Pair §5](overlap_schedule_pair_contact_dec27.md)
**4dbf7a9d6d18680eb6120b44600230a80212d871** gives a fixed nonzero
conversion to the current in [Matrix (2)](overlap_original_current_matrix_dec27.md)
**acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
The clover is neutral, so projecting the word to the opposite
charge preserves the nonzero pairing.

## 3. The period estimate and the actual equation

In [Limits §§3–4](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336** the parameter $p$
counts labels per group. Any fixed separated list fits with
$p=1$ and a fixed number of groups per cell. The derivative order
and constants may depend on this list and its gaps.
[Hybrid §2](overlap_original_current_hybrid_dec27.md)
**447ccfffabbbf4103f96167ce1f398de064e2c30** keeps hits of the
retained stencil on the old packing at the first step.
The distinct starts carry one square-zero source and opposite
signs. Cross-group subtractions vanish. The singleton change of
[Translations (5)–(6)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e** cancels in the
difference. Other numerical changes expand on complementary lists.

Use the spacing ratio $M_{l,t-1}=a_l/a_{t-1}$ of (4).
Below $t-1$ the difference factor of Products (6) leaves
$M_{l,t-1}^{-1/20+1/40}=M_{l,t-1}^{-1/40}$ after weighting.
For largest weight $\Delta$ and $\delta=1/40$, each singleton
exponent after the radius is at most
$\Delta-4+\delta-\max(\Delta-4,0)-4\delta\le-3\delta$.
For $b\ge2$ groups the number of differences is additive over
the partition and at most $b\le2(b-1)$. Thus both the step
and terminal restorations in [Test (2)–(4)](overlap_variation_test_dec27.md)
**bbac3c67c66feaaab80ab5bd755b87d49e6ec1c9** use
$\kappa_*+1/40$ in Limits (5). The exponential cover absorbs
the extra power before summing the allowed groups. Each early
level costs a fixed factor per distinguished label.

At period $d$ and cell side $\ell$ there are $(d/\ell)^4$
differences in the filled coefficient. Take a cutoff limit point
at fixed $d,t$ before using reflection positivity. The chessboard
root turns the extensive factor into $\exp(C'\ell^4)$ and the
difference weight into the single gain of (4). No convergence of
the retained inverse matrix is needed. The empty-list bound of
(4) and Limits (8) bound the scalar in successive upper limits.
Its pairing with the shell and word thus vanishes. If all four
fixed tests had zero limiting pairing, boundedness of their
coefficients at this fixed $t$ would contradict (3) and (4).

The word avoids the support of the spin test. All incident jets
on it vanish in [Current (2)](overlap_marginal_current_dec27.md)
**ded8854379930864d38f6ac3f2b21acf75ce1a54**. The gauge test has
no exterior letters. [Gauge (1)–(3)](overlap_marginal_gauge_dec27.md)
**ec581b658b70975412b0f395bc928f2358c1d897** kills the first row
on the measurement and leaves the second with **positive**
$Z_N q_N$ in the normalization of Current (1). The weak derivative
includes the conditional law. This proves the claimed nonzero
entry and the successive lower bound for each chirality.

## 4. Finite checks and scope

I ran the following checks with Python 3.13.2 and `-I -B -W error`.

| Checker | Blob | Passed |
| --- | --- | ---: |
| [Symmetry](check_overlap_schedule_symmetry_dec26.py) | **2d2e46cacb66738f05bee529bd5ceaa7a40e8e2e** | 25515 comparisons |
| [Short](check_overlap_schedule_short_distance_dec26.py) | **67cd6f0ad6e8db06c1c4ce2d34070e9a9e87cc7d** | 12838 comparisons |
| [Equations](check_overlap_schedule_field_equations_dec26.py) | **181a9a0ac0cf4287cc869d7ac43f43e6f510dd14** | 2670 comparisons |
| [Measured equations](check_overlap_marginal_dec27.py) | **c8484e9d45349ad69883b960e3e812a106ff97cf** | 6 tests |
| [Variations](check_overlap_variation_dec27.py) | **4c1ab28043e740598918acf693aff7736696f5c2** | 15 tests |

These are finite checks. Under [map 1.34.0](../../milestones/ledger.json)
**8fbec700aa52d0577beda717670de3bf9ebd3e2b** I hold full E10.2,
E08.2 and E12.2. A nonzero measured gauge action leaves separate
general equation contacts, a uniform remainder for the full
breaking and the normalized transformations with mixing open.
No grade action.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
