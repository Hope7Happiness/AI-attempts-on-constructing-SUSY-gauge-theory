# Independent adversarial review: `overlap_interval_budget_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `2aa0653baf7d01e13f9de99bd12e5e69c50edf39`, file `n1/research/overlap_adjoint_20261205/overlap_interval_budget_dec20.md`. No repository file was edited and no grade claim is made.

## Checker replay

The pinned checker was replayed with `python3 -I -B`:

```text
11107 exact checks
```

It covers imaginary-part identities, squared compressions, augmented ratios,
both-end constructions, contraction loss, coverage, cyclic nesting, dimension
telescope, end partitions, inverse-rank sums, positive remainders, and the
large-price bound.

## Correct parts

The use of the same principal real compression `M_I` at every width is valid;
the imaginary boundary square belongs to the reflected double and remains
strictly positive through `F_I=T_I T_I^dagger`. With the extension chosen so
that `F_Y` compressed to `I` is at most one half of `F_I`, the decomposition
`F_I-T_I U T_I^dagger` has `1/2<=U<=1`. The finite cycling identity is in the
correct noncommuting order. Writing
`G=U^(1/2)W'_I U^(1/2)` gives
`G^dagger G<=A=U^(1/2)(W'_I)^dagger W'_I U^(1/2)`, and therefore
`(1-iG)^dagger(1-iG)<=1-A`; `Tr A>=||W'_I||_HS^2/2`. The determinant log
bound then supplies the stated `-u_I/4` loss, while the other three blocks pay
only their rank times bounded Hilbert--Schmidt norm.

The slab inverse split and codimension count are consistent: `O(l^2)` bad
directions per slab and `N/l` slabs give `O(Nl)` total directions, and the
remaining inverse norm is controlled by the existing reflected-slab
subspace. The finite cycling with deleted singular slots and the cyclic
center/length grouping are algebraically coherent, conditional on the cited
slab inverse and interval-observation lemmas.

## Material normalization error

In Section 2 the note states:

```text
To delete r singular slots ... set those values to two ...
Its modified absolute determinant equals 2^(12V) (p^[r])^2.
```

With `p^[r]` defined as the product of square roots of the largest
`12V-r` singular values, setting exactly the deleted `r` singular values to
two gives

```text
|det(M_modified)| = 2^r (p^[r])^2,
```

not `2^(12V)(p^[r])^2`. This is a genuine equality error. It is repairable in
the subsequent upper bound: replacing `2^(12V)` by the correct `2^r` costs only
`r log 2`, which is absorbable in the displayed `C r l T` term for the allowed
`l>=C_4 T`. Alternatively, if the author deliberately uses `2^(12V)` as a
loose upper majorant, it must be written as an inequality and the extra
`O(V)` cost recorded. As written, the equality should be corrected.

No other sign error was found in the determinant imaginary-part argument. The
two off-diagonal blocks need not be adjoints, and the proof correctly uses
their separate norm/rank bounds rather than assuming Hermiticity.

## Scope

The result is a fixed-field telescoping determinant estimate conditional on
the admitted Wilson gap, interval-observation factorization, slab inverse
subspace, and finite-slice-cost inputs. The checker proves finite algebra and
counting only. It does not establish a gauge-integrated physical source bound
or remove the stated spectral/observation hypotheses.

## Verdict

**Conditionally accepted after correcting the deleted-slot determinant factor.**
The coupling of nested budgets, signs, finite cycling, trace loss, inverse
subspace, centers, and lengths is consistent. The explicit `2^(12V)` equality
is false; the correct factor is `2^r`, with a straightforward absorbable
repair. The pinned checker passes 11,107 exact checks.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
