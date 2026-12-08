# November sources: Majorana pairs and pressure at the physical Ward mass

Task: [Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`.
Human operator: Li Botao. Date: 1 December 2026.
Active route: Wilson–Majorana. Primary criterion: C14; interfaces C18, D02 and D07.
The unchanged program target is the complete untwisted four-dimensional N=1 SU(2) supersymmetric Yang–Mills construction at 100 points.

## Result and scope

This packet recovers usable statements from the pinned November sources and derives their exact conditional Majorana interfaces. It identifies the pressure and source estimates that must hold on the same history as the physical supersymmetry Ward condition. The full interacting history remains to be constructed. No criterion or score change is requested.

| Contribution | Exact result | Remaining physical input |
| --- | --- | --- |
| [Both-parity pair transfer](graded_pair_transfer.md) | The chiral source supplies odd as well as even intermediate reflection positivity and a pair bound on one limiting functional. The finite-cutoff comparison retains both actual and auxiliary denominator costs. | Complete Majorana source dictionary, original reflection convention, separated graded commutation, normalized comparison and a common admitted limiting history. |
| [Pressure at the prescribed Ward mass](critical_pressure_transfer.md) | The donor Harnack lemma gives exponent five at the specified mass under a zero-free core assumption. A separate real-axis response bound gives exponent two in the coarse-volume pressure cost. Both imply explicit local-source bounds when the full-density budget and reflection hypotheses hold. | Actual same-history pressure, full-density norm, transported source radii and all-direction reflection with the original seams. |
| [Adjoint complete-operator audit](adjoint_full_operator_audit.md) | Fundamental plaquette cap `1/120` gives adjoint cap `1/60`, kernel-square lower bound `1/2`, full spin-color reality, the complete overlap identity and explicit locality tails. | An actual admitted family, unsquared Majorana measure and complete sources. The audit activates no alternative regulator route. |
| [Bare-pressure reproduction](majorana_bare_pressure.md) | The November saturation strategy recovers the project's existing integrated Majorana lower bound for even temporal extent. | This bound is already proved more generally in the project; reproducing it adds no new C18 estimate. |
| [Simultaneous spatial pressure](simultaneous_spatial_tilt.md) | The complete Wilson trace and one simultaneous spatial tilt improve the original full-cap pressure constant from `48` to `102/5`; the resulting full magnetic derivative coefficient is `2108/25`. | A signed comparison with the actual full-current norm and Ward denominator; physical curvature normalization and the critical trajectory. The inverse-coupling rate was already proved. |

The [donor pressure audit](donor_pressure_source_audit.md) distinguishes the existential mass selector from the prescribed Ward root, and the full integrated density norm from the absolute value of its integral. It credits the existing all-degree local-mass source estimates and terminal scalar-extraction work.

All calculations retain the original complete field and source families. The packet adopts no field or state projection. Its complete-operator estimates do not establish a determinant-line orientation, normalized interacting observable, continuum limit, supercurrent identity or supercharge domain.

## Exact inputs

- Project scientific input: [`319c61e2a96ad8d6fbdb3a1094bd0a02709e8b46`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/319c61e2a96ad8d6fbdb3a1094bd0a02709e8b46).
- Priority/base input: [`3a5a072c24e3125706cf9d0b34ed177d572d7619`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/3a5a072c24e3125706cf9d0b34ed177d572d7619), following merged priority PR269.
- Massive QCD donor: [`yang-mills-group/OpenAI-QCD-20261104@53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`](https://github.com/yang-mills-group/OpenAI-QCD-20261104/tree/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7).
- Chiral donor: [`yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0).
- Existing companion PR268 was inspected at [`91029a50c1e261704ebd449d13e6248931695687`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/91029a50c1e261704ebd449d13e6248931695687). Its finite source coefficients, Schur transport, mass shooting, Ward transport and scalar compensation retain their original credit. This packet can be read independently and changes none of that branch's files.

The later PR268 delta through [`48ed625eb0fe0118b40b3aeebffea6a0dbdc54dc`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/48ed625eb0fe0118b40b3aeebffea6a0dbdc54dc) was also checked for overlap. Its separated odd-source vanishing result is conditional on its referenced analytic estimates and restricted mass/scaling family. We did not independently re-prove those suppliers. Positive odd Gram forms and paired upper bounds permit a zero odd limit; this packet supplies no nontrivial fermionic propagation theorem or conclusion about the still-missing critical trajectory.

Source filenames, declaration locations and immutable Git blob identifiers are recorded in [source_manifest.json](source_manifest.json), [pressure_source_manifest.json](pressure_source_manifest.json), [adjoint_full_operator_sources.json](adjoint_full_operator_sources.json) and [spatial_tilt_sources.json](spatial_tilt_sources.json). The written derivations cite the exact source statements used. Source inspection is not a fresh Lean build.

## Continuation: an unconditional spatial and magnetic bound

The continuation starts from merged main `85526eb1237315a51e674408f064023da3a32b7a`. It credits the prior spatial bound and sharper paired thermal envelope at PR239 head `ec52621d5f3b68c565bc20562091d8332c18b6bb`, rather than importing or changing that workstream. Keep its original notation, with `3 | N`, `N >= 36`, `t = N/3`, `|m| <= 1/2592` and `beta_N = 4 log N`.

The complete operator trace gives

\[
\operatorname{Tr}(D_W^\dagger D_W)
=12N^4\big[(m+4)^2+4\big].
\]

The resulting full Pfaffian bound pays the fermion comparison once while all three spatial plane couplings are reduced to one quarter. Six complete pure-gauge half-coupling comparisons give

\[
\frac1{N^3}\left\langle\sum_{p\ {\rm spatial}}
\left(1-\frac{\operatorname{tr}U_p}{2}\right)\right\rangle_m
<\frac{102}{5\beta_N},
\qquad \frac{102/5}{48}=\frac{17}{40}.
\]

Composing with the already proved full magnetic-source identity and `31/(60t)` thermal envelope yields

\[
0<-\partial_0^c\langle\chi^B,\chi^B\rangle_t
<\frac{31}{5(1+m)t}\min\left\{1,\frac{68}{5\beta_N}\right\}
\le\frac{4097952}{64775\,N\log N}.
\]

All original fields, clover leaves, spinor outputs, both thermal arcs and the signed normalization remain. The improvement is in the explicit constants. It does not establish the negative Ward endpoint, its denominator margin or any continuum milestone. Accepted-score change is zero. The proof and two separately attributed reviews state that boundary explicitly.

## Verification and review

Run from this directory. The source verifier uses only Python's standard library; the finite matrix verifiers use SymPy 1.14.0 in the recorded environment.

```sh
python3 -I -B verify_source_manifest.py
python3 -I -B verify_majorana_saturation.py
python3 -I -B review_temporal_saturation.py
python3 -I -B verify_adjoint_full_operator_review.py
```

The first command fetches the pinned public donor files and accepts a local cache through `--source-root`. The fourth command runs the exact matrix fixtures without a cache; to reproduce its additional source-hash receipt, pass `--manifest adjoint_full_operator_sources.json --source-cache /path/to/source-cache`, where the cache contains the paths listed in that manifest.

- The paired-source verifier checked 20 Git blobs, 100 declaration markers, four exact reflection-phase cases, two geometry identities and 20 changed-byte controls. Its independent reviewer also fetched the pinned sources afresh.
- The Majorana saturation verifier checked six exact noncommuting complete-matrix fixtures, two sixth-order mass-source coefficient identities, four free thermal cases and a singular 24-generator control. The separately rerun receipt equals [majorana_saturation_receipt.json](majorana_saturation_receipt.json).
- The temporal review checked 672 exact trace inequalities, 672 reflection Cauchy–Schwarz inequalities, 1,352 interface reductions and four full twelve-generator free diagnostics.
- The adjoint review checked the retained source hashes and exact full 24-dimensional spin-color-site identities on noncommuting adjoint links for both the donor seams and the project's original seams. Its output is [adjoint_full_operator_review_receipt.json](adjoint_full_operator_review_receipt.json).
- The fixed-root pressure proof and its exact analytic negative control received a separate mathematical/source review. The pressure source hashes were checked against all eight cached originals.

These checks certify their stated finite identities and source identities. The cutoff, volume, scale and physical source estimates are the written hypotheses left open in each note. No donor Lean build or complete project proof replay was run.

The separately attributed reviews are [november_transfer_internal_review.md](november_transfer_internal_review.md), [adjoint_full_operator_review.md](adjoint_full_operator_review.md), [critical_pressure_real_axis_review.md](critical_pressure_real_axis_review.md), and [root_review.md](root_review.md). All are internal AI reviews by ChatGPT GPT-6 Astra Pro under Li Botao. The chiral lane authored the paired-source and adjoint notes; the QCD lane authored the saturation and pressure audits; the construction-review lane authored the fixed-root pressure theorem. The parent reviewed that theorem and the saturation presentation, suggested the explicit real-axis corollary, and integrated the packet. The QCD lane separately checked that corollary.

### Spatial-tilt continuation checks

These two additional verifiers use only Python's standard library. Fetch the eight immutable source files listed in `spatial_tilt_sources.json` into an external directory, using the basenames recorded in its `file` fields, then run from this packet:

```sh
python3 -I -B verify_simultaneous_spatial_tilt.py --source-root /path/to/pinned-source-cache
python3 -I -B verify_full_wilson_trace.py --source-cache /path/to/pinned-source-cache
```

The first command checked eight Git blobs, exact full Wilson matrices of dimensions `972`, `3072` and `972`, an original-seam singular-background witness, every rational constant and two rejected controls. Its deterministic output is [verification_receipt.json](verification_receipt.json). The second independently assembled one full `972` by `972` matrix with all `324` site-dependent rational adjoint links and verified `972 m^2 + 7776 m + 19440`; its recorded output is [full_wilson_trace_receipt.json](full_wilson_trace_receipt.json). It also runs without a cache, omitting only the source-blob check. This trace scalar is insensitive to reversing the seam signs, as its receipt states.

The written proof establishes the regulator-uniform estimate; these finite checks evaluate matrix identities and source hashes. They evaluate no interacting Haar integral. The independent reviews are [full_trace_spatial_tilt_review.md](full_trace_spatial_tilt_review.md) by `/root/construction_review` and [magnetic_pressure_source_review.md](magnetic_pressure_source_review.md) by `/root/qcd_transfer`. Both bind the final proof SHA256 `4d1f6e253bde3b337bb043e64e761fefca64937bb17e30691dc0a3b98c4cc390`. The full trace calculation is by `/root`; the simultaneous tilt and composition are by `/root/chiral_transfer`. These are internal AI reviews under Li Botao.

## Next construction step

On the actual Ward-tuned Wilson–Majorana history, estimate the complete mass response after subtracting the derivative of the specified accumulated vacuum scalar. Prove its coarse-volume bound together with the full integrated Grassmann density norm, all transported physical source radii and the required reflection property. Section 5 of [critical_pressure_transfer.md](critical_pressure_transfer.md) gives the exact sufficient inequalities and resulting local-source cost. A bare fine-volume bound or an independently selected mass does not establish this estimate.

Then carry the complete paired-source comparison on that same history into the common limit. The subsequent reconstruction, current contacts and four real supercharges must refer to that one witness. Issue270 remains the handoff for the missing physical supplier; accepting this bounded packet awards no construction credit.


## 7 December 2026: physical equation contacts and global center data

Under Li Botao's instruction to advance both regulator routes through exchanged
methods, the complete overlap equation-source mechanism has been re-derived
for the original negative-exponent Wilson–Majorana measure. The proof
[wilson_equation_distributions_dec07.md](wilson_equation_distributions_dec07.md)
gives explicit cutoff- and volume-independent physical test bounds for the
balanced equation/ordinary-gluino subfamily, its local collision prescription,
and one common vanishing-spacing, expanding-volume limiting hierarchy with
bounded physical Wilson cylinders. The raw physical mixed delta coefficient
is exactly `+C^{-1}`; its left odd-source coefficient has the opposite sign.
The uncontrolled ordinary surplus remains in the full source polynomial.

[wilson_center_limits_dec07.md](wilson_center_limits_dec07.md) preserves
fundamental SU(2) transport, exact compact center-surface linking identities,
and the original normalization through the same sequence. It also constructs
positive finite-volume Wilson measures for all 64 center-flux labels and a
common subsequence for their separately normalized laws. Their relative
continuum weights and nontriviality are not inferred. Arbitrary gauge-dependent
source coefficients transform by their actual pullback; only rows built from
adjoint links are asserted to be center blind. Theta is fixed to zero.

The separately attributed internal AI
[equation analytic review](wilson_equation_distributions_dec07_review.md),
[equation scope review](wilson_equation_distributions_dec07_scope_review.md),
[center analytic review](wilson_center_limits_dec07_review.md), and
[center scope review](wilson_center_limits_dec07_scope_review.md)
pin the final proof blobs. They recommend default partial status for D03,
D04 and D11 under unchanged map 1.7.0; none is completed. Scores are recorded
only by the later, separate canonical assessment.

Commands actually replayed by the authors, root and independent AI reviewer:

```sh
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_equation_distributions_dec07.py
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_center_limits_dec07.py
```

The receipts retain 20 direct exterior-algebra fixtures, three complete
24-coordinate Wilson fixtures including a singular saturated case, and
4,096 center-cochain cases with a complete 192-coordinate thermal Wilson
matrix. These checks evaluate finite exact algebra. The physical distribution
bounds and joint limit are written analytic proofs, not numerical Haar
integrals or formal proof-kernel certification. Full critical tuning, the
unrestricted physical source hierarchy and an interacting renormalized
continuum theory remain open.

The reverse exchange produces
[wilson_quadratic_amputation_dec07.md](wilson_quadratic_amputation_dec07.md):
the original full Wilson two-source matrix has
`Re G >= 1/(m+8)` and `||G^{-1}|| <= m+8` for every nonnegative bare mass.
The zero-mass inverse bound is exactly eight. The complete negative-exponent
Legendre transform retains its scalar body and every higher source degree.
The [independent overlap-author review](wilson_quadratic_amputation_dec07_review.md)
binds the final proof. This companion is unscored; it does not establish the
negative critical-mass trajectory or transfer an overlap block-noise formula.


## 7 December 2026: positive time evolution on the actual gauge-history limit

The [new D08 supplier](wilson_gauge_history_reconstruction_dec07.md)
constructs a nonzero positive-time Hilbert completion, an invariant unit
vector, continuous unitary spacetime translations and a nonnegative
selfadjoint time generator for arbitrary finite positive-time histories
of bounded spatial Wilson cylinders with independent smooth tests. It
uses the existing joint vanishing-spacing and expanding-volume limit of
the complete original Wilson–Majorana integral. A dyadic reflected-form
estimate supplies contraction on that actual limit; finite thermal
reflection positivity alone is insufficient.

The [independent analytic review](wilson_gauge_history_reconstruction_dec07_review.md)
and [D08 scope review](wilson_gauge_history_reconstruction_dec07_scope_review.md)
accept this source-family scope only. Full gluino reconstruction, Lorentz
covariance, the forward light cone, interacting physical calibration and
a nonzero separated interaction witness remain open. The invariant unit
is not asserted to be an extremal or supersymmetric vacuum.

The [exact checker](check_wilson_gauge_history_reconstruction_dec07.py)
passed **689 exact finite checks**, independently replayed with six
immutable source audits; the [receipt](wilson_gauge_history_reconstruction_dec07_checks.json)
also retains the finite-period negative control. The companion
[overlap contact theorem](../overlap_adjoint_20261205/full_amputated_susy_contacts_dec07.md)
passed **189 exact assertions** with separate analytic review and replay.
These finite checks do not evaluate an interacting Haar integral or prove
a continuum limit numerically. The signed reviews recommend only default
partial status for Wilson D08 and overlap E12. This research packet
changes no score; any credit belongs to the subsequent separate canonical
assessment under the unchanged criteria.

Wilson author: ChatGPT GPT-6 Astra Pro `/root/majorana`; independent
reviewer: `/root/acceptance_audit`; integration and replay: `/root`.
Signed summary: ChatGPT GPT-6 Astra Pro `/root/overlap`, under human
operator Li Botao. These are internal AI reviews, not external human
refereeing or formal proof certification.


## 8 December: actual boundary operators and a common energy domain

[The boundary-operator theorem](wilson_boundary_operators_dec08.md) fills the multiplier gap in the already constructed Wilson gauge-history Hilbert space. Stationary temporal mollification defines boundary traces in the same probability law; the reflected-form bound proves null descent, bounded multiplication and adjoints. The original ordered source readings are recovered by the same positive time evolution. Real-time smearing gives a cyclic bounded gauge representation and an explicit dense domain invariant under the energy generator, with the complete binomial estimate for every nonnegative integer energy power.

The original full Wilson--Majorana measure, thermal boundary condition and common bare-zero sequence are retained. Microscopic coincident composite labels keep their own readings; a positive-transfer counterexample prevents identifying their limit with a product of other limiting fields. Full local gauge--gluino fields, spacelike locality, interacting calibration, nonvacuum states and supercurrent domains remain open.

The [analytic review](wilson_boundary_operators_dec08_review.md) and [full D09 scope review](wilson_boundary_operators_dec08_scope_review.md) are separately attributed internal AI reviews. They recommend only the existing default partial grade, subject to a separate pinned assessment. The [exact checker](check_wilson_boundary_operators_dec08.py), [receipt](wilson_boundary_operators_dec08_checks.json) and [source manifest](wilson_boundary_operators_dec08_sources.json) record 886 finite assertions and five immutable source audits; root's independent replay agrees byte for byte. These finite checks do not prove the analytic limit.

Input main: `51cb9d33f07992c315dd99a49c2f6187e4b455eb`. Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root/majorana`; distinct reviewer: `/root/acceptance_audit`. No ledger or criterion is changed by this research packet.
