# Scope review of the spin setup of the adjoint overlap route

Review of [the proposal for map 1.12.0](overlap_spin_1_12.md), commit
**124f76d70cb7464e5990d54b821700ce90e09576**,
blob **db9a4b928f08a3830b08d8c347b6e20ce20099bb**.
[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.

The reviewer is a separate AI agent. It is of **the same model family** as the author
of the proposal and of the transfer notes. This is not external refereeing and not
formal verification. A reading by another model family is still requested.

The rules are [workflow §§2–6](workflow.md), blob
**71948dd8af35fc94564b5b8857963fc169bb6bd8**. The map is 1.11.0 with ledger
**49c1b7b4a53fee34f25610a498d6141cf4ab53c0** and assessment
**74480f7f61baaab6f738fbcb93623d0b65e07c09**. AP means Majorana spin antiperiodic on
all four axes. T means antiperiodic time and periodic space. The operator accepted the
AP prescription. That is not used here as a reason for any grade.

## 1. Decisions

**The proposal is not accepted as written. It is accepted after corrections R1–R12 of
§9.** R1 corrects a false statement. R4 and R7 close ways in which a grade could survive
without evidence. No completed record of the sample and no partial record of the sample
loses its grade once the corrections are made.

| Question | Decision |
|---|---|
| 1. Shared clauses | No meaning changes for another route. The place where the reading is recorded must be corrected (R5) |
| 2. A01, A02–A07, B01–B10 | A01 is met. Nothing in A02–A07 or B01–B08, B10 is broken. B09 keeps half credit only with new evidence. Two additions (R6) |
| 3. Local soft mass | Admissible. All twelve B08 leaves and C16 keep `complete`, under R1–R4 |
| 4. Completed records | The records opened in §5 keep `complete`. D02.1, E13.1, D05 and C14.1 need evidence that transfer §4 does not assign to them (R8) |
| 5. Partial records | None of the thirteen opened loses half credit. B09 needs its evidence and its review field replaced (R10) |
| 6. Rules and accounting | Not strict enough as written (R7, R9, R11). The claim on the other three routes is correct |
| 7. Hypotheses and exclusions | Listed in §8. They are required (R12) |

## 2. Question 1: shared clauses

I compared the twenty-one listed leaves with the ledger text, and searched all clauses
for thermal, seam, periodic, temporal, parity trace, spin boundary, temperature, torus
and boundary.

**Decision: the shared text keeps its meaning for the other three routes.** Proposal §3
confines the reading to `adjoint_overlap` and changes no shared word. The list has
twenty-one members, as stated.

* A01, A07 and B09 are rightly not reread. Their words describe a distinction.
* B08.3.6 has only "spatial" words and no seam word. Its place on the list is harmless.
* These leaves use neutral words and need no rereading: A02 ("boundary convention"),
  A08, B03, B04 and B06 ("temporal"), B08.1 ("boundary conditions"), B08.2.1, C04, C12
  and C14.2 ("tori"), D06.2, D08, D10.2 ("prescribed boundary conditions"), D12
  ("infrared and boundary conditions"), F02, F03 and F09. They are read with AP.

Three defects concern the record of the reading.

1. **The field.** Of the twenty-one leaves, A01, A07 and B09 have no field
   `route_acceptance`. In the B08 leaves that field is a word-for-word copy of the shared
   clauses. In 34 other entries of C14, D and E, parent D03.2 included, its first line is
   the old route description with "temporal-antiperiodic". See R5.
2. **Other route text.** [Workflow §3](workflow.md) says "thermal seam" for this route.
   The route entry and `route_assessment_scopes` of the ledger change too. See R5.
3. **The letters AP are already in use.** In map 1.11.0 "AP" means antiperiodic
   **time**. It occurs in the records of A09, B08.2 to B08.4, C01, C02, C07, C13, E01,
   E03 and E05, for example "physical AP seam, cutoff 6 divides N" and "actual AP time".
   These old lines read as if they were already the new prescription. See R7.

## 3. Question 2: A01 to A07 and B01 to B10

**A01 is met.** The text asks for the group, the field, the action, the gauge domain, the
spin structure, orientation, bare parameters and normalization. Proposal §2 fixes each.
The second clause asks which finite-volume functionals lead to the zero-temperature theory
on $\mathbb R^4$, and asks to separate an ordinary trace from a periodic supertrace. Items
2 and 3 of §2 do both: AP cubes, cutoff first, side second, and an ordinary trace over
antiperiodic states. The shared scope note allows this. Three remarks:

* On an AP cube inverse temperature and spatial size are removed **together**. No
  statement about a zero-temperature state at finite spatial size is available.
* AP breaks supersymmetry at every finite side. No finite-volume supercharge, Witten
  index or unbroken supersymmetry identity may be read from this box. The exact
  regulated Ward identities keep their defect and seam terms. The proposal must say so
  (R6).
* A01 does not assert that the limit exists. That stays with the C, D and G gates.

**A02–A07.** I opened the seven texts.

| Leaf | What could break | Decision |
|---|---|---|
| A02 | "boundary convention" | Links stay periodic. Not broken |
| A03 | Skewness and orientation | Needs real seam signs and an even number of sites. Not broken |
| A04 | Zero-mode coefficients | Polynomial minors for any real signs. Not broken |
| A05, A06 | None | No boundary condition is used. Not broken |
| A07 | Strict positivity at $m=0$ | The identity field has $\sin p_\mu\ne0$ on every axis for even extents. Not broken |

**Even extents.** The old description allowed odd spatial extents. The new one does not.
This is a narrowing of the declared range. It removes no clause.

**B01–B10.**

| Leaf | Seam step | Decision |
|---|---|---|
| B01, B05 | Hop norms, and $\Vert D_m^{-1}\Vert$ at positive mass | Keep |
| B02 | The free form is positive at each spatial momentum separately ([joint §§1–2](../research/joint65_20261211/seventy_1212/joint.md)). The Ward calibration there uses $(2\pi/N,0,0)$ and is dropped. It is not needed | Keep |
| B03, B04 | Time shifts and time reflection see the time seam only | Keep |
| B06 | One lift that keeps the source off all seams | Keep |
| B07 | Fixed even time extent and growing space, a rectangular AP torus | Keep, at fixed spacing only |
| B08 | See §4 | Keep |
| B09 | Slice sums and the momentum $(2\pi/N,0,0)$ | Half credit only with new evidence (R10) |
| B10 | One functional with one choice of seams throughout | Keep |

The closure note of B02 says "Exact positivity fails". Its certificate on $6^4$ uses
$(\pi,0,0)$, which is not on the AP mesh. The new note must cite
[the local obstruction](../research/joint65_20261211/seventy_1212/positive/obstruction.md)
or drop the sentence. The comparison with Wilson in joint §1 is between two T laws.

## 4. Question 3: the local soft mass

The evidence is [Ward (1)–(10)](../research/overlap_adjoint_20261205/overlap_antiperiodic_ward_dec25.md),
blob **6ef50c5fd45efc5c925354a156d48a4df93dede7**,
[the calibration](../research/overlap_adjoint_20261205/overlap_antiperiodic_calibration_dec25.md),
blob **fb547c74a060865e58a897a101757a0a025c9aff**,
[transfer §5](../research/overlap_adjoint_20261205/overlap_antiperiodic_transfer_dec25.md),
blob **1a67011c9425be742cd5cff4acbcb73e3a67962d**, and
[the hierarchy](../research/overlap_adjoint_20261205/overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.

**The change is admissible in kind.** B08.1 asks each route to *specify one*
prescription. It does not name the slice. But B08.2.2.1 speaks of "the same original
physical mass prescription", and B08.3 and B08.4 of the original zero-soft-mass limit. The
local reading is not a proved equivalent of the slice reading. So the record must say that
these words mean the prescription declared in B08.1 of this route (R3).

**One sentence of proposal §5 is false.** It says that the other two conditions of C16
"keep their form". Only the gauge condition does. The wave condition of the T trajectory
is read at $\pm\pi e_0$. Its other three components are zero, and zero is not on the AP
mesh. Hierarchy (1) replaces $e_0$ by $e=(1,1,1,1)$, with physical momentum $\pm\pi e$ of
length $2\pi$. I checked the normalization $W^\chi(\mathcal D)=-1$ by hand. This is a
second new renormalization condition, and the records must say so (R1).

**The calibration constants.** I recomputed them from the two source notes.

| Constant | Result |
|---|---|
| Variation $1/25$ for $\widehat c_2$ and $2/25$ for $\widehat\tau_1$ | Correct |
| Derivative in $K$ at most $N^5/1200$ on $[1,2]$ | Correct |
| Interval radius $\eta_N\cdot1200/(2N^5)$, which leaves a margin $\eta_N$ | Correct |
| $\lvert\delta_N(0)\rvert\ge\eta_N^2$ in (3) | Correct |
| $r_N=\min(1/4,\eta_N^2/(8M_N))$ and the three bounds (4) | Correct |
| Normalization of the weight $f$ | Cancels in $\mathfrak m$ |

Two points are open in the text. *First*, §1 there chooses sites and weights "at each
$N$". The first clause of B08.1 asks for **one** prescription. A separate choice at each
cutoff would be a family of prescriptions (R2). *Second*, $n_*$ exists and is not
computed. B08.2.1 asks for "every required cutoff" and B08.3 for "every regulator
required", so the required set must be declared (R4). The admission rule at the end of the
calibration note does this. An even $N$ is admitted if the finite momentum sums for $c_2$
and $\tau_1$ in Ward (9) are certified to be nonzero.

**Leaf by leaf.** All decisions assume R1–R4.

| Leaf | What the clause asks | What supplies it for AP | Decision |
|---|---|---|---|
| B08.1 | One prescription, exact response, limit condition | Ward (1)–(3), quotient rule, $\mathfrak m/a\to0$ | Keep |
| B08.2.1 | One coupling family, regular domains, complex disk | Calibration (3), (4) | Keep |
| B08.2.2.1 | An absolute lower bound with its cutoff dependence | $\eta_N^2$, defined by a terminating computation | Keep |
| B08.2.2.2 | The bound holds on the actual tuning domain | At $m=0$ itself, and on the disk of radius $r_N$ | Keep |
| B08.3.1–B08.3.6 | Either the listed method, or a direct proof of original B08.3 | The last clause of each. $\mathfrak m_N(0)=0$ exactly, denominator nonzero, one $K_0$ | Keep |
| B08.4 | One compatible trajectory | $m=0$ and $\beta_N=4\log N/K_0$ on the admitted set | Keep |
| B08.5 | Domain of the critical trajectory, and identification with the soft-mass coefficient | Transfer §5 with [Codex's Ward note §§3–4](../research/overlap_adjoint_20261205/overlap_ap_ward_dec25.md), blob **5545602909174af6e775806f92bcb4189b855a31** | Keep |
| C16 | An explicit condition at a fixed physical scale, remainder bounds, relation to bare data | Hierarchy §1 items 1–2 and §§2–4, with (1) for the wave | Keep |

For B08.3.3 and B08.3.4 no sign on either side of the root is claimed. For B08.5 the
sixteen momenta $(\pi/n_0)(\pm1,\pm1,\pm1,\pm1)$ lie on every mesh of the sequence,
because $n_s(i)/n_0$ is odd. The set is stable under $p\mapsto-p$ and under every axis
reflection. Those are the two properties that the scalar note uses.

**What is lost.** The slice at $N/3$, the opposite-sign patches of the old B08.1 evidence,
the cutoffs below the admitted set, and any agreement with the slice away from $m=0$.
Codex reviewed the Ward note and transfer §5. It did **not** review the calibration note.
That note has only a reading by the author's family and this one.

## 5. Question 4: completed records

The count is right: $22+36+12+5=75$, with 70 leaves and 5 parents. The checker of the
transfer note was run again and passes.

"Opened" means that I read the clause in the ledger and the seam step in a note that the
ledger cites. It does not mean that I verified the whole T proof.

| Record | Clause that names or uses the boundary | Where the seams enter | Decision |
|---|---|---|---|
| D02.2 | Every joint coefficient on the actual critical trajectory | Signs of lifts and rows. Pressure at $m=0$ in [moments §2](../research/overlap_adjoint_20261205/overlap_spectrum_moments_dec25.md) and [limits (1)](../research/overlap_adjoint_20261205/overlap_spectrum_limits_dec25.md) | Keep, with the formula of transfer §4 |
| C16 | An explicit condition at a fixed scale | Wave test at $\pm\pi e_0$ | Keep, with hierarchy (1), R1 |
| C17 | Constants independent of cutoff and depth | Mesh bound, first boxes, target §2, signed lifts in tests and forests | Keep, with hierarchy item 3 and Codex's measured, raw, graph and continuation notes |
| B08.5 | Soft-mass coefficient of the output | Slices at $1/3$ and $d/3$, modes $\pm\pi e_0/n_0$ | Keep, transfer §5 |
| D05 | Fixed normalization, witness against every Gaussian | [Probe §1](../research/overlap_adjoint_20261205/overlap_spectrum_probe_dec25.md) fixes wave and mass by the T conditions. Moments and limits use the massless pressure | Keep, **with R8** |
| D10.1 | "original contacts and seam" | Box pressure. One step of [the windows note](../research/overlap_adjoint_20261205/overlap_massless_windows_dec23.md) on the side $n$ | Keep, with [slab (1)](../research/overlap_adjoint_20261205/overlap_thermal_boxes_slabs_dec23.md) |
| E13.1 | "thermal sequence", "original denominator" | The sharp residue uses a T pressure chain | Keep, **with R8** |
| C14.1 | "original normalized thermal", "spin boundary" | [Gauge rows (2)](../research/overlap_adjoint_20261205/overlap_thermal_rows_gauge_dec23.md) at $a/\sqrt\ell\le m\le a$ | Keep, **with R8** |
| D01.1 | "original normalized thermal" law | As D10.1 | Keep, with slab (1) |
| E07.1 | One expanding sequence, first defect | [Corner pressure (1)](../research/overlap_adjoint_20261205/overlap_corner_pressure_dec19.md) in clovers §3 | Keep, with [resolvent (2), (13)](../research/joint65_20261211/transported_resolvent_dec12.md) |
| E04 | One explicit nonzero witness | Witness momentum $(0,0,0,\pi/2)$ | Keep, with transfer (1) at $(\pi/2)^4$ |
| E01 | List of channels on the lattice | Axis group of order 96 | Keep, with order 384 on the cube and the counts $1,2,0,0$ |
| D02.1 | "expanding-volume thermal sequence" | The valence proof rests on a long T pressure chain at $m=0$ | Keep, **with R8** |
| E08.1, E16.1 | "thermal seam, the original denominator" | [Diagonal §§2, 4](../research/overlap_adjoint_20261205/overlap_repeated_diagonal_dec23.md): seam off the box, same pressure | Keep, as E07.1 |
| D04.1, D06.1, D07.1 | "original normalized thermal" | As D10.1 | Keep, with slab (1) |
| B02, B07 | See §3 | See §3 | Keep |
| C15 | Generated remainder | Signs of shortest lifts only | Keep |
| C08 | Bound at $m=0$ | $\sin(\pi/N)$ of the time momentum | Keep. It holds on any one axis |
| C13 | Complete extraction | Lift sign $(-1)^{n_0}$ | Keep, with the sum of all four windings |
| A09 | Center-background law and index | Spin line in [the index note](../research/overlap_adjoint_20261205/nonabelian_center_index.md). It treats every flat character by a gapped path | Keep, **with R6** |
| C03, C05 | Local norms, exact blocking | Signs do not enter the norms. A winding coarse hop keeps its sign, and a factor $3^j$ keeps an extent even | Keep |
| C09 | One-loop coefficient | Ultraviolet annulus. The note covers "periodic or AP shifted" sums | Keep |
| E03 | One contact and its vacuum subtraction | "The seam is temporal and unaffected by this spatial reflection" | Keep, after moving the seam back by site signs of determinant one |

**E13.1.** Transfer §4 says that the resolvent bound "covers the acceptance clauses". This
does not follow from what it cites. The residue (2) of
[the residue note](../research/overlap_adjoint_20261205/overlap_current_products_residue_dec23.md),
blob **7e8934568140f25551dc572d0e46b298d2ece6e0**, uses the curvature projection of
[the low note](../research/overlap_adjoint_20261205/overlap_current_products_low_dec23.md).
That note uses [rectangle moments](../research/overlap_adjoint_20261205/overlap_rectangle_moments_dec13.md).
They need a smaller pressure error per site than $\log^2\!\beta/\beta$, also on
$\beta^{-1/4}\le m\le1$. Two repairs work.

* *Lower bound.* The second clause allows "a nonzero singular contribution **or lower
  bound**". On the spectrum of $D$, with $|2z-1|=1$ and $w=m+(1-m)z$, one has
  $\operatorname{Re}w-|w|^2=m(1-m)(1-|z|^2)\ge0$. So $\operatorname{Re}D_m^{-1}\ge1$ for
  $0<m\le1$. For $h=f$ the Hermitian part of $a^3$ times the pair is at least the contact
  matrix of residue (5). Its limit is $24I_0\mathcal P_{\mu\nu}\int|f|^2$ with
  $I_0>1/14$. This limit uses only clovers (3) at offset zero, which needs a pressure
  error $o(V/d^8)$. The resolvent bound supplies that. The third clause uses segments,
  placements and clovers, as in E07.1.
* *Sharp coefficient.* [Massless boxes (4)](../research/overlap_adjoint_20261205/overlap_massless_boxes_dec23.md),
  blob **d59b0d2e1ca7ac0da377eebe1455922f92e6d2cc**, hold for AP by
  [addendum §1](../research/overlap_adjoint_20261205/overlap_antiperiodic_addendum_dec25.md)
  and are strong enough for the rectangle moments. Only with this citation may the closure
  note keep $24I_m$ and the hypothesis line on the Hermitian part at $m=0$.

**D02.1.** Transfer §4 has no paragraph for it. Its valence notes use sharp projections,
conditional information, a spatial grid and scale sources of 19–22 December. Nobody
followed that chain for AP, and massless boxes (4) do not replace it. The repair is
[expanding words §§1–2](../research/overlap_adjoint_20261205/overlap_mixed_expanding_dec25.md),
blob **b94e7cdd3daca0583b8e50e49361dd81709a7269**. It proves the **unmodified**
alternative, which the third clause of D02.1 allows, "at the degrees and on the gauges of
D02.1 within the common fit". It gives (2), the determinant (3), every ordinary surplus
and the vanishing for separated odd groups. For AP it rests on the same inputs as D02.2. I
found no use of D02.1 inside it. The record then speaks of the fitted trajectory and no
longer of a shrinking valence mass.

**D05.** The ledger cites moments and limits under D05. Transfer §4 assigns the massless
pressure formula only to D02.2. The same formula serves D05, so D05 must cite it too.

**C14.1.** Transfer §2 lists it under "changes of §§3–4", but §4 has no paragraph for it.
The change is slab (1), which applies because $1/\sqrt\ell\ge\beta^{-1/10}$ for large
$\beta$. The record must name it. The notes on probe, force, heat, trace, transport and
iteration were only searched, by the transfer author and by me.

**The shift $\xi$.** The proposal says that ten completed records use it. The target of
the edge notes fixes $\beta$ with this shift in its §1. The targets of the current, local
and repeated product notes inherit that sequence. So D03.1, D03.2.1, E08.1, E12.1, E13.1,
E14.1, E15.1 and E16.1 use it too. The number is **eighteen** (R9). The estimates use only
$0<\xi<1$, so addendum §3 repairs all of them in the same way.

**Records that I did not open to the seam step.** For A02–A08, B01, B03–B06, B10, C01,
C02, C04, C06, C07, C10–C12, E02, E05 and E06 I read the ledger clause, and searched the
cited notes for uses of the spin. I found nothing against the transfer table. For
D03.1, D03.2.1, E10.1, E12.1, E14.1 and E15.1 I read the clause, the target and the
pressure step only. For both groups I accept the class, not a proof.

## 6. Question 5: partial records

The rule is workflow §2: useful results exist, and a named part is missing. The counts of
[the reading of the partial records](../research/overlap_adjoint_20261205/overlap_antiperiodic_partials_dec25.md),
blob **44805e9036d599c1db421601fd2343c7214b9549**, add up to 33.

| Leaf | What the old partial result uses | Decision |
|---|---|---|
| B09 | Slice sums, their values $-36/N$, $-24/N$, and $(2\pi/N,0,0)$ | **Old evidence is lost.** Half credit stands on Ward (4), (9), (10), calibration (3), [common §§2–5](../research/overlap_adjoint_20261205/overlap_antiperiodic_common_dec25.md), [radius (1)](../research/overlap_adjoint_20261205/overlap_antiperiodic_radius_dec25.md) and [continuation (2)](../research/overlap_adjoint_20261205/overlap_ap_continuation_dec25.md) |
| C14.2 | Bands on interior tile links, box pressure, clover projection at $m=0$ | Keep, with addendum §2 |
| E08.2 | Local patch and winding contacts with the time seam | Keep, signs on all axes |
| E09, E11 | Fixed box, $g\to0$, sixteen central holonomies | Keep. Central signs do not touch adjoint hops, the free AP Pfaffian is positive, and the infinite free law is the same |
| D08 | Reflection and shifts in time, gauge marginal positive | Keep. All sides grow |
| D12 | "inside the physical box with the thermal seam outside" | Keep, with all four seams outside |
| F02, F03, F10 | Compact profiles in a box with time $\ge12b$ and space $\ge8b$ | Keep. The test takes the signs of all axes |
| D09, E16.2 | Inherit the four-space limit and the local patch | Keep |
| D11 | An exact center background made by central signs on links | Keep, with R6. Adjoint hops do not see these signs |

These are thirteen leaves, with E09 and E11 counted separately. **None loses half
credit.**

The field `partial_status_review` of B09 points to the scope review of the old slice
proof. If it stays, the record claims a review of evidence that no longer supports it
(R10). F01 and F04–F09 use free laws on the infinite lattice or in four-space. I read
only the reading note for them. They stand or fall with E09 and E11.

The hypothesis lines of all 33 records name the old seam. All must be rewritten.

## 7. Question 6: rules and accounting

**Section 4 of the proposal is right in kind and too weak in one place.** Rules 1, 3, 4
and 5 are accepted. Rule 2 accepts a T result if "its proof does not see the spatial
seams". Nobody has to show this. A grade could survive in four ways.

1. The first row of the table in §6 asks for "one added check that names AP". Old lines
   already contain "AP" for antiperiodic time. The check could be met by old text.
2. Row 1 of that table asks for no citation.
3. A record that no separate reviewer opened would look the same as one that was opened.
4. A review field that points to an old scope could stay.

R7 and R10 close these.

**Section 8.** The claim is correct for totals, weights, identifiers and dependencies of
`native_original`, `native_corners` and `wilson_majorana`. The totals must stay 39.8,
37.8 and 72.7, and main-only 34.8, 32.8 and 72.7. But the headline and the coverage are
maxima over routes. Both are 77.9, the total of the overlap route. **Every loss on this
route lowers the headline**, and it lowers the coverage unless another route has the same
grade on that leaf. The proposal does not say so (R11).

The order freeze, transfer, new decisions is correct. C18, C14.2 and B09 stay outside the
transfer step. This review decides nothing about their completion.

## 8. Question 7: lines that the new records must carry

"AP" must be spelled out in the ledger. A record takes the lines that apply to it.

**Hypotheses, every record.**

* H1. One adjoint Majorana field with the literal half overlap, the original smooth
  collar, the positive Berezin exponent and the complete source polynomial.
* H2. Majorana field antiperiodic on **all four axes**, in space and in time. Links
  periodic. All extents even. Trivial center background in the vacuum.
* H3. The mass range of the record itself: $m=0$, or its stated window.
* H4. The coupling family of the record itself. A record on a vanishing coupling, on
  $4\log N/K_0$, on a sequence with $\xi$, or on the fitted trajectory says which.

**Hypotheses, records with $\xi$.** H5. An allowed $\xi\in(0,1)$ chosen for the local
reading by addendum §3. The sequence starts at an admitted side.

**Hypotheses, B08.1 to B08.4.** H6. One declared weight $\varphi\ge0$ as in R2, with
support in the ball $K_{\rho_0}$ of radius $\rho_0/4$ around $\rho_0e_4$, $\rho_0\le1/4$,
scaled by the side. The cutoffs are the admitted even $N$ of R4. They replace "6 divides
$N$" and "$t=N/3$". One selected $K_0$. No value of $n_*$ or $\eta_N$ is computed.

**Hypotheses, C16, C17, D02.1, D02.2, D05 and B08.5.**

* H7. Equal sides $3^i$, $a_s=1/(n_0L^s)$, $n_0\ge n_*$ and large as in the trajectory,
  one target $x_*$ in a set of full measure, bare mass zero.
* H8. Gauge condition at $2\pi e_0$. Wave condition hierarchy (1) at $\pm\pi(1,1,1,1)$.
  Third condition $\mathfrak m=0$ for the local reading with $f=\varphi$ at the fixed
  distance $\rho_0$, in place of the slice at $1/3$.
* H9. The cutoff sequence of the target, with onsets that depend on the side and on the
  compact set.
* H10. The November inputs and their modified versions as in hierarchy §5. The
  modified lemmas are listed there and are not written out in full.
* H11. Where a permutation of axes is used: covariance of the instruction law of
  [repair §1](../research/overlap_adjoint_20261205/overlap_occupied_repair_dec24.md)
  under signed permutations is a named hypothesis.

**Exclusions, every record.**

* X1. No statement for spin that is periodic on some axis, and no comparison or equality
  of the two limits.
* X2. No finite-volume supercharge, Witten index or unbroken supersymmetry identity.
* X3. No nontrivial center flux in the vacuum, except where the record is about it.
* X4. No existence, uniqueness, clustering or gap for the limit on $\mathbb R^4$ beyond
  what the record proves.

**Exclusions, records on the fitted trajectory.**

* X5. No bound below the onsets. No constant uniform in the observation cube or in the
  auxiliary level.
* X6. No lower bound uniform in the cutoff for $\delta(0)$, $\mathfrak m'(0)$ or
  $\tau_1(0)$. No uniqueness of the root. No agreement with the slice reading away from
  $m=0$.
* X7. No cutoff-dependent gauge multipliers, composites or derivative bilinears.
* X8. No unrestricted volume limit at fixed spacing. No bound on the whole growing
  auxiliary array. No separately resolved renormalized index projection. No complete
  composite hierarchy of D03, D04, D07 and D10.
* X9. No positivity at a finite cutoff.

**Lines that must go or change.**

* B02: "Exact positivity fails", unless the local obstruction is cited.
* B08.1: the line on two restricted determinant signs.
* C16: "distance 1/3" and "physical momenta $2\pi$ and $\pi$".
* D02.1: the valence lines. D05: "one fixed thermal torus".
* E01: "equal-spatial-period permutations only" and "actual AP time".
* E13.1: $24I_m$ and the Hermitian part at $m=0$, unless massless boxes (4) are cited.

## 9. Corrections

### Required

**R1.** §5, last bullet. Replace it by:

> * C16 has three renormalization conditions. The gauge condition at $2\pi e_0$ keeps its
>   form and is imposed for AP. The wave condition changes. Its old test momentum
>   $\pm\pi e_0$ is not on the AP mesh. It is replaced by (1) of
>   [the hierarchy note](../research/overlap_adjoint_20261205/overlap_antiperiodic_hierarchy_dec25.md)
>   with $e=(1,1,1,1)$ and physical momentum $\pm\pi e$. The third becomes $\mathfrak m=0$
>   for the local reading. The records of C16, C17, D02.1, D02.2, D05 and B08.5 cite
>   this.

**R2.** §5, first bullet. Replace it by:

> * The first clause of B08.1 asks for one gauge-invariant prescription with its domain.
>   This is (1)–(2) there with one rational $\rho_0$ and one declared function
>   $\varphi\ge0$ with support in $K_{\rho_0}$, for example
>   $\varphi(y)=\max(0,\rho_0^2/16-|y-\rho_0e_4|^2)$. It is fixed once, for all cutoffs and
>   periods. On the family of the calibration note, at side $\ell$, take
>   $f(y)=\varphi(y/\ell)$. The finite weights there are the normalized values of this $f$,
>   not a new choice at each $N$. On the fitted trajectory take $f=\varphi$ for every
>   period. B08.5 also uses $f(y)=\varphi(y/3^i)$ at the distance $\rho_0 3^i$.

**R3.** §5, after the bullets. Add:

> For this route "original", said of a mass prescription, a separation, a quotient or a
> soft-mass limit in B08.2.1–B08.5, refers to the prescription that its B08.1 record
> declares, that is the local reading. The slice reading is not claimed to be equivalent.

**R4.** §5, after R3. Add:

> The required cutoffs of B08.2.1–B08.4 are the admitted even $N\ge16/\rho_0$: those for
> which the two finite momentum sums for $c_2$ and $\tau_1$ in (9) of the Ward note are
> certified to be nonzero. All even $N\ge n_*$ are admitted. The number $n_*$ exists and is
> not computed.

**R5.** §3, first sentence of the last paragraph. Replace it by:

> The reading is recorded in the route description, in the hypothesis lines of every
> record of this route, and in `route_acceptance.adjoint_overlap` wherever that field
> repeats the old route description (34 entries in C14, D and E). A01, A07 and B09 have
> no such field. In the B08 leaves the field repeats the shared clauses and stays equal to
> them. The route text in workflow §3 and `route_assessment_scopes` are updated with it.

**R6.** §2. In the route description replace "trivial center background" by "trivial
center background in the vacuum and on the trajectory". Add as items 5 and 6:

> 5. External center backgrounds stay available as a response variable, as in A09, D11 and
>    E01.
> 6. AP breaks supersymmetry at every finite side. No finite-volume supercharge, Witten
>    index or unbroken supersymmetry identity is claimed. The exact regulated Ward
>    identities keep their defect and the seam terms on all axes. That the limit exists is
>    not part of A01.

**R7.** §4, rule 2. Replace it by:

> 2. A result proved for T counts here only through a stated transfer. The record cites
>    the row and paragraph of the transfer note, or of a later note, that shows one of
>    three things: the proof does not see the spatial seams, or the changes are written
>    out, or a comparison with an error bound is proved. A line that only names AP is not
>    a transfer.

Add as rules 6 and 7:

> 6. In map 1.11.0 the letters "AP" mean antiperiodic **time** in the records of A09,
>    B08.2–B08.4, C01, C02, C07, C13, E01, E03 and E05. New records write "antiperiodic on
>    all four axes". No old line with "AP", "seam", "thermal" or "periodic" is kept
>    without rewriting.
> 7. The ledger change lists the completed records that no reviewer other than the
>    author's readers opened to the seam step. It also lists the notes that were only
>    searched, from transfer §7.

In the first row of the table in §6 write "one added check that cites its row in the
transfer note and says antiperiodic on all four axes".

**R8.** §6, after the table. Add:

> Four records need evidence that the transfer note does not assign to them.
>
> * D02.1 cites §§1–2 of
>   [expanding words](../research/overlap_adjoint_20261205/overlap_mixed_expanding_dec25.md)
>   for the unmodified alternative of its third clause. The valence notes are no longer
>   its evidence.
> * E13.1 cites $\operatorname{Re}D_m^{-1}\ge1$ with (5) of the residue note as a lower
>   bound. It keeps the coefficient $24I_m$ only if it also cites massless boxes (4) with
>   addendum §1 in place of the T pressure behind the rectangle moments.
> * D05 cites the pressure formula at mass zero of transfer §4, as D02.2 does.
> * C14.1 cites slab (1) for its gauge estimate.

**R9.** §6. Replace "Ten of the completed records" by "Eighteen of the completed
records", and add after that sentence:

> They are the ten that the addendum names, and D03.1, D03.2.1, E08.1, E12.1, E13.1,
> E14.1, E15.1 and E16.1, which inherit the same sequence.

**R10.** §7, last sentence. Replace it by:

> The evidence of B09 and its field `partial_status_review` must be replaced in the new
> ledger. The hypothesis lines of all 33 records and the route text of the 15 split ones
> are rewritten.

**R11.** §8, item 4. Add:

> The headline and the coverage are maxima over routes. Both now equal the total of this
> route. A loss on this route can lower both, and is reported for both.

**R12.** §8. Add as item 5:

> 5. Every record of this route carries the hypotheses and exclusions of §8 of
>    [the scope review](overlap_spin_scope_1_12.md) that apply to it.

### Optional

* O1. Add to §3 the leaves with neutral words listed in §2 above, as read with AP.
* O2. Drop B08.3.6 from the list in §3. It has no seam word.
* O3. Say in §2 that even extents on all axes narrow the old range.
* O4. In the transfer note correct "For E13.1 this covers the acceptance clauses", add
  paragraphs for D02.1 and C14.1, and name D05 beside D02.2.
* O5. In addendum §2 the sentence "No completed record depends on this claim" is right
  only once D02.1 has the evidence of R8. Say so.

## 10. What was not checked

* The November manuscript and the Lean sources.
* The T proofs themselves. I read them for their use of the spin, not for correctness.
* For C14.1: probe, force, heat, trace, transport and iteration notes. For D05:
  exterior, separation, rows, paths, hybrid, angles and contacts in detail. Most
  division and charged notes were only searched.
* The notes on filter, expansion and separation behind addendum §2, and the 19–22
  December pressure chain behind the valence notes.
* The proofs of the records named at the end of §5, and the partial leaves that are not
  in §6.
* `manage.py` and its tests against the new texts. I made no trial ledger.
* Codex's measured, raw and graph notes in detail. For them I used Codex's scope note and
  [the reading of its packet](../research/overlap_adjoint_20261205/overlap_ap_reading_dec25.md).

I ran five recorded checkers again: the AP hierarchy, transfer, Ward, Codex Ward and Codex
sources scripts. All passed. They test finite identities and free fields only.

## 11. Condition for the next step

The ledger change may start when R1–R12 are in the proposal. A reader of another model
family should first look at R1, the calibration note, and the replacements in R8. Those
are the places where a mistake of this model family would change a grade.

## 12. Confirmation of the corrected text

I read the corrected proposal, blob **9e1dfdac39a5b1a1a4a06d1c171c24ad33790848**, and its
full difference from the reviewed blob. It was not committed when I read it.

**Decision: confirmed.** The condition of §11 on R1–R12 is met for this blob. The
decisions of §1 and the limits of §10 do not change.

* The quoted text of R1–R12 is present word for word, apart from added links. The change
  to the route description (R6) and to the first table row (R7) are also made.
* O1 and O3 are included. For O2, B08.3.6 stays on the list with a remark that it has no
  seam word. That is accepted.
* Nothing else changes the scope. The only other edit replaces "It" by "The local
  reading" in §5.
* Section 9 describes this review correctly.

Three remarks for the ledger step. None asks for a change of the proposal.

1. In §5 the number $\rho_0$ is one with the property stated in Ward §3. Such a rational
   number exists and is not computed, like $n_*$. B08.1 is complete for any explicit
   $\rho_0\le1/4$. The later B08 leaves and the trajectory need the property. H6 and H8
   must say this.
2. With its new evidence D02.1 is on the fitted trajectory. It then takes H7–H11 and not
   H5, although the old record is one of the eighteen with $\xi$.
3. O4, O5 and the count of R9 are recorded in a later version of the addendum, blob
   **3ee756815717be618a550c11a1f010261885a1ed**, on the research branch. It is not on this
   branch. It must be on main before a record cites its §4. Its §5 says that this review
   "read §§1–3 and found no error in them". That is too strong. The review asked for
   corrections to §2 and §3, and did not check the three notes behind §2.

This confirmation is by the same reviewer. It is not the reading by another model family.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
