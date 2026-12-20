# Independent technical review: `overlap_collar_moment_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by
OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently
reviewed immutable commit `8e01af9cd12c15c4e4c5f719bb4efb6dc5f2f1e5`,
path `n1/research/overlap_adjoint_20261205/overlap_collar_moment_dec20.md`.
No repository file was edited.

## Checker replay

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_collar_moment_dec20.py
```

Result:

```text
PASS 86403 exact checks
```

The checker reports the following finite checks as passing: quadratic
identities, pressure exponents, finite-size powers, rank window, adaptive
partition volume/count/additivity, seam and even-divisibility conditions,
crossing counts, mass passage through kernels, complementary-minor positivity,
gauge shifts, circle range, subset counting, sorted-rank inequalities, dyadic
rank bins, and volume bounds. It does not evaluate the Haar integral, overlap
convolution, local-log additivity, slab comparison, or thermodynamic-pressure
claims.

## Algebraic assessment

The numerical powers are internally consistent. In particular,

```text
a=(sqrt(5)-1)/2,  a(1-a)=sqrt(5)-2,
t=D_*^(1-a),       t^(-a)=D_*^(-(sqrt(5)-2)),
gamma=p(6-sqrt(5))/4<1
```

give the displayed pressure and sorted-tail exponents. The adaptive partition
identities in (8), the crossing count, and the dyadic summation are correctly
organized. The deletion inequality is also valid at a kernel at the scalar
singular-value level: if the removed slots are bounded below by
`m' >= exp(-t)`, their omitted square-root factors cost at most
`exp(rt/2)`. The finite checker gives no algebraic contradiction.

## Major scope issue: not unconditional

The result is conditional, not unconditional in the physical overlap law. The
derivation invokes, without reproving them in this note, the original
convolution support bound, the thermal one-link Haar estimate, the cut-vacuum
lower bound, the massive local-log construction and extension comparison, the
mixed-sign slab comparison, the observation estimate, and the circle/rank
recursion. The earlier reviews of the cited cut-vacuum and pressure notes also
leave these as imported analytic hypotheses. Passing 86,403 exact finite tests
cannot establish any of these interacting estimates.

The claimed extension from `0 <= beta <= B log n` to the auxiliary range
`0 <= beta <= n` is only a bookkeeping argument. It says that the altered
circle and observation costs can be absorbed into the previous recursion, but
does not reproduce the underlying Haar, observation, and slab inequalities at
that range. In particular, the assertion that the spatial exceptional set
costs at most `exp(C n^4(1+log(1+beta)))` and is still excluded by a prescribed
`exp(-n^4 T_n)` Markov bound requires the cited observation estimate with the
same normalization; this is not checked by the script.

## Deleted-product domain and normalization

The note defines `s_f^{-1}` only on the positive support interior, but (2) is
integrated with `p_m^[r] d mu_beta` over the complete unmodified gauge measure.
For `r>0`, `p_m^[r]` can be nonzero when `p_m=0` because zero singular slots
have been deleted. Thus the measure used in (2) can charge precisely the
kernel/boundary configurations on which the stated `s_f^{-1}` is not defined
(and it can also charge configurations outside an original weight support if
the support restriction is retained). A convention such as an extended-value
integrand, or a proof that the deleted-product measure remains on the same
positive support, is required. The phrase “including a saturated kernel” does
not by itself resolve this measure-domain problem.

Relatedly, (11) is said to follow from a full-torus estimate using
`p_m^[r] <= 1` and `Z_m >= Z_0`. Those two pointwise/partition-function
inequalities alone do not transfer an exponentially tilted integral from the
massless weight to the deleted-product weight; the required estimate must be
stated with exactly `p_m^[r] d mu_beta` normalization. This is especially
important at `m=0` and on configurations with deleted zero modes.

## Independent-cell and local-log gap

The factorization in (9) is valid only after establishing that the massive
local logs `F_{m'}` depend on each cell’s internal variables separately once
the crossing links are fixed, and that the stated `O(L^3(1+t)^2)` extension
comparison holds uniformly for the actual thermal torus and all selected
cells. The note calls the sum of compressed logs “exactly `log p_{m'}` by
trace additivity,” but determinant logarithms of a global overlap operator do
not become additive under a spatial partition without the specific Schur/
compression identity supplied by the cited massive-pressure construction.
That identity and its boundary error are imported rather than verified here.

The use of (7) also depends on the tilted local-gauge bound for an arbitrary
selected set of internal faces while retaining the same `F_{m'}` and missing
face factor. The finite script checks the count `b_L`; it does not check this
analytic factorization or the absence of double charging of crossing factors.

## Sorted tails and moment conclusion

Conditional on (9), the union bound over fixed face subsets, the sorted-list
inequality, and the dyadic sum do yield a first inverse-margin moment for
`1 < p < 4/(6-sqrt(5))`. The `z/i` contribution is summable exactly because
`p>1`, and the threshold split using (11) gives the stated logarithmic control.
This is a first moment of the collar margins only. It does not yield an
unrestricted full source-to-vacuum ratio, an eighth terminal moment, or a
spectral gap. The note correctly states those limitations in its final
paragraph, but its opening “unrestricted law” and “unconditional” framing must
be weakened to “conditional on the cited analytic inputs.”

## Verdict

**Conditionally accepted for the finite exponent/partition calculation and
the claimed first-moment implication, subject to the deleted-product domain
and normalization repairs above. Not accepted as an unconditional theorem of
the physical overlap law.**

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao,
20 December 2026 UTC.
