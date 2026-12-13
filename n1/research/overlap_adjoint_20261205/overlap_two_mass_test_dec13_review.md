# Independent review of overlap two-mass test

## Verdict

Conditional acceptance. The positive-root argument, phase-variation estimate, singular-field continuation, two positive normalized observables, and normalization constants are consistent under the cited suppliers. No P0 or P1 contradiction was found.

The result is a conditional finite-volume criterion. It does not assert bounded source inputs, convergence on the physical trajectory, or a cutoff-independent positive mass. The checker tests positive real masses with imaginary spectral poles; it does not test arbitrary complex masses.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | aa8ecbcfe2d411e3383e034e8ed9dc3bbb3afa93 |
| Reviewed parent | 106a8d8b1c685587d7d7125dd0108a98bf5f5628 |
| Reviewed tree | d3d9d006bc376c1b547e859dca28857705ac3a34 |
| Input-main identifier | 9f54d94d48165dce1e401854e8ceed08beee650b |
| Input tree | 60c30c7f0dddc789e87081ede3ea2ce5d945e952 |
| Proof blob | c7d655d860def4da8ad8e9efa8a0ab071fd29134 |
| Checker blob | f42f1088900666d7529de77ffc4fe7d9de91ed79 |

Reviewed by OpenAI Codex GPT-6, operator /root/scope, under Li Botao.

## Supplier pins

| Supplier | Blob |
|---|---|
| overlap same-degree disk | f2af630b58e2d99c86614216eb8dd23cd2be66ab |
| overlap same-degree domination | f0aaebc8d0ad3cba6c7c24bcd5c4bf248d6a7f8c |
| charge convention | 1fd51842e3580d4434ec28a75565c891257b1d13 |
| overlap quartet product | a810a09999f758d7e4cd4db668409fff03e6bf27 |

All cited objects resolve in the reviewed checkout.

## Checker replay

The pinned checker produced:

    Overlap two-mass test: 4326 exact assertions

The replay covers the positive polynomial, phase-rank estimate, saturation, two-point modulus inequalities, and normalization constants. It uses rational positive masses and rational imaginary spectral poles; it does not certify arbitrary complex-mass behavior or the analytic suppliers.

## Positive polynomial and roots

For a charge-invariant row projection \(P\),

$$
Y_z=x_dP+z(1-x_dP),\qquad
A_z=D+(1-D)Y_z.
$$

The determinant identity gives

$$
F_z(U;E)^2
=s_d^{2h}\det(EC^{-1}E^T)\det A_z.
$$

If \(\operatorname{Re}z>0\), both eigenvalues \(z\) and \(x_d+(1-x_d)z\) of \(Y_z\) lie in the right half-plane. Writing \(W=2D-1\), the overlap-circle identity gives

$$
2A_z=
\left[1+W(1-Y_z)(1+Y_z)^{-1}\right](1+Y_z),
$$

where \((1-Y_z)(1+Y_z)^{-1}\) is a strict contraction. Hence \(A_z\), and therefore \(F_z\), is nonzero in the open right half-plane. Every root \(\rho\) of \(F_z\) has \(\operatorname{Re}\rho\le0\).

For real \(r\), each individual root \(\rho\) of \(F_z\), together with the conjugate-polynomial factor in \(q=F\overline F\), contributes

$$
r^2-2\operatorname{Re}\rho\,r+|\rho|^2,
$$

whose coefficients are nonnegative. Thus \(q(r)=|F_r|^2\) has nonnegative coefficients, \(q'\) is nondecreasing, and

$$
q(m)-q(0)\le2\left[q(m)-q(m/2)\right].
$$

This controls the modulus change without assuming an inverse at the massless vacuum.

## Phase estimate and singularities

For \(r>0\), put \(H=(1-x_dP)^{1/2}\), \(K=A_r^{-1}(1-D)\), and \(T=rHKH\). Differentiating the determinant gives

$$
2r\frac{\partial_rF_r}{F_r}=\operatorname{Tr}T,
\qquad
\operatorname{Re}\operatorname{Tr}T=r\frac{q'(r)}{q(r)}.
$$

The overlap identity implies

$$
\operatorname{Re}K=KY_rK^\dagger,\qquad
Y_r\ge rH^2,
$$

and consequently

$$
TT^\dagger\le\operatorname{Re}T.
$$

With \(K_{\rm f}=D_r^{-1}(1-D)\), chirality gives \(\Gamma K_{\rm f}^\dagger\Gamma=K_{\rm f}\). The resolvent difference has range in the sum of the ranges of \(P\) and \(K_{\rm f}P\), of dimension at most \(4h\). Therefore

$$
\operatorname{rank}(T-\Gamma T^\dagger\Gamma)\le8h.
$$

Summing singular values and using \(TT^\dagger\le\operatorname{Re}T\) yields

$$
\sqrt{q(r)}\,|\varphi'(r)|
\le\sqrt{2h}\sqrt{\frac{q'(r)}r}.
$$

The factors \(\sqrt{q'(r)}\) and \(r^{-1/2}\) are oppositely ordered, so their integral is bounded by the product of their means:

$$
\int_0^m\sqrt{q'(r)/r}\,dr
\le \frac1m\left(\int_0^m\sqrt{q'(r)}\,dr\right)
\left(\int_0^m r^{-1/2}\,dr\right)
=\frac2{\sqrt m}\int_0^m\sqrt{q'(r)}\,dr.
$$

Cauchy–Schwarz then gives

$$
\int_0^m\sqrt{\frac{q'(r)}r}\,dr
\le2\sqrt{q(m)-q(0)}.
$$

Adding radial variation proves

$$
\int_0^m|\partial_rF_r(U;E)|\,dr
\le(1+2\sqrt{2h})\sqrt{q(m)-q(0)}.
$$

The argument is first made away from the finite singular set of \(D_r\). The undivided words are polynomial in the mass, so continuity extends it through singular fields and through \(r=0\), without dividing by \(p_0\).

## Two positive normalized observables

For \(0<m\le1\), define

$$
v=1-\frac{Z_{m/2}}{Z_m},\qquad
B_h=\int\sup_E|f_m(U;E)|\,d\mu_\beta,
$$

and

$$
e_h=\int\sup_E
\left||f_m(U;E)|-|f_{m/2}(U;E)|\right|\,d\mu_\beta.
$$

The same rows are used at both masses. Charge-pair polarization costs \(2^h\), and

$$
\sqrt{q(m)-q(0)}
\le2\sqrt{|F_m|\left(|F_m|-|F_{m/2}|\right)}.
$$

For \(v\le1/4\), the following estimate applies. Since

$$
\frac{|F_m|-|F_{m/2}|}{Z_m}
\le
\left||f_m|-|f_{m/2}|\right|
\;+\;
\frac{v}{1-v}|f_m|,
$$

Cauchy–Schwarz and the phase estimate give the unnormalized interval difference bound. The even nonnegative-coefficient quartet polynomial gives

$$
Z_m-Z_0\le\frac43(Z_m-Z_{m/2}),
\qquad
Z_a\ge\frac23Z_m
\quad(0\le a\le m).
$$

Thus the denominator variation costs at most \(3v\), while polarization bounds all intermediate rows by \(2^h\) times the \(m\)-input. Combining both costs gives

$$
\int\sup_{0\le a,a'\le m}\sup_{\rm rows}|f_a-f_{a'}|\,d\mu_\beta
\le
3\cdot2^h
\left[
(1+2\sqrt{2h})
\sqrt{B_h\left(e_h+\frac43vB_h\right)}
+vB_h
\right].
$$

The two-mass absolute readings therefore control the complete real interval at fixed degree whenever \(v\to0\) and \(B_h\) remains bounded. The proof does not claim those hypotheses on the physical trajectory.

## Scope and limitations

The phase estimate controls complex word values only along the real positive-mass interval; it does not establish arbitrary complex-mass paths. The finite checker only samples rational positive masses and imaginary spectral poles. The proof also leaves boundedness or convergence of the positive inputs open, gives no cutoff-independent lower bound on \(m\), and does not establish a physical continuum trajectory.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao. Review date: 13 December 2026, Los Angeles.
