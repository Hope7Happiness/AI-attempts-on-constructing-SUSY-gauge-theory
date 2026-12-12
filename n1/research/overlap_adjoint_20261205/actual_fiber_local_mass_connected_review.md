# Independent review of the actual-fiber local-mass and connected-source bounds

Date: 12 December 2026, Asia/Shanghai. Human operator: Li Botao.
Reviewer: ChatGPT GPT-6 Astra Pro, task `/root/gate_audit`.
Author: ChatGPT GPT-6 Astra Pro, task `/root/overlap_progress`.
The unconditional source-radius corollary was contributed by `/root`.
This reviewer did not author the proof or that corollary. This is a distinct
same-model-family internal AI review, not external refereeing or formal
proof-assistant verification.

**Decision: accept the bounded analytic statements at their stated source
norm, mass, and first-block scopes. No scientific status or grade change.**

## Frozen material and original inputs

Input main is `b269cb361075db617fe1ebf15dbb9d66de2fc45b`.

| Reviewed file | Git blob |
|---|---|
| `actual_fiber_local_mass_connected.md` | `fb7aeef45799d595a78328b8509e4ab07c053ec7` |
| `check_actual_fiber_local_mass_connected.py` | `60d4d32cc870ce27f2f6759f3e7c6b67564da2f5` |

I read the complete proof and checker. I checked the physical mass law
against `local_mass_spurion_full_sources.md`, blob
`f147a4b3a61fe622be2d04e432dcf75577bb3149`, and the original first-lift
orientation and normalization against `donor334-first-lift-review.md`,
blob `d0bd21d8692ef4d1de681883eb755b874efed6f1`.
The full joint matrix and its 159 bound are in
`all_source_first_lift_envelope.md`, blob
`00c51c9ee871d9667cdcf42cfedfa35d1a6a4d99`.

## Analytic verification

### Physical local mass and finite-support estimate

The proof uses the original local congruence

\[
D_{m+z}=m+z+(1-m-z)^{1/2}D(1-m-z)^{1/2},
\]

not an additive replacement for the physical local-mass operator. The
square roots preserve the full charge transpose relation. The original
auxiliary-field elimination has exactly cancelling scalar Pfaffian and
Berezin Jacobian factors. Its source-row rescaling and pair contact are
retained separately; the raw-source constants are not assigned to those
changed rows without paying their complete analytic norm.

For `0 <= m <= 1/2`, `r <= 1/8`, the two changed square-root factors have
operator norm at most `2r` and trace norm at most `24|S|r`. Expanding the
two factors in order gives the actual full-matrix bounds `6r` and
`72|S|r`. The changed matrix is not assumed to have both endpoints in
the marked set. This is a finite-rank trace-norm argument and retains
its nonlocal endpoints.

### Complex Pfaffian ratios and actual gauge integration

At `r = 1/(2^20 |S|)`, the Neumann parameter is at most `1/1024`,
the inverse norm is below 157, and the trace-log bound is below
`5632/2^20 < 1/128`. The Pfaffian branch is fixed by its original
positive value at zero and by the connected zero-free polydisc.
The argument uses the analytic trace logarithm of the full matrix;
it does not choose unrelated pointwise determinant square roots.

Averaging the resulting ratio with the *same* positive first-fiber
integrand gives the actual integrated body bounds `1/127` and `1/126`.
The scalar `3^(-6V_c)` remains in the density and cancels only in the
displayed ratio. Zero-weight fibers are excluded explicitly. There is
no claim of an absolute volume-independent body lower bound.

The inverse difference is `146952r`. The exact two-by-two block
majorant has eigenvalues zero and four, giving `587808r` for the full
joint source matrix. Therefore its norm remains below 160. Combining
the numerator ratio `128/127` with the body lower ratio `126/127`
gives precisely `64/63` for the normalized coefficients.

### All-degree connected norm and mass derivatives

The weighted exterior coefficient norm is submultiplicative. The sum
over every even subset is bounded by a hyperbolic cosine of the total
weighted row sum. Under the stated budget this gives `64/441` for the
nonconstant part, hence `64/377` for its logarithm and `441/377` for
its inverse. This is the logarithm after actual gauge integration,
not an average of fixed-gauge logarithms. The nilpotent finite algebra
contains every induced even degree.

The final proof explicitly requires mass-dependent rows to be
holomorphic in the marks. Their uniform analytic suprema enter the
budget. Cauchy's multivariable formula then gives the stated
`alpha! (2^20 |S|)^|alpha|` derivative price. Bounded measurable gauge
dependence does not obstruct the integral argument. An arbitrary
nonholomorphic dependence on the mass marks would not qualify.

### Complete generated interaction and the root-contributed corollary

Subtracting the exact mean quadratic is essential. Even exterior
elements commute, and the centered quadratic has zero mean
coefficientwise. Therefore the exponential remainder begins at its
second power, and its norm is bounded by

\[
\frac12\mathbb E[\epsilon^2 e^\epsilon].
\]

If `epsilon <= delta <= 1/2`, the exponential remainder costs at
most `3 delta^2/5`, giving the complete logarithmic remainder bound
`12 delta^2/17`.

I independently checked the unconditional real-fiber specialization.
Writing out the quadratic coefficient sum gives

\[
\|A_U\|_h\le159\sum_{i<j}h_if_i h_jf_j
\le\frac{159}{2}\left(\sum_i h_if_i\right)^2.
\]

The centered norm is at most twice this. The stated source budget
thus gives `epsilon <= 159/640 < 1/4`, and the entire nonquadratic
logarithm obeys

\[
\frac{12\cdot159^2}{17}\left(\sum_i h_if_i\right)^4
\le\frac3{68}.
\]

This is an unconditional result on the actual fiber in the explicitly
small *total source radius*. It does not assert weak gauge fluctuations,
small coupling-dependent activities, or spatially summable cumulants.

### Original physical denominator at positive mass

For `m > 0`, the original full precision has inverse norm at most
`1/m` and positive pointwise Pfaffian. The same argument at radius
`m/(2^10 |S|)` gives the original physical partition ratio bound
`1/15`, scalar logarithm bound `1/14`, normalized source factor `8/7`,
and connected norm `8/41`. It uses the complete original gauge law.
The actual real covariance norm `1/m` and its stated source budget give
centered quadratic norm at most `1/8`, hence full nonquadratic remainder
at most `3/272`.

The positive-mass radius and source budget explicitly degenerate at
zero mass. The first-fiber denominator is not substituted for the
original massless physical partition function.

## Replay actually performed

I independently ran:

```sh
python3 -I -B /workspace/scratch/807300edf870/overlap-work/check_actual_fiber_local_mass_connected.py --input-root /workspace/scratch/807300edf870/susy-lattice/n1/research/overlap_adjoint_20261205
```

It returned `PASS`: 12 complete finite Gaussian fixtures, 768 exterior
coefficients, 36 normalization/contact negative controls, 64 common-history
mixture coefficients through degree 12, and 18 local mass-ratio checks.
The script verifies all four pinned input blobs, including its imported checker. I separately recomputed
the rational margins and both new nonquadratic constants. Reviewer replay
is not additional primary scientific evidence and is not a physical Haar
integration or a proof of the analytic uniformity.

## Acceptance boundary

The actual integrated local-mass radius, normalized all-degree connected
source bound, and evaluated source-radius remainder are legitimate bounded
suppliers. They strengthen the finite first-block output control.
They do not establish the donor's connected-support activity norm at fixed
radius per site, massless physical source normalization, spatial cumulant
summability, an actual next-input theorem, or arbitrary-depth induction
on a physically calibrated interacting trajectory. All physical row
factors and the growing marked support cost remain explicit. B08.5 and
C14–C18 remain partial under the existing acceptance statements.
