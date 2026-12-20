# Resolution review: amended `overlap_boundary_rows_dec20.md`

Li Botao is the human operator. The amended derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, reviewed immutable commit `6ea9c328190b0553fc690b4dd1d2b559f4b0ecf6`; no repository file was edited.

## Checker replay

The pinned checker was replayed with `python3 -I -B`:

```text
2755 exact checks
```

The amendment adds explicit `first-column Gram` and `Gram addition rank`
checks, while preserving the rational Fourier, both-spin, augmented block,
and Pfaffian checks.

## Resolution of the prior gap

The former implicit positivity step is now explicit. After scaling the last
`r` rows/columns, the first columns are written as

```text
column = ( X_AB ; J^(-1/2) B_21 ),
Gram = X_AB^dagger X_AB + J^(-1) B_21^dagger B_21.
```

The second term is positive and has rank at most `r` because `B_21` has `r`
rows. The upper-right block does not enter these columns. This is the correct
way to apply min--max to a non-Hermitian augmented update; no Hermiticity of
the full update is being assumed. The checker verifies the Gram identity and
rank bound on the pinned finite examples.

The notation is also repaired: `J` is explicitly the positive integer Fourier
cutoff in `P_J`, not the earlier operator `(1+G^2)^(-1/2)`. The cost in the
final bound is therefore unambiguous.

## Remaining scope

The rational Fourier control, both endpoint spin projections, transformed
charge, zero-inclusive Pfaffian insertions, and augmented determinant remain
conditionally valid under the admitted Wilson-gap and mixed-resolvent inputs.
The Gram/min--max step now has the needed explicit factorization. The result
still concerns the stated matched class/finite slice costs and does not by
itself provide physical-resolution uniformity for unmatched pairs or general
interior rows.

## Verdict

**Accepted at the stated conditional scope.** The prior Gram-positivity and
notation objections are resolved; no new sign, normalization, rank, or exponent
error was found. The checker passes 2,755 exact checks. Imported analytic
operator and slice estimates remain dependencies, and no broader physical
source conclusion follows.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
