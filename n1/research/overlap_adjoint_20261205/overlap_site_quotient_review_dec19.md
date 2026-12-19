# Review: `overlap_site_quotient_dec19.md`

Reviewed source at immutable commit
`8794d86b7f326e8b1c089eb0435a99e859050f2f` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_site_quotient_dec19.md`.
The note records input main `d2096f3822bf942bbb0654e51d04a78d1d9066fe`
and uses the site-flux conventions reviewed at `7c58072555bdd07e410de5f8ef650806ac1b78e2`.

## Verdict

The finite auxiliary representation is technically consistent. Pole
residues, charge/skew signs, temporal spin basis, coherent transfer, and
the two conditional Gram kernels have the stated normalization. The note
correctly warns that the quotient of two positive Gram kernels is not
itself positive semidefinite.

## Poles and signs

For `theta_k=(k+1/2)pi/L`, the zeros of the denominator occur at
`z=i t_k`, `t_k=8 tan(theta_k)`. Direct differentiation gives residue

\[
\operatorname*{Res}_{z=i t_k}S_L(z)=\frac{8}{L\cos^2\theta_k}
=\frac{w_k^2}{1},
\]

matching `w_k^2=8 sec^2(theta_k)/L`; conjugate layer poles pair under
`k -> -1-k`. Since `D_W=chir H`,
`W_0=chir(H-i t)` and
`wW_0^{-1}w^T=S_L(H)chir` have the stated order. The extended charge
matrix makes both `CW_0` and `CW_r` skew, with no extra spin-parity sign.
The positive orientation at identity and conjugate pole pairing fix the
unsquared Pfaffian ratio continuously.

## Transfer and kernels

The real temporal spin frame gives `gamma_4=diag(1,-1)`, the stated
off-diagonal chirality/charge blocks, and `A^T=-A`. The positive
Majorana exponent produces the displayed local quadratic terms and a
single forward hopping coefficient; the antiperiodic closing hop is the
only minus sign. For `B>=0`, `det(B) Gamma(B^{-1})` has a positive
semidefinite polynomial continuation by replacing `B` with `B+delta`
and taking `delta` down to zero.

Thus `p(W_r)=Tr prod[F_r(j)Gamma(U_j)]` is valid at finite layers,
including zero spatial eigenvalues. Reflection reverses the second
history and gives separate positive Gram kernels for numerator and
denominator. Their entrywise quotient is not positive in general; the
explicit two-vector counterexample correctly demonstrates this.

The even-layer rational sign converges uniformly on the Wilson bands,
while finite Pfaffian minors are polynomials and the gauge support is
compact. Passing only the scalar quotient to the limit is therefore
legitimate. No separate infinite Gram-matrix limit is asserted.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
