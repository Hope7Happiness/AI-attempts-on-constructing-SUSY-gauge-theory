# Which partial records keep a proved partial result with spin antiperiodic on all four axes

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap, all partial records of map 1.11.0.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **ae488a8fc812ecec4a2e87af6e2953581db3f38d**, ledger **49c1b7b4a53fee34f25610a498d6141cf4ab53c0**.
Use [the transfer note](overlap_antiperiodic_transfer_dec25.md),
blob **1a67011c9425be742cd5cff4acbcb73e3a67962d**. Its §3 is cited below as
**items 1–6**: mesh, moving a seam, open boxes, cuts in time, index, tests.

## 1. The question

The map gives half credit to 33 leaves of the overlap route, 22.1 points in
total. Their proofs were written for the thermal prescription, with
antiperiodic time and periodic space. The operator accepted spin antiperiodic
on all four axes (AP), with periodic links, trivial center and equal sides. The
transfer note read the 75 completed records. This note asks the same of the
partial ones: does each still have at least one relevant proved partial result
for AP?

This is a **reading of proofs by an AI**. It is not a new assessment, not
external refereeing, and it changes no grade, no status and no acceptance text.
The reader is of the same model family as the author of the transfer note.

Classes:

* **H**: the old partial result holds as written, up to naming the character.
* **C**: it holds with the changes named in §3.
* **C\***: the cited note itself needs no change. It starts from free laws on
  the infinite lattice or in four-space, and its input E09/E11 is class C.
* **R**: the old result does not survive, but another result already in the
  repository for AP advances the same leaf.
* **X**: neither.

## 2. Result

| Class | Leaves | Number |
|---|---|---:|
| H | D11 | 1 |
| C | C14.2, C18, D01.2, D03.2.2, D04.2, D06.2, D07.2, D08, D09, D10.2, D12, E07.2, E08.2, E09, E10.2, E11, E12.2, E13.2, E14.2, E15.2, E16.2, F02, F03, F10 | 24 |
| C\* | F01, F04, F05, F06, F07, F08, F09 | 7 |
| R | B09 | 1 |
| X | none | 0 |
| Total | | 33 |

So every partial leaf has at least one relevant partial result for AP. One
recorded result, that of B09, has no meaning for AP and must be replaced in the
record. Per leaf, with the items used:

| Leaf | Class | Changes | AP results already in the repository on the same leaf |
|---|---|---|---|
| B09 | R | — | Ward (4), (9), (10); calibration (3); common §§2–5; radius (1); continuation (2) |
| C14.2 | C | 3, 5 | radius (1); continuation (2) and §3 |
| C18 | C | 1, 2, 3 | radius (1); volume (7); tags Theorem 1 |
| D01.2 | C | 2, 5 | none needed |
| D03.2.2 | C | 2, 5, 6 | volume §4; tags Theorems 1, 2 |
| D04.2 | C | 2 | volume §4; tags Theorem 2; continuation (2) |
| D06.2 | C | 2, 6 | states Theorem 1; volume §4 |
| D07.2 | C | 4 | hierarchy §1 item 4; volume §4; states §3; tags Theorem 3 |
| D08 | C | 2, 4 | states Theorem 2; volume §4 |
| D09 | C | 2, 4 | states Theorem 2, time evolution only |
| D10.2 | C | 2, 3 | volume (7) and §4; tags Theorem 2 |
| D11 | H | — | common §4, on trivial center flux |
| D12 | C | 2, 4, 5, 6 | states Theorem 2, invariant vector only |
| E07.2 | C | 5, 6 | none |
| E08.2 | C | 2, 6 | calibration (3), for its second coupling family |
| E09, E11 | C | 1, 2, 6 | none |
| E10.2 | C | 1, 2 | none |
| E12.2, E13.2 | C | 2, 5, 6 | calibration (3), only for one remark |
| E14.2 | C | 1, 6 | none |
| E15.2 | C | 1, 2, 5, 6 | none |
| E16.2 | C | 2, 6 | none |
| F01, F04–F09 | C\* | 1, 6 in the inputs | none |
| F02, F03, F10 | C | 4, 5, 6, and 1 in the inputs | none |

The AP notes are
[hierarchy](overlap_antiperiodic_hierarchy_dec25.md),
[volume](overlap_antiperiodic_volume_dec25.md),
[states](overlap_antiperiodic_states_dec25.md),
[tags](overlap_antiperiodic_tags_dec25.md),
[Ward](overlap_antiperiodic_ward_dec25.md),
[calibration](overlap_antiperiodic_calibration_dec25.md),
[common](overlap_antiperiodic_common_dec25.md),
[radius](overlap_ap_radius_dec25.md) with a
[second proof](overlap_antiperiodic_radius_dec25.md), and
[continuation](overlap_ap_continuation_dec25.md). They are conditional on their
November inputs. The last column is for information. No C above depends on it.

**Four conventions for reading the table.**

1. *Partial means partial.* The remaining conditions of the 33 records stay
   open for AP as they were for thermal spin, unless a scope note says
   otherwise. For C14.2, C18 and B09 separate decisions exist, in
   [Codex's scope note](overlap_ap_scope_dec25.md) (C14.2, C18) and
   [the scope note after the radius](overlap_antiperiodic_scope_radius_dec25.md)
   (all three). I audit only the old partial results and take no position on
   those decisions.
2. *Coupling families do not move.* D03.2.2, D04.2 and the records that use
   their sequence (D08, D09, D11, D12) have $\beta=3\log(1/a)/\pi^2$ at bare
   mass zero. The box, slice and band notes behind C14.2, C18, D06.2, D07.2 and
   D10.2 add $\xi e^{-(32\cdot3^{2j})^8}$ with one "allowed" $\xi\in(0,1)$.
   E09, E11 and F have $g\to0$ at a fixed box, or $\beta=4\log N/K_0$. None of
   these is the fitted trajectory, for either character.
3. *The allowed $\xi$ must be chosen again.* The excluded set comes from the
   slice reading of B09. For AP take the zeros of the local reading. By the
   first paragraph of Ward §4 they are isolated in $\beta$ at each even
   $n\ge n_*$, so the excluded set is again countable. The estimates use only
   the size of the shift. At $\xi=0$ exactly nobody has shown for AP that the
   determinant is nonzero, and the partial proofs do not use it.
4. *Conditional stays conditional.* E08.2 and E16.2 rest on the strict
   intrinsic domain and the November sources C04 and C11, as before.

## 3. Leaf by leaf

### B09: R

The proof is [the fixed-distance Ward note](fixed_distance_ward_volume.md). It
sums the current over a spatial slice, uses the zero spatial mode (its leading
values $-36/N$, $-24/N$) and the momentum $(2\pi/N,0,0)$. For AP the sum
depends on the position of the cut, as in transfer §5, and neither momentum is
on the mesh. So the recorded statement on the slice reading does not survive.

Two steps of the proof do survive: one coupling at each spacing for all volumes,
and the stability of the four-space limits under that shift of the coupling.
The second uses [the density bound §§4–5](raw_full_density.md), where the
character enters only through $\sin(\pi/N)$ of the time momentum. With the
first paragraph of Ward §4 in place of the free slice sums they give the same
theorem for the local reading, at all $n\ge n_*$ and almost every $\xi$. This
combination is short, but I found it written nowhere in the repository. The
class R does not rest on it.

For AP the three clauses are advanced by existing notes. Clause 1: the local
reading Ward (4), (9), (10), with $\delta\ne0$ on the fitted trajectory for
almost every starting point, and calibration (3). Clause 2: common §2 puts
locality, sources, positivity and chirality on one sequence, and common §4
lists the prescriptions. Clause 3: common §§3, 5, with radius (1) and
continuation (2). The replacement value $\rho_0\le1/4$ is a new condition of
the same kind, not the old one transferred.

### C14.2: C, items 3 and 5

[Massless bands](overlap_massless_bands_dec23.md) uses events on interior links
of tiles, the open-box comparison, normality of $D$ and $\Pi^TC=C\Pi$. The last
two hold for real seam signs. The first needs
[massless boxes (1)–(5)](overlap_massless_boxes_dec23.md) for AP, see C18.
[Clover bands §§1–3](overlap_clover_bands_dec23.md) is linear algebra with a
kernel of dimension at least four, item 5.
[Clover projection (1)–(3)](overlap_clover_projection_dec23.md) and
[clover chirality](overlap_clover_chiral_dec23.md) use the same boxes and, at
$m=0$, the conditional windows. For the windows the repair of §4 item 2 is
needed, not the slab bound.

For AP the leaf has much more: radius (1) and continuation (2), §3 (low modes
and ordinary surplus).

### C18: C, items 1, 2 and 3

[Boxes §1](overlap_massless_boxes_dec23.md) starts from
[the frequency bound (1)](overlap_frequency_mass_dec20.md). That chain uses a
heat-trace bound, a lower bound on the free determinant, and transports along
contractible paths. Item 1 gives the first two. In the image sums the sign of a
winding becomes the product over all axes, item 2. The step from the torus to
open boxes is item 3, with the thermal pressure kept on the matched torus at
the floored mass $\max(m,e^{-n^{1/3}})$.
[The state note](overlap_massless_state_dec23.md) takes its infinite-volume
pressure from [cut pressure](overlap_cut_pressure_dec19.md), which states its
result for arbitrary flat spin characters.

For AP volume (7) advances clause 3 on its dictionary, tags Theorem 1 the
joint list, and radius (1) clause 2.

### D01.2: C, items 2 and 5

[The two-point note](chiral_two_point_spectral_variation.md) uses the index
modulo four, the kernel in one chirality, and a variation along links. The seam
enters through the central difference and the choice of a lift. Both take the
signs of all four seams. The compactness step sees gauge links only.

### D03.2.2: C, items 2, 5 and 6

[The balanced equations](four_space_balanced_equations.md) take one joint
sequence in which spacing, sides and coupling move together. All sides are
equal, $3^n$. There is **no** order "infinite space first". Translation
invariance moves the frame across the time seam. For AP it is moved across all
four. The kernel is $C^{-1}\delta$ and does not see the character. "Place the
seam outside their supports" becomes all four seams. The two-row excess result
uses item 5.

### D04.2: C, item 2

[The gluino equation limit](balanced_gluino_gauge_equation_limit.md) is the
undivided Berezin identity at each cutoff, compactness on finite products of
$SU(2)$, and projective consistency. The only use of the character is the
invariance that is used later for D03.2.2.

### D06.2: C, items 2 and 6

It uses D03.2.2 and [slice limits](overlap_slice_limits_dec23.md) §§1–3. The
rotation statement there is for the limiting contact law, where no seam is
left. The estimates before the limit are at positive mass in the window
$m\ge a\beta^{-1/10}$ and are covered by transfer §4, D01.1–D10.1, with the
slab bound. The aside at $m=0$ in slice limits §1 falls under §4 item 2 below.

For AP states Theorem 1 gives continuous translations on separated words of the
marks. That is a stronger partial result on the first part of the leaf.

### D07.2: C, item 4

[The reflected words](four_space_reflected_spatial_words.md) reflect time and
place words in a time slab. Their spatial paths can wrap only through links,
which are periodic. The spin signs on the spatial seams are equal on a slice
and its mirror image. [Slice limits (3)](overlap_slice_limits_dec23.md) and
[radial reflection §§1–2](overlap_radial_reflection_dec23.md) use the truncated
sign series with finite range and the identity $SC^{-1}S^T=-C^{-1}$. Both hold
for real signs. The limiting form there has rank one, as before.

For AP the positivity in hierarchy §1 item 4, volume §4 and tags Theorem 3 is
for the fitted trajectory and is the more relevant result.

### D08 and D09: C, items 2 and 4

[The boundary note](../joint65_20261211/charges_1212/overlap_boundary.md) §§1–3
uses two things: the measure $\mu$ on gauge histories of $\mathbb R^4$ from
D03.2.2, and its reflection invariance from
[temporal forms (9)–(17)](sources20_temporal_forms.md). I checked the two
points raised for these leaves.

* *Temperature and infinite space.* The sequence has all sides $3^n$ growing
  with the cutoff. No step takes infinite space at fixed temperature. So the
  proof does not change its order of limits for AP.
* *Sector selection and the reflected quotient.* The matrix $r_\theta$ in
  temporal forms contains the sign of the time lift only. Spatial signs commute
  with it. After $\mu$ exists, the Hilbert space, the invariant vectors and the
  quotient are abstract.

For AP states Theorem 2 gives a Hilbert space, an invariant unit vector,
commuting momenta and $H\ge0$ on separated marks of the fitted trajectory.
This advances D08. For D09 it gives the time evolution only. Its §5 says that
fields as operators, their domains and locality are not obtained.

### D10.2: C, items 2 and 3

[Thermal boxes, states](overlap_thermal_boxes_state_dec23.md) and
[rows](overlap_thermal_boxes_rows_dec23.md) are covered by transfer §4 with the
slab bound, since they are at positive mass in the window. The volume-first
limit at fixed cutoff uses local convergence of $D$ and the box law. The
position of the seams goes to infinity on all axes.

For AP volume (7) is uniform in the period and volume §4 gives a four-space
functional with the order cutoff first, then volume. Tags Theorem 2 does the
same for the joint list.

### D11: H

[The center surfaces note](four_space_center_surfaces.md) is a bijection of
link fields. It multiplies links by central elements. Adjoint links do not
change, so the fermion integral is the same with any spin signs. The "thermal
Wilson operator" enters only in that sentence. The limit is taken along the
sequence of D03.2.2, which is class C, item 2. If the record pins that sequence
the name must change with it.

The AP results of the repository are for trivial center flux. They do not add
to this leaf.

### D12: C, items 2, 4, 5 and 6

[Sector selection](../joint65_20261211/response_1212/overlap_sector_selection.md)
decomposes $\mu$ into ergodic parts under all four translations. That step is
abstract. The remote insertions are placed "inside the physical box with the
thermal seam outside". For AP all four seams must be outside. This is possible,
because the selector is fixed before the cutoff index grows and all sides grow.
The contacts use the index modulo four, item 5.

States Theorem 2 gives an invariant vector for AP. It does not show that the
state is extremal, so it does not select a sector.

### E07.2: C, items 5 and 6

[The one-ghost selection](one_susy_ghost_chiral_index_selection.md) is an exact
identity at each cutoff. It uses the kernel dimension, a multiple of four, and
the central difference, which "includes the thermal seam". For AP it includes
four seams, and the ghost $\xi$ takes the same signs. The locally constant
index cut-off is unchanged. The separated identity needs supports and paths off
all seams.

### E08.2: C, items 2 and 6

[The local expansion](complete_quantum_defect_local_expansion_dec09b.md). I
followed the four points named for this leaf.

* *First block estimate.* It uses the gap on the collar, unitary shifts and
  finite words. A sign $\pm1$ on a link of the 2500-link patch keeps the
  response entries in $2^{-16}\mathbb Z[\mathrm i]$.
* *The 1024 odd representatives.* The list of $1024\times81$ labels uses no
  lattice symmetry. So the smaller or larger axis group does not matter.
* *Ghost offsets.* $\xi$, $\chi$ and $\nabla_j\chi$ take the seam signs on
  every axis. A constant $\xi$ on a cell gets terms on up to four faces, as in
  transfer §4 for E02–E06.
* *Winding supports.* A support that winds carries the product of the signs of
  the axes. The lift sign $(-1)^{n_0}$ in
  [the extraction note §4](continuation40/uv/full_real_output_extraction.md)
  becomes the sum over all axes, as for C13.

Its statement (19) uses only the formulas for $\beta(a)$. Its second family,
$\beta=4\log N/K_0$, exists for AP by calibration (3), with a different $K_0$
and $N\ge n_*$.

### E09 and E11: C, items 1, 2 and 6

The sources are [the Ward README](../joint65_20261211/graded_1212/ward/README.md),
[central holonomies](../joint65_20261211/graded_1212/ward/central_holonomies.md),
[the coefficient](../joint65_20261211/graded_1212/ward/coefficient.md) and
[the tangent note](../joint65_20261211/graded_1212/tangent.md). The proof lets
$g\to0$ at a fixed box, then removes the box.

* The sixteen central holonomies act trivially on adjoint links. Each gives the
  fermion integral of the identity. For AP it is the AP free one.
* The free kernel is zero only at $p=0$. The note excludes it by the half shift
  of the time momentum. For AP all four are shifted. So the free Pfaffian is
  strictly positive here too, and its lower bound improves.
* Flat holonomies that are not central can still give small or zero modes. The
  proof does not divide by the Pfaffian there. It uses the undivided minors,
  which are continuous, and the plaquette weight. That argument does not see
  the character.
* In the removal of the box the shells of momenta have the same count. The
  innermost cell has distance at least $2\pi/N$ from zero. The infinite free
  law is the same for both characters.
* The coefficient formula contains $p(1)$. It is the AP value. The number in a
  fixed box changes, the formula does not.
* The logarithmic family uses pure-gauge boxes, a gap of order $1/N$, a mode
  count $C(x+1/N)^4$, $p(1)\ge2^{-12V}$ and signed translations. All hold.

The recorded words "fixed thermal box" must be renamed. The result stays an
iterated limit at weak coupling and not a statement at fixed physical distance.

### E10.2: C, items 1 and 2

[The equation contacts](physical_gluino_equation_contacts.md) (1), (2), (6),
(7) are algebra. The divergence bounds (4), (5) use these inputs, which I read:
[small ball](rough_row_residual_small_ball.md) with a Haar integral along a time
chain and a free resolvent written as a sum of images,
[source range](massless_source_action_range.md),
[vacuum pressure](massless_vacuum_pressure.md),
[terminal rows](terminal_row_spectrum.md) and
[loop filling](carry_loop_filling.md). They need the sign of an image, the free
bound $2^{-12V}$, a tree gauge and signed translations. No corner pressure
enters, so the replacement of transfer §4 for E10.1 is not needed here.

### E12.2 and E13.2: C, items 2, 5 and 6

[Amputated contacts](full_amputated_susy_contacts_dec07.md),
[the Legendre note](full_source_legendre_axial_dec07.md) and
[double current contacts](double_current_legendre_contacts_dec08.md). The
inverse bound $2b/(b+1)$ uses the overlap relation, charge symmetry, positivity
and a kernel of dimension at least four. The ghost and both currents take the
signs of all seams. One application in Legendre §5 uses the Ward-critical
family. The partial results do not need it. For AP it can cite calibration (3).

### E14.2: C, items 1 and 6

[The translation stress](covariant_translation_stress_dec09.md). The
displacement (4), the Haar divergence (7) and the ranges (24)–(27) use no
character. The vector $\epsilon$ is a periodic scalar and stays so. The spinor
variation takes all seam signs. The free formula (28) is on the AP mesh. The
recorded checker runs a thermal $2^4$ lattice.

### E15.2: C, items 1, 2, 5 and 6

[The temporal bracket](temporal_bracket_chiral_mass_profiles.md),
[the mixed hierarchy](mixed_susy_ghost_chiral_bracket_hierarchy.md) and
[separation](chiral_bilinear_separation_law.md).

* The profiles are bosonic and constant in time. This is a zero mode of a
  periodic scalar, not of the fermion. It stays.
* A ghost constant on the fundamental box is continued with all four signs.
  The product of two ghosts is periodic, so $v_\rho$ is periodic. The gluino and
  the ghost "acquire the same seam sign" at a lifted endpoint
  ([the clover trace note](charged_clover_trace_and_mass_bracket.md)). This
  holds on each axis.
* The support rule needs the index divisible by four, item 5.
* The positivity on two regions uses
  [a smooth field of charge one](thermal_charge_one.md),
  [its singular values](smooth_thermal_singular_values.md) and
  [the relative pressure](charge_four_relative_pressure.md). The first uses
  antiperiodic time only, which AP keeps. The second treats the seam as a
  transition function, now on each axis. The third uses item 1.

The recorded checkers have thermal signs.

### E16.2: C, items 2 and 6

[Quadratic stress sources](../joint60_20261210/overlap/joint_quadratic_stress_sources.md)
use the hop, clover and seam of E14.2. The transposition identities (6) hold for
real unitary signs.
[The contact forests (5)–(11)](../joint60_20261210/finite_contact_forest_extension.md)
use norms, supports, the gap and one-block fibers. The sentence at (15) on the
"original antiperiodic spinor continuation" must say all axes. The 583 recorded
transposition checks were run on a thermal $2^4$ lattice only.

### F01 and F04–F09: C\*

[Operators](../joint65_20261211/graded_1212/operators.md) (F01–F05, F07, F10) and
[the algebra README](../joint65_20261211/graded_1212/algebra/README.md)
(F05, F06, F08–F10) work in the Hilbert space reconstructed from the free laws
after the box is removed. No torus is left. Those laws are the same for both
characters, by the entry for E09 and E11. So the results are exactly as good as
E09/E11 for AP, and exactly as limited: free fields, no interacting charge. The
recorded mismatch of the coefficients 4 and 2 in F08 is unchanged.

### F02, F03 and F10: C, items 4, 5 and 6

These also use [the infrared README](../joint65_20261211/graded_1212/infrared/README.md).
It works on the original torus with time at least $12b$ and space at least $8b$.
The ghost test takes all four signs. Its compact profile must lie off the
spatial seams as well as off the time seam, which these sizes allow. The nullity
bound in §§3–4 is item 5. The reflection (8)–(17) crosses the time seam only,
item 4.

## 4. Three points on the transfer note

None contradicts a class in transfer §2. They concern a reason, a replacement
and an omission there.

1. **Item 3 at mass zero.** Transfer §4 says for D02.2 that item 3 cannot
   replace the massless pressure comparison "because it needs a positive mass".
   That is too strong. [Massless boxes (2)–(4)](overlap_massless_boxes_dec23.md)
   reaches $m=0$ by flooring the mass at $e^{-n^{1/3}}$. With item 3 this gives
   a comparison at mass zero for AP too, where the logarithm of the second moment
   is at most $CV\ell_\beta^{33}\beta^{-3/2}$. Also
   [the massless relative pressure (1)](massless_relative_pressure.md) gives
   one with error $CV\beta^{-1/40}$ on the logarithmic family from the mesh gap
   alone. The replacement in transfer §4 remains a valid route.
2. **The slab bound does not cover $m=0$.** Transfer §4 replaces the step of
   [the windows note](overlap_massless_windows_dec23.md) by
   [slab (1)](overlap_thermal_boxes_slabs_dec23.md). That note assumes
   $m\ge a\beta^{-1/10}$. This suffices for the records D01.1–D10.1. It does not
   cover the uses at $m=0$:
   [massless contacts (2)–(3)](overlap_massless_contacts_dec23.md),
   clover projection §3, the bands note, and the aside at mass zero in slice
   limits §1. These matter for C14.2 here. *Repair:* repeat
   [the gauge rows note §1](overlap_thermal_rows_gauge_dec23.md) with massless
   boxes (4) for AP in place of the thermal corner pressure. The rate is the
   same. The other steps use propagation, the gap and mode counts, and a change
   of seam with determinant one. I did not write this out in full, and three of
   its inputs were only searched, see §6. For C14.2 the AP results in the table
   do not depend on it.
3. **The allowed $\xi$.** The targets of several completed records use the shift
   of the coupling in §2 convention 3, with $\xi$ taken from the B09 note. I
   found it in the cited notes of C14.1, C15, D01.1, D02.1, D04.1, D06.1, D07.1,
   D10.1, E07.1 and E10.1. Transfer does not mention it. The repair is the same:
   exclude the zeros of the local reading. It changes no estimate.

## 5. Texts that name a prescription

I searched `acceptance`, the route text, `remaining_condition`, `closure_note`
and `hypothesis_checks` of all 33 leaves for thermal, periodic, temporal, seam,
parity trace and supertrace, and read the acceptance texts.

* **Shared acceptance.** Only **B09** clause 2 names it: the "antiperiodic
  thermal and periodic parity-trace prescriptions". No other partial leaf's
  shared acceptance text names a spin prescription. Neutral words that must be
  read with AP: "tori" (C14.2), "fixed finite torus" (D06.2), "finite-torus"
  (D08), "prescribed boundary conditions", "finite physical torus" and "spatial
  limit at fixed lattice spacing" (D10.2), "infrared and boundary conditions"
  (D12).
* **Route acceptance.** Item 1 of `route_acceptance.adjoint_overlap` fixes the
  thermal prescription in all **15** split leaves: C14.2, D01.2, D03.2.2, D04.2,
  D06.2, D07.2, D10.2, E07.2, E08.2, E10.2, E12.2, E13.2, E14.2, E15.2, E16.2.
  It says "periodic gauge/spatial fields, temporal-antiperiodic Majorana field".
  Item 2 says to apply every clause to this regulator. The other 18 leaves have
  no route text.
* **Hypothesis checks.** The same sentence is in the hypotheses of all 33. A
  further hypothesis line names thermal, seam or periodic for B09, D01.2, D07.2,
  D08, D10.2, D12, E07.2, E08.2, E09, E11, E12.2, E13.2, E15.2 and F01–F10.
* **Other fields.** The closure notes of B09 and E15.2 and the remaining
  condition of D11 also use one of these words.

A revision that declares AP must change the route text of the 15 leaves and the
hypothesis lines of all 33. It must also replace the evidence of B09.

## 6. What was read and what was not followed

*Read in full:* the proof notes linked in §3, except the density bound, and most
of the notes they rest on directly. Among them are the box, state, slab, row,
slice and frequency notes of 19–23 December, the measure note, the index note,
the gauge weight, the current and defect note, the running Wilson and energy
laws, the free anchor, and the AP notes named in §2 except those in the next
paragraph.

*Read in part:* the review of E08.2, the review of D12, slice Gaussian, thermal
masks, cut slabs, the density and normalization bounds used for B09, the first
proof of the radius, the continuation note, Codex's scope note. Of the second
proof of the radius I read only the headings and statements. So the last column of
§2 cites radius and continuation by their statements and by [the separate
reading](overlap_ap_reading_dec25.md) of them.

*Only searched for uses of the character:*

* the filter, expansion and separation notes behind the gauge rows note. They
  carry the repair in §4 item 2;
* the surface trace, crossing weight, thermal circle, boundary sign, frequency
  minors and surface pressure notes, and the original exact blocking note;
* the reviews of the tangent, operator and algebra notes.

*Not opened:* the November manuscript and Lean sources; the calibrated domains
note and the Wilson sector note, except that the latter was searched; the
charge-four detection and source pressure notes; the count of low modes on two
sides; the smooth history probability; the scope reviews of E08.2, E12.2, E13.2
and E14.2; the measured, raw and graph notes of the AP packet.

*Not done:* no recorded checker was rerun with AP signs. The correctness of the
thermal proofs was not verified again. No finite check accompanies this note.

*Least certain:* C14.2 and C18, whose old results rest on the long frequency
and gauge-row chains. For both the AP column of §2 gives independent support.
E08.2 and E16.2 keep their conditional hypotheses. The seven C\* leaves and F02,
F03, F10 stand or fall with E09/E11.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
