# Which completed records hold with spin antiperiodic on all four axes

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap, all completed records of map 1.11.0.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **ec9bb9bec9351cb8e80a39c450b5e7d533bb1683**, ledger **49c1b7b4a53fee34f25610a498d6141cf4ab53c0**.
Use [the hierarchy note](overlap_antiperiodic_hierarchy_dec25.md),
[the volume note](overlap_antiperiodic_volume_dec25.md) and
[the local Ward reading](overlap_antiperiodic_ward_dec25.md).

## 1. The decision and the question

On 25 December 2026 the operator accepted spin that is **antiperiodic on all
four axes** (AP below) as the finite-volume prescription of the overlap route.
Gauge links stay periodic, the center is trivial, and the tori have equal
sides. The records were proved for the thermal prescription, with
antiperiodic time and periodic space. This note records, for each of the 75
completed records, whether its proof survives.

It is a **reading of proofs**, not a new assessment. The map, the acceptance
texts and all grades are unchanged. Four AI readers of the signer's model
family followed each chain to the places where the character enters. The
signer re-read the decisive steps for B02, B08.5 and D01.1, read the notes of
C17, D02.2 and D05 in full except those named in §7, and recomputed the two
finite results that change (E01 and E04). §7 lists what nobody followed.

## 2. Result

| Reading | Records | Number |
|---|---|---:|
| Holds as written, up to naming the character | A02–A09, B01, B04, B05, C01–C07, C09–C12 | 22 |
| Holds with the changes of §§3–4 | A01, B02, B03, B06, B07, B10, C08, C13, C14.1, C15–C17, D01.1, D02.1, D02.2, D03.1, D03.2.1, D04.1, D05, D06.1, D07.1, D10.1, E01–E06, E07.1, E08.1, E10.1, E12.1, E13.1, E14.1, E15.1, E16.1 | 36 |
| Statement replaced by the local Ward reading, §5 | B08.1, B08.2.1, B08.2.2.1, B08.2.2.2, B08.3.1–B08.3.6, B08.4, B08.5 | 12 |
| Parents that follow from their parts | B08, B08.2, B08.2.2, B08.3, D02 | 5 |

No completed record is contradicted. One recorded **statement** has no meaning
for AP, the slice sum of B08.1. "Holds" keeps the hypotheses, the parameter
family and the cited inputs of the record. In particular:

* B02, B03, B10 use vanishing bare coupling. B07 uses rectangular tori. C14.1,
  C15, the valence proof of D02.1, D01.1, D04.1, D06.1, D07.1, D10.1, D03.1,
  D03.2.1 and the E records with a suffix use their own coupling sequences,
  most at positive mass. None of this moves them to the fitted trajectory, for
  either character.
* C16, C17, D02.2, D05 and B08.5 are on the fitted trajectory. They need the
  trajectory for AP, which is the content of the hierarchy note, with its
  November inputs.

## 3. Changes used by several records

1. **Mesh.** All four momentum components are odd multiples of $\pi/n$. The
   proofs use a mode count $C V s^4$ below $s$, the lower bound on $|p|$, now
   $2\pi/n$ and so larger, invariance of the mesh under shifts by $2\pi/n$, and
   Riemann comparisons. There is no spatial zero mode.
2. **Moving a seam.** Multiplying all twelve slots of a site by a sign moves the
   seam on any axis, with determinant one and no effect on adjoint links. The
   records do this for time. The sign of a lift or image becomes
   $(-1)^{w_1+w_2+w_3+w_4}$ in place of $(-1)^{w_4}$.
3. **Open boxes.** The integrals over interior links in
   [the box pressure note](overlap_thermal_boxes_pressure_dec23.md) see no seam
   when seams lie on tile cuts, and the number of tiles per axis is even. So the
   box integral is **the same** for both characters. The long pressure inputs
   on the matched torus can be kept for thermal spin and compared to AP
   through it.
4. **Cuts in time.** Reflections and transfer forms in time use the time seam
   only. Spatial seam signs join equal times, are real, and are the same on a
   slice and its mirror image.
5. **Index.** A flat $U(1)$ twist changes no plaquette, so the Wilson kernel
   keeps its gap and the index does not depend on the character. It stays a
   multiple of four on the admitted fields. The nullity bound needs only real
   signs.
6. **Tests.** Test spinors take the seam signs of the current on all axes.
   Compact supports are placed off all seams.

## 4. Records with their own changes

**A01.** Declare the four seams. The four-space functional is the limit of
growing AP cubes after the cutoff limit. It is no longer infinite space first
and zero temperature second. Along any one axis the integral is still an
ordinary trace, over spatial fields with antiperiodic spin.

**B02, B03, B10.** The free form is positive at each spatial momentum
separately, for any real $k\ne0$. The case $k=0$ disappears. Center signs drop
out on adjoint links, so the comparison at small $g$ changes only through
constants at fixed $n$, and one coupling threshold can serve both characters.
The Ward calibration inside
[joint §1](../joint65_20261211/seventy_1212/joint.md) uses the spatial mode
$(2\pi/n,0,0)$ and must be dropped. These records do not need it. The
certificate that exact positivity fails at $6^4$ uses momentum $(\pi,0,0)$,
which is not on the mesh. Use the local obstruction in
[positive/obstruction](../joint65_20261211/seventy_1212/positive/obstruction.md).

**B06.** Require that sources do not wrap in time either, and use one lift
that contains them away from all seams.

**B07.** This record takes the spatial side to infinity at fixed time extent.
Its proof holds with signed translations. The rectangular torus is not the
accepted equal-sided one, so the record is a statement at fixed spacing only.

**C08.** The bound uses $\sin(\pi/n)$ of the time momentum, which is unchanged.
**C13.** The lift sign of item 2 applies in
[the extraction note](continuation40/uv/full_real_output_extraction.md) and in
its source.

**C15–C17, D02.2, D05.** Only items 1–6 enter, and for D02.2 also the next
paragraph. The subsequence and the target
must be selected for the AP trajectory, whose bare couplings differ. The flux
patch of D05 has index eight for every flat spin line, so its witness is
unchanged.

**D02.2, the pressure at mass zero.** Two proofs of this record compare the
massless density with pure gauge on the matched torus:
[moments §2](overlap_spectrum_moments_dec25.md), through
[corner pressure (1)](overlap_corner_pressure_dec19.md), and
[limits (1)](overlap_spectrum_limits_dec25.md), through
[the face tails (1)](../joint65_20261211/overlap_physical_tails_dec12.md). Item 3
does not replace them, because it needs a positive mass. For AP use instead, with
$V=n^4$, $\ell_\beta=1+\log\beta$, $\beta/\log n$ in a compact positive interval,
$Z_{\rm g}$ the pure integral and $\mathbb E_{\rm g}$ its mean,
$$
 0\le\log\mathbb E_{\rm g}\left(\frac{Z_{\rm g}\,p_0}{\mathcal Z}\right)^{q}
     \le C_q V\left(\frac{\ell_\beta^2}{\beta}+\frac{\ell_\beta^{17}}{\beta^2}\right),
     \qquad q\ge1 .
$$
*Proof.* Let $E$ be the sum of the face deficits, $u=\beta^{-1}$, $C_0(u)$ the
clipped product and $p_{\rm f}>0$ the free value. By (2) of
[the transported resolvent](../joint65_20261211/transported_resolvent_dec12.md),
$|\log(C_0(u)/p_{\rm f})|\le X:=C[(1+E)\ell_\beta^2+V\beta^{-4}]$ on every field.
It uses item 1 only. By convexity from the pure bound
$\log\mathbb E_{\rm g}e^{\beta E/4}\le CV$ one has
$\log\mathbb E_{\rm g}e^{qX}\le C_qV\ell_\beta^2/\beta$. Since $p_0\le C_0(u)$,
this bounds the numerator. For $\mathcal Z$ take the event $\mathcal A$ of
[corner frames (1)](overlap_corner_frames_dec19.md). Its proof sees the spin only
in the count of free modes below a height and in the absence of a free kernel. So
it holds for AP, at mass zero as well: $\mathbb P_{\rm g}(\mathcal A)\ge
e^{-CV\ell_\beta^{16}/\beta^2}$, and $p_0\ge e^{-CV\ell_\beta^{17}/\beta^2}C_0(u)$
on $\mathcal A$. By Cauchy–Schwarz
$\mathbb E_{\rm g}\mathbf1_{\mathcal A}e^{-X}\ge
\mathbb P_{\rm g}(\mathcal A)^2/\mathbb E_{\rm g}e^X$, which is the lower bound.
$\square$

This is weaker than the thermal $\beta^{-3/2}$ but enough. Moments §2 needs
$o(\beta^{-1/15}\ell_\beta^{-2})$ per site, and limits (1) needs a constant.

**D01.1–D10.1.** Item 3 gives the box estimates. One step of
[the windows note](overlap_massless_windows_dec23.md) applies a thermal bound
directly on the side $n$. Replace it by (1) of
[the slab note](overlap_thermal_boxes_slabs_dec23.md), which covers all sides at
the masses of these records. For D10.1 cite §2 of
[the state note](overlap_thermal_boxes_state_dec23.md).

**E01.** The axis group of an AP cube contains all 24 permutations and has order
384, not 96. The recorded counts change:

| Cube | planes | jets per position | cubic | quotient |
|---|---:|---:|---:|---:|
| Thermal, as recorded | 2 | 6 | 1 | 2 |
| AP | 1 | 2 | 0 | 0 |

The old list still spans. No new channel appears, and the two classes that
were left after the quotient for thermal spin disappear.

**E02, E03, E05, E06.** Item 6. The identities hold for any $\xi$ with the seam
signs. A $\xi$ that is constant on one cell now has terms on up to four faces
of the cell. They stay in the identity.

**E04.** The identity is general. Its explicit witness used momentum
$(0,0,0,\pi/2)$, which AP forbids. Take $p=(\pi/2,\pi/2,\pi/2,\pi/2)$ on the
same $2^4$ lattice at $m=1/2$, with the same rows, spins 1 and 3 and colors 1
and 2. Then $H^2=13$ on the block, $P_2=0$, and the derivative along all links
of direction one is
$$
 XP_2=\frac{3(1-\mathrm i)}{52\sqrt{13}}\operatorname{Pf}(A_0),\qquad
 \operatorname{Pf}(A_0)=\Big(\frac58+\frac9{8\sqrt{13}}\Big)^{48}>0 .       \tag{1}
$$
A single link gives one sixteenth of it, which is not zero.

**E07.1, E08.1, E10.1, E12.1–E16.1.** They use one thermal pressure bound,
(1) of [corner pressure](overlap_corner_pressure_dec19.md), at masses
$\beta^{-1/4}\le m\le1$. Replace it by (2) and (13) of
[the transported resolvent](../joint65_20261211/transported_resolvent_dec12.md),
which use only item 1 and cost $C V(1+\log\beta)^2/\beta$. The records need
$o(V/d^8)$ with $d$ growing like an iterated logarithm. For E13.1 this covers
the acceptance clauses. It does not cover the sharp coefficient at smaller mass
or the formula at $m=0$ in the same note.

## 5. The soft mass

**B08.1.** The recorded reading sums $\gamma(F)\lambda$ over a spatial slice.
For AP the row changes sign across a spatial seam, so the sum depends on the
position of the cut, and the spatial currents do not drop out of the identity.
The replacement is (1)–(3) of the local Ward note. It keeps the action, the
rows, the fit and the exact defect, and the value zero at $m=0$ wherever the
determinant is not zero. The distance changes from $1/3$ to $\rho_0\le1/4$. So
this is a new condition of the same kind, not the old one transferred.

**B08.2.1–B08.4.** The recorded proofs need one input about the reading: at
$m=0$ neither $c_2$ nor $\tau_1$ vanishes identically in $\beta$. The numerator
is zero identically, so all finite losses multiply zero. For AP this input is
(9) of the Ward note, for all sides at least a constant $n_*$. On the fitted
trajectory choose $n_0\ge n_*$. On the recorded family
$g_N^2=K_0/\log N$, start at $N\ge n_*$. The selection of $K_0$ and the
absolute cubature then work with the new weight and changed constants. They
use compact groups, the collar gap and finite polynomials. The opposite-sign
patches of [the patch note](ward_mass_denominator_patches.md) use a spatial zero
mode and are lost. They are not needed.

**B08.5.** Two places in the charged notes change.

* *Calibration.* Use the local reading with weights $f$ and $f(y/3^i)$ at
  distances $\rho_0$ and $\rho_0 3^i$ in place of the slices at $1/3$ and $d/3$.
  Equation (10) of the Ward note gives $c_1=s_2=\tau_2=0$, $\delta(0)\ne0$,
  $P(\beta,0)\equiv0$ and $\partial_mP\ne0$, which is (3) of
  [calibration](overlap_charged_calibration_dec25.md).
* *Scalar response.* Section 3 of [the scalar note](overlap_charged_scalar_dec25.md)
  tests the mass on the modes $\pm\pi e_0/n_0$. They are not on the AP mesh, and
  a spatial reflection does not fix a diagonal mode. Average instead over the
  sixteen momenta
  $$
     \frac{\pi}{n_0}(\pm1,\pm1,\pm1,\pm1),                                  \tag{2}
  $$
  with $p$ on one leg and $-p$ on the other. They lie on the mesh of every side
  $n_s(i)$, since $3^i$ is odd. The set is stable under $p\mapsto-p$ and under
  every axis reflection. These are the two properties used there. The first makes
  the spin coefficient alternating, and both give the two reality symmetries of
  §1. The proof of (4) then holds with $|p|=2\pi/n_0$ in place of $\pi/n_0$, and
  $n_0$ is chosen after $L$ as before. Section 4 of that note uses the same modes.

## 6. Consequence for the route

The completed evidence does not stand in the way of using AP throughout. The
estimates that are uniform in the volume exist at present for AP only. For
thermal spin the best bounds
[grow as a power of the side](overlap_volume_scope_dec25.md). The route
description in the map and most hypothesis lists still say periodic space, and
the texts of E08.1, E12.1, E13.1 and E14.1–E16.1 name a thermal seam or
sequence. So a record may be credited for AP only after a **map revision**
that changes the declared prescription, keeps every clause, and records this
table as its transfer evidence. That revision needs its own pull request and a
scope review by another model family. We suggest that it also require one
character along a complete hierarchy, so that a thermal estimate and an AP
estimate are never combined in one conjunction without a comparison.

## 7. What was not followed

* The November sources, as in the hierarchy note.
* Notes that were only searched for uses of the character. For C14.1: probe, force, heat,
  trace, transport, iteration. For the E records at positive mass: the box,
  cover, shell filling and energy replacement notes. For D: slice Gaussian, edge
  clovers, thermal frames, Wilson planes and bands. For C12: the rare tag note.
  For D02.2: the exterior and separation notes.
* The pressure chain behind the sharp coefficient of E13.1.
* The recorded checkers were not rerun with AP signs, except E01 and E04 below.
* The correctness of the thermal proofs themselves.

## 8. Finite check

    python3 -I -B -W error check_overlap_antiperiodic_transfer_dec25.py

The [checker](check_overlap_antiperiodic_transfer_dec25.py) recomputes both rows
of the E01 table, proves (1) exactly on the momentum block, compares it with
all 192 modes of the $2^4$ lattice, and tests the set (2). It does not test the
readings of proofs in §2.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
