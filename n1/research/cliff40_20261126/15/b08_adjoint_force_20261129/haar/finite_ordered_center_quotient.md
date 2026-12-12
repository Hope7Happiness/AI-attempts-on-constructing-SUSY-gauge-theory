# Finite Haar quotient with both ordered density responses

Scoped from [PR #227](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/227), Li Botao with ChatGPT. The [original derivation](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9696f48a/n1/research/cliff40_20261126/15/b08_adjoint_force_20261129/haar/actual_center_partition_haar_identity.md) and [independent review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9696f48a/n1/research/cliff40_20261126/15/b08_adjoint_force_20261129/reviews/distinct_acceptance_review.md) contain the full history; retain their equations (5)–(15) only, without inheriting the B08 rate or the physical current substitution. The action and seam are those of the original adjoint Wilson–Majorana regulator.

## 2. Smooth descent of the actual center partition

There are `4N^4` independent positively oriented links. The auxiliary
signs `xi_e=+1` or `-1` enumerate all their fundamental lifts. On a
face the inherited `xi_f` is their product around its boundary.
The actual conditional center partition is

$$
Z_{\mathrm{center}}(\operatorname{Ad}U)
=\frac1{2^{4N^4}}
\sum_{\{\xi_e=\pm1\}}
\exp\!\left[-\beta\sum_p
\left(1-\frac12\operatorname{tr}_{\mathbf2}(\xi U)_p\right)\right].
\tag{5}
$$

All vertex-center signs and flat lifts occur with their original
multiplicity. No maximizing lift is selected. This finite positive
sum is a smooth center-invariant function on the fundamental product
group, hence descends smoothly to the product of adjoint groups.
Changing any representative permutes its summands. There is no
section-boundary term.

For an original source polynomial `Phi`, the inherited notation
`E[Phi|Ad U]` means the same finite sum with `Phi(xi U,lambda)`
inserted, divided by (5). The full adjoint Wilson matrix and its
Majorana density are constant on each center fiber. Consequently

$$
\begin{aligned}
&\int dU\int d_C\lambda\,e^{-S_{\rm total}}\Phi(U,\lambda)\\
&=\int dH_{\operatorname{Ad}U}\int d_C\lambda\,
 Z_{\mathrm{center}}(\operatorname{Ad}U)
 e^{-\lambda^TC D_W(m)\lambda/2}
 \mathbb E[\Phi\mid\operatorname{Ad}U].
\end{aligned}
\tag{6}
$$

Here `dH_{Ad U}` is normalized product adjoint Haar, the exact
pushforward of normalized original Haar. The factor in (5) is what
makes (6) have no extra multiplicity or Jacobian. The finite positive
conditional law is the Wilson center law alone. No positivity is
assigned to the remaining signed Majorana integral.

On the adjoint base, `L_e^k` uses the original parameter:
`Ad U_e` is replaced by `Ad(exp(s T_k) U_e)` and differentiated
at zero. Center signs commute with this replacement, so differentiation
commutes with the finite sum. No generator rescaling is introduced.

## 3. Partition, source and density derivatives

Direct differentiation gives

$$
L_e^k\log Z_{\mathrm{center}}
=-\mathbb E\!\left[
 \beta L_e^k\sum_p
 \left(1-\frac12\operatorname{tr}_{\mathbf2}U_p\right)
 \middle|\operatorname{Ad}U\right].
\tag{7}
$$

The complete quotient rule, with no source or normalization omitted, is

$$
\begin{aligned}
L_e^k\mathbb E[\Phi\mid\operatorname{Ad}U]
={}&\mathbb E[L_e^k\Phi\mid\operatorname{Ad}U]\\
&-\mathbb E\!\left[\Phi\,
 \beta L_e^k\sum_p\left(1-\frac12\operatorname{tr}_{\mathbf2}U_p\right)
 \middle|\operatorname{Ad}U\right]\\
&+\mathbb E[\Phi\mid\operatorname{Ad}U]
 \mathbb E\!\left[
 \beta L_e^k\sum_p\left(1-\frac12\operatorname{tr}_{\mathbf2}U_p\right)
 \middle|\operatorname{Ad}U\right].
\end{aligned}
\tag{8}
$$

Its last two terms are minus the conditional covariance with the
original gauge force. The final term is exactly the denominator
derivative in (5). That force is even; no odd factor is reordered.

Before the complete Berezin integral,

$$
L_e^k\!\left(e^{-\lambda^TC D_W(m)\lambda/2}\Phi\right)
=e^{-\lambda^TC D_W(m)\lambda/2}
\left[L_e^k\Phi
-\frac12\Phi\lambda^TC(L_e^kD_W(m))\lambda\right].
\tag{9}
$$

After that integral the exact identity is

$$
\begin{aligned}
L_e^k\!\left(\int d_C\lambda\,
 e^{-\lambda^TC D_W(m)\lambda/2}\Phi\right)
=\int d_C\lambda\,e^{-\lambda^TC D_W(m)\lambda/2}
\left[L_e^k\Phi
-\frac12\Phi\lambda^TC(L_e^kD_W(m))\lambda\right].
\end{aligned}
\tag{10}
$$

Both are finite Grassmann-polynomial identities, including every
kernel stratum of `D_W(m)`. The bilinear contains both Wilson hopping
orientations and the original temporal seam. Against the two odd
sources it is the complete four-gluino insertion. No fixed-field
Pfaffian logarithm or inverse is used.

In the next formula only, `Phi` is a smooth center-invariant test
polynomial on the adjoint base, such as an ordered product of the
conditional means in (8). A bare center-dependent source must first
be averaged; it cannot be used directly as an adjoint test function.
Integrating its globally defined adjoint Haar derivative gives

$$
\begin{aligned}
0={}&\int dH_{\operatorname{Ad}U}\int d_C\lambda\,
 Z_{\mathrm{center}}e^{-\lambda^TC D_W(m)\lambda/2}\\
&\quad\times\left[
 L_e^k\Phi+\Phi L_e^k\log Z_{\mathrm{center}}
-\frac12\Phi\lambda^TC(L_e^kD_W(m))\lambda\right].
\end{aligned}
\tag{11}
$$

This is the complete adjoint Haar identity. Equations (7), (9) and
(10) exhibit both derivatives of the true integration density.


## Two ordered source placements

Let \(\mu\) be the conditional center average above, \(L=L_e^k\), \(F_e=LS_g\) and \(V_e=\lambda^TC(LD_W)\lambda/2\). Write \(\langle\!\langle\cdot\rangle\!\rangle\) for the same undivided adjoint gauge/Berezin integral including \(Z_{\rm center}\). For arbitrary smooth odd source polynomials \(A,B\), Eq. (11) applied to \(\mu(LA)\mu(B)\) and \(\mu(A)\mu(LB)\) respectively gives
$$
\begin{aligned}
\langle\!\langle \mu((LA)F_e)\mu(B)+\mu(LA)\mu(B)V_e\rangle\!\rangle
 &=\langle\!\langle \mu(L^2 A)\mu(B)+\mu(LA)L\mu(B)\rangle\!\rangle,\\
\langle\!\langle \mu(A)\mu((LB)F_e)+\mu(A)\mu(LB)V_e\rangle\!\rangle
 &=\langle\!\langle \mu(A)\mu(L^2 B)+(L\mu(A))\mu(LB)\rangle\!\rangle.
\end{aligned}
$$
Use \(L\mu(G)=\mu(LG)-\operatorname{Cov}_\mu(G,F_e)\). Thus when the two bare sources have disjoint link supports, the last term in each line is the ordered negative remote conditional covariance on the links where its differentiated bare factor is nonzero. No odd factors are exchanged. Disjoint bare supports alone do not set these conditional covariances to zero, and the even \(V_e\) insertion is retained on both left sides.

Run [the original exact diagnostic](verify_actual_center_partition_haar.py); its finite examples test normalization, nonzero second derivatives, and the density term. The values do not establish a physical remote rate.
