# Review: `overlap_cut_circle_dec19.md`

Reviewed source at full commit pin
`e1461a4cab078d1ad35e20a86fd45ed65aa87a11`, path
`n1/research/overlap_adjoint_20261205/overlap_cut_circle_dec19.md`.
The source uses slab note `ce44bcae3ac34756c31c2f4cf917063196fcf4fe`,
average note `38e720e02f6993c4cb499f5c23cc7b9daa000bc6`, and input main
`859831affc8a35d4a4a461713a7fb379eba04ca4`.

## Verdict

The cyclic trace identity, thermal seam parity, exterior contraction
bound, and unsquared gauge-measure bookkeeping are consistent. The
proof is conditional on the slab graph projection and collar estimates;
it establishes a finite-graph lower integral, not the final physical
source closure.

## Trace and signs

For `s=1`, expanding `|<g_A,g_B>|^2` gives the Hilbert--Schmidt square
`Tr(K K^dagger)`. The cyclic index `I_{s+1}=I_1` gives the general exact
identity

\[
\mathbb E|\det O|^2=\operatorname{Tr}[(K K^\dagger)^s].
\]

The exterior reordering exponent and bond-sign exponent sum to an even
integer because `D_*` is even:

\[
(s-1)k^2+2(s-1)k(D_*-k)+s(D_*-k)+k
\equiv (s-1)(k^2-k)=0\pmod 2.
\]

Thus the thermal seam contributes no residual parity insertion to (1).

For one contraction, the resulting alternating product has one slab
degree reduced by one. Left and right contractions are norm-one maps;
the right contraction's `(-1)^{|I|}` is diagonal and norm one. Splitting
the two possible first-index parity sectors before applying Schatten
Hölder gives

\[
\mathbb E|\langle\iota_xg_A,\iota_yg_B\rangle|^2
\le 2\operatorname{Tr}[(K K^\dagger)^s].
\]

There are at most `(2sD_*)^2` contraction pairs, so the excluded
singular-threshold contribution is a relative factor
`C(sD_*)^2N^{-20}`. With `sD_*<=C N^5`, this is below one half for
large `N`.

## Integral and measure

The diagonal qualified-subset vectors in §3 select a nonnegative sum of
expected squared wedge coefficients, giving `v_L^dagger K v_R>=1/2`.
Their norms are bounded by the stated exterior-subset entropy. Taking
the `2s`-th power yields the displayed lower trace bound.

The same boundary bin is imposed on each of the `2s` slabs. The crossing
links are removed by endpoint Haar translations with unit Jacobian, and
the crossing face factors occur once in the original gauge density.
Therefore the original measure is not squared or replaced by a reflected
measure. The thermal spin signs affect only the fermionic boundary
permutation, not the fundamental gauge-face weights.

The result remains conditional on the slab exceptional-rank construction,
the mixed Schur/locality estimate, and the positive collar. It does not
claim a massless mixed-field gap or complete C14/C18/D01/D02.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
