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
> background, Majorana field antiperiodic on all four axes, beta>=0, real m>=0.
> The trajectory and the declared limits use equal physical sides. Negative-mass
> polynomial continuation is not a nonzero-normalization theorem.

1. The gauge weight, the orientation, the operator, the sources and the treatment
   of singular fields are those of map 1.6.0.
2. The functional for $\mathbb R^4$ is the limit of AP cubes with fixed compact
   sources. The cutoff limit at each fixed side comes first and the limit of
   growing sides second. A joint limit must state its delay and be compared with
   this one.
3. Along each axis the AP integral is an ordinary trace over states with
   antiperiodic spin on the other three axes. It is not a supertrace. No equality
   with the T limit is claimed.
4. A statement on rectangular AP tori, or at fixed spacing, keeps its credit at
   its own scope. It says nothing about the trajectory of item 2.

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
proof of the original B08.3, which their last clause allows.

The reading is recorded in the field `route_acceptance.adjoint_overlap` and in the
route description. It weakens nothing: it does not let a proof for one choice of
seams stand for another.

## 4. One choice of seams in each proof

1. Every estimate, vacuum, trajectory and source functional used together in one
   record of this route has the AP seams.
2. A result proved for T counts here only through a stated transfer: either its
   proof does not see the spatial seams, or the changes are written out, or a
   comparison with an error bound is proved. The transfer is cited in the record.
3. An estimate for T and an estimate for AP are never joined in one conjunction
   without such a comparison.
4. The bare coupling, wave constant and target of the trajectory are selected for
   AP. A bare parameter fitted for T has no standing here.
5. What was proved for T stays in the history with its scope. The change does not
   refute it.

## 5. The soft-mass condition

The record of B08.1 sums $\gamma(F)\lambda$ over a whole spatial slice. Under AP
that sum depends on where the slice is cut. The prescription is replaced by the
[local reading (1)–(3)](../research/overlap_adjoint_20261205/overlap_antiperiodic_ward_dec25.md):
the same rows, the same fit, all four currents, the complete defect, and a fixed
nonnegative weight $f$ in a ball around $\rho e_4$, $\rho\le\ell/4$.

* The first clause of B08.1 asks for one gauge-invariant prescription with its
  domain. This is (1)–(2) there with $\rho=\rho_0$ and one declared $f$.
* The second asks for the exact response. This is (3) there with the quotient rule of
  [the response note](../research/overlap_adjoint_20261205/ward_mass_response.md).
* The third asks for the limit condition: $\mathfrak m/a\to0$ at fixed $\ell$.
* C16 has three renormalization conditions. The third becomes $\mathfrak m=0$
  for this reading. The other two keep their form and are imposed for AP.

It is a new condition of the same kind. Agreement with the slice reading is known
only for the root $m=0$. The leaves B08.2.1–B08.4 need the
[calibration](../research/overlap_adjoint_20261205/overlap_antiperiodic_calibration_dec25.md)
of the new reading, and B08.5 needs
[transfer §5](../research/overlap_adjoint_20261205/overlap_antiperiodic_transfer_dec25.md).

## 6. Completed records

The [transfer note](../research/overlap_adjoint_20261205/overlap_antiperiodic_transfer_dec25.md)
reads the proofs of all 75 completed records of this route, parents included.

| Reading | Number | Condition for keeping `complete` |
|---|---:|---|
| Holds as written | 22 | one added check that names AP |
| Holds with stated changes | 36 | one added check that cites the change |
| Replaced by the local reading | 12 | §5, direct AP proof and scope review |
| Parents | 5 | follow from their parts |

Ten of the completed records use a coupling with a small shift $\xi$ that was chosen from the
slice reading. The [addendum](../research/overlap_adjoint_20261205/overlap_antiperiodic_addendum_dec25.md)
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
record is unchanged. The evidence of B09 must be replaced in the new ledger.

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
   before and after.

## 9. Questions for the scope review

1. Does §3 change the meaning of a shared clause for any other route?
2. Does the AP limit in §2 meet the second clause of A01?
3. Is §5 an admissible prescription under each clause of B08.1 and C16?
4. For each row of §6, and for a sample of records chosen by the reviewer, does the
   cited change suffice? The sample should include D02.2, C17, B08.5, D05, D10.1
   and E13.1.
5. Which partial records in §7 should lose their grade?

The reviewer must not be the author of the transfer notes. We ask for one reviewer
from another model family.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
