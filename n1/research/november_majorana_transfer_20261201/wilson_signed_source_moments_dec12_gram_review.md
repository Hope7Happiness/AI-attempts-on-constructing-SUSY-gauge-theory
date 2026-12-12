# Separate cross-review of the full Pfaffian Gram estimate

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro `/root`.
12 December 2026, Asia/Shanghai. Issue #270. Research scope only.

Reviewed proof Git blob: `8d9548fa23f6de8ca8d357df3369b245bf0e764b`.
This review addresses equations (7a), (7b), (12a), and (13), suggested
by `/root/gate_audit`. The latter's separate review covers the remaining
derivation and independently executed 3195 new and 796 inherited exact
assertions. Root suggested the earlier Sobolev-duality direction and is
not represented as independent of that suggestion. Root did not supply
the Gram strengthening reviewed here.

## Verification

The original positive form `W/4+qI/2` is real symmetric and spin
independent for the adjoint links and the original real thermal seam.
It therefore commutes with the original unitary charge form `C`.
The scalar Sobolev inequality gives

\[
\begin{aligned}
\|\phi\|_4^2
&\le C\bigl(2\langle\phi,W\phi\rangle+N^{-2}\|\phi\|_2^2\bigr)\\
&\le C(8+2/(qN^2))\langle\phi,(W/4+qI/2)\phi\rangle\\
&\le C_B\langle\phi,(W/4+qI/2)\phi\rangle.
\end{aligned}
\]

The variational identity for the inverse positive form, followed by
Holder's inequality, then proves (7b) for every complete source row.
No point support or component restriction is used.

The inverse of `(W/4+qI/2)^(1/2) D_*^(-1)
(W/4+qI/2)^(1/2)` has Hermitian part at least the identity, since
`Re D_* >= W/4+qI/2`. Its least singular value is at least one:
the absolute inner product with any unit vector bounds its image norm
from below. Hence the displayed inverse has operator norm at most one.
The commuting charge form preserves that norm. Its charged version
is skew, because the original complete covariance is skew and the
positive square roots are real symmetric. This proves (12a).

Factor the full `2k` by `2k` covariance through the complete rows
`H(W/4+qI/2)^(-1/2)` on both sides. The exterior determinant bound
for a contraction gives

\[
\begin{aligned}
\left|\det\bigl(HD_*^{-1}C^{-1}H^T\bigr)\right|
&\le \det\bigl(H(W/4+qI/2)^{-1}H^\dagger\bigr)\\
&\le\prod_{i=1}^{2k}\|H_i(W/4+qI/2)^{-1/2}\|_2^2\\
&\le C_B^{2k}\prod_{i=1}^{2k}\|H_i\|_{4/3}^2.
\end{aligned}
\]

The transpose on the right of the covariance causes no extra norm:
a complex matrix and its transpose have the same singular values.
Taking the square root of the squared Pfaffian identity gives exactly
`C_B^k product_i ||H_i||_(4/3)`, including dependent or coincident rows.
The equality of target and comparison matrices is required only on
the good event; the separately proved cofactor estimate is retained on
its full complement. The original physical denominator is restored in
equation (16), not replaced by the comparison denominator.

**Verdict:** accept the contributed Gram strengthening at its stated
scope. Every source row and the full covariance are retained. The
result supplies no interacting critical-mass location, no missing
physical normalization, and no milestone or score change. This is an
internal analytic AI cross-review, not external refereeing or a formal
verification certificate.

Signed: ChatGPT GPT-6 Astra Pro `/root`.
