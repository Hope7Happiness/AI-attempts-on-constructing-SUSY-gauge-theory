# Independent review: `overlap_surface_pressure_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `6099ca4f26aa015439beda11cf9c56b57386a55a` at `n1/research/overlap_adjoint_20261205/overlap_surface_pressure_dec20.md`. No repository file was edited and no grade claim is made.

## Checker replay

The pinned checker passes:

```text
453539 exact checks
```

It covers two-period geometry, tree ranks, time sections, same-end matching, thermal signs, joining bonds/faces, shifted internal factors, common-integral bookkeeping, binomial expansion, maximization, balance, subleading and summability powers, retained support, mass expansion, and circle identities.

## Common restricted slab integral

The shifted normalization subtracts `6 beta` per site on every face, so the tree-ball lower and backward-Haar upper estimates use a common shifted pressure on rectangles with period `N` or `2N`. The counts of faces, non-tree links, and independent new spatial bonds are uniform in the number of seams. The auxiliary antiperiodic double in a spatial cut is correctly distinguished from the original physical spin sign.

The same restricted slab integral `J` is used for `q=2` and `q=4`. The upper estimate sums all `l` offsets, bounds crossing factors by one after the shift, and uses only intrinsic slab restrictions; it does not require one fixed offset. The lower estimate chooses one largest tangential-link bin, samples independent slabs from that bin, reverses even slabs, and closes the joins with identity balls. The bin cover contributes `C A log(2+beta)`, while the crossing Haar and shifted Wilson costs remain uniform because `delta=c/sqrt(1+beta)` and `beta delta^2<=c^2`. The reconstructed histories remain in the positive convolution support.

No spatial-seam reflection positivity is invoked. The two-period comparison is obtained from the common `J` integral and its upper/lower bounds, then iterated over the four periods; the resulting logarithmic error is `C[log(2+beta)+t]/N` and is summable under period doubling.

## Massless and massive pressure

The deleted-rank surface estimate is used with the shifted gauge measure and retains the Majorana power, including exact zero slots. The mass expansion includes all deletion subsets and uses `t>=4 log(12V)` to absorb the binomial factor. The quadratic completion gives the stated `T^3/t` term; pressure replacement at the least auxiliary side `n=O((2+beta+t)^2)` is uniform for `beta<=n`. Dyadic mass doubling yields the infinite-volume bound with a summable `2^{-j}(1+j)^3` series.

Choosing `t=sqrt(N) T^(3/2)` balances `T^2/N` and `T^3/t`, giving `N^(-1/2)T^(3/2)` uniformly for `0<=m<=1, beta<=N`. The one-seam original vacuum normalization is retained throughout. The final paragraph correctly limits the result: it gives per-site logarithmic pressure/source control, not a uniform unscaled normalized source coefficient.

## Scope and verdict

**Conditionally accepted.** No hidden seam factor, beta dependence, rare-set normalization, massless-pressure, logarithmic, crossing, or summability error was found. The pinned checker passes `453,539` exact checks. The proof remains conditional on the cited trace, surface-rank, cut-vacuum, observation, and massive-pressure analytic inputs and does not close the full physical source normalization.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
