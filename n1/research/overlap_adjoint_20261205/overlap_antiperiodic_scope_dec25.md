# Scope of the all-antiperiodic evidence for five gates

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18, D10.2, D07.2, B09.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
This is a distinct internal AI scope review. The reviewer did not write the
notes and is of the same model family as their author. There was no external
refereeing and no formal verification.

Pins, recorded by the author of the notes after the review. The decision and the
text are the reviewer's. The hierarchy, volume, Ward and transfer notes are those of
**46e07f99091b85987c90d0a7c4707ca58481bef4**, on main through
**9b72af1a1ed5d32b17979a72bc2e566fa7ef23d9**. The tags note is
blob **fdafd97543cebdd16c0a437fedc72612c0d62d51**.

## 1. Decision

**C18, C14.2, D10.2, D07.2 and B09 remain partial**, at the default grade, on
the unchanged texts of map 1.11.0 in the [catalog](../../milestones/catalog.md).

The review assumes a later map revision that declares spin antiperiodic on all
four axes (AP) and changes nothing else. The evidence is the
[hierarchy](overlap_antiperiodic_hierarchy_dec25.md),
[volume](overlap_antiperiodic_volume_dec25.md),
[tags](overlap_antiperiodic_tags_dec25.md),
[Ward](overlap_antiperiodic_ward_dec25.md) and
[transfer](overlap_antiperiodic_transfer_dec25.md) notes, with their sources.
No mathematical error was found. The volume bound is a real advance over the
[thermal estimates](overlap_volume_scope_dec25.md). Two things are missing:
the bound in the norm of the induction, and the complete list of fields.

**One standard.** The AP results are conditional on the November inputs on
which the completed C16, C17, D02.2 and D05 rest. That is not used against
them. One such input now carries more weight. Reflection on the spatial axes,
and so every volume bound, needs exact covariance under signed permutations.
Hierarchy §4 says that the closure of the November tree records under that
group is asserted by the packets and was not checked in the source.

**Transfer.** Hierarchy §§2–4 argue their items one by one. The transfer table
is a reading of the thermal proofs, with proofs of the replacements where the
thermal mesh was used. It replaces the statement of B08.1.

## 2. C18

1. *"Extract the extensive vacuum contribution and bound the remaining
   normalization in the same scale induction."* **MET**, conditionally as above.
   Hierarchy items 1 and 2 give trajectory (2)–(6), first boxes (1)–(5) and
   [target (1)–(4)](overlap_division_target_dec24.md) for AP on the selected
   periods, with one $w_0$.
2. *"Normalized retained source functionals inherit the stated uniform bounds
   after all gauge and fermion integrations."* **NOT MET.** The stated bounds
   are those of C17, in the norm of
   [continuation §3](overlap_division_continuation_dec25.md). It sums the
   absolute coefficients of **all** degrees at one fixed physical radius. The
   [C17 decision §5](overlap_division_scope_dec25.md) names what remains:
   uniform control of $F_N$ over the physical lists. Volume (7) and tags (3)
   are bounds at each fixed degree. Their $\kappa(s,p,K)$ has no stated growth
   in $p$, and volume §4 and tags §6 disclaim uniformity in $p$. No radius
   independent of the period follows. The thermal estimates were
   [judged](overlap_volume_scope_dec25.md) by the same norm. Also, (7) and (3)
   concern the cutoff limits $\omega_d$, since reflection positivity is proved
   only there. By tags §4 a bound at finite cutoff follows for marks in a $C^5$
   ball, beyond an onset that depends on the period and the degree.
3. *"Prevent an uncontrolled exponential-in-volume numerator/denominator loss
   from re-entering physical observables."* **MET at each fixed degree** on the
   joint list of tags §1, for $\omega_d$ and $\omega_\infty$. **NOT MET** in the
   summed norm, where continuation (4) with $e^{CV_0}$ is the stated AP bound.

The list itself is not the obstacle here. It is the list accepted for C17.

## 3. C14.2

1. *"The physical-resolution infrared/source integrability estimate actually
   needed for the chosen observables and blocking norm."* **NOT MET** for the
   blocking norm, by the second item of §2. It is supplied at fixed degree.
2. *"Retain near-zero quartets and topological saturation; use weighted source
   coefficients or a valid low-moment/resolvent criterion."* **MET.** The
   polynomial is undivided on every rank and the coefficients are weighted
   exterior ones, by [saturation §1](overlap_mixed_saturation_dec25.md) and
   [raw §1](overlap_mixed_raw_dec25.md). Neither uses the spin character.
3. *"Control the near-zero expectation ratio and separated profile factor, or
   replace that route by another proved normalization mechanism."* **MET at
   fixed degree** by the second alternative: the integrated vacuum of target
   (3) with volume (5)–(7).
4. *"The complete original physical-resolution estimate at the chosen critical
   trajectory and every required source and blocking norm, including the actual
   joint blocking noise."* **NOT MET**, for the same norm. The equal periods,
   the trajectory, the noise and the unrestricted low histories are present in
   tags §1 at fixed degree. The
   [scope of 24 December](overlap_division_scope_dec24.md) also names gauge
   composites. The C17 decision does not repeat them. Whether C14.2 needs more
   than the gauge averages is **UNCLEAR** and not used for the decision.

## 4. D10.2

1. *"At fixed renormalization scale, obtain the full Euclidean four-space source
   hierarchy ... with a declared common sequence for all compactly supported
   physical tests and fixed source degrees."* The scale is **MET** by hierarchy
   item 1 and Ward (10). The sequence is **MET** on the joint list by tags
   Theorem 2. The **full** hierarchy is **NOT MET**. As local renormalized
   fields the list has 24 currents and six bilinears. It has no square of the
   field strength and no derivative bilinear of the gluino. The adjoint
   identities are not proved either. These belong to D03.2.2 and D04.2, which
   are open already at one fixed period.
2. *"Control the prescribed boundary conditions and all relevant
   topological/source sectors. State the ... order exactly, and prove every
   interchange actually used."* Boundary and order are **MET**: bare mass zero,
   $N\to\infty$, then $d\to\infty$ on selected periods. No interchange is used.
   All index sectors are summed in the undivided integral. Nontrivial center
   flux is **UNCLEAR**. Volume §6 calls it an unmet requirement and D11 lists
   it, while C16 uses the trivial background. The revision should say which is
   the declared SU(2) functional. This is not decisive.
3. *"Volume-uniform distributional estimates sufficient to extend the common
   limit from the dense test family."* **MET** on the joint list by tags (3),
   with the $C^4$ and $C^{10q+2}$ seminorms. The gate asks for fixed degrees,
   so the defect of §2 does not enter.
4. *"All fields and sectors of the target theory ..."* **NOT MET**, by item 1.

## 5. D07.2

1. *"On the full Euclidean four-space hierarchy obtained in D10, pass the ...
   reflection-positivity estimate through the declared ... limits for every
   finite linear combination of positive-time physical source words."* **NOT
   MET**, since that hierarchy is not available. On the joint list tags Theorem
   3 proves it, with one functional, at the planes
   $x_4\in(\mathbb Z+\frac12)a_0$ and a positive margin.
2. *"Retain odd-spinor reflection signs, contacts, and zero-mode-saturated
   coefficients."* **MET** on that list, by [plane
   §2](overlap_gram_plane_dec25.md) and [halves](overlap_gram_halves_dec25.md).
3. *"Full continuum reflection positivity with all required physical
   operators."* **NOT MET**, for the composites of §4.

## 6. B09

1. *"The massless/coupling trajectory simultaneously satisfies the actual
   locality, source, positivity or asymptotic positivity, and quantum
   chiral-identity hypotheses used downstream."* **NOT MET.** Locality and
   asymptotic positivity are available on one trajectory. The source
   hypotheses C14.2, C18 and D03.2.2 are open. Ward (10) gives
   $\mathfrak m(0)=0$, $\delta(0)\ne0$ and $\mathfrak m'(0)\ne0$ at almost every
   target, with no lower bound by Ward §5. The ledger asks for uniform
   conditioning. [Calibration §2](overlap_charged_calibration_dec25.md) argues
   that B08.5 needs none. For the other uses that is not shown. The parts of
   B08 also need their own decision for the replaced reading.
2. *"Track the chosen finite-volume, infinite-volume, antiperiodic thermal and
   periodic parity-trace prescriptions explicitly."* **UNCLEAR.** The AP torus
   and its limit are tracked, and hierarchy §5 says that no comparison with
   thermal spin is proved. No AP note mentions the parity trace.
3. *"For a native positive comparison, show its error stays small ..."* Not
   applicable. The error of the comparison used on this route vanishes at fixed
   period by [division (2)–(4)](overlap_gram_division_dec25.md).

## 7. The missing theorems

* **T1, for C18 and C14.2.** *For each compact box $B$ there are $\eta_B>0$ and
  $C_B$ such that on the AP torus of every selected side $d$ and for every
  $N\ge N_B(d)$ one has* $\sup\|F_N\|_{\rm phys}\le C_B$ *at total radius
  $\eta_B$, over all finite lists of currents and bilinears with unit $C^4$
  profiles in $B$.* Continuation (4) then bounds the full norm. A bound
  $\kappa_p\le C_BA_B^p\,p!$ in volume (7), valid at finite cutoff, would
  suffice. Volume §2 at a fixed total radius per cell looks suited to it. No
  note states this and the reviewer has not proved it.
* **T2, for D10.2 and D07.2.** *On the fitted AP trajectory the renormalized
  gauge-invariant composites of two clovers and the covariant derivative
  bilinears of the gluino exist, with mixing, contacts and scalar subtractions,
  and volume (4)–(7) holds for joint words that contain them.*
* **T3, for D10.2 and D07.2.** *Along one sequence, cutoff first and then
  volume, all words of tags §1 and T2 converge with volume-uniform seminorms.
  The limit satisfies the adjoint and consistency identities of D04.2, and its
  reflected matrices on positive-time words are positive semidefinite.*
* **T4, for B09.** *On one full-measure set of $x_*$ and one sequence the
  locality, source (T1, T2), positivity and chiral hypotheses hold together.
  Either $|\delta(0)|$ and $|\mathfrak m'(0)|$ have lower bounds in physical
  units uniform in depth and period, or every downstream use needs only that
  they are not zero.* A table of the boundary prescriptions should go with it.

## 8. What was checked

The five notes and their main thermal sources were read. Volume §§2–4 was
followed by hand. The four AP checkers passed. They test finite algebra only.
The November sources and the notes that transfer §7 lists as only searched
were not read. The upstream estimates were not proved again.

Signed by a separate scope reviewer, Claude Opus 5.6 (Anthropic), under
Li Botao, 25 December 2026 UTC.
