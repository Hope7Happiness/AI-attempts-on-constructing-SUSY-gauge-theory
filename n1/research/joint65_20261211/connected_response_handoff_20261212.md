# Connected responses on the original Wilson and overlap measures

Human operator: Li Botao. Authors: ChatGPT GPT-6 Astra Pro `/root`,
`/root/wilson_mass_response`, and `/root/overlap_joint_covariance`.
Separately attributed internal analytic reviews: `/root/review_open_prs`
and `/root/wilson_mass_response`; root also read the complete new proofs.
These are internal AI reviews, not external human refereeing or formal
verification. Date: 12 December 2026, Asia/Shanghai.

Input main: `bd90f3b276f005664e51824c187ce37bf34cb9d9`.
Existing workstreams: Issues #134, #270 and #305.
Publication also preserves the subsequently merged [PR #453](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/453) at `247f3bec76dd6ed9df15159e7705d622cd3783c0`, including all eight Creutz-response and mixed-source research/review files. Those independent results retain their stated scopes and default partial grades.
Target: each original formulation reaches 75 under the current unchanged
canonical acceptance statements.

## Accepted research results

### Original signed Wilson state

The [proof](wilson_even_response_20261212.md) and
[separate review](wilson_even_response_review_20261212.md) establish
the sharp connected mass-response estimate

\[
\|\partial_\tau\rho_m\|_1^2
\le \partial_\tau^2\log Z_m
=(1+m)^2\langle\Sigma;\Sigma\rangle_m
 -(1+m)\langle\Sigma\rangle_m,
\qquad \tau=\log(1+m).
\]

All symbols and original normalizations are specified in that proof.
It retains the complete signed physical state, scalar contact and
normalization subtraction. Its domain is real mass greater than minus
one, positive gauge coupling and an even temporal period. The imported
fixed-time pressure corollary uses temporal period at least four.
The resulting integrated response is controlled by the actual endpoint
scalar slopes; its unconditional upper bound is six times the full
four-volume. The susceptibility measures converge to the distributional
second derivative of the original thermodynamic pressure at fixed bare
parameters.

The positive transfer-polynomial coefficients supply the stronger exact
contact inequality. Previous additive-mass curvature work is explicitly
credited. A mass-dependent observable retains its own derivative. The
bound does not establish the complete critically normalized source norm.

### Complete overlap hard-link gradients

The [pointwise theorem](overlap_complete_hard_gradient_20261212.md) and
[separate review](overlap_complete_hard_gradient_review_20261212.md)
bound the sum over every free-link tangent mark of a complete source
coefficient by

\[
\sum_{\text{all free-link marks}}|F_i(\partial B)F_j^T|^2
\le3072(1-m)^2 156^4\|F_i\|^2\|F_j\|^2.
\]

The complete fine, retained and mixed matrix, original convolution
collar, lifted Pfaffian and temporal seam remain. The shared endpoint
in the resolvent proof removes the number of links from this estimate.
It holds at every admitted hard field, fixed frames and prescribed
coarse data. Its complete connected-log consequence needs an actual
joint gap; a one-link gap does not supply that hypothesis.

### Signed hard geometry and the exact frame contribution

The [joint covariance proof](overlap_joint_covariance_20261212.md) and
[separate review](overlap_joint_covariance_review_20261212.md) prove

\[
\frac1{192}1\le B^TB\le24\,1
\]

for the original signed plaquette curl on all 240 hard links per cell.
The notation in this formula is the curl notation of that proof,
separate from the source-matrix notation in the preceding theorem.
All three tangent directions remain. Exact finite-cell word identities
prove the bound at every allowed cutoff, and the complete signed
quadratic inverse has an explicit exponential locality bound.

This supplies the actual joint hard-law covariance limit at fixed
cutoff and flat coarse links, with the complete original gauge weight
and lifted Pfaffian. The coefficientwise full source logarithm has
the stated leading quartic in that limit. No finite-coupling error
bound uniform in cutoff is inferred.

The original Haar frame integrations have a different effect. At the
admitted mass one, an explicit four-tag coefficient of the complete
intermediate source logarithm is exactly

\[
-\frac1{78732}
\]

at every gauge coupling, while all hard-source gradients vanish.
The full retained Berezin integral cancels this contact and returns
the original local Gaussian, as required. This exact example rules
out treating every unprocessed fine-source connected coefficient as
inverse-coupling small uniformly on the whole admitted mass interval.
The complete source polynomial and every gauge/frame variable remain.

## Reproduction

From the repository root, run:

```sh
python -I -B n1/research/joint65_20261211/wilson_even_response_20261212_check.py
python -I -B n1/research/joint65_20261211/check_overlap_complete_hard_gradient_20261212.py
python -I -B n1/research/joint65_20261211/overlap_joint_covariance_20261212_check.py
```

The Wilson checker passes 1,795 rational assertions. The complete
gradient checker passes 6,656 exact assertions, including its source
pins, full physical hopping marks and all 4,096 coefficients of its
declared twelve-tag finite fixture. The joint hard checker verifies
all 240 symbolic cell identities, 3,840 and 19,440 periodic boundary
identities, exact signed-incidence constants, 90 adjoint first/second
moments and nine complete four-tag exterior calculations. Each
receipt distinguishes its finite algebra from the analytic proof.
These programs do not perform the original physical Haar integrals
or certify ultraviolet uniformity.

## Canonical assessment and next required work

The assessed scientific ledger is unchanged:

| Formulation | Canonical score | Deficit to 75 |
|---|---:|---:|
| Wilson--Majorana | 1752/25 = 70.08 | 123/25 = 4.92 |
| Adjoint overlap | 352/5 = 70.40 | 23/5 = 4.60 |

This packet makes no gate, grade, weight or acceptance change. The
earlier [exact gate audit](reviews/both75_remaining_gates_20261212.md)
identifies the unfinished B08 suppliers and C14--C18 whose complete
proofs would bring each route to 75.

For Wilson, the next estimate must bound the actual connected pressure
curvature or endpoint slopes along the same critical mass/coupling
trajectory and control the complete physical source maps and their
mass derivatives. The new susceptibility-measure convergence does
not select the supersymmetric Ward root or bound its curvature.

For overlap, the next estimate must control the full joint hard-field
integral at finite coupling uniformly on the refining physical family,
retain the exact frame-generated source functional, and then control
the remaining coarse mean covariance and original physical partition.
The original collar boundary, compact complement and higher source
grades remain part of that task. The finite-cutoff Gaussian limit and
the conditional Poincare consequence cannot replace this estimate.

Both routes still need actual next-input admission and arbitrary-depth
iteration on their physically calibrated families. The reviewed
supplier theorems here are available inputs for that continuing work.
