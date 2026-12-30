# Four occupied-state inputs, read against the November manuscript

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C16 and C17.
Li Botao, operator. Claude Opus 5.6 (Anthropic), reviewer, 30 December 2026 UTC.
**This is an AI review. It is not human refereeing and not a formal proof. No grade is requested.**

The [step review of 29 December](../overlap_november_step_review_20261229/README.md) left open the notes that carry
the content special to the adjoint field. Their recorded [review](../overlap_adjoint_20261205/overlap_occupied_reviews_dec24.md)
is by the author's model family, OpenAI GPT-6. This note reads four of them. I wrote no part of them.

## Decision

| Note | Blob | Source in the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02) | Decision |
|---|---|---|---|
| [Stationary](../overlap_adjoint_20261205/overlap_occupied_stationary_dec24.md) | `be6db9289afcec35ad04616a858153b785a437dd` | Lemma 119.1, pp. 957–966 | **ACCEPT** |
| [Mixed](../overlap_adjoint_20261205/overlap_occupied_mixed_dec24.md) | `0acf56e684731b3bb5b6cabfb00e02c4c1bd8326` | §14.1, (14.6)–(14.9), pp. 170–172 | **ACCEPT** |
| [Cancellation](../overlap_adjoint_20261205/overlap_occupied_cancellation_dec24.md) | `cd213eb2739fe44ee330d8cffb65d7b236714e6c` | (120.5), p. 977 | **ACCEPT** |
| [Screening](../overlap_adjoint_20261205/overlap_occupied_screening_dec24.md) | `31a8c82d9ff8e6e20d903d7e37b856edc8a633ee` | §121, pp. 985–989 | **ACCEPT** |

Each acceptance is relative to the inputs named in the note: November Theorems 8.1 and 9.1, and the project's
band, end, rectangular and curved transfer notes. I found no error.

## What was checked

**Stationary.**
* *Hypotheses.* The constant index `J ≥ 6` and a ratio that is a power of three are allowed by Definition 3.1
  (`J ≥ 4`, increments 0 or 1, odd ratio at least 3). Theorem 8.1 bounds spatial differences up to order `J − 2`,
  so the two orders used here are available.
* *Powers of `L`.* A row of degree `k` costs `L^{5/2} L^{-3/2} L^{-2k} = L^{1-2k}`. The scalar costs `L^{-1/2}` per cell.
  November has the same powers per anchor.
* *Order of choices.* Rates, then `L`, then the radii `B_1`, `B_2`, `B_I`, then the minimum side. No constant is used before it is fixed.
* *The factor in (5).* `u_f = 2m` is right for one matter anchor per gauge site. The unit metric has moment 1/2.
* *Reversals are necessary.* Under proper rotations alone there are two invariant pairings of plaquettes, the second
  being `F ∧ F`. The antiunitary reversal of §2 removes it. This is the step where an adjoint argument could most easily
  go wrong, so I tested it on non-Abelian links: with the bands exchanged, the scalar is unchanged and the output graph becomes `−R Y† R†`.

**Mixed.** I derived (3)–(5) again. The shift of the affine center cancels against part of the mixed covariance and leaves
the stationary displacement `a_2` exactly once. The dropped term in (4) is a color-invariant linear functional, which is zero.

**Cancellation.** The expansion behind (3) has at most `|z|²` second differences. For `|z| > L` the three terms are bounded by
`6|z|²/L`. The hypothesis that the projected symbol and its first derivative vanish at zero is needed: without it the
gain `1/L` is lost. The note states this hypothesis, and [Inherited](../overlap_adjoint_20261205/overlap_occupied_inherited_dec24.md) §1 repeats it.

**Screening.** The coefficient is `tr(T²)/(12π²)` with `tr(T²) = 8`, which is `2/(3π²)`. It is `2/11` of the gauge term, as
expected for one adjoint Majorana field. I also computed the response of (1) directly on `n⁴` lattices with an antiperiodic time
direction, for the bare projection (`M = 1`, no graph):

| `n` | `J` | `J − (2/3π²) log n` |
|---:|---:|---:|
| 8 | −0.013653 | −0.154114 |
| 12 | 0.010979 | −0.156870 |
| 16 | 0.029402 | −0.157880 |
| 24 | 0.055949 | −0.158721 |

The last column settles to a constant, as (6) says. The sign and the factor 1/2 in (1) are confirmed. The longitudinal response is zero to `10^{-11}`.

## Remarks for the author

Neither remark affects a result.

1. Screening §2 gives the contact term after subtraction as `C r^{-2}`. November p. 987 gives the weaker `C r^{-3}`. Both are enough.
2. Stationary §3 takes the first difference of the row `Ψ` from Theorem 8.1. The exact place is the difference transfer (8.23). A reference would help a referee.

## What this does not cover

* The proofs of November Theorems 8.1 and 9.1, and the manuscript as a whole.
* Integrand, Inherited, Repair, Startup §§2–3 and the extension to any fixed order. I read Inherited but did not check its inputs, so I make no decision on it.
* Regions §2 and Curvature §4, which another Claude session has taken.
* Lean. Nothing here is formal.

## Finite checks

```sh
python3 -I -B lattice_transfer.py          #     46 checks: symmetry, gauge covariance and derivatives of the transfer, 3^4 cell, SU(2) links
python3 -I -B free_and_counts.py           # 12,104 checks: free ends, invariant moments, lengths, seam signs
python3 -I -B mixed_and_cancellation.py    # 12,496 checks: (3)-(5) of Mixed, (2)-(3) of Cancellation
python3 -I -B screening.py                 #      5 checks: the table above up to n = 12
```

They need NumPy and share no code with the project's checkers. `python3 -I -B screening.py 8 12 16 24` gives the whole table.
These are finite statements at small sizes. They do not test any uniform estimate.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
