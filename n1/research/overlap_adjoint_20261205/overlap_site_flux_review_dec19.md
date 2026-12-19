# Review: `overlap_site_flux_dec19.md`

Reviewed source at immutable commit
`7c58072555bdd07e410de5f8ef650806ac1b78e2` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_site_flux_dec19.md`.
The note records input main `d2096f3822bf942bbb0654e51d04a78d1d9066fe`.

## Verdict

The fixed-site-double response identity and the raw/centered boundary
coefficient bounds are technically consistent on `(A,A)`, including
singular kernels. The sharpness example has the stated normalization.
The note correctly excludes mixed `(A,B)` doubles and interior sources;
therefore it is not a full terminal-normalization result.

## Boundary identity and signs

The spectral-flow cancellation gives

\[
\|PDv\|^2-\|P(1-D)v\|^2
=2\sum_{t\in\{0,M\},q=\pm1}\langle f_{q,t},B_t f_{q,t}\rangle\ge0.
\]

With `h=PDv+mP(1-D)v`, this implies
`||(1+m)Pv-h||<=||h||` after multiplying the difference by
`1-m^2`; the sign is correct. The thermal endpoint sign and the
skew-adjoint endpoint jump are used consistently. The recurrence uses
`B_t^*=B_t` and `C_t^*=-C_t` with the stated gamma4 parity.

For positive mass, the compression bounds

\[
\|(1+m)PD_m^{-1}P-P\|\le1,
\qquad \|P(D_m^{-1}-1)P\|\le1
\]

follow directly from the response inequality. At `m=0`, `P ker D=0`
and normality give a well-defined limiting boundary compression even on
singular doubles.

## Raw, centered, and sharp coefficients

For `2l` row-norm-one Majorana rows supported on the two slices, row
orthogonalization and the complementary Pfaffian bound give the raw
coefficient price `p_m(2/(1+m))^l`. Centered rows use `D_m^{-1}-1` and
cost at most `p_m`; dependent rows vanish by Pfaffian alternation. The
argument remains meaningful on kernels through complementary minors and
the boundary annihilation of the kernel.

For the flat antiperiodic example, `S^N=-1` and
`D^{-1}=sum_{j=0}^{N-1}S^j`; compressing to the two endpoint slices gives
`P(D^{-1}-1)P=PS^MP`, a unitary endpoint map. Thus the centered constant
in the boundary estimate is sharp.

## Scope limitation

The cancellation depends on the reflected `(A,A)` spatial operators and
matching time-frame data. It need not hold for `(A,B)` mixed halves or
flat holonomy that cancels the thermal seam. Interior sources can also
have large response. The result therefore supplies a fixed-double
boundary coefficient lemma only; the original mixed-half integration and
independent pairwise time choices remain necessary for terminal
normalization.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
