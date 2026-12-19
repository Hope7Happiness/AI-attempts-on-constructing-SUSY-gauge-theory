# Review: `overlap_site_sources_dec19.md`

Reviewed source at immutable commit
`fe45d10b3df048e71725862b19523d6cadddc93f` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_site_sources_dec19.md`.
The note uses auxiliary quotient pin
`8794d86b7f326e8b1c089eb0435a99e859050f2f` and input main
`d2096f3822bf942bbb0654e51d04a78d1d9066fe`.

## Verdict

The single-Majorana source identity, distinct/equal-time ordering,
contact signs, norm and saturation bounds, and finite-layer limiting
statements are technically consistent under the cited coherent-transfer
inputs. The gauge-dependent quotient is correctly left as a comparison
of two weighted integrals; bounded slice operators alone do not prove a
uniform physical source ratio.

## Covariance and ordering

At `m=0`, the centered covariance has the stated decomposition

\[
-(D_L^{-1}-1)C^{-1}
=-C^{-1}+2\,\mathrm{chir}\,wW_1^{-1}w^T\mathrm{chir}C^{-1},
\]

while the raw covariance replaces the first term by `-2C^{-1}`. The two
auxiliary factors `i sqrt(2)` give the required minus sign, and the
contact is diagonal in time. The tag calculation preserves the original
ordered-row permutation sign. Distinct slices acquire only the declared
time-sorting sign because the integrated outer products and slice
Berezin differentials are even; equal-time contacts are retained by the
same antisymmetrized product.

## Norm and saturated limits

The coherent row change is unitary, so the combined row norm is at most
one. The auxiliary annihilator completion makes the transformed `a`
canonical, and `X_i=x_i a+y_i(a^dagger)^T` has anticommutator bounded by
one. The antisymmetrized `k`-row insertion consequently has norm at most
`2^(k/2)`. Replacing `B` by `B+delta` and taking the finite-dimensional
polynomial limit gives the same representation at singular `B`; the
support spectral inverse prescription is measurable.

The centered pair-frame divisor has modulus one, and the cited
accretivity/pair-frame deformation fixes the nonnegative sign for the
specified orthonormal pair coefficients. This sign claim is not extended
to arbitrary unsorted or non-pair source lists.

## Gauge-dependent quotient

The finite-layer identity keeps `p(W_0)` inside the conditional
integral. The physical coefficient is obtained only after the even-layer
limit by the quotient of the numerator trace and empty-list trace. This
handles fieldwise physical kernels through polynomial minors and does
not divide by a vanishing physical Pfaffian pointwise. The denominator is
nonzero after integration because the original positive vacuum integral
survives the finite-layer limit.

The endpoint Hilbert--Schmidt estimate supplies a fixed-list bound, but
the note explicitly leaves comparison of the two weighted integrals in
the quotient open. Therefore it does not establish uniform boundedness
of the full physical source family or C14/C18 closure.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
