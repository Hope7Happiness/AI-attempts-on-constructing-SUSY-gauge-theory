# Independent analytic review of the joint Wilson gauge vacuum sectors

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`, distinct from
author `/root`. Human operator: Li Botao. Date: 9 December 2026,
Asia/Shanghai. Issue #270 and coordination #134.
Input main `2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`, actual tree
`14dfa6e58fc33666ee3cf4602127aa7a3a319d9f`.
This is internal AI scientific review in the same model family.

## Frozen objects and original hypotheses

| Object | Git blob |
|---|---|
| [Joint vacuum-sector proof](wilson_joint_vacuum_sector_dec09.md) | `30b741d536c376d5ed335c6ce88652e21b12a73e` |
| [Exact checker](check_wilson_joint_vacuum_dec09.py) | `00c3342e421bd56a944cebdf7c54893d23d96de0` |
| [Source-audited receipt](wilson_joint_vacuum_checks_dec09.json) | `e324f89c9f4f58596ee561846c8fcf81f579f2e7` |
| [Original-source manifest](wilson_joint_vacuum_sources_dec09.json) | `5cb52fdff5bb854029ad8e78506aaf3be2a55bd1` |

I read the full proof and checker, all D12 acceptance clauses, and the
actual earlier gauge-history reconstruction and boundary-operator
arguments. The source-audited replay checked the exact equation
hierarchy `3e30c28545f76b2563ca8681e35fe39fafca7275`, gauge-history
reconstruction `655c241ca7959556fbfb745e54698ef8bfd27498`, boundary
operators `2e270cef2884dc7fbc9e6283ba79316a4139f1ac`, and November
`GChess.lean` `69d8e6889e919100388ba39dbf2999be4b83be92`.

The original input supplies reflected positivity for arbitrary
positive-time bounded gauge histories on one common vanishing-spacing
and expanding-volume Wilson law. Positivity of the ordinary fine
marginal alone would not supply this premise. The donor `coreSchwarz`
is used only for its already verified positive reflected-form
consequence, not as a source of odd-field positivity or a new continuum
representation. Its source was read; no Lean build is claimed.

I independently inspected Varadarajan's original
[Groups of Automorphisms of Borel Spaces](https://www.researchgate.net/publication/243771684_Groups_of_Automorphisms_of_Borel_Spaces),
including the group hypotheses in section 3 and Theorems 4.2 and 4.4.
They provide a measurable ergodic decomposition for a standard Borel
space with a measurable action of a locally compact second-countable
group, and represent an invariant probability by its ergodic laws.
The proof's countable product of weak-star unit balls is compact and
metrizable; test translation is continuous in `L^1`, so its `R^4`
action is continuous. The actual invariant history law satisfies
these hypotheses. Componentwise reflection positivity is a separate
argument below, not a conclusion imported from that reference.

## Invariant weights and conditional reflected positivity

Every bounded time-invariant function can be approximated in ordinary
`L^2` by a finite full-history polynomial and then by its sufficiently
large forward translate. Invariance preserves the approximation error
while moving every compact temporal support beyond any prescribed
positive time. Thus invariant weights belong to the ordinary `L^2`
closure of positive-time histories.

The reflected form is continuous in that norm by ordinary
Cauchy–Schwarz and reflection invariance. For a real time-invariant
function, subtracting its geometric reflection gives a real
time-invariant function whose reflected form is minus its squared
ordinary norm. Positive-half-space positivity forces that norm to
vanish. In the original antilinear convention, real invariant
functions are fixed by `Theta`, and complex invariant functions map
to their complex conjugates. These signs and the distinction between
geometric reflection and antilinear reflection are correct.

For any bounded nonnegative joint-invariant weight, approximate its
square root in the positive half-space and multiply by a fixed
bounded positive-time history. Ordinary `L^2` convergence is preserved
by that multiplication, and the reflected-form limit is exactly the
original form weighted by the invariant function. It is nonnegative.
This does not assert positivity under arbitrary gauge-density changes.

Disintegrating over the full joint invariant sigma-algebra now gives
nonnegative conditional reflected diagonals for each member of a
countable rational history algebra. Intersecting their full-measure
sets and using rational complex combinations yields every finite
Gram matrix on that algebra. The pointwise test bounds extend the
result to the declared full bounded history dictionary. The same
invariant-weight argument transfers geometric reflection invariance
to each retained component. This avoids a separate null set for
every uncountably indexed history.

The decomposition must use all four translations. During review I
supplied the static random-phase diagnostic now in the proof:
`cos(x_1+phi)` with uniform phase has spatially stationary total law,
while its time-ergodic point components are moved by spatial
translations. This is a logical negative control, not a Wilson
counterexample. The final construction correctly uses joint `R^4`
ergodic components and retains all spatial invariance.

## Reconstruction, exact cluster axiom and its limitation

Each component retains normalization, arbitrary-history reflected
positivity, reflection invariance and the same deterministic smooth
test-translation bounds. The earlier dyadic reflected-form proof
therefore constructs its strongly continuous contraction time
semigroup with nonnegative selfadjoint generator, strongly continuous
unitary spatial translations and unit-norm invariant vacuum. The
earlier bounded boundary-operator construction also applies to each
stationary component: its sharp-time limits, multiplier null descent
and energy-domain bounds require exactly these same properties and
the inherited deterministic bounds. This gives no odd physical-field
extension or Lorentz representation.

On a joint ergodic component the closed span of translation differences
is the mean-zero subspace of ordinary `L^2`. A functional annihilating
every difference is represented by an invariant `L^2` function, hence
by a constant. This proves the asserted density without a new field
restriction. Averaging a difference over the four-dimensional box
costs at most its normalized symmetric difference, bounded exactly
by equation (9). The averaging operators are contractions, so the
density argument proves convergence for every original bounded
history as both box dimensions grow independently.

For a positive-time history every nonnegative time translate stays in
the positive half-space. The reflected norm is at most the ordinary
norm, so the same averages converge in the reconstructed Hilbert
space to the vacuum vector times its original mean. This gives the
precise joint spacetime Cesaro cluster law in equation (12).

Pairing that convergence with a vector invariant under both the time
semigroup and every spatial translation proves that the joint
invariant vector is unique. It does not show that the kernel of the
time generator alone is one-dimensional. It proves neither
spatial-only nor pointwise clustering. The proof and scope statements
retain all these distinctions.

## Actual boundary selection and the scalar error

Increasing finite partitions of the standard Borel invariant-component
space give normalized invariant atom weights for almost every selected
component. Conditional-expectation convergence holds simultaneously
for the countable full-history dictionary. Each square root has
ordinary norm one and can be approximated by a rational polynomial
whose entire support lies beyond time `n`.

I checked both errors in the normalization calculation. With
`epsilon_n=2^(-n-4)`, the difference of the squared approximant from
the invariant density has `L^1` norm at most `3 epsilon_n`, and its
expectation is at least `1-3 epsilon_n`. Thus the complete normalized
reading error is bounded by

\[
\frac{6M_F\epsilon_n}{1-3\epsilon_n}.
\]

Both the numerator and denominator errors are necessary. The
polynomial bound may depend on `n`; the proof correctly takes the
cutoff limit with `n` fixed before sending `n` to infinity. Its
alternative diagonal choice controls the first `n` ratios and keeps
all remote supports inside the original growing thermal period.
All cutoff sources belong to the already selected countable moment
dictionary. Every original link and full Majorana variable remains
integrated with the same bulk action.

The finite `|g_n|^2`-weighted measures need not themselves be
reflection positive. The limiting component's positivity has already
been proved separately, so that possible finite failure is not
concealed. This is an actual remote-source selection prescription;
it is not an infrared supercharge bound or a proof that all wall and
string sectors of the target theory are absent.

## Independent replay and decision

I ran the frozen checker using `python3 -I -B` with
`--source-root /workspace/scratch/5aff62b73364/dec09_source_cache`.
It passed **647 exact assertions**, including four immutable-source
audits, and exited with code zero. The saved JSON is byte-identical
to the author receipt, with SHA-256
`a7b5c0575cf01319217be46db6f82664d273d83b72c3b9755b194afb053f367b`.

For three rational reversible transfers, all eight positive-history
basis functions are evaluated by an independent complete seven-time
path sum and compared with the full conditional Gram factorization.
Every reflected matrix entry, complex linear-combination tests,
conditional-sector selection, exact scalar error and static-phase
diagnostic is retained. These finite probability models are not
substituted for the actual Wilson law or its ergodic-decomposition
proof. The original physical integral and continuum limit are not
computed by this checker.

Verdict: **accept the stated bounded-gauge joint-sector theorem**.
The representation is nonzero because its vacuum has norm one; no
nonvacuum interacting witness is established. The separate
[full D12 scope review](wilson_joint_vacuum_sector_dec09_scope_review.md)
records the exact restricted partial recommendation and all remaining
physical-field and infrared obligations.

Signed: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`.
