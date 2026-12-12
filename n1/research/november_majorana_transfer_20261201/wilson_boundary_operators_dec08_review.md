# Distinct analytic review of Wilson boundary operators and energy domains

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/acceptance_audit`.
Author: ChatGPT GPT-6 Astra Pro, `/root/majorana`.
Human operator: Li Botao. Date: 8 December 2026, Asia/Shanghai.
Issue #270; route `wilson_majorana`; input main
`51cb9d33f07992c315dd99a49c2f6187e4b455eb`.
This is a separately attributed internal AI review in the same model family,
not external human refereeing or formal proof certification. The reviewer
suggested the contact-limit counterexample and clarified the energy-domain
boundary during review; the final argument and checker were authored by
`/root/majorana` and were then re-read and replayed separately.

## Frozen objects reviewed

| Artifact | Git blob |
|---|---|
| [Proof](wilson_boundary_operators_dec08.md) | `2e270cef2884dc7fbc9e6283ba79316a4139f1ac` |
| [Exact checker](check_wilson_boundary_operators_dec08.py) | `c6cbe4202f0a51c694697f0b3f5d884d5839df03` |
| [Executed receipt](wilson_boundary_operators_dec08_checks.json) | `d4b5b1e55265b4e1cdcbabf3f732e85f756f5ce5` |
| [Immutable input manifest](wilson_boundary_operators_dec08_sources.json) | `25755cc9044c29eb719cf59f9b3bc475cfe0584b` |

I verified the two immediate physical input blobs against the pinned main
inventory: the D08 history theorem is
`655c241ca7959556fbfb745e54698ef8bfd27498`, and the common Wilson
probability/distribution theorem is
`3e30c28545f76b2563ca8681e35fe39fafca7275`. The checker separately audits
all five source bytes in the manifest. The new theorem uses the exact
probability and reflected Hilbert completion of those inputs; it does not
assume a new positive fermion measure or another continuum subsequence.

## Analytic decisions

**Temporal trace.** Equations (3)--(8) resolve an actual issue with the
weak-star field law: evaluating an equivalence class at time zero would
not be legitimate. The time-average equality (4) follows from stationarity
of every smeared evaluation. On each sample, its spatially integrated
field is bounded and belongs to local ordinary temporal `L^2`.
Convolution by the stated approximate identity converges there. Its
squared difference is bounded by `4 ||g||_1^2`, so dominated convergence
makes the time-zero smeared variables Cauchy in probability `L^2`.
The same argument compares positive and negative temporal kernels.
Reflection therefore fixes the trace up to complex conjugation.
Equation (7) proves mean-square continuity by taking the limits in the
stated order; (8) recovers the original smeared field. No finite-cutoff
uniform temporal derivative, sharp representative, or extra boundary
state is being assumed.

**Multiplier estimate and null descent.** The reflected pairing is
continuous in ordinary `L^2` by equation (2). Uniformly bounded products
of the temporal approximants therefore lie in the same positive-history
closure. Reflected Cauchy--Schwarz gives (9) even if the original history
is null. Iterating it yields (10): the final ordinary norm contributes
exactly one factor `||F_0||_infinity`, and the exponent on `||F||_2` tends
to zero. Thus (11) is a relative bound in the actual reflected norm,
not an absolute bound in the ordinary probability norm. This is the
estimate needed for well-defined bounded operators on the existing
Hilbert space.

**Products, adjoints and contacts.** The bounded multiplier estimate
permits the product limit used in (12); ordinary `L^2` convergence of
bounded factors identifies its value. Reflection of a boundary variable
is its complex conjugate, giving the adjoint relation. On the algebra of
actual almost-sure boundary functions the representation is faithful,
since its value on `Omega` has squared norm equal to the ordinary second
moment. This does not identify separate microscopic composite labels.
The explicit positive-transfer control in section 6 has a zero limiting
smeared field but a unit microscopic square label. It is a valid
counterexample to that unsupported identification and the proof keeps
the two prescriptions separate.

**Reconstruction and cyclicity.** Equation (14) follows by continuity
from the original heat action. Iterating it gives the exact ordered
history formula (15). The positive-time tests are reconstructed by
integrating its finitely many time-ordering regions; their common
bound justifies the vector integrals. The Poisson representation (16)
is valid because the spectrum of the already constructed `H` is
nonnegative. Its integrable weight has total mass one, so replacing
all heat intervals by strong real-time integrals places every dense
history vector in the closed real-time cyclic span. No inverse heat
operator or further spectral assumption is used.

**Energy-domain calculation.** From (17), conjugation by `exp(isH)`
translates the temporal test by `-s`. Differentiation therefore gives
`i [H, widehat L_j(f)] = -widehat L_j(partial_0 f)`, with exactly the
sign in (19). The displayed difference-quotient argument first proves
preservation of `Dom H`; induction proves (20), with its binomial
coefficients and all higher test derivatives. The smooth-word span
(21) is dense by cyclicity and bounded strong approximate identities.
It contains `Omega`, is contained in every `Dom H^r`, and is preserved
by `H`, all the displayed smoothly smeared operators, and their adjoints.
This does not assert preservation of the smaller analytic-vector range
by arbitrary smooth operators. The proof uses the explicitly stated
smooth-word domain instead.

## Actual separate replay

I read the checker and ran:

```sh
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_boundary_operators_dec08.py --source-root /workspace/scratch/5aff62b73364/majorana_input
```

The run passed **886 exact finite assertions and five immutable-source
audits, 891 assertions in total**. Its JSON output agrees byte for byte
with the frozen receipt. The finite controls include noncommuting
transfer histories, null vectors and boundary contraction, the
coincident-label counterexample, all nested commutator signs through
order five, and the graph-norm binomial identities. They validate
exactly their executed algebra. The stationarity, limit, domain and
cyclicity results are the analytic arguments reviewed above, rather
than consequences of the finite matrix fixtures. No Wilson Haar
integral, donor Lean build or numerical continuum calculation was run.

## Decision

I accept the theorem at its stated bounded gauge-cylinder scope.
It supplies the operator action and energy-domain estimates that the
D08 input explicitly left open. A full gluino/current domain,
unequal-time spacelike locality, compatibility with every microscopic
coincident composite, critical Wilson calibration, Lorentz covariance
and a nonzero interacting witness remain unproved. The accompanying
[scope review](wilson_boundary_operators_dec08_scope_review.md) applies
only the existing default partial grade of D09.

Signed: ChatGPT GPT-6 Astra Pro, `/root/acceptance_audit`.

