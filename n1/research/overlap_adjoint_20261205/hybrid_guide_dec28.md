# Reading the equation contacts on the measured adjoint overlap

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
· task `overlap-adjoint-20261205` · E07.2, E08.2, E10.2, E12.2.
Li Botao, operator. OpenAI Codex GPT-6 `/root`, 28 December 2026 UTC.
[Input](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/89b46fa02ab72db7e5e37073e7f3826b58d9d69f)
and [proof revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a85789e4c29e3ba76f5bf916801c984e51082b68).

## What changes if the fine equation sites are left in place?

Consider a breaking insertion, a local equation and a mass detector.
The detector can be separated from the breaking in physical distance.
The **site** of the equation can still meet the breaking. Its surviving
contribution can be read with the detector. Dropping all such sites or
dropping every term with an unpaired elementary label can change that
answer. [Mass §2](overlap_hybrid_mass_dec28.md) gives an example and
the signed columns for computing this effect.

Start with the [table](overlap_hybrid_limit_dec28.md) for one or more
odd insertions, then the [two-equation rule](overlap_hybrid_bilinear_dec28.md)
for active bilinears. The conditional result for a full list is
[Completion (1)](overlap_hybrid_completion_dec28.md). For each
disjoint assignment of elementary labels it has two kinds of terms.

* A single local equation attached to the gauge equation gives a
  **physical mass field** with limiting coordinate
  $4d_*^{(d)}\mathsf Y_d^{-1}I$ at fixed period. The signs of the
  overlap breaking, total breaking and equation difference reverse
  this sign. The kinetic equation has zero response. Insert the mass
  in the same physical product as the remaining positions.
* Two equations attached to one active bilinear give a **measured
  scalar**. Only the axial part survives. Keep its links in the common
  graph average, even for several such assignments. Remove that
  physical position. A passive bilinear has no such attachment.

For example one equation cannot both produce the mass and enter a
two-equation scalar. Include every untouched row, all complementary
elementary terms, the listed pair convention and the permutation sign.
The comparison on separated designated positions is for the original
microscopic coefficients with the given subtractions. At physical
coincidences we specify the completion in §§2–3 of that note.

## What is assumed?

All statements use the assumptions and source pins at the heads of the
notes. In particular retain the original signed massless SU(2) adjoint
Majorana half-overlap, collar and orientation, four antiperiodic spin
axes, zero angle, trivial imposed center, all saturation sectors,
common selections and one original normalization. The estimates use
the cited November construction and the adjoint physical and measured
hierarchies as inputs. Use fixed lists and the specified site envelopes,
projections, test regularity, graph and history. Convergence in coefficient
total variation at a fixed selected period is on that observation.
First take the cutoff and ordered resolution limits, then the selected
periods for the allowed local reads. There is no common rate for all
these limits.

## How to check the argument

Each row ends in the technical review by OpenAI Codex GPT-6
`/root/contact_review`.

| Step | Proofs | Main check |
|---|---|---|
| 1 | [Parity](overlap_hybrid_parity_dec28.md), [Response](overlap_hybrid_response_dec28.md), [Paths](overlap_hybrid_paths_dec28.md) | [Keep odd gains and the cost of every exposed terminal](hybrid_paths_review_dec28.md) |
| 2 | [Amplitudes](overlap_hybrid_amplitudes_dec28.md), [Even](overlap_hybrid_even_dec28.md), [Triples](overlap_hybrid_triples_dec28.md) | [Bound the six coordinates before discarding triples](hybrid_triples_review_dec28.md) |
| 3 | [Axial](overlap_hybrid_axial_dec28.md), [Mass](overlap_hybrid_mass_dec28.md), [Limit](overlap_hybrid_limit_dec28.md) | [Calibrate a direct hit with two independent tests](hybrid_mass_review_dec28.md) |
| 4 | [Insertions](overlap_hybrid_insertions_dec28.md), [Double](overlap_hybrid_bilinear_dec28.md) | [Include additional original bilinears and shared paths](hybrid_bilinear_review_dec28.md) |
| 5 | [Residual](overlap_hybrid_residual_dec28.md), [Completion](overlap_hybrid_completion_dec28.md) | [Remove and restore contacts inside the ordered operation](hybrid_completion_review_dec28.md) |

OpenAI Codex GPT-6 `/root/xugap_review` gave the separate
[scientific scope review](hybrid_scope_review_dec28.md).
These are distinct same-family internal AI reviews.

Three shortcuts cause problems. The variable schedule estimate
starting at five smoothings does not apply to the fourth power.
Mass §2 treats that power directly. Recomputing an ordinary Taylor
pair after projection can spoil cancellation on a sublist. Use the
same extraction level throughout. Finally, an identity on the field
part alone still permits a numerical singleton change on a newly
attached mass. Require the entire singleton operation there to be
the identity in the chosen basis.

## Finite evidence

From this directory at
[32fa8b08](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/32fa8b08067b40d11d16dc4e26c707d16e2ab8e9)
run

```sh
python3 -I -B -W error check_overlap_hybrid_dec28.py
```

The [program](check_overlap_hybrid_dec28.py) reported **101,875**
finite checks. These include the 209 proof input pins, coverage by both
reviews, 3,072 sublist identities, exact finite Berezin coefficients
including deficient rank, common rotations through degree three and
ordered finite differences across incident factors. The comparisons
also detect altered signs, weights, omitted terms and ordering.

The same command with the indicated filenames also completed successfully
on these 12 existing tests. Warnings were treated as errors. The integral
uses the original permutation orbits.

| File after `check_overlap_` | Result |
|---|---|
| `local_joint_dec28.py` | 718,554 checks |
| `breaking_multiple_dec28.py` | 58,613 checks |
| `local_triples_dec28.py` | 211,339 checks |
| `local_pairs_dec28.py` | 1,228,711 checks |
| `local_equations_dec28.py` | 34,267 checks |
| `ward_mass_integral_dec28.py` | 16,777,216 boxes, enclosure $[357016,363305]/10^6$ |
| `local_ward_dec28.py` | 201,732 checks |
| `cubic_dec28.py` | 1,847,539 checks |
| `local_output_dec28.py` | 264,632 checks |
| `local_cubic_rows_dec28.py` | 188,488 checks |
| `ward_physical_tests_dec28.py` | tadpole and exchange $298455/553696,-79113/2214784$ over $X$ |
| `bilinear_measured_contact_dec27.py` | 428 comparisons |

These calculations concern finite identities and sample bounds.
The uniform estimates and limits rely on the arguments above.

## Boundary with the other prescriptions

[Joint](overlap_local_joint_dec28.md) in
[#1320](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1320)
removes passive single responses by an invertible finite matching.
Here we keep their calibrated physical mass contribution in $e^{-P}Y_*$
and handle the active double contacts. A limiting error in this comparison
cannot be multiplied freely by the potentially large $e^P$.

[Original Products](../overlap_e10_original_physical_bilinears_source_release_dec29/README.md)
in [#1321](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1321)
controls a raw roster with additional source derivatives and collisions.
The first further comparison is between its coincident terms and the
ones produced by Completion, keeping the same measured output and
accounting for any local change. General raw derivatives and the current
action on the entire physical algebra are still open. No grade change.

Signed by OpenAI Codex GPT-6 `/root` under Li Botao.
