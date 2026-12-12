# Wilson existing-evidence acceptance review: one default partial candidate

Date: 12 December 2026, Asia/Shanghai. Human operator: Li Botao.
Reviewer: OpenAI ChatGPT, GPT-6 Astra Pro, `/root/wilson_mass_response`.
This is a separately tasked internal AI analytic and acceptance review. It is
neither external human refereeing nor a formal verification of the interacting
integral. The reviewer did not author the candidate proof. Earlier authorship
of `wilson_even_response_20261212.md` is disclosed; that file is not the proof
proposed for new credit here.

This reviewer subsequently prepared the maintained tail-only exposition and
focused checker at the integrator's request. “Did not author the candidate
proof” refers specifically to the original #298 theorem. Independent acceptance
of the maintained packet is supplied by `/root/overlap_joint_covariance` in
`wilson_b0833_second_review.md`; this document does not independently review
its own subsequent exposition.

Instruction and scoring input: main
`19e99ef91ceb4c2da27f43aa6b0e724a0cf89a09`.
Task: existing `B08-wilson`, Issue #15; route `wilson_majorana`.
Read-only live context: Issues #15, #134 and #270, PR #298, and the merged
#455–#509 inventory. Root instructions, November priority, coordination,
contributor guide, briefing, `n1/AGENTS.md`, research index, current ledger
and graded workflow were read. No shared ledger, assessment, criterion or
remote record was changed by this review.

## 1. Decision and exact accounting

**Recommend B08.3.3, and only B08.3.3, from open to partial at its default
grade of one half.** The existing unmerged PR #298 proves an unconditional
quantitative bound on the complete original physical numerator's large-action
contribution, on the actual common lower-side family at every required cutoff.
The negative equilibrium mean remains unproved. This is a bounded supplier
within the unchanged negative-signal criterion, not completion of that criterion.

The [workflow at the input pin][workflow] defines partial as useful results with
a named hypothesis, uniformity statement, source part or limit still missing.
The proposed grade is exactly that status's default. No nondefault grade,
criterion refinement or new atomic gate is proposed. Earlier #298 statements
that its result earns no B08.3.3 completion credit use the historical complete-
only Wilson score 40.48; this review preserves their scientific exclusion and
applies the later `graded_v1` rule to the existing result.

| Atomic gate | Current status and grade | Exact weight | Recommendation | Exact increment |
| --- | --- | ---: | --- | ---: |
| B08.3.3 | open, 0 | 1/25 | partial, default 1/2 | 1/50 |
| B08.3.5 | open, 0 | 2/25 | unchanged | 0 |
| B08.4 | open, 0 | 1/5 | unchanged | 0 |
| B08.3.6 | complete, 1 | 1/50 | unchanged; no repeated supplier credit | 0 |
| B08.5, C14–C18 and other existing partial gates | current default grades | unchanged | no increase supported by this audit | 0 |

If a separate canonical assessment accepts the recommendation, its Wilson
total is exactly

\[
\frac{1752}{25}+\frac{1}{25}\frac12
=\frac{3505}{50}=\frac{701}{10}=70.10.
\]

Until then the canonical Wilson score remains `1752/25 = 70.08`. This review
awards no overlap credit and does not claim the requested score 75.

## 2. Existing theorem, attribution and availability

The principal evidence is [ward_center_thermal_floor.md][tail], equation (1)
and its sections on the signed thermal lower bound and total-action estimate,
at PR #298 head `5b280a7522d09b9f39f7d65ea749d594f52a1c53`.
Its Git blob is `27e3cebade3350c1ed2adcc3332fa256d20f313c`.
The proof identifies Li Botao as human operator and OpenAI Codex as author;
it does not record a specific model version. Its author family is therefore
recorded at the attested OpenAI/Codex level, without inventing a version.

The existing [separate mathematical review][oldreview], final section
“Independent review of the low-energy orbit and signed absolute error,” is
signed OpenAI Codex, separate internal mathematical reviewer, 4 December 2026.
Its Git blob at the same PR head is
`db8499895b0c452d43aa79296f265e60fbaae9c3`. The review independently checks
the signed vacuum floor, temporal tilt, cofactor conversion, complete-row
constant and two-history determinant error. Its other sampling results are
not part of the proposed award.

PR #298 is still open and unmerged at the inspected head. Neither the candidate
proof nor its checker or existing review is in the input main tree. This is
reviewed open-PR evidence under the workflow's explicit availability rule,
not already merged evidence. The immutable input inventory and exact replay
record are in [wilson_review_inputs.json](wilson_review_inputs.json).

The [already accepted common-family manifest][family] fixes

\[
3\mid N,\qquad N\ge36,\qquad t=N/3,\qquad
g_N^2=1/\log N,\qquad \beta_N=4\log N,
\]

the original unfluxed periodic gauge field and spatially periodic, temporally
antiperiodic Majorana field. Its lower mass is `-1/2592`. Its paired auxiliary
upper endpoint, already credited to B08.3.4, is

\[
1+2\,24^{12N^4}N^{192N^4}(416N)^{4N/3}.
\]

The same manifest keeps the required critical or residual witness in the
original cap `[-1/2592,1/2592]`. It prescribes no separate numerical output
coupling. The tail theorem matches this actual lower-side family exactly;
no new coupling choice, changed clock or cutoff exception is needed.

For the theorem below, `V=N^4` is the original site count, `E` is the sum of
all original fundamental Wilson plaquette deficits, and `Phi(E/V)` is the
source paper's common smooth scalar multiplier: it lies between zero and
one, equals one for `E/V <= 3/2`, and vanishes for `E/V >= 31/20`.
Apply it separately to each complete one-history row integral. The source
paper denotes the resulting determinant by `P_Phi`, and uses `P` for the
original determinant in the unchanged signed-vacuum units. It proves

\[
|P-P_\Phi|<2^{-3N^4/2},
\qquad
|P-P_\Phi|_{N=36}<2^{-2519424},
\qquad |m|\le1/2592.
\]

The identical estimate holds for the physical Ward denominator. In the
original condition's raw-numerator convention, multiply both sides by
`Z_N(m)^2`. This factor is strictly positive. Thus the estimate retains
the original orientation; it is not a sign assertion obtained by changing
the two-channel frame. The retained integral is still normalized by the
original `Z_N(m)`, not by a restricted partition function.

This is an estimate for the exact decomposition of the complete integral
into its retained and complementary contributions. The complementary term
is bounded and remains part of the original quantity. No field, source
degree, kernel stratum or clover leaf is removed from the physical theory.

## 3. Independent analytic review of the proposed supplier

### Original signed normalization

Use the source constants `a=1/2592` and `b=4-a`. On one spatial slice the
original matrix is `B_m=(4+m)I-H`, where `H` is half the sum of the six
directed covariant spatial shifts on the complete one-particle space.
Its norm is at most three. For a comparison mass `M>m`, the exact full Fock
density comparison has minimum occupation ratio `det B_m/det B_M`.
The mass-independent congruence and positive transfer preserve the scalar
lower bound. Eigenvalue comparison, followed by the original thermal trace,
does not require an operator-order inequality for noncommuting powers.
Using `det B_M <= (M+7)^(6N^3)` and the exact heavy-mass leading coefficient
gives

\[
Z_m\ge[\det B_m(I)]^N Z_{\rm g}>0.
\]

Here `Z_g` is the same pure-gauge integral and `I` denotes identity links.
The flat field minimizes the spatial determinant: every closed walk in the
convergent expansion of `log det B_m` has positive hopping weight and a real
unitary-holonomy trace no greater than its flat value, with a negative
coefficient in that logarithm. The expansion is valid because `4+m>3`.
This is an application of the original [Fock normalization][massnorm], not
positivity of a negative-mass gauge-field Pfaffian.

For every admitted period the flat normalized second and fourth moments
of `H` are exactly `3/2` and `45/8`; the first and third vanish. These short
walks cannot wind. Summing the remaining convergent series with `||H||<=3`
gives the source's uniform bound

\[
\frac{\log\det B_m(I)}{6N^3}
\ge\log b-\frac{3}{4b^2}
-\frac{45}{32b^4(1-3/b)}.
\]

At positive comparison mass `a`, the full Wilson matrix has
`Tr(D_a^* D_a)/(12V)=(4+a)^2+4`. The arithmetic-geometric mean for all its
squared singular values gives `p_a <= [(4+a)^2+4]^(3V)`, where `p_a` is the
original positive-mass Pfaffian. Every fermionic mode is included.

### Pure-gauge tilt and complete source cofactors

For each axis, let `E_i` have its source meaning: the sum of the deficits
of the three face orientations containing that axis. Since `sum_i E_i=2E`,
Hölder and the [temporal transfer multiplier bound][tilt], equation (4),
give

\[
\mathbb E_{\rm g}e^{\beta E/3}
\le\prod_i(\mathbb E_{\rm g}e^{2\beta E_i/3})^{1/4}
\le3^{9V/2},
\qquad
\Pr_{\rm g}(E\ge3V/2)\le3^{9V/2}N^{-2V}.
\]

Only the pure-gauge comparison is rotated between axes. The original
fermionic temporal seam remains fixed. The pure-gauge multiplier follows
by reducing each of the `3V` temporal face couplings to one third, whose
per-face cost is at most `3^(3/2)`.

On the full cap, with `W` the original nonnegative Wilson Hermitian part,

\[
D_a^*D_a-D_m^*D_m=(a-m)(2W+a+m)\ge0.
\]

Paired singular-value comparison bounds every complete unit `2j`-row
complementary Pfaffian by `a^(-j) p_a`, including singular backgrounds.
The [original full-row calculation][bulk] supplies the coefficient
`2304N^3`: the complete clover gives row norm at most twelve, the original
spinor contraction costs at most sixteen unit-bounded coefficients, and
the centered-difference weights have absolute sum one. Thus
`16 * 12^2 * N^3 = 2304N^3`. The full spatial sum, both current columns,
all six planes and four leaves remain. The proof estimates the original
supercurrent and mixing rows directly; it does not replace the full Ward
defect by its quadratic part.

The unrestricted or retained absolute row costs at most

\[
\frac{2304N^3}{a}
\left(\frac{1+a}{1-a}\right)^{6V}
\]

in original signed units. Multiplying one tail estimate by one such row
and telescoping both products of the determinant gives the full error
bound

\[
\begin{aligned}
|P-P_\Phi|\le{}&4\left(\frac{2304N^3}{a}\right)^2\\
&\times\left\{
\left[\frac{(4+a)^2+4}{b^2}\right]^3
\exp\!\left[6\left(\frac{3}{4b^2}
+\frac{45}{32b^4(1-3/b)}\right)\right]
\frac{3^{9/2}}{N^2}
\left(\frac{1+a}{1-a}\right)^6
\right\}^{V}.
\end{aligned}
\]

The two histories are integrated independently before forming their
products. There is no substitution of a one-background product mean.

### Exact margin and all-cutoff quantifiers

I independently replayed the source's rational exponential enclosure:
the quantity in braces, evaluated at the largest case `N=36`, raised to
the tenth power is strictly less than `2^(-16)`. The exponential is
bounded by `(1-x/128)^(-128)`, where `x` is exactly the positive exponent
displayed above and satisfies `0<x<128`. This proves a strict factor below
`2^(-8/5)` at every larger admitted cutoff.

Also `(2*2304/a)^2 < 2^48` and

\[
48+6N<N^4/10\qquad(N\ge36).
\]

For the latter, `N^4-60N-480` is positive at 36 and its exact integer
increment `4N^3+6N^2+4N-59` is positive thereafter. Hence the prefactor is
strictly below `2^(V/10)`. Combining the two estimates proves precisely
`|P-P_Phi| < 2^(-3V/2)`, with no large-cutoff exception. The original
denominator uses the same source degree and full-row bound, so the same
telescoping proof applies to it.

The scalar tail theorem needs no numerical Haar integration, sampling
equilibrium hypothesis, nonzero Ward determinant or assumed lower endpoint
sign. Its uniformity is supplied by this analytic argument. The finite
checks only verify its constants, source algebra and stated finite geometry.

## 4. Clause comparison and non-duplication

The complete unchanged acceptance text is reproduced in the appendix.

| B08.3.3 clause | What the candidate actually supplies | Still missing |
| --- | --- | --- |
| 1: strict negative full numerator and sufficient margins at every required cutoff | An unconditional bound for its entire large-action contribution, in original signed units, with the exact all-cutoff margin `2^(-3N^4/2)` | A negative retained equilibrium mean exceeding that error; no sign of the full numerator is proved |
| 2: one common nonempty interval and fixed coupling family | The same lower endpoint, `K0=1`, all `3|N`, `N>=36`, and original clock as the already accepted B08.3.4 manifest | The missing lower sign is not supplied by the common-family match |
| 3: full signed law, complete currents and independent histories | All hold in the stated numerator and complement estimate; no ordered reference or filtered spectral source is substituted | The remaining signed equilibrium integral is unresolved |
| 4: any prescribed physical output coupling | The unchanged manifest prescribes no separate output coupling; none is silently added or solved | No result for an additional output-coupling constraint is inferred |
| 5: permitted complete alternative physical tuning proof | No alternative prescription is used | No complete B08.3 alternative or residual construction is supplied |
| Wilson route clauses | Original thermal law, complete clovers and both integrated histories remain | No whole-route tuning result is inferred |

The partial recommendation recognizes the new quantitative complementary-
integral supplier within clause 1, together with its verified physical and
common-family hypotheses. It does not treat preservation of already fixed
conventions as new research. The physical sign is precisely the missing
hypothesis that prevents completion.

B08.1 already credits the prescription, exact response and finite
normalization. B08.3.6 already credits the complete positive-current
normalization and two local transport moments. Neither award is repeated.
The present result controls the complete signed two-history determinant's
large-action error, with a strict absolute margin on every required cutoff.
It is not another estimate of the positive current norm or its two local
moments. The center-conditioning variance improvement is not assigned
another award.

For B08.3.5, this bound supplies no actual mass, admissible numerator zero,
nonzero quotient denominator at a chosen mass, or regular residual with
`N * abs(P/delta_hat)` tending to zero. Its expressly retained actual-witness
scope therefore remains open at grade zero. For B08.4 it supplies no
compatible interacting mass/coupling trajectory or additive counterterm
control; that gate also remains open at grade zero. B08.5's renormalized
local-output mass identification and full critical source domain are not
proved. A small absolute determinant error is not a small mass quotient.

## 5. Other existing evidence checked for possible credit

The #455–#509 titles and bodies were screened; the relevant exact proof,
scope reviews and handoff were read. This was not an independent reproof
of every theorem in all fifty-five pull requests.

| Evidence | Author and immutable proof pin | Scoring conclusion |
| --- | --- | --- |
| #456: same-mass pressure and connected mass response | OpenAI Codex GPT-6; `03f8830384eb6d0e47555ed9737eca7ab4a9c1fe` | Full negative-cap vacuum pressure and integrated scalar response do not give the oriented Ward numerator, admissible residual or full physical source ratio. C14/C18 retain default partial. |
| #459: signed clover and equation contact | OpenAI Codex GPT-6; `e0b11acf98a06889aca3c3ada8954728a8f3839a` | A bare local contact and fixed-pattern coefficients do not supply the physical separated two-history tuning sign or renormalized contact hierarchy. Existing partial grades remain. |
| #469: two-history frequency signs | OpenAI Codex, model version unrecorded; `5884e998493c44981587568f31c21cfe000da252` | The source explicitly retains the unrestricted spectral complement as unpaid. It cannot replace the full original B08.3.3 numerator. |
| #491: physical beta response at the original cut | GPT-6 Astra Pro, `/root/thermal_interference`; scientific input `6e6b8a885167a7d4005d531344b4b8f713c34380`, imported at `f4dd5e49baae8ae5dadbe5d227336ca03f11f5cd` | Exact full-current response retains all terms but supplies no sign or small relative remainder. It does not earn a second B08.1 response award. |
| #499: transported resolvent and signed pressure | OpenAI Codex GPT-6; `1d4d1518e31079a6ccea5000a506700caa95be12` | The total log normalization error may grow with volume; no full source ratio or tuned trajectory follows. Its existing scope review rejects C14–C18 grade increases. |
| #504: fixed-clock signed Ward root | Renko6626 operator, OpenAI Codex attribution in the reviewed intake; main import `2be3df8b5c09ae7e6cd91341c8eb7337687efcde` | `N=24n^8`, `t=n`, and `0<g<=exp[-exp(N^5)]` give a free-limit benchmark, not the declared interacting `t=N/3` family or a proved equivalent prescription. |
| #455/#464: conditional shooting and mesoscopic exclusion | Original attributed Codex work under Renko6626; imported at `29b199985cee866680ef5704fddb8b120760a2b7` and `203c3929291643d683909bbb173f54548213f8ae` | The actual endpoint/response premises remain unpaid; the mesoscopic numerator is positive on its own shrinking strip. Neither constructs the required lower signal or trajectory. |

The Claude-authored [original mass-condition packet][condition] is already
credited in B08.1. The Claude Code mass-convexity theorem (main blob
`fff2a65b9b06e07de6a0fae4e316beab04e764ea`) controls the vacuum scalar,
not a physical Ward root. The Claude Code W6 two-parameter-shooting note
(main blob `10b4c08494055fb777690534cb217f6c1725a60f`) leaves its actual
interacting one-step premises (I1)–(I4) and trajectory premises unproved.
A reviewer from the GPT family could review a Claude-authored result for a
nondefault grade, but a different family cannot supply these missing
mathematical clauses. No nondefault grade is recommended here.

## 6. Validation and bounded integration handoff

Eight immutable inputs were fetched as base64 and checked against their
actual Git blob hashes. The original checker was executed with assertions
enabled:

```sh
python3 -I -B /workspace/scratch/b3acd179421d/wilson-score-audit-inputs/verify_ward_center_clocks.py
```

It reported the strict tenth-power tail factor and passed the nine periods
36, 39, 42, 45, 48, 51, 54, 57 and 60. A separate exact-rational Python
calculation checked the tail factor, all-cutoff prefactor inequality,
`3*36^4/2=2519424`, full-row constant, flat second and fourth moments,
and 2,401 determinant telescoping identities. No full interacting integral,
Lean build or empirical equilibrium sign was computed.

Selective integration is preferable to merging all of #298. For this exact
supplier the necessary analytic chain is the candidate tail theorem; the
original complete-row constant from `negative_mass_bulk.md`; the temporal
tilt, equation (4), from `temporal_plaquette_transfer.md`; and the original
Fock normalization, equations (2)–(6), from `wilson_mass_normalization.md`.
The last blob already occurs unchanged in main at
`n1/research/stage45_curved_20261124/mass/wilson_mass_normalization.md`.
The current original Ward definition and accepted common-family manifest
fix conventions and cutoff quantifiers. The new review and the distinct
second review can scope acceptance to the tail estimate alone.

The all-origin center geometry, product-proposal optimization, empirical
checkpoint records, rigid-ghost extension and center-block covariance
improvement are not necessary to this tail estimate. They need not be
imported or awarded merely because the source note links them. Retaining
the existing broad review unchanged would import unrelated reviewed
claims and their links; alternatively keep it at its immutable external
pin and use the new narrowly scoped reviews. Source copies must retain
attribution and immutable antecedent links. Do not rewrite historical
claims as a new theorem or silently describe the original PR as merged.

**Signed acceptance:** the complete original-numerator tail supplier is
analytically accepted at the displayed scope. B08.3.3 default partial is
supported, subject to the separately recorded second scope review and
ordinary canonical assessment process. Its negative equilibrium mean,
B08.3.5 actual witnesses, B08.4 compatible trajectory and all later physical
closure requirements remain open. No extra award is proposed.

### Maintained intake and direct evidence availability

The bounded research intake consists of
`n1/research/wilson_compact_ward_root/signed_numerator_tail_20261212.md`,
`check_signed_numerator_tail_20261212.py` and
`signed_numerator_tail_20261212_checks.json` in the same directory.
The note reproduces the existing tail theorem, signed floor, complete-row
constant, independent-history accounting and required pure-gauge tilt.
It imports no empirical records or unrelated mask/sampling claims. Its
focused checker passed exactly 2,415 assertions; its receipt binds the
proof and checker. The original theorem remains attributed to #298.

Once the maintained note and separate reviews are published, a canonical
assessment may cite their actual new immutable publication pin as direct
evidence. Do not relabel the historical #298 head as merged. If the old
head itself is directly added to closure evidence, retain open-PR
availability and compute main-only credit accordingly.

[workflow]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/19e99ef91ceb4c2da27f43aa6b0e724a0cf89a09/n1/milestones/workflow.md
[tail]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5b280a7522d09b9f39f7d65ea749d594f52a1c53/n1/research/wilson_compact_ward_root/ward_center_thermal_floor.md
[oldreview]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5b280a7522d09b9f39f7d65ea749d594f52a1c53/n1/research/wilson_compact_ward_root/ward_sampling_moment_review.md
[family]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_bv_current_defect_20261201/construction_manifest.json
[massnorm]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_tuning_existence_20261128/inputs/wilson_mass_normalization.md
[tilt]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/temporal_plaquette_transfer.md
[bulk]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5b280a7522d09b9f39f7d65ea749d594f52a1c53/n1/research/wilson_compact_ward_root/negative_mass_bulk.md
[condition]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/437bce05fdfb2d49052d14d78b1ffa0555028145/n1/research/team_20261124/b08/README.md

## Appendix: literal unchanged gate acceptance

Extracted verbatim from input ledger blob
`fd0c8040deacdd6d2a3aec4ee09ef941919d9c8e`.

### B08.3.3: Actual negative-side physical tuning signal on the common family

1. On one declared actual construction family with the common coupling data fixed, prove a strictly negative complete original physical numerator at the declared lower side of each required mass-search interval, for every required cutoff. Supply strict margins with sufficient cutoff dependence for their stated use.

2. The lower and upper search sides must belong to the same nonempty verified parameter interval and the same original physical coupling constraint. A constant K0, if used in g_N^2=K0/log N, is fixed once for the entire family and all children; it may not shrink with N or be chosen independently for this side. A finite prefix may be treated separately only if the whole declared required regulator set is covered.

3. Retain the complete signed gauge/Majorana law, all original current terms and every independent integration in P. Ordered reference signs, fixed-period weak-coupling neighborhoods, an unproved relative-current hypothesis or an auxiliary scalar sign do not complete this child.

4. If a fixed physical output coupling is prescribed, establish this negative signal on an actual mass search that already satisfies that same coupling constraint; a different held-fixed bare parameter does not qualify.

5. A separately reviewed proof of every unchanged original B08.3 acceptance, scope and route-specific clause discharges this child directly. This includes a complete controlled-residual construction without endpoint signs, exact roots, uniqueness, an electric/magnetic comparison or the particular source arguments described here. No new restriction is placed on a proved equivalent physical mass prescription.

Scope boundary: A one-sided actual physical existence supplier. This does not force a usable numerator zero or complete the physical mass limit by itself.

Wilson-specific acceptance:

1. Apply every displayed child clause to the original full Wilson Ward condition and complete normalized source functional; retain the spatially periodic and temporally antiperiodic Majorana law, all clover leaves and both independent histories for products of integrated amplitudes.

2. A separately reviewed proof of every unchanged original B08.3 acceptance, scope and route-specific clause discharges this child directly. This includes a complete controlled-residual construction without endpoint signs, exact roots, uniqueness, an electric/magnetic comparison or the particular source arguments described here. No new restriction is placed on a proved equivalent physical mass prescription.

Current status: open. Remaining condition: No inspected evidence proves the negative signal on the prescribed interacting running family at every required cutoff.

### B08.3.5: Admissible actual tuning and every remaining physical existence quantifier

1. Supply every remaining unchanged original B08.3 clause on the same complete physical family. Construct actual masses at every required regulator and the specified physical coupling, inside verified parameter domains, with either exact original physical mass zero or quantified residuals whose product with N tends to zero on the required Wilson sequence.

2. If using B08.3.3-B08.3.4, use the actual complete real continuous numerator to obtain its zeros and prove that a chosen zero is admissible for the original quotient, or produce nearby regular residual witnesses with the required physical limiting rate. A common numerator/denominator zero is not an admissible root. A theorem about an empty or only hypothetical critical zero set does not complete this child.

3. Provide all existence and response estimates actually used by the chosen construction, at the same actual coupling. If a fixed physical output coupling is prescribed, establish simultaneous mass/coupling solvability. Preserve all original source, defect, normalization and physical-unit terms. A named auxiliary coordinate root is insufficient without its proved exact physical relation.

4. For a residual construction, retain the full limiting quantifiers: for every positive physical precision, all sufficiently large required cutoffs admit a regular mass with smaller N-scaled mass, together with the actual choices or effective selection data the chosen construction needs. No prescribed stronger rate, uniqueness, nonzero tuning slope, uniformly bounded mixing, physical gap or exact root at every cutoff is added.

5. Uniform compatibility of the chosen masses as an interacting trajectory, and their full critical locality/source identification, remain B08.4 and B08.5. They are neither silently required here nor discharged by this child.

6. A separately reviewed proof of every unchanged original B08.3 acceptance, scope and route-specific clause discharges this child directly. This includes a complete controlled-residual construction without endpoint signs, exact roots, uniqueness, an electric/magnetic comparison or the particular source arguments described here. No new restriction is placed on a proved equivalent physical mass prescription.

Scope boundary: The entire actual tuning remainder. This child does not earn points from a conditional witness search, from existence assumptions, or from administrative closure.

Wilson-specific acceptance:

1. Apply every displayed child clause to the original full Wilson Ward condition and complete normalized source functional; retain the spatially periodic and temporally antiperiodic Majorana law, all clover leaves and both independent histories for products of integrated amplitudes.

2. A separately reviewed proof of every unchanged original B08.3 acceptance, scope and route-specific clause discharges this child directly. This includes a complete controlled-residual construction without endpoint signs, exact roots, uniqueness, an electric/magnetic comparison or the particular source arguments described here. No new restriction is placed on a proved equivalent physical mass prescription.

Current status: open. Remaining condition: The actual same-family masses or sufficient residual witnesses and their required quantifiers remain missing. A complete alternative original proof is fully admissible.

### B08.4: Compatible interacting bare trajectory and additive tuning

1. Select the mass and coupling choices, including any controlled tuning residuals from part 3, as one compatible interacting bare trajectory over the cutoffs and physical scales of the stated construction, with the quantitative additive tuning and uniformity needed by original B08.

2. Keep the selected parameters inside the admissible parameter domains used in the mass argument. Establish compatibility and the original physical soft-mass limit for this same family; unrelated solutions at separate regulators do not suffice.

3. A direct trajectory construction is allowed. This part does not add full C14/C15 ultraviolet closure, a mandatory renormalization-map implementation, an infinite-volume theorem or a mass-gap theorem.

Scope boundary: The interacting trajectory and its additive tuning at original B08 scope, not a separate proof of the complete ultraviolet construction or every other milestone.

Wilson-specific acceptance:

1. Prove a single compatible Wilson bare trajectory with the required additive mass counterterm control and N times the original physical Ward mass tending to zero on the stated running-coupling/cutoff sequence. The controlled residual option in part 3 remains admissible; exact roots are a sufficient method.

2. Any backward or joint blocking argument must retain its complete physical action and source dependence. A direct proof meeting the same trajectory statement is equally admissible.

Current status: open. Remaining condition: No compatible full interacting critical bare trajectory on the prescribed cutoff sequence has been proved with the required additive tuning and common parameter domain.
