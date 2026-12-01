# Lean verification

Formal verification is a separate project goal, not a fourth regulator route or a change to scientific scores. Start with finite-cutoff lemmas stated independently of any open continuum claim.

| Stage | Target | Status |
|---|---|---|
| 1 | Finite Ward-kernel truncation: restore the zero constant-field moment by compensating the removed coefficients at the origin. | Kernel-checked over finite integer coefficients |
| 2 | Formalize the norm estimate for the compensation and the finite lattice shell-counting bound behind the truncation error. | Kernel-checked over finite integer/natural coefficients (`ShellTruncation.lean`) |
| 3 | Formalize a specified sampled Majorana equation-of-motion insertion, including the contact term and singular kinetic matrices. | Generic integer shear and fixtures checked; physical specialization open |
| 4 | Thermal Gram Cauchy-Schwarz, trial-vector projection residual, Ward contrast cancellation, and `2 x 2` joint Gram Loewner sandwich (`ThermalGramCauchy.lean`). | Kernel-checked over finite integer transitions and vectors |
| 5 | Integer quaternions, `SU(2)` adjoint `SO(3)` action, `Q_8` interior color annihilation, `2T` Schur isotropy, and two-history boundary pure-electric wedge cancellation (`QuaternionSU2Haar.lean`). | Kernel-checked over integer quaternions, finite subgroups, and boundary pairs |
| 6 | General-`n` exterior-square `dwedge` representation and trace identities, three-generation chiral `SU(5)` anomaly cancellation (`43/3` one-loop slope), real `SU(2)` adjoint Killing/anomaly algebra (`b_0 = 6` vs `14/3`), and massive-QCD 6-flavor ray evenness (`NovemberAnomalyBridge.lean`). | Kernel-checked over arbitrary `n x n` integer matrices, `su(2)`, and rational pairs |
| 7 | `4 x 4` Euclidean Clifford and `gamma_5` algebra, skew-orthogonal Majorana `C`, `R_0 = -C * gamma_0` clover/gamma reflection, opposing Wilson spin projectors, and general `4 x 4` Ginsparg-Wilson + discrete `Z_4` Majorana mass forbidding (`CliffordMajoranaGW.lean`). | Kernel-checked over Gaussian integers `Z[i]` and general `4 x 4` matrices |
| 8 | Single-Majorana global vacuum-scalar compensation, `2 x 2` Ward determinant and supercurrent fit invariance, finite two-knob gauge-constrained Schur slope and rectangle bracketing, and three-knob `(b_s, z_s, mu_s)` backward RG shooting and Banach contraction (`NovemberMassShooting.lean`). | Kernel-checked over exact rationals `QRat` with proof-gated division |
| 9 | Frozen physical zero-mean residual and signed-ensemble vacuum-mean invariance without `|Pf|`, connected Ward-Schur projection `F_m - xi*F_beta = -C_SW`, Ward-`Sigma` `+c` contact cancellation (`+1` contrast and `0.8`-to-`1` `B_*` gate), orthogonal current `T` floor, and one-sided integrated sign gate (`ConnectedWardSchur.lean`). | Kernel-checked over exact rationals `QRat` and finite signed ensembles |

The pilot also checks the exact centered-tail formula and the bound by twice the signal bound times the sum of absolute omitted coefficients. This is a scalar integer model, not yet the real multilinear Ward kernel.

The pilot is motivated by [the compact-lattice cubic Ward kernel](../n1/quartic_compatibility.md#11-norms-of-the-cubic-supersymmetry-variation-on-the-compact-lattice). Zero sum of the input kernel is an input hypothesis, not a consequence of the pilot. Finite algebra does not certify its physical identification, kernel decay, volume uniformity, or the full quantum Ward identity.

## Acceptance

- Pin the Lean toolchain and any library revisions. Record the exact check command.
- State the theorem, match it to the exact source lemma, and list unformalized physical assumptions.
- Accept no placeholders or custom axioms. Record `#print axioms` for the stated result and review the listed dependencies.
- Distinguish planned, formalized but unchecked, and kernel-checked statements. A successful Lean run certifies the formal statement, not its interpretation or an entire milestone.

## Reproduce the pilot

With Elan installed, run:

```sh
cd lean
lean --version
lean WardTruncation.lean
```

The toolchain is Lean 4.19.0 (commit `6caaee842e94`), with no Mathlib dependency. The file was checked with the pinned compiler. The three audited theorems, `corrected_sum`, `corrected_output_identity`, and `centered_error_bound`, report only `propext` and `Quot.sound`. The file also checks examples that distinguish compensated from naive truncation and show the factor two can be attained.

## Winding-density reweighting

[`WindingReweighting.lean`](WindingReweighting.lean) checks the finite weighted
variance chord, the denominator-free squared likelihood-ratio bound, and an exact
two-point equality case, over integer weights and samples. This is a second
finite-cutoff pilot. It does not formalize the compact gauge probability, the
expected-value transfer on that probability, or the winding-density construction.

For the [four-corner winding comparison at input `31d8da9`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/31d8da93fc60404b9d335795097b7e55df925c7a/n1/research/winding_density/README.md),
let `mu` be the normalized native gauge probability and let `nu` have
density `Phi / m` relative to `mu`, where `m = E_mu[Phi]`. Let `u > 0`
and `v >= u` be pointwise lower and upper bounds on `Phi`. Integrating
`(Phi - u)(v - Phi) >= 0` bounds the variance by `(v - m)(m - u)`.
The identity
`(v - u)^2 m^2 - 4uv(v - m)(m - u) = ((u + v)m - 2uv)^2`
then gives a bound of `(v - u) / (2 sqrt(uv))` on
`||Phi / m - 1||_2`. Centering any `F` in native `L^2` and applying
Cauchy-Schwarz yields
`|E_nu[F] - E_mu[F]| <= sinh(D_N / 2) SD_mu(F)`,
using `v/u <= exp(D_N)` from the source. The constant is sharp over two-point
laws: take the mass of `v` to be `u/(u+v)` and take `F` proportional to
the centered likelihood ratio. The Lean example uses endpoints 1 and 4.

The transfer is uniform in bare coupling for a fixed bound on the native
standard deviation. On any chosen sequence of probes the error tends to zero
if `sinh(D_N / 2) SD_mu(F_N)` tends to zero. In particular, polynomial growth
in the native standard deviation is enough for the exponential `D_N` in the
source. No bound on a particular probe or on a fermion-saturated insertion
measure is inferred here. This estimate neither settles reflection positivity
on the interacting trajectory nor changes any milestone score.

Run `lean WindingReweighting.lean` from this directory with the same toolchain.
The chord, gap identity and finite bound report only `propext` and `Quot.sound`;
the two-point equality example reports no axioms.

## First-moment-preserving Ward stencil

[WardFirstMoments.lean](WardFirstMoments.lean) checks that a finite tail
can be moved inside the cutoff while preserving its total coefficient
and every first coordinate moment. The corrected kernel therefore gives
exactly the same output on affine inputs, after clearing the factor
$2R$. Run `lean WardFirstMoments.lean` with the pinned toolchain.

The [analytic note](WardFirstMoments.md) proves the operator-norm rate
from the original kernel decay, gives a counterexample to dropping its
logarithm under those hypotheses alone, and explains the improved
pointwise rate on prescribed smooth inputs. Neither the analytic bounds
nor the identification with the physical action are Lean-checked.

## Sampled Majorana contact

The [finite Pfaffian contact note](WardPfaffianContact.md) derives the ordered
contact at singular or invertible kinetic matrices and includes mutual contacts
between equation-of-motion insertions. Lean checks the conditional shear lemma,
entry formulas, ordered recursion, and exact corank-four fixtures.
[PfaffianAlternation.lean](PfaffianAlternation.lean) proves the arbitrary-fuel
ordered evaluator alternates for skew pairings. With an additive pairing it
proves the single-slot shear over integer values without a rank hypothesis.
This does not formalize the physical specialization or the saturation theorem.

The [singular derivative note](PfaffianThreshold.md) isolates the two-source
link derivative at corank four. Lean checks the order-counting equality case
and two ordered-list lemmas for the leading exchange.

## Witnessed Pfaffian blocking

[PfaffianBlocking.lean](PfaffianBlocking.lean) proves that the ordered
integer-valued Pfaffian factors if trailing vectors can be shifted to
be orthogonal to the leading block. The leading list has even length.
The shifts are arbitrary integer combinations of its vectors, furnished
as witnesses. No determinant or invertibility hypothesis is used. The
generic theorem reports only `propext` and `Quot.sound`.

For an alternating block matrix `[[R,Y],[-Y^T,K]]`, the matrix-level
witness equation is `R W = -Y`. The shifted trailing block is
`K + W^T Y`. This is the analytic route to the two elimination
orders of the [sampled-source identity](../n1/fermion_refinement.md):
eliminate the site normalizer or the lifted fine kinetic block in the
same augmented array. It avoids taking an inverse of either unlifted
kinetic matrix.

Two exact corank-two finite fixtures check the corresponding ordered
Pfaffian values, after clearing the site denominator. The four-source
fixture becomes zero if its last induced contact is deleted. These
fixtures test the algebra, not reconstruction from gauge links. The
general physical matrix specialization, scalar extension beyond
integer values, and interacting-measure estimates are not formalized.

Reproduce from this directory with the pinned Lean toolchain:

```sh
lean -o WardPfaffianContact.olean WardPfaffianContact.lean
LEAN_PATH=. lean -o PfaffianAlternation.olean PfaffianAlternation.lean
LEAN_PATH=. lean -o PfaffianBlocking.olean PfaffianBlocking.lean
LEAN_PATH=. lean PfaffianScaling.lean
```

[PfaffianScaling.lean](PfaffianScaling.lean) kernel-checks the two
integer homogeneity factors. Multiplying every matrix entry by an
integer `d` multiplies the Pfaffian at size `2*n` by `d^n`.
Scaling the individual trailing vectors multiplies its value by
the product of their weights. Both theorems use the original pruned
evaluator. For a rational Gram matrix and witness, clearing the two
denominators therefore has an analytic bridge through the corresponding
integer lattice. Transport to rational values, cancellation of the
nonzero common multiplier, and the physical sampler maps are not
yet Lean theorems.

## Shell counting and compensated Ward-stencil norm bounds

[`ShellTruncation.lean`](ShellTruncation.lean) and
[`ShellTruncation.md`](ShellTruncation.md) complete Stage 2 over exact
integer/natural arithmetic: they kernel-check the `(d+1)`-dimensional
hypercubic shell bound `(2*r + 1)^(d + 1) - (2*r - 1)^(d + 1) <= 2*(d + 1)*(2*r + 1)^d`,
the exact 4D shell polynomial `64*r^3 + 16*r`, the universal support lower bound
`|moment A j| <= R * l1Mass A` for kernels supported in `|n_j| <= R`, and the
scaled `l^1`, bounded-signal, and quadratic Taylor remainder bounds for
`WardFirstMoments.stencil`. All ten audited theorems report only `propext` or
`propext` and `Quot.sound`; analytic shell summation, continuous symbol
smoothness, and interacting Ward identities remain external and no milestone
score is changed.

## Thermal Gram Cauchy-Schwarz and joint Loewner sandwich

[`ThermalGramCauchy.lean`](ThermalGramCauchy.lean) and
[`ThermalGramCauchy.md`](ThermalGramCauchy.md) kernel-check the finite
nonnegative-weight Cauchy-Schwarz inequality, the rank-free trial-vector
thermal Gram residual bound `(z - (v^T w + u^T h - v^T H u))^2 <= eRes * tRes`,
the `a_+ * a_-` Ward contrast cancellation, and the `2 x 2` joint coefficient
Gram determinant factorization and optimal matrix-inverse-free Loewner sandwich
`A*(x^T B_0 x) <= A*(x^T Gram x) <= (A + G*E_2)*(x^T B_0 x)` (plus upper-bound
monotonicity in `E_2`). All nine audited theorems report only `propext` and
`Quot.sound`; lattice transfer positivity, spectral gap rates, and compact Haar
expectations remain external physical inputs and no milestone score is changed.

## Quaternions, SU(2) adjoint action, Q_8 / 2T Haar identities, and boundary wedge cancellation

[`QuaternionSU2Haar.lean`](QuaternionSU2Haar.lean) and
[`QuaternionSU2Haar.md`](QuaternionSU2Haar.md) kernel-check quaternion
conjugation and norm multiplicativity, the `3 x 3` adjoint action trace
`4*w^2 - normSq q`, inner-product preservation, and homomorphism property,
exact `Q_8` first-moment and open interior color-column annihilation, full
bilinear Schur isotropy `3 * sum_{g in 2T} <Ad(g) u, M Ad(g) v> = 384 * tr(M) * <u, v>`
via the normal subgroup decomposition `2T = Q_8 * C_3`, and the two-history
`gamma_0`-antisymmetric boundary pure-electric wedge cancellation
`s_2 * tau_1 - s_1 * tau_2 = 2*(b_+ * e_- - b_- * e_+)`. All twenty audited
theorems report no axioms, `propext`, or `propext` and `Quot.sound`; continuous
`S^3` Haar measure theory and asymptotic lattice bounds remain external and no
milestone score is changed.

## November chiral SU(5), adjoint SU(2) Majorana, and massive-QCD ray algebra

[`NovemberAnomalyBridge.lean`](NovemberAnomalyBridge.lean) and
[`NovemberAnomalyBridge.md`](NovemberAnomalyBridge.md) kernel-check the general-`n`
exterior-square Lie representation `dwedge` on the `n*(n-1)/2`-dimensional ordered
basis `WedgeIdx n` (`YM/CF/Matter/Indices.lean:11-50` and `Anomaly.lean:54-111` at
`OpenAI-chiral-20261115` `986dd35e`), proving `dwedge [X, Y] = [dwedge X, dwedge Y]`,
`tr(dwedge X) = (n - 1)*tr X`, `tr((dwedge X)^2) = (n - 2)*tr(X^2) + (tr X)^2`, and
`tr((dwedge X)^3) = (n - 4)*tr(X^3) + 3*(tr X)*tr(X^2)` for all `n : Nat` and all
noncommuting `n x n` integer matrices `X`; three-generation chiral `SU(5)`
`3*(10 + bar 5)` linear, cubic, and polarized three-generator anomaly cancellation,
quadratic trace `12*tr(X^2)`, `T = 6`, and one-loop coefficient `55/3 - 4 = 43/3`;
real `SU(2)` adjoint action `ad(X)(Y) = X*Y - Y*X` on traceless `2 x 2` matrices with
`tr_ad(ad X * ad Y) = 4*tr_2(X*Y)`, `tr_ad((ad X)^3) = 0`, polarized cubic vanishing,
`T(ad) = 2`, and one-Majorana = one-Weyl `b_0 = 22/3 - 4/3 = 6` (distinguished from
unrooted Dirac-doubled `14/3`); and massive-QCD 6-flavor ray `r = (-5,-3,-1,1,3,5)`
identities `sum r_i = 0`, `sum r_i^2 = 70`, `sum r_i^3 = 0`, and
`prod_i (d + z*r_i) = prod_i (d - z*r_i) = d^6 - 35*d^4*z^2 + 259*d^2*z^4 - 225*z^6`
(`OpenAI-QCD-20261104` `53f81ca`). All twenty-eight audited theorems report no axioms
or `propext` and `Quot.sound`; nonperturbative RG flow, finite-lattice Pfaffian
orientation, and single-gluino Ward mass shooting remain external obligations and no
milestone score is changed.

## Euclidean Clifford, Majorana reflection, Wilson projectors, and Ginsparg-Wilson Z_4 algebra

[`CliffordMajoranaGW.lean`](CliffordMajoranaGW.lean) and
[`CliffordMajoranaGW.md`](CliffordMajoranaGW.md) kernel-check over `Z[i]` the `4 x 4`
Hermitian Euclidean gamma matrices `gamma_0, ..., gamma_3`, chirality
`gamma_5 = gamma_0 * gamma_1 * gamma_2 * gamma_3` (`gamma_5^2 = I_4`,
`{gamma_5, gamma_mu} = 0`), skew-orthogonal charge conjugation `C = i * gamma_2`
(`C^T = -C`, `C^2 = -I_4`, `C^T * C = I_4`, `C * gamma_mu * C^{-1} = -gamma_mu^T`,
`(C * gamma_5)^T = -C * gamma_5`, `(C * gamma_mu)^T = +C * gamma_mu`, plus
`cPlus = C * gamma_5` with `(cPlus * gamma_mu)^T = -cPlus * gamma_mu` and full
spacetime-color-spinor block skew-symmetry `K^T = -K`), Majorana reflection
`R_0 = -C * gamma_0` intertwining `s_mu * bar(gamma_mu) * R_0 = R_0 * gamma_mu` and
all 12 distinct-pair clover blades (`original_graded_clover_reflection.md`), opposing
Wilson projectors `(I_4 - gamma_mu)*(I_4 + gamma_mu) = 0`, and general `4 x 4`
Ginsparg-Wilson / discrete `Z_4` chiral algebra (`(I_4 - a*D)^*(I_4 - a*D) = I_4 <-> D + D^* = a*D^* * D`,
Luscher `hat_gamma_5^2 = I_4`, exact `Z_4` negation `(J x)^T C (J y) = -(x^T C y)`
forcing invariant Majorana mass `m = 0`, asymmetric split-bilinear / Weyl-projected
Luscher `Z_4` intertwining `J^T * (C * D) * hat_J = C * D`, and exact symmetry
`M^T = +M` of the unsplit single-Majorana Luscher variation matrix
`M = (C * D) * gamma_5 * (2 * I_4 - a * D)` when `(C * D)^T = -(C * D)`). All seventeen
audited theorems report `propext`, `propext` and `Quot.sound`, or `propext`,
`Classical.choice`, and `Quot.sound`; overlap operator locality, positive-slab Schatten
estimates, and continuum SUSY restoration remain external and no milestone score is changed.

## Single-Majorana vacuum compensation, two-knob Schur shooting, and three-knob RG contraction

[`NovemberMassShooting.lean`](NovemberMassShooting.lean) and
[`NovemberMassShooting.md`](NovemberMassShooting.md) construct an exact ordered
rational field `QRat` with proof-gated division `qdiv a b hb` (`hb : Ne b 0`, zero
division-by-zero traps) and kernel-check the Workstream 1 / Gates `X2a` and `X2b`
algebraic and contraction interfaces from the companion open-PR research notes
(`PR #268`, pinned at commit `91029a50`, not yet merged into `main`:
`n1/research/openai_november_reproduction_20261201/finite_interfaces/majorana_single_mass_shooting.md`
Sections 1-3,
`n1/research/openai_november_reproduction_20261201/finite_interfaces/verify_majorana_single_mass_shooting.py`
lines 14-69, and
`n1/research/openai_november_reproduction_20261201/joint_rg/su2_same_history_three_knob.md`
Sections 2-3; upstream precedents in `OpenAI-QCD-20261104` `53f81ca`
`proof/YM/Massive/Target/Calibration.lean:98-105, 167-171` and
`proof/YM/VStages/MirrorW.lean:56-87`, and `OpenAI-chiral-20261115` `986dd35e`
`SU5ExactJointSolution.lean:15-34`):
single-Majorana global vacuum-scalar compensation `r = Z_* / Z > 0`, centered
input derivative `-((Sigma - Sigma_hat / Z)) * R_nat`, blocked marked-to-unmarked
ratio invariance, and `r^2` determinant scaling of `(P, W_hat, delta_hat)` leaving
`F = 2*P / W_hat`, `T = 2*delta_hat / W_hat`, `m_fit = F / T`, and `A = 2 - 2 / T`
strictly invariant alongside `F = m + det2(b, d) / W_hat`,
`T = 1 + det2(c, b) / W_hat`, and `s + m_fit * c + A * tau = 0`; finite two-knob
gauge-constrained Schur slope `F_m - F_beta * G_m / G_beta >= mu > 0`, strict
`beta`-face and section `m`-face sign bracketing, root uniqueness, and root-tube
localization `|m_* - m_0| <= (E_F + c_g * E_kappa / a) / mu < r` (with sharp
rational saturation at `|m_*| = 17/220`); and finite-depth three-knob
`(b_s, z_s, mu_s)` backward RG shooting fixed-point equivalence, endpoint running
telescope, geometric relevant-mass weight bound `sum_{j < s} A_{j:s}^{-1} <= 1 / (a_* - 1)`,
`3/8`-subbox self-mapping from per-step supremum bounds (`hSupErr`), and
`Q`-Lipschitz Banach contraction from per-step Lipschitz bounds
`|Delta(x)_j - Delta(y)_j| <= d^b_j * dist(x, y)` (`hLipErr`, with complex-disk
Cauchy extraction from supremum to Lipschitz bounds external to `QRat`). All
eighty-six audited public theorems report `propext` and `Quot.sound`; interacting
Haar/Berezin bounds and multiscale RG error budgets remain external and no
milestone score is changed.

## X2a connected Ward-Schur slope, Ward-Sigma contact cancellation, and root sign gate

[`ConnectedWardSchur.lean`](ConnectedWardSchur.lean) and
[`ConnectedWardSchur.md`](ConnectedWardSchur.md) import
`NovemberMassShooting.lean` and kernel-check the Gate `X2a` connected Ward-Schur
identities from the companion open-PR research notes (`PR #268`, pinned at commit
`91029a50`, not yet merged into `main`:
`n1/research/openai_november_reproduction_20261201/ward_mass/x2a_connected_ward_schur.md`
Sections 1-3 and
`n1/research/openai_november_reproduction_20261201/ward_mass/verify_x2a_connected_ward_schur.py`
lines 18-49): identical vanishing of the frozen physical
residual `R_vec = 2*tau - F*c - T*d = 0`, exact `c^{op}` dropout at `F = 0`, and
connected cumulant `C_SW` invariance under arbitrary scalar vacuum-mean subtraction
and common nonzero rescaling over finite signed-weight ensembles without `|Pf|`;
exact connected Ward-Schur derivative projection `F_m - xi * F_beta = -C_SW` with
`(D_xi T) * det2(d, d) = 0` and unconditional `2 x 2` Plucker verification against
the quotient-rule derivative `2*(D_P * W - P * D_W) / W^2`; Ward-`Sigma` `+c`
local scalar contact cancellation yielding
`F_m|_{F=0} = -det2(2*I_tau - T*I_d, d) / W`, the explicit `+1` wrong-contact
contrast theorem `F_m_wrong = F_m + 1`, and the compact `B_* = b - u*c - v*d`
gate combining unconditional quotient-rule Plucker identity on `1 + det2(b, d) / W`
with `det2(D_xi_Bstar, d) <= (1/5)*W <-> F_m - xi * F_beta >= 4/5`; orthogonal
current regularity `T >= eta > 0` at `F = 0` when `normB_sq - normE_sq <= (1 - eta)*g`;
and the one-sided integrated sign gate `F(m_0 - r) < 0 < F(m_0 + r)` across
piecewise partitions with a non-monotone sign-changing witness. All eight audited
public theorems report `propext` and `Quot.sound`; physical lattice proofs of the
defect inequality, integrated covariance bound, and spatial-electric dominance
remain external and no milestone score is changed.

## Automated suite check

Run the full 15-module compiler and axiom gate from the repository root:

```sh
python3 -I -B lean/verify_lean_suite.py
```
