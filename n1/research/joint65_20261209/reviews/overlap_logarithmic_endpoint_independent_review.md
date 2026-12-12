# Independent review of the original-law logarithmic endpoint

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/score_audit`. Date: 9 December 2026, Asia/Shanghai.
Author reviewed: ChatGPT GPT-6 Astra Pro, `/root/overlap_proof`.
This is a separately attributed analytic and scope review; it is not a
different-model-family review and requests no nondefault grade.

## Reviewed bytes and decision

The input main is `ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
The reviewed files, intended for
`n1/research/joint65_20261209/overlap/`, have these Git blob hashes:

| File | Git blob |
|---|---|
| `logarithmic_endpoint_dec09.md` | `bb7bc37f672b95f4610589f09784bbac207d3393` |
| `check_logarithmic_endpoint_dec09.py` | `4ef81a00152a155858c183149c80c5bd4c36ce24` |
| `logarithmic_endpoint_sources.json` | `ffd4d6f635620b61e7334df2f3ef6e71f9996b04` |

**Decision: accept the displayed logarithmic endpoint and original-vacuum-unit
exceptional-count bound as new supporting results. No milestone closure or
additional partial credit is supported.** C14 and C18 are already partial.

## Analytic checks

1. **The measures and their zero sets are handled correctly.** Multiplication
   by the reciprocal density cancels it only on its positive support, giving
   the inequalities in (6), with the complete pure-gauge integral on the right.
   The terminal law retains vacuum-zero strata whenever their terminal density
   is nonzero. An index beyond its rank with zero singular value forces that
   density to vanish. Thus neither entropy bound silently replaces the terminal
   law by the vacuum law or removes saturated sectors.

2. **The pressure is used at the needed relative scale.** The total negative
   logarithm is bounded by twice the logarithm of the corresponding partition
   function ratio. Subtracting the capped expectation yields (11) exactly.
   Omitting the first terminal-rank capped logarithms costs at most
   `r log(1/eta)`, while the comparison
   `Z_T >= 2^(-r/2) Z_0` costs `r log 2` after multiplication by two.
   Their sum is the stated `r log(2/eta)`. The unnormalized free Pfaffian in
   the relative pressure is retained throughout.

3. **The logarithmic estimates close at the asserted endpoint.** The cap is
   Lipschitz with constant `1/eta`; sorted singular-value comparison and
   Cauchy--Schwarz give (10). The free thermal gap together with the original
   four-dimensional count yields the bound `C V t^4` at every positive `t`:
   below the gap the count is zero, and above it the previous
   `C V (t+1/N)^4` estimate has the required form. Layer integration gives
   the free cap cost `C V eta^4`. The choice `eta=beta^(-1/30)` makes both
   `eta^4` and `eta^(-1) beta^(-1/6)` exactly `beta^(-2/15)`.
   Both terms tend to zero. The extra terminal-rank term divided by `12V`
   also tends to zero. This supplies uniform integrability at the first
   logarithmic moment, beyond the earlier exponents strictly below one.

4. **The statement compares all ordered slots that its source bound allows.**
   For each slot the uncapped absolute difference is bounded by its capped
   absolute difference and the two nonnegative tails. This proves (3)--(4)
   without exchanging a limit with an uncontrolled logarithm. The free
   Riemann sum converges because the single quadratic zero is integrable in
   four dimensions and the same count controls its neighborhood uniformly.
   Removing the fixed number of free slots costs at most `C r log N/(12V)`.

5. **The absolute exceptional estimate has the original denominator.** On
   the fixed energy shell, the fieldwise translated-cell inequality gives
   the same squared spectral displacement bound as its averaged version.
   Applying the cap comparison pointwise gives (23). The rank-product bound
   contributes exactly `eta^(-r/2) (h/eta)^(k/2)`, producing (24) after
   integration and division by `Z_0`. The imported
   `running_terminal_rank.md` estimates the complementary energy shell in
   `Z_0` units, not only as a probability under the normalized terminal law.
   The ceiling in (25a) then makes (25) valid with its displayed exponential
   coefficient. The finite terminal-algebra domination factor is retained.

6. **The limitation is mathematically necessary for this argument.** An
   average logarithm and a subextensive exceptional count do not bound the
   reciprocal contribution of a fixed set of low singular values. The exact
   eight-coordinate control in (26)--(28) illustrates that nonimplication
   without claiming the fixture occurs in the original gauge measure. The
   actual transported low-quartet cofactors, charged saturation sectors, and
   a uniform upper bound for `Z_T/Z_0` remain open. No positive transfer,
   interacting continuum limit, or supersymmetry restoration follows here.

## Reproduction

I independently ran:

```sh
python3 -I -B /workspace/scratch/cc30ba88ed93/overlap-work/check_logarithmic_endpoint_dec09.py --source-root /workspace/scratch/cc30ba88ed93/overlap-work/input
```

The checker passed **10,738 exact finite assertions**, including all eleven
immutable input blobs, 1,344 rank-product cases, 126 retained-zero cases,
8,064 capped-source count cases, 1,053 saturated-zero cases, 126 entropy
cases, four exponent identities, and ten fixed-rank control assertions.
No input was skipped. These finite checks support the algebra and source
provenance; the analytic conclusions depend on the reviewed pressure,
spectral, energy-tail, and source-domination proofs described above.

## Milestone scope

| Gate | Existing status | Review consequence |
|---|---|---|
| Adjoint overlap C14 | partial | Stronger original-law logarithmic and low-count supplier; remains partial. |
| Adjoint overlap C18 | partial | Stronger quantitative supporting estimate; remains partial. |
| Other gates | unchanged | No new complete or partial claim supported by this note. |

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
