# Independent technical review: `overlap_sparse_collar_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by
OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently
reviewed immutable pin `84c531b096db7996e3c7922736d823ccb7d8171c` at
`n1/research/overlap_adjoint_20261205/overlap_sparse_collar_dec20.md`.
No repository file was edited.

## Checker replay

I replayed the pinned checker with `python3 -I -B`:

```text
PASS 79748 exact checks
```

The checker covers adaptive rectangle shapes and ternary digits, non-overlap
and tiling, stretch counts, parity/divisibility, spatial-cell volume and
surface sums, disjoint slab groups, marked-cell accounting, copy volumes,
boundary defects, telescoping rank costs, rectangular intertwining, face
crossings, translated/reflected images, thermal factors, count interpolation,
entropy powers, moments, and endpoint inequalities. It does not evaluate the
interacting Haar, slab, circle, or overlap-count integrals.

## Nonuniform partition and parity

The geometric construction is consistent. With
`N=32*3^i`, `l_max=3^floor(i/2)`, and `L` a ternary power at most
`N^(4/7)`, every exterior width has `2l | N`. The spatial cell side `l^2`
also satisfies `2l^2 | N`; the children preserve the invariant
`time length = (spatial side)^(1/2)` because time is split into three and each
spatial axis into nine. The sums in (3) have the correct characteristic
surface power:

```text
sum_cells l^6 <= C V^(6/7) M^(1/7),
sum_selected l^7 <= C T V^(6/7) M^(1/7).
```

The initial spatial grid has at most `96^3` cells per kept interval. The
exterior-stretch estimate `q_0 N^3 <= C V^(6/7) M^(1/7) T` follows from the
`N^(3/7)+min(N^(1/2),MT)` bound and
`min(x,y)<=x^(6/7)y^(1/7)`. The small-mask whole-torus branch is valid because
`V <= l_min V^(6/7)M^(1/7)` when `(V/M)^(1/7)<l_min`.

## Simultaneous disjoint-count argument

The count argument is internally sound under the cited box-collar first-column
lemma. At one width, the final cells are grouped by exact aligned time
interval. Their spatial projections are disjoint, so the reflected cell
spaces embed into eight copies of the corresponding whole time double. The
boundary defect has rank

```text
C l sum_(cells at X) Sigma_cell.
```

The sign-polynomial truncation with `n=O_K(T)` adds the stated `T` factor.
For a disjoint family of whole spatial slabs, the first-column embedding maps
the small right singular subspaces to pairwise orthogonal original-site
subspaces. The individual full-operator norm is `O(N^(-K/2))`; Cauchy--Schwarz
over at most `N` disjoint time slabs gives `O(sqrt(N)N^(-K/2))`, which is below
`N^(-a)` for `K>2a+12`. Consequently the dimensions sum before comparison with
the original count `H`, giving the claimed `2H` bound. Summing each width with
`sum_widths l <= 3 l_max/2` yields (5), including the incomplete spatial
boundary term `C T sum l^6`.

This does not count the same full `H` once per spatial cell. The use of eight
copies for the time double and sixteen reflected copies for each cell is
consistent with the volume factors: a cell contributes `1/16 log p_Lambda`,
while a time double contributes `1/2 log p_XX`. The checker confirms the copy
volume and boundary accounting.

## Large temporal widths and slot costs

The exterior mass-replacement estimate

```text
C[1 + H L T + N^2 L T],       sum_X l_X^2 <= N L,
```

has the correct order. With `L <= N^(4/7)`, both `H L T` and `N^2LT` are
absorbed by the final `H N^(4/7)T` penalty and
`V^(6/7)M^(1/7)T^3`, respectively. The list-count cost is `O(T)` per count
list and is absorbed by the same `T^3` budget. For the exterior slabs, (6)
uses `Z_0^(sum l_X/N)` and the volume fractions sum to the unselected temporal
volume. For cells, the sixteenfold reflected volume gives exactly the selected
volume. Thus the bulk exponent sums to one `log Z_0`; no extra factor of
eight or sixteen remains.

## Mask entropy and characteristic exponent

For fixed `M`,

```text
log binom(6V,M) <= M log(6eV/M)
                     <= C V^(6/7) M^(1/7).
```

Adding this to the fixed-mask exponential estimate and applying Markov gives
(1). Sorting the inverse margins gives
`x_j <= C[T^3(V/j)^(6/7)+z/j]`; hence the `p`-moment converges for
`p<7/6`. At `p=7/6`, the harmonic dyadic sum supplies exactly one additional
logarithm, yielding `V T^(3p+1)`. The count condition
`H<=C_0 N^(20/7)` absorbs the count term because
`H N^(4/7)<=C N^(24/7)=C V^(6/7)`.

## Remaining analytic status

The construction and exponent arithmetic are conditionally accepted, not an
unconditional physical theorem. The proof explicitly imports the following:

* the box-collar tilted Haar estimate and its support normalization;
* the mixed-sign/first-column estimate giving the disjoint slab count;
* the observation lower bound and circle matching estimate for each slab;
* the reflected-cell pressure bounds and their count-conditioned versions;
* the overlap Wilson-square gap and sign-polynomial locality estimate.

These inputs are named repository results, so using them is legitimate as a
conditional derivation. The finite checker does not prove them. In particular,
the statement that the whole time double `XX` is admitted and that all
reflected cell plaquettes remain in support is inherited from the support
lemma; it is not independently rederived for every adaptive partition here.
Likewise, “enlarge the original event to a product ... after bounding coupled
weights” is valid only with the cited positive-factor/Haar bounds; it is not a
literal probabilistic independence statement before those bounds.

## Verdict

**Conditionally accepted.** No finite algebraic contradiction was found, and
the simultaneous disjoint count, eight/sixteen-copy factors, large-width slot
costs, parity, and `6/7` mask exponent are internally consistent. The result
remains conditional on the named overlap, Haar, observation, circle, slab,
and pressure lemmas and does not establish the probability of the spectral
restriction or a full physical source integral.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao,
20 December 2026 UTC.
