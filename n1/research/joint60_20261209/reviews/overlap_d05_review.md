# Independent overlap D05 analytic and acceptance review

Date: 9 December 2026, Asia/Shanghai. Human operator: Li Botao.
Reviewer: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
Author reviewed: ChatGPT GPT-6 Astra Pro, `/root/overlap_construction`.
This is a separately attributed internal AI review, not external human
refereeing or formal verification. Author and reviewer are from the same
model family. The recommendation uses only the existing default grade.

Input main: `1617836c3360bdd26a4ec40f516f9c2bcb6b3332`.
Existing workstream: Issue 305, adjoint overlap D05.
The full acceptance statement is the unchanged map 1.7.0 statement in
[`catalog.md`](../../../milestones/catalog.md#d05).

## Reviewed bytes and independent replay

| Artifact | SHA-256 |
|---|---|
| [Proof](../overlap/separated_wick_excess.md) | `c2fe156a30bc0f5ad36c89235860e328efde279b6b30fb168108c4ce88493f93` |
| [Verifier](../overlap/check_separated_wick_excess.py) | `f230ca6e07bbd85a7d3ec0ff9c6adb8807a338b4154ea49f423cf5f29d4b9b9f` |
| [Author receipt](../overlap/separated_wick_excess_checks.json) | `f9db789e589d818fb489b5df7f358a909ceede085b64696c4e0a8e77f2f2f851` |
| [Source manifest](../overlap/separated_wick_excess_sources.json) | `668b82ff0048af3c2e909d2951963890af5bd2c1ab6ea242af960c63f66c4970` |

I independently executed, from the repository root:

```sh
python -I -B n1/research/joint60_20261209/overlap/check_separated_wick_excess.py
```

The result was **1952 exact assertions passed**. I independently recomputed
all seven imported source Git blob identifiers and SHA-256 values and
matched them to the input main tree. The individual pins and the
independent verification are in
[`independent_replay.json`](independent_replay.json).

The fixtures retain two complete four-spinor, three-color site blocks,
hence 24 original coordinates. They test invertible, positive-quartet,
negative-quartet, paired index-zero and eight-zero-mode strata. Both
Weyl chiralities and three strictly positive mixtures are checked. These
are exact algebra fixtures, not samples from the actual gauge law.

The corrected Gaussian negative control constructs its full invertible
skew matrix from its specified covariance and independently integrates
the complete Berezin polynomial. Its connected composite coefficient is
`-2/15` while its full Wick excess is zero. This genuinely rejects the
false inference from a connected composite alone; it is not the
subtraction of one symbolic Wick expression from itself.

## Analytic review

The operator, charge form, positive fermion exponent, global orientation,
gauge weight, temporal spin structure and massless normalization are the
original adjoint-overlap ones. Both Weyl spinors, all sites, all colors
and every admitted gauge component remain in the full integral.

On invertible fields, the original circle identity and chiral Hermiticity
give equation (2) of the proof. Its same-Weyl entries imply equation (3)
with the positive-exponent covariance sign. On singular fields,
quaternionic symmetry makes each Weyl nullity even, while the untwisted
index is divisible by four. A nonempty kernel therefore has dimension
at least four. Every complementary two-source matrix then has size
`12*N^4-2` and rank at most `12*N^4-4`, so its Pfaffian vanishes.

Consequently the same-Weyl contact is an **undivided identity on every
admitted field**, not an identity that excludes singular components:

\[
\int\lambda_a^A(x)\lambda_b^B(y)
 e^{\lambda^TCD\lambda/2}\,d\lambda
=-(C^{-1})_{ab}\delta^{AB}\delta_{xy}\operatorname{Pf}(CD).
\]

The indices and source notation here are those already specified in the
proof. Integrating this identity fixes the measured same-Weyl two-point
data independently of the four-point comparison. A bounded gauge
insertion can be included before integration. A positive bounded
exponential gauge tilt preserves the same contact after its own scalar
normalization. The revised transport statement correctly retains the
transport matrix at coincident endpoints.

The charge contraction fixes one contact per color and hence exactly
three for the original color-singlet bilinear. At disjoint supports,
both cross-site terms in the complete three-pairing Wick formula vanish.
The local product and the predetermined subtractions give

\[
3\cdot3-3\cdot3-3\cdot3+9=0.
\]

Opposite-Weyl two-point entries do not enter this four-field reading.
Thus every quasifree functional with the independently measured relevant
two-point block gives exactly zero for the declared centered pair.
Neither the contact subtraction nor the Gaussian covariance is fitted
to its measured four-point value.

The strictly positive value of the full gauge-integrated coefficient is
imported from the pinned `chiral_bilinear_separation_law.md`, with its
precise saturation and pointwise sign statement. The fixed nonnegative
profiles have disjoint physical supports. The fixed thermal charged seed,
unique continuation and smooth lattice spectral comparison provide a
positive neighborhood for each sufficiently fine sample. The full inner
Berezin coefficient has a positive minimum on a sufficiently small closed
ball in that neighborhood; the ball has positive original gauge measure.
Equations (9)–(10) therefore prove strict positivity for the actual full
integral, not only for a constructed finite matrix mixture.

The contributing charged components have zero vacuum Pfaffian and a
nonzero saturated four-source coefficient. Replacing the source law by
an ordinary vacuum-probability average of invertible covariances would
discard precisely these contributions. The proof makes no such
replacement. The finite fixtures explicitly detect its failure.

This establishes a new complete comparison against Gaussian data. The
positive finite chiral coefficient itself was already available and is
not credited a second time. No cutoff-independent lower bound in an
independently fixed physical composite normalization follows from the
positive ball. The existing allowed logarithmic error
`N^4*beta^(-1/40)` grows on the stated logarithmic running family and
cannot supply such a bound.

## Every unchanged D05 acceptance clause

| Full-credit requirement | What is established | What remains unproved |
|---|---|---|
| At fixed noncoincident physical tests, establish a declared renormalized interaction witness whose continuum value is incompatible with the full relevant Gaussian/Wick hierarchy, using independently fixed two-point data and composite renormalization prescriptions, or an independently justified physical interaction observable that vanishes in every relevant Gaussian theory. | Fixed disjoint physical profiles, an existing predetermined local contact prescription, complete independently determined same-Weyl two-point data, and a strictly positive finite-regulator excess over the full Wick value. | The independently fixed multiplicative physical composite normalization, a common continuum value, and a definite nonzero limiting excess. |
| A nonzero connected correlator of composite operators is insufficient by itself: composites of Gaussian elementary fields can have nonzero higher connected correlators. Calculate the relevant complete Wick prediction or otherwise prove the proposed witness distinguishes interaction before claiming nontrivial interacting credit. | All three four-field pairings are evaluated. The exact matched-data prediction is zero. The full original integral is strictly positive. The independent Gaussian negative control has connected value `-2/15` and Wick excess zero. | No missing finite comparator remains; this does not settle the limiting clause of the preceding requirement. |
| Fix the coupling/scale normalization used to interpret the witness and exclude a limit supported only on coincident contacts. | The physical test supports are fixed and disjoint at every cutoff; the original source normalization is explicit. | The independently calibrated interacting coupling/scale prescription and a limiting separated margin excluding a zero or contact-only limit. |
| A positive finite-cutoff chiral pair, a topological index, or a deliberately faster weak-coupling trajectory giving a zero limit does not meet the gate. | The new evidence supplies the missing complete Gaussian comparison in addition to the older finite positivity result. It makes no change to the physical trajectory. | This exclusion remains binding: finite strict positivity, even with its comparator, does not complete D05. |

Dependencies D04 and C16 retain their existing assessed scope. This
review supplies neither their completion nor an alternative regulator.

## Recommendation and next missing estimate

**Accept as a useful new partial supplier for adjoint-overlap D05.**
The reason is the new complete matched-data comparator, including the
singular source strata, rather than finite chiral positivity alone.
Under the unchanged workflow definition of partial, the missing physical
normalization and limit remain named obligations. The default grade is
`1/2` on weight `2`, giving exactly `1` point if adopted through the
separate canonical assessment. D05 is not complete. This review changes
no ledger record and supports no further reconstruction or charge credit.

The next decisive estimate is a **strictly positive cutoff-independent
lower bound for the full separated coefficient in equation (9), after
the composite and coupling normalizations have been fixed independently**,
on the same trajectory as the continuum hierarchy. The Gaussian value
will remain zero in those prescribed units. A common convergence theorem
would then turn that margin into the required nonzero continuum witness.
An upper bound for additional finite chiral moments would be useful
source control, but by itself would not supply this missing D05 margin.

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
