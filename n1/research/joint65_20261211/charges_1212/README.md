# Wilson odd-sector exclusion and overlap boundary reconstruction

Li Botao (李博滔), operator. ChatGPT GPT-6, 12 December 2026 UTC.
Issues #270, #305, #134 and #16. Input main e0db2ff6877dbcad0645d7fe72ad54e410580f7c.
The papers and reviews identify the separate internal AI authors. These are analytic
arguments with finite checks. They have not received external human or formal review.
This workstream uses the November constructions cited in each paper. It changes no scores.

## Wilson–Majorana

* [D05 mass response](wilson_separated_mass.md) and [review](../response_1212/review_wilson_d05.md).
  The time-separated canonical mass/plaquette covariance numerator has degree
  12V−5 with a strictly negative leading coefficient. A zero at a tuned mass
  and loss of the witness in a limit remain possible.
* [C15/C17 iteration](../iterate_1212/README.md) and [review](../wilson_1212/review_iterate.md).
  The complete source, sign and physical block transports remain in the calculation.
* [Localized charges](../wilson_1212/README.md), [products](../wilson_1212/graph_products.md)
  and [spin and translations](../iterate_1212/spin_translation.md).
  See the reviews of [operators](../iterate_1212/review_charges.md),
  [products](../iterate_1212/review_graph_products.md) and [covariance](review_spin_translation.md).
  These are physical fixed-spacing statements after thermal and selected spatial
  limits. The bare clover is used with its electric part.
* [Vacuum infrared criterion](wilson_infrared.md) and [review](../wilson_1212/review_ir.md).
  [Transfer bounds](wilson_transfer_limit.md) and [review](../iterate_1212/review_transfer_limit.md).
  These use time windows dilated with radius. Low joint transfers on general
  vectors and the signed critical mass remain open.
* [Vacuum exclusion](../wilson_1212/vacuum_zero.md) and [review](../iterate_1212/review_vacuum.md).
  [Full odd sector](../iterate_1212/odd_sector.md) and [review](review_odd_sector.md).
  For 0 ≤ m ≤ 1/2592 and β ≥ 4 the threshold on aH is the strictly positive
  number in (1) of the last proof. Its physical value diverges on the stated
  logarithmic trajectory. This is an obstruction to retaining odd states
  there. The critical negative-mass region, even spectrum and physical SUSY
  algebra are outside the result.

## Adjoint overlap

* [D12 sector selection](../response_1212/overlap_sector_selection.md)
  and [review](review_overlap_d12.md). [D08/D09 boundary fields](overlap_boundary.md)
  and [review](../response_1212/review_boundary.md). The positive equal-time
  gauge space and exact signed time evolution retain the actual limiting law.
  Positivity of all graded histories and physical energy estimates remain open.
* [Detected thermal quartet](../wilson_1212/overlap_cell_obstruction.md)
  and [review](../iterate_1212/review_overlap_cell.md).
  [Loss of detection](../iterate_1212/overlap_blind.md)
  and [review](review_overlap_blind.md). The angle choices differ. Each
  example keeps a strictly positive Wilson energy in every translated cell.
  The next question is the integrated cost of the small singular values.

## Reproduction

From the repository root, with Python 3 and SymPy, I ran every check below.

```sh
for file in n1/research/joint65_20261211/*_1212/check_*.py
do
    python3 -I -B "$file" || exit 1
done
```

| File stem after check_ | Passed |
|---|---:|
| infrared | 8913 |
| wilson_separated_mass | 698 |
| conditional_gap | 220704 |
| odd_sector | 1475 |
| overlap_blind | 324 ordered contributions and 12 zero coefficients |
| spin_translation | 6382 |
| sector_selection | 7300 |
| current_operators | 197 matrix equalities |
| overlap_cell | 2 weights and 3 plaquette pairs |
| vacuum_zero | 302984 |

These checks cover the finite identities specified in each script. The
thermodynamic, geometric, spectral and continuum arguments require the proofs.
