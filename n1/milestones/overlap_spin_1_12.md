# The spin setup of the adjoint overlap route

Proposal for map 1.12.0 on main **ae488a8fc812ecec4a2e87af6e2953581db3f38d**.
[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Apply [workflow §§2–6](workflow.md). Map 1.11.0 has ledger
**49c1b7b4a53fee34f25610a498d6141cf4ab53c0** and assessment
**74480f7f61baaab6f738fbcb93623d0b65e07c09**.

This proposal changes one thing, the declared finite volume of the route
`adjoint_overlap`. It splits no leaf and changes no weight, no shared acceptance
clause and no other route. It assigns no score.

## 1. Reason

Map 1.6.0 declared a thermal box: the gluino is antiperiodic in time and periodic
in space ([the route](overlap_route_1_6.md)). Two facts now speak against it as
the setup for the whole construction.

* With periodic space the free reflected form in a spatial direction can be
  negative ([volume §5](../research/overlap_adjoint_20261205/overlap_antiperiodic_volume_dec25.md)).
  The best bounds that we have there [grow as a power of the
  side](../research/overlap_adjoint_20261205/overlap_volume_scope_dec25.md).
* With spin antiperiodic on all four axes every axis has a positive transfer
  form, and there are proofs of source bounds uniform in the volume
  ([hierarchy](../research/overlap_adjoint_20261205/overlap_antiperiodic_hierarchy_dec25.md),
  [radius](../research/overlap_adjoint_20261205/overlap_ap_radius_dec25.md)).

On 25 December 2026 the operator accepted spin antiperiodic on all four axes as
the finite-volume prescription of this route. A finite-volume prescription is part of
A01, so it needs a new map version. The target theory on $\mathbb R^4$ is unchanged.

## 2. The declared prescription

Write AP for the seam signs $\chi=(-,-,-,-)$ and T for the thermal signs
$(+,+,+,-)$. The new route description is:

> The full literal donor overlap matrix, one adjoint Majorana field and fixed
> Berezin orientation, actual smooth positive-type plaquette factor times Wilson
> factor, complete source polynomial and every admitted component. Finite
> rectangular lattice with even extents>=2, periodic gauge links, trivial center
> background in the vacuum and on the trajectory, Majorana field antiperiodic on all
> four axes, beta>=0, real m>=0.
> The trajectory and the declared limits use equal physical sides. Negative-mass
> polynomial continuation is not a nonzero-normalization theorem.

1. The gauge weight, the orientation, the operator, the sources and the treatment
   of singular fields are those of map 1.6.0. Map 1.6.0 allowed odd spatial extents.
   Even extents on all axes narrow that range.
2. The functional for $\mathbb R^4$ is the limit of AP cubes with fixed compact
   sources. The cutoff limit at each fixed side comes first and the limit of
   growing sides second. A joint limit must state its delay and be compared with
   this one.
3. Along each axis the AP integral is an ordinary trace over states with
   antiperiodic spin on the other three axes. It is not a supertrace. No equality
   with the T limit is claimed.
4. A statement on rectangular AP tori, or at fixed spacing, keeps its credit at
   its own scope. It says nothing about the trajectory of item 2.
5. External center backgrounds stay available as a response variable, as in A09, D11 and
   E01.
6. AP breaks supersymmetry at every finite side. No finite-volume supercharge, Witten
   index or unbroken supersymmetry identity is claimed. The exact regulated Ward
   identities keep their defect and the seam terms on all axes. That the limit exists is
   not part of A01.

## 3. How the clauses are read

Shared clauses stay word for word, since they also serve the Wilson route. In
twenty-one leaves they contain a word tied to the old seam:

A01, A07, B08.3.2, B08.3.4, B08.3.6, B09, C14.1, D01.1, D02.1, D03.1, D03.2.1,
D04.1, D06.1, D07.1, D10.1, E08.1, E12.1, E13.1 and E14.1–E16.1.

For `adjoint_overlap` the words "thermal integral", "thermal sequence", "thermal
seam", "seam" and "spin boundary" mean **the integral, sequence and seams declared
in §2**. Everything else in those clauses is unchanged: the original denominator, one
Majorana integral, singular fields, logarithmic coupling, expanding volume, mass
domain. In A01, A07 and B09 the words describe a distinction to be made. They are
not reread there. B09 must still track the T, AP and parity-trace prescriptions,
and must name AP as the one used. The B08.3 leaves are discharged by a direct
proof of the original B08.3, which their last clause allows. B08.3.6 has no seam word
and is listed only with its group.

Neutral words need no rereading and are read with AP: "boundary convention" (A02),
"boundary conditions" (B08.1, D10.2, D12), "tori" (C14.2), and similar words in A08, B03,
B04, B06, B08.2.1, C04, C12, D06.2, D08, F02, F03 and F09.

The reading is recorded in the route description, in the hypothesis lines of every
record of this route, and in `route_acceptance.adjoint_overlap` wherever that field
repeats the old route description (34 entries in C14, D and E). A01, A07 and B09 have
no such field. In the B08 leaves the field repeats the shared clauses and stays equal to
them. The route text in workflow §3 and `route_assessment_scopes` are updated with it.
It weakens nothing: it does not let a proof for one choice of seams stand for another.

## 4. One choice of seams in each proof

1. Every estimate, vacuum, trajectory and source functional used together in one
   record of this route has the AP seams.
2. A result proved for T counts here only through a stated transfer. The record cites
   the row and paragraph of the transfer note, or of a later note, that shows one of
   three things: the proof does not see the spatial seams, or the changes are written
   out, or a comparison with an error bound is proved. A line that only names AP is not
   a transfer.
3. An estimate for T and an estimate for AP are never joined in one conjunction
   without such a comparison.
4. The bare coupling, wave constant and target of the trajectory are selected for
   AP. A bare parameter fitted for T has no standing here.
5. What was proved for T stays in the history with its scope. The change does not
   refute it.
6. In map 1.11.0 the letters "AP" mean antiperiodic **time** in the records of A09,
   B08.2–B08.4, C01, C02, C07, C13, E01, E03 and E05. New records write "antiperiodic on
   all four axes". No old line with "AP", "seam", "thermal" or "periodic" is kept
   without rewriting.
7. The ledger change lists the completed records that no reviewer other than the
   author's readers opened to the seam step. It also lists the notes that were only
   searched, from transfer §7.

## 5. The soft-mass condition

The record of B08.1 sums $\gamma(F)\lambda$ over a whole spatial slice. Under AP
that sum depends on where the slice is cut. The prescription is replaced by the
[local reading (1)–(3)](../research/overlap_adjoint_20261205/overlap_antiperiodic_ward_dec25.md):
the same rows, the same fit, all four currents, the complete defect, and a fixed
nonnegative weight $f$ in a ball around $\rho e_4$, $\rho\le\ell/4$.

* The first clause of B08.1 asks for one gauge-invariant prescription with its domain.
  This is (1)–(2) there with one rational $\rho_0$ and one declared function
  $\varphi\ge0$ with support in $K_{\rho_0}$, for example
  $\varphi(y)=\max(0,\rho_0^2/16-|y-\rho_0e_4|^2)$. It is fixed once, for all cutoffs and
  periods. On the family of the calibration note, at side $\ell$, take
  $f(y)=\varphi(y/\ell)$. The finite weights there are the normalized values of this $f$,
  not a new choice at each $N$. On the fitted trajectory take $f=\varphi$ for every
  period. B08.5 also uses $f(y)=\varphi(y/3^i)$ at the distance $\rho_0 3^i$.
* The second asks for the exact response. This is (3) there with the quotient rule of
  [the response note](../research/overlap_adjoint_20261205/ward_mass_response.md).
* The third asks for the limit condition: $\mathfrak m/a\to0$ at fixed $\ell$.
* C16 has three renormalization conditions. The gauge condition at $2\pi e_0$ keeps its
  form and is imposed for AP. The wave condition changes. Its old test momentum
  $\pm\pi e_0$ is not on the AP mesh. It is replaced by (1) of
  [the hierarchy note](../research/overlap_adjoint_20261205/overlap_antiperiodic_hierarchy_dec25.md)
  with $e=(1,1,1,1)$ and physical momentum $\pm\pi e$. The third becomes $\mathfrak m=0$
  for the local reading. The records of C16, C17, D02.1, D02.2, D05 and B08.5 cite
  this.

For this route "original", said of a mass prescription, a separation, a quotient or a
soft-mass limit in B08.2.1–B08.5, refers to the prescription that its B08.1 record
declares, that is the local reading. The slice reading is not claimed to be equivalent.

The required cutoffs of B08.2.1–B08.4 are the admitted even $N\ge16/\rho_0$: those for
which the two finite momentum sums for $c_2$ and $\tau_1$ in (9) of the Ward note are
certified to be nonzero. All even $N\ge n_*$ are admitted. The number $n_*$ exists and is
not computed.

The local reading is a new condition of the same kind. Agreement with the slice reading is known
only for the root $m=0$. The leaves B08.2.1–B08.4 need the
[calibration](../research/overlap_adjoint_20261205/overlap_antiperiodic_calibration_dec25.md)
of the new reading, and B08.5 needs
[transfer §5](../research/overlap_adjoint_20261205/overlap_antiperiodic_transfer_dec25.md).

## 6. Completed records

The [transfer note](../research/overlap_adjoint_20261205/overlap_antiperiodic_transfer_dec25.md)
reads the proofs of all 75 completed records of this route, parents included.

| Reading | Number | Condition for keeping `complete` |
|---|---:|---|
| Holds as written | 22 | one added check that cites its row in the transfer note and says antiperiodic on all four axes |
| Holds with stated changes | 36 | one added check that cites the change |
| Replaced by the local reading | 12 | §5, direct AP proof and scope review |
| Parents | 5 | follow from their parts |

Four records need evidence that the transfer note does not assign to them.

* D02.1 cites §§1–2 of
  [expanding words](../research/overlap_adjoint_20261205/overlap_mixed_expanding_dec25.md)
  for the unmodified alternative of its third clause. The valence notes are no longer
  its evidence.
* E13.1 cites $\operatorname{Re}D_m^{-1}\ge1$ with (5) of
  [the residue note](../research/overlap_adjoint_20261205/overlap_current_products_residue_dec23.md)
  as a lower bound. It keeps the coefficient $24I_m$ only if it also cites
  [massless boxes (4)](../research/overlap_adjoint_20261205/overlap_massless_boxes_dec23.md)
  with addendum §1 in place of the T pressure behind the rectangle moments.
* D05 cites the pressure formula at mass zero of transfer §4, as D02.2 does.
* C14.1 cites
  [slab (1)](../research/overlap_adjoint_20261205/overlap_thermal_boxes_slabs_dec23.md)
  for its gauge estimate.

Eighteen of the completed records use a coupling with a small shift $\xi$ that was chosen
from the slice reading. They are the ten that the addendum names, and D03.1, D03.2.1,
E08.1, E12.1, E13.1, E14.1, E15.1 and E16.1, which inherit the same sequence. The
[addendum](../research/overlap_adjoint_20261205/overlap_antiperiodic_addendum_dec25.md)
§3 chooses it again for the local reading. It also corrects one reason in the transfer
note. A record that a reviewer does not accept under §4 loses `complete` in this revision.
Keeping the total equal is not a reason to keep a record.

## 7. Partial records

A partial record keeps its default grade only if some proved result still advances
its remaining clause for AP. The
[reading of the partial records](../research/overlap_adjoint_20261205/overlap_antiperiodic_partials_dec25.md)
goes through all 33 one by one. For 32 of them the old partial result holds, as written or
with stated changes. For B09 the slice reading does not survive, and
[the common trajectory](../research/overlap_adjoint_20261205/overlap_antiperiodic_common_dec25.md)
takes its place. So no partial record becomes open. The remaining condition of each
record is unchanged. The evidence of B09 and its field `partial_status_review` must be
replaced in the new ledger. The hypothesis lines of all 33 records and the route text of
the 15 split ones are rewritten.

## 8. Accounting

1. Freeze the last 1.11.0 assessment and replay it byte for byte.
2. Apply §§2–7 with no new decision. Report the score before and after. Any loss
   from §§6–7 is a correction and is shown on its own line.
3. Apply new decisions on single leaves afterwards. Each needs its proof and scope
   review on main. Three are ready for that step: C18 and C14.2, with
   [Codex's scope review](../research/overlap_adjoint_20261205/overlap_ap_scope_dec25.md)
   and [a second one](../research/overlap_adjoint_20261205/overlap_antiperiodic_scope_radius_dec25.md),
   and B09 with the second one. The union of the hypotheses and exclusions of both
   reviews goes into the records, as listed in
   [the reading of Codex's packet §6](../research/overlap_adjoint_20261205/overlap_ap_reading_dec25.md).
   One hypothesis is named: covariance of the instruction law in
   [repair §1](../research/overlap_adjoint_20261205/overlap_occupied_repair_dec24.md)
   under signed permutations.
4. The other three routes, all weights, identifiers and dependencies must be equal
   before and after. The headline and the coverage are maxima over routes. Both now equal
   the total of this route. A loss on this route can lower both, and is reported for both.
5. Every record of this route carries the hypotheses and exclusions of §8 of
   [the scope review](overlap_spin_scope_1_12.md) that apply to it.

## 9. Questions for the scope review

1. Does §3 change the meaning of a shared clause for any other route?
2. Does the AP limit in §2 meet the second clause of A01?
3. Is §5 an admissible prescription under each clause of B08.1 and C16?
4. For each row of §6, and for a sample of records chosen by the reviewer, does the
   cited change suffice? The sample should include D02.2, C17, B08.5, D05, D10.1
   and E13.1.
5. Which partial records in §7 should lose their grade?

The reviewer must not be the author of the transfer notes. A separate agent of the same
model family answered these questions in [the scope review](overlap_spin_scope_1_12.md) and
asked for twelve corrections. They are included above. We still ask for one reviewer from
another model family. That reading should start with the wave condition in §5, the
calibration note, and the four replacements in §6.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
