# Scope of C18, C14.2 and B09 after the uniform radius

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C18, C14.2, B09.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
This is a distinct internal AI scope review. The reviewer did not write the
notes and is of the same model family as their author. There was no external
refereeing and no formal verification.

Reviewed texts, by git blob:
[radius](overlap_antiperiodic_radius_dec25.md)
**c0946f290aeea5a8a69c01b3f7ad80b82dc381d5**,
[common trajectory](overlap_antiperiodic_common_dec25.md)
**33464e872f207efac664b8dc094f0fded2a65417**,
[hierarchy](overlap_antiperiodic_hierarchy_dec25.md)
**d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
[volume](overlap_antiperiodic_volume_dec25.md)
**d0b834d5678f515f8feec873a7cf4d8c76e14f85**,
[tags](overlap_antiperiodic_tags_dec25.md)
**fdafd97543cebdd16c0a437fedc72612c0d62d51**,
[Ward](overlap_antiperiodic_ward_dec25.md)
**6ef50c5fd45efc5c925354a156d48a4df93dede7** and
[transfer](overlap_antiperiodic_transfer_dec25.md)
**1a67011c9425be742cd5cff4acbcb73e3a67962d**. The
[previous scope](overlap_antiperiodic_scope_dec25.md) is
**ebb0fea10dba4e89ffc277a959e308536900828f**.

## 1. Decision

For spin antiperiodic on all four axes (AP), on the unchanged texts of map
1.11.0 in the [catalog](../../milestones/catalog.md):

| Gate | Decision for AP |
|---|---|
| C18 | **COMPLETE**, conditional on the hypotheses of §6 |
| C14.2 | **COMPLETE**, conditional on the hypotheses of §6 |
| B09 | **COMPLETE**, conditional on the hypotheses of §6. The common note must be corrected before it is pinned as evidence, see §4 |

Nothing is decided for thermal spin. No record changes until a map revision
declares AP.

## 2. Four questions of standard

**Onsets and cubes.** The bound of radius Theorem 1 holds for $N\ge N_K(d)$, and
its constants depend on a cube $K$. This is the uniform bound the gates ask for.
C17 was accepted with "period-dependent cutoff onsets" in its record, and its norm
is defined on a fixed physical box. The order of limits is cutoff first, then
period. The [C17 decision §5](overlap_division_scope_dec25.md) asks for "uniform
control of the renormalized microscopic current and pair functional $F_N$ over the
physical lists on the selected expanding equal periods. Sufficiency follows from
continuation (4)." No clause asks for one onset for all periods, or for a list
that spreads over the whole torus.

**Composites.** C14.2 does not require them. This is a reading of its text, which
says "the chosen observables and blocking norm" and "every required source". The
required sources are those of the induction, the lists of
[continuation §3](overlap_division_continuation_dec25.md). The map gives
"derivatives and gauge composites" to D03.2 by name, and D02.2 was completed with
the "general local composite extension" excluded. The scope of 24 December did
name gauge composites. The later C17 decision names only $F_N$ as the remaining
test.

**Signed permutations.** Every volume bound rests on exact covariance under the
384 signed permutations. Hierarchy §4 did not check it in the November source.
[Codex's transfer §1](overlap_ap_transfer_dec25.md), on main since pull request 842,
records a check of the two tree laws, the bond kernel, the column and the clipping
formula. It does not mention the instruction law of the repaired field (November
Lemma 118.2), which stays an assertion of repair §1. The covariance is an inherited
input and does not block. The completed C16 and C17 use the
same property: [repair §1](overlap_occupied_repair_dec24.md) states that the
law is covariant under "signed coordinate permutations", and
[lifts §2](overlap_occupied_lifts_dec24.md) deduces "full signed-axis covariance"
of the short lifted sums. The single wave and the single gauge scalar of C16
depend on it. If it failed, C16 would fail too. What changed is its weight. It must
be a named hypothesis of all three records.

**B08 for AP.** The parts of B08 keep their content. Ward (1)–(4) is a
gauge-invariant prescription with the exact identity and defect. Ward (10) gives
the regular root $m=0$ on the trajectory. Transfer §5 gives the changes in B08.5.
[Codex's Ward note](overlap_ap_ward_dec25.md) checked both and accepts them.
One recorded statement, the slice sum at distance $1/3$, is **replaced**. The
cubature of B08.2.2.1 was read for the new weight and not written out. The map
revision must restate B08.1 and the third condition of C16. B09 uses only Ward
(4), (10) and the B08.5 part.

## 3. C18 and C14.2

**C18.**

1. *"Extract the extensive vacuum contribution and bound the remaining
   normalization in the same scale induction."* **MET**, as before, by hierarchy
   items 1 and 2 with [target (1)–(4)](overlap_division_target_dec24.md): one
   $w_0$ for all selected periods.
2. *"Show that normalized retained source functionals inherit the stated uniform
   bounds after all gauge and fermion integrations."* **MET.** Radius Theorem 1
   bounds $\|F_{d,N}\|_{\rho_K}$, all degrees at one physical radius, for every
   selected $d$ and $N\ge N_K(d)$. Theorem 3 bounds the full norm of C17. It
   needs the cutoffs of continuation §4 and fixed cube, budgets, widths and
   grids.
3. *"Prevent an uncontrolled exponential-in-volume numerator/denominator loss
   from re-entering physical observables."* **MET.** Radius (15) has a constant
   where continuation (4) had $\exp\{(M+w_0+CKr)V_0\}$. Volume factors remain only
   inside proofs at fixed $d$, where they move the onset.

**C14.2.**

1. *"Prove the physical-resolution infrared/source integrability estimate actually
   needed for the chosen observables and blocking norm."* **MET** by radius
   Theorems 1 and 3.
2. *"Retain near-zero quartets and topological saturation; use weighted source
   coefficients or a valid low-moment/resolvent criterion."* **MET**, by
   [saturation §1](overlap_mixed_saturation_dec25.md) and
   [raw §1](overlap_mixed_raw_dec25.md). The polynomial is undivided on every rank.
3. *"For the chiral-pair route, control the near-zero expectation ratio and
   separated profile factor, or replace that route by another proved normalization
   mechanism."* **MET** by the second alternative: the integrated vacuum of
   target (3), then the chessboard estimate in radius (10).
4. *"C14.2 retains the complete original physical-resolution estimate at the
   chosen critical trajectory and every required source and blocking norm,
   including the actual joint blocking noise ... and the required periods."*
   **MET.** The trajectory is that of C16 at $m=0$. The list of radius Theorem 3
   has the measured hierarchy with its shared noise, equation and ordinary rows,
   gauge averages and 30 local fields. The sides are equal. No low mode or index
   sector is removed.

The previous scope found one thing missing for both gates, its theorem T1. Radius
Theorem 1 is T1, with a proof. The route text says "temporal-antiperiodic". That
is the clause which the map revision must change.

**The proofs.** The repairs of radius §9 are sound. The constants of Theorem 2 do
not depend on the subsequence of cutoffs. So a violating subsequence has a
convergent one, whose limit obeys the same bound, a contradiction. The finitely
many periods below $d_K$ are covered by density (1). Theorem 3 uses only cutoffs
for which continuation (4) was proved, and C17 for AP. The reviewer searched the
division notes for the spin seam. It enters through signs, the mode sum of first
boxes and the placement of boxes. Hierarchy §§2–3 and transfer §3 cover these.

## 4. B09

1. *"Prove the massless/coupling trajectory simultaneously satisfies the actual
   locality, source, positivity or asymptotic positivity, and quantum
   chiral-identity hypotheses used downstream."* **MET.**
   Only B10 and D01 depend on B09. They take one normalized functional, with the
   same mass, coupling, contacts and sectors, and the estimates on it.
   *One trajectory:* common (1), with the order of choices in its §1.
   *Locality:* C16, C17 and [calibration §3](overlap_charged_calibration_dec25.md).
   *Sources:* radius Theorems 1 and 3. *Positivity:*
   [division (2)–(4)](overlap_gram_division_dec25.md) at fixed period, and tags
   Theorem 3 in the limits, for a positive margin and planes
   $x_4\in(\mathbb Z+\frac12)a_0$. *Chirality:* Ward (4) and (10), and
   [action §4](overlap_charged_action_dec25.md) with transfer §5.
   *Conditioning:* the clause does not ask for a lower bound on $\delta(0)$. In
   the notes of 24 and 25 December only the calibration for B08.5 divides by
   $\delta(0)$, at exact roots and on radii that may shrink. Common (2) gives a
   uniform response of the local mass, and its proof is correct.
2. *"Track the chosen finite-volume, infinite-volume, antiperiodic thermal and
   periodic parity-trace prescriptions explicitly. Establish the boundary/limit
   prescription actually used for the declared whole-space target; nonvanishing of
   a periodic supertrace is not required."* **MET** by common §4, with volume §4
   and tags Theorem 2 for the existence of the limit. Trivial center flux is the
   declared functional. Fluxes are not summed.
3. *"For a native positive comparison, show its error stays small ..."* **Not
   applicable**, since this route has no native comparison. For its own comparison
   the error vanishes at each fixed period by division (2)–(4).

**D03.2.2 is not a hypothesis here.** D03 depends on D01, and D01 on B09, so the
requirement would be circular. The previous scope listed it. That is corrected.

**The common note as it stands** has two statements that must not be credited.

* §2 (Q) says "at every $(d,N)$, and hence in every limit". This is right for the
  equalities. It is not proved for $\delta(0)\ne0$, which can be lost in a limit.
* The proof of (P) says that "both integrals are taken at bare mass zero". The
  physical one is. The comparison has a real fitted mass multiplier and its own
  coupling, by [gram trajectory §§1–2](overlap_gram_trajectory_dec25.md).

The proof of the selection rule in (Q) also needs repair. Scalar subtractions and
inverse matrices conserve $n_+-n_-$ only modulo four. The rule itself is
correct. No clause of B09 rests on these sentences, because the sources named above
carry the clauses. So they do not change the decision. They do change what may be
pinned: the closure evidence must be a corrected text, not blob **33464e87**.

## 5. Compared with the previous scope

| Missing then | Now |
|---|---|
| T1, the summed norm at one radius (C18, C14.2) | Radius Theorems 1 and 3 |
| Composites for C14.2: unclear | Not required, §2 |
| B09 clause 1, sources | Supplied for C14.2 and C18. D03.2.2 not required |
| B09 clause 1, $\delta(0)$ | Second alternative of T4: nonzero is enough |
| B09 clause 1, B08 for AP | §2. To be restated in the map revision |
| B09 clause 2, parity trace and flux | Common §4 |

D10.2 and D07.2 are not reviewed here. T2 and T3 are still missing. After this
decision pull request 842 put a second proof of T1 on main, and a
[scope decision](overlap_ap_scope_dec25.md) by a reviewer of another model family
that also passes C14.2 and C18 for AP. It does not treat B09.

## 6. What the records must say

**Hypotheses.** One adjoint Majorana field, half overlap, original collar, $m=0$.
AP spin, periodic SU(2) links, trivial center. Equal selected sides $3^i$. One
$x_*$ in a set of full measure and $n_0\ge n_*$. The cutoff sequence of target §2,
or continuation §4 for the full norm. Onsets that depend on $d$, $K$ and the fixed
data. The packets of 24 and 25 December and their November inputs. Covariance of
the tree records (November §118.3) and of the rooted prescription (§7.1) under
signed permutations. C17 for AP. In transfer §4 this is a reading of its proof. A
written transfer is now in Codex's [measured](overlap_ap_measured_dec25.md),
[raw](overlap_ap_raw_dec25.md), [graphs](overlap_ap_graphs_dec25.md) and
[continuation](overlap_ap_continuation_dec25.md) notes.

**Excluded.**

* Thermal spin, and any comparison of the limits of the two characters.
* Bounds below the onset, explicit onsets, and constants uniform in $K$ or as the
  observing level tends to infinity.
* Arbitrary cutoff-dependent gauge multipliers, composites, derivative bilinears.
* Lower bounds for $\delta(0)$, $\mathfrak m'(0)$ or $\tau_1(0)$. So there is no
  bound for the fitted coefficient $A=-s_1/\tau_1$ at $m=0$. A later
  supercurrent normalization may need one.
* Uniqueness of the root, or equivalence of approximate roots. Uniqueness,
  clustering, nontriviality or a gap of the four-space limit.
* Positivity at finite cutoff, and nontrivial center flux.

## 7. What was checked

The AP notes and the main sources they cite were read. The proofs of the radius
note and of common §§2–3 were followed by hand. The blobs pinned by the common note
match the working tree. The five AP checkers passed. They test finite algebra only.
The November sources, the notes that transfer §7 lists as only searched, and the
upstream estimates of the packets were not verified again. The references to pull
request 842 were added later and are not a ground of the decision.

## 8. Diff check

Both notes were revised after this review. The final blobs are

* common trajectory **7b906167516995dad0b39bbe0d74309ae5ea4eb4**,
* radius **beec1bf6bd27d0c2b27e03e934ffec729d394d18**.

**Radius.** Only the "Input main" lines changed, and §10, "A second proof", is new.
Undoing these two edits gives blob c0946f29 again. The theorems and proofs are the
reviewed ones. The comparison in §10 agrees with
[Codex's radius note](overlap_ap_radius_dec25.md) and
[continuation note](overlap_ap_continuation_dec25.md).

**Common.** The two statements which §4 above did not credit are corrected.
Nonvanishing of $\delta(0)$ is now claimed at finite $(d,N)$ only. The comparison
integral has its own coupling, waves and mass multiplier. The selection rule is
proved modulo four. (S) now cites Codex's radius (1) and continuation (2) first,
and the radius note as a second proof. Its §7 records the review.

An earlier revision, blob cf151eed, still had three wrong or unclear sentences. They
are corrected in 7b906167. Undoing the three edits gives cf151eed again.

* §4, row "Thermal torus", now says that transfer §3, item 3 compares box integrals
  and pressures. Before, it said "local stationary numbers".
* The proof of (P) now names hierarchy §1, item 4. Before, it said "item 4 there".
* The table of uses, row "periods §1", no longer says that the root is quoted there.

**The decisions of §1 stand for these two texts.** The common note to pin as evidence
is blob **7b906167**. The condition in the B09 row of §1 is met by it.

Signed by a separate scope reviewer, Claude Opus 5.6 (Anthropic), under
Li Botao, 25 December 2026 UTC.
