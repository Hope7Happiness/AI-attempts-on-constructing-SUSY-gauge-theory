# Independent review of overlap same-degree domination

## Verdict

Conditional acceptance. The antiunitary charge-pair construction, Loewner comparison, simultaneous prefix basis, singular-field phase limit, measurable selection, nested-width triangular transformation, and calibrated normalized bounds are logically consistent under the cited suppliers. No P0 or P1 contradiction was found.

The theorem is a finite-volume, supplier-conditional source comparison. It does not prove a uniform bound on the positive-mass inputs, a lower bound on the calibration mass, or a continuum physical conclusion.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | f7ca2cc1778ed4213008900ed7483b149d557428 |
| Reviewed parent | 6b3aa264212f5a2131875eb85a876710edb2f711 |
| Reviewed tree | 0c29633b7dc6688718fb0f6abe9189e31f749b82 |
| Input-main identifier | 9f54d94d48165dce1e401854e8ceed08beee650b |
| Input tree | 60c30c7f0dddc789e87081ede3ea2ce5d945e952 |
| Proof blob | f0aaebc8d0ad3cba6c7c24bcd5c4bf248d6a7f8c |
| Checker blob | f35df81cd7295909ee61bed28f846e80b180e43f |

Reviewed by OpenAI Codex GPT-6, operator /root/scope, under Li Botao.

## Supplier pins

| Supplier | Blob |
|---|---|
| overlap all-width pair bounds | ed8b2fed9f908ecaa777d16fec991c3a02b2cdbd |
| overlap normalized nodes | 53c8a0de9897c0a3ce94cb7cc1e1df65f3c3a657 |
| charge convention | 1fd51842e3580d4434ec28a75565c891257b1d13 |
| overlap zero-centered disk | b46233a76f1928e085a4d9e824a73237405caea2 |
| nested exact blocking | f1c9be16f985bef85869c7c86f04981537aa3ca4 |
| overlap exterior marks | 224600591d631afdbf8ff4699f3f48db438a3905 |
| overlap calibrated sea | 59bf085ff794429fb746a0aa82717348afa39556 |

All cited objects resolve in the reviewed checkout.

## Checker replay

The pinned checker produced:

    Overlap same degree: 8643 exact assertions

The replay covers projection determinants, positive real masses with imaginary spectral poles, charge-pair ordering, singular limits, nested-noise subtraction, and the rank-independent comparison. It does not test arbitrary complex masses and does not certify the analytic suppliers or the physical gauge measure.

## Charge-invariant rows and Loewner comparison

For a row isometry \(E\) whose output range, meaning the range of \(E^\dagger\), is invariant under the antiunitary \(v\mapsto C^{-1}\overline v\), the compressed charge matrix \(EC^{-1}E^T\) is unitary and skew. This permits the charge factor to be moved inside the row-space determinant without changing its modulus.

With

$$
K_0=D^{-1}-1,\qquad K_m=(1-D)D_m^{-1},
$$

the squared ordered coefficient has the exact determinant form

$$
s_d^{-2h}|F_m(U;E)|^2
=|\det D_m|\,
|\det[1+(1-m)x_dEQ_dK_mQ_d^TE^\dagger]|
=|\det[D+(1-D)Y_m]|
$$

with

$$
Y_m=m1+(1-m)x_dP,\qquad
P=Q_d^TE^\dagger EQ_d.
$$

For \(0\le m\le m'\le1\),

$$
0\le Y_m\le Y_{m'}\le1.
$$

For \(m'>0\), taking \(A=Y_m^{1/2}Y_{m'}^{-1/2}\), the contraction identity

$$
Y_m^{1/2}K_0Y_m^{1/2}
=A\bigl(Y_{m'}^{1/2}K_0Y_{m'}^{1/2}\bigr)A^\dagger
$$

and singular-value min–max monotonicity show that every anti-Hermitian pair amplitude at \(m\) is no larger than its amplitude at \(m'\). Since

$$
|\det(1+B)|
=\prod_{\rm singular\ slots}(1+l_i^2)^{1/2}
$$

for anti-Hermitian \(B\), this proves the middle comparison for every charge-invariant row space. The endpoint \(m=m'=0\) is the same point and is trivial; the inverse square root is not invoked there.

## Simultaneous basis and singular fields

At \(m=0\), \(B=Q_dK_0Q_d^T\) is anti-Hermitian and charge-transpose compatible. Its eigenspaces have orthonormal antiunitary pairs. Ordering complete pairs by \(|1+\mathrm i x_d\eta_i|\) makes every prefix charge-invariant and simultaneously maximizes all even degrees:

$$
|F_0(U;E_h)|
=|p_0|s_d^h\prod_{i=1}^h|1+\mathrm i x_d\eta_i|.
$$

The usual compressed Pfaffian singular-value bound shows no other \(2h\) rows can exceed this prefix. Thus one basis works for every \(h\) and every real mass interval.

For singular \(D\), the phase deformation

$$
D_\theta=\frac{1+e^{\mathrm i\theta}(2D-1)}2
$$

preserves the overlap-circle and charge-transpose identities and is invertible away from finitely many phases. Compactness gives a convergent subsequence of complete pair bases. Polynomial continuity of undivided words extends all inequalities to \(D\) singular, \(p_0=0\), and saturated degrees. The stated closed-graph/compact-fiber construction supplies a measurable basis selection; the compact gauge support and finite-dimensional row unitary group are the needed hypotheses.

## Nested widths and triangular noise removal

For observed widths \(d_1<d_2<\cdots\), the later, coarser averages factor through the first, finest selected width. Subtracting the conditional mean of each later field given its predecessor gives a triangular map \(S=1-T\), with

$$
\|T\|\le\frac1{\sqrt3},\qquad
\|S\|\le1+\frac1{\sqrt3},\qquad
\|S^{-1}\|\le\frac1{1-1/\sqrt3}.
$$

The transformed covariance is block diagonal. A later block has noise amplitude

$$
\sum_{k=1}^{\ell}3^{-k}
=\frac{1-3^{-\ell}}2
\qquad(d_{i+1}/d_i=3^\ell),
$$

and all mixed contacts are removed by the triangular subtraction. The maximal transformed Pfaffian is controlled degree-by-degree by the first block and the independent noise amplitudes. Returning to the original coordinates costs at most

$$
(\|S\|\|S^{-1}\|)^{2h}
=(2+\sqrt3)^{2h}.
$$

This proves

$$
L_h(0;U)
\le(2+\sqrt3)^{2h}L_h(m;U)
\qquad(0\le m\le1)
$$

for any selected width set; the one-width factor is one.

## Calibrated normalized bounds

With \(M_h(m)=\int L_h(m;U)\,d\mu_\beta/Z_m\), coefficient positivity and \(Z_m\le2Z_0\) give

$$
M_h(0)\le2M_h(m)
$$

for one width, and

$$
M_h(0)\le2(2+\sqrt3)^{2h}M_h(m)
$$

for any selected widths. The denominators are the same unrestricted gauge partition functions in the comparison; no event-dependent renormalization is introduced.

## Scope and limitations

The proof preserves source degree and does not add a rank factor to the one-width monotonicity. The multi-width comparison has the explicit triangular factor \((2+\sqrt3)^{2h}\). The checker’s rational tests and synthetic nested-noise model do not establish the analytic overlap suppliers, the measurable selection for the full physical gauge law beyond the stated compactness argument, or a uniform positive-mass source bound. A positive physical input at the calibrated mass remains a sufficient but unproved estimate.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao. Review date: 13 December 2026, Los Angeles.
