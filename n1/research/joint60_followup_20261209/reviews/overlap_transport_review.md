# Independent review of the uncapped overlap logarithmic transport bound

Reviewer: OpenAI assistant `/root/score_audit`, a separate AI agent from
the author `/root/overlap_construction`. This is an internal independent
analytic review, not an external human referee report or a different-model
scoring review. Date: 2026-12-09.

## Reviewed state

The input repository commit is
`fc5e916a1e54ce8b706c9bd33968612c6573233f`, with tree
`e4852d420cb2baca041978d3710957623b5ae9a2`. The reviewed files have these
SHA-256 hashes:

| File in `../overlap/` | SHA-256 |
| --- | --- |
| `uncapped_logarithmic_transport.md` | `ba6b81bda15b0b67f22e2086bb7e424d132c24ca739f048c5b73b713cc34ccf6` |
| `check_uncapped_logarithmic_transport.py` | `358bc047193c43561773a097e552f83496b734300ed6549778ca5a4bf0ad41f8` |
| `uncapped_logarithmic_transport_sources.json` | `7e73222fed7c1e2e0ef4d9cc7badb69dc883b9a71508423deaafec43753b050e` |
| `uncapped_logarithmic_transport_checks.json` | `9038184954502865c281336c8718c8cbf0db6dacc29b92309c122400deccf870` |

## Analytic checks

The review keeps the proof's original full twelve-component lattice
operator, all singular values, original gauge measure, and complete
terminal source. In particular, the terminal envelope divided by the
vacuum partition function is not assumed to be a probability density.

1. The free thermal symbol estimates imply the counting bound
   `12 V min(1,256 t^4)`. Splitting the inverse-square layer integral at
   `t=1/4` gives exactly `12 V + 192 V + 180 V = 384 V`.
   Cauchy--Schwarz therefore gives the displayed positive logarithmic
   transport constant without a lower cutoff on the interacting spectrum.
2. The entropy comparison uses the actual support of each positive
   density. The terminal argument removes only the first `r` slots in its
   existing envelope; vacuum-null fields with at most `r` zero singular
   values remain. Fields with more than `r` zeros have zero envelope.
   The sign of both entropy inequalities and their original normalization
   were checked directly.
3. Combining the imported mean-square spectral bound with the inverse
   square estimate gives the leading power `beta^(-1/6)`. The identity
   `1/6 - 2/15 = 1/30` verifies the claimed improvement in that leading
   mean-logarithm term. The displayed finite-size terminal correction
   grows to `r log(4N)/(12V)`; the proof now states that the minimum of the
   old and new estimates can be used, and does not claim pointwise finite
   volume domination of the old bound.
4. The physical-window count follows from the deterministic threshold
   argument and `eta=beta^(-7/24)`. The exponent is exactly `-7/6` after
   division by `log N = K_0 beta/4`. The result still permits an extensive
   number of low modes and does not control a fixed quartet residue.
5. The ordered free lower bound produces the factorial factor
   `[(3072 V h^4)^k r!/(r+k)!]^(1/8)`. The omitted free prefix costs
   `(2N)^(r/2)`, and the remaining positive log ratios give exactly
   `sqrt(96 V sum_i |sigma_i(U)-sigma_i(1)|^2)`. No inverse interacting
   vacuum weight was introduced.
6. The shell estimate, the factorial condition, and the full exceptional
   integral use the same constant in the stated order. For the proposed
   trial integer, `log[k/(3072 e M^4)] >= 2 log N` eventually. Together
   with `log k! >= k log k-k` this verifies the explicit coefficient
   `4{C(2+30/e)+2}` in the threshold. The upper trial integer is eventually
   inside the allowed range `1 <= k <= 12V-r`.
7. The old and new exponential bounds were compared with their signs
   retained: for `beta>1`, `exp(-V beta^(-1/6))` is larger than
   `exp(-V beta^(-2/15))`. The revision correctly describes a smaller
   count threshold at a weaker displayed exponential upper bound. It
   also calls the terminal quantity an exceptional source integral,
   rather than a probability.

The proof depends on the cited previously established pressure,
mean-square spectral, terminal envelope, and original-vacuum energy
estimates. The source manifest identifies these dependencies at immutable
Git blobs. This review checked those hypotheses and their application;
it does not replace the cited results by a finite checker.

## Reproduction

I independently executed, from the repository root:

```sh
python3 -I -B n1/research/joint60_followup_20261209/overlap/check_uncapped_logarithmic_transport.py --external-source-root /workspace/scratch/1fb31b502fa0/overlap-donor-source
```

The command passed **6,615 exact assertions** and verified all **nine**
source Git blobs and SHA-256 values. I also read the checker. Its rational
logarithm enclosures have an explicit remainder, its finite thermal grids
retain all momentum, spin, and color multiplicities, and its 192-slot
fixtures are explicitly algebraic controls rather than claimed physical
gauge configurations. The fixtures include vacuum-zero and saturated
terminal strata. No numerical Haar integration, continuum simulation, or
Lean build is inferred from this replay.

## Disposition

Accepted for the stated bounded research claims after the finite-size,
exponential-order, and source-integral wording corrections above.
The result improves already partial C14/C18 evidence. It does not prove
a uniform bound on `Z_T/Z_0`, fixed low-quartet integrability, the
physically calibrated interacting trajectory, positive reconstruction,
or current closure. It requests **no scoring change** and supplies no
second partial award for an already partial gate.
