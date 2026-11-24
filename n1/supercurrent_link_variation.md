# Link integration by parts with two physical gluinos

On the original fundamental-admissible periodic lattice, the change of a single link in the two-gluino integral of the untwisted supercurrent has a massless limit, including at an accidental Dirac kernel. The resulting identity splits the unshifted curvature force into an interpolation error, the variation of the difference of the two gauge energies, and a differentiated two-source density. All three occur at the same links.

## 1. Differentiate the source before removing the mass

Work first in gauge-cell units. For positive scalar mass $m$, let $u^\dagger$ and $v$ be a row and a column test for the physical covariance from $\lambda$ to $\lambda^T C$. Here $\dagger$ denotes the row dual from the spin-color $L^2$ inner product. Tests may depend smoothly on the links. With $B$ the covariant site average and $C$ the site charge-conjugation matrix, the fine inverse and site operator of the [Majorana factorization](fermion_refinement.md) are
$$
G=(\not D+m+2B^\dagger B)^{-1},\qquad D_m=2\mathbf1-4BGB^\dagger .
$$
In the two added rows and columns of the following matrix, $T$ is ordinary transpose. The entry $u^\dagger Gv$ includes integration on the continuum torus. The unnormalized two-gluino coefficient, before the gauge action, is exactly
$$
\begin{aligned}
\mathcal W(\not D+m)\,u^\dagger(\not D+m)^{-1}v
={}&\frac{\mathcal W(\not D+m+2B^\dagger B)}{\operatorname{Pf}(2C)}
\operatorname{Pf}\begin{pmatrix}
 CD_m & 2(u^\dagger G B^\dagger)^T & 2CBGv\\
 -2u^\dagger G B^\dagger & 0 & u^\dagger Gv\\
 -2(CBGv)^T & -u^\dagger Gv &0
\end{pmatrix}.
\end{aligned}
$$
Indeed, if the upper-left skew matrix $M$ is invertible, elimination by a unit-determinant triangular congruence adds $W^TM^{-1}W$ to the lower-right block, where $W$ consists of the two added columns. Since $(CD_m)^{-1}C=D_m^{-1}$, the resulting upper-right scalar is $u^\dagger(G+4GB^\dagger D_m^{-1}BG)v$. The resolvent identity gives the physical covariance. The scalar prefactor follows from the positive-mass orientation. Denote the whole right side by $\mathcal T_m(u,v)$, also at $m=0$, where only $G$ is inverted. [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1)

For an oriented link $e$, $X$ differentiates its left multiplication by $\exp(tT_i)$ for one anti-Hermitian Pauli generator $T_i$. Identify nearby reconstructed bundles by the polar isometry of their projectors. Write $\dot A=X\nabla^0$ in this identification, as an adjoint one-form, using the adjoint representation for its action on the spinor. For $F=F_{\nabla^0}$ and orthonormal frame components $\mu,\nu=1,\dots,4$,
$$
\begin{aligned}
X\not D&=\gamma^\mu\operatorname{ad}(\dot A_\mu),&
XF&=\mathrm d_{\nabla^0}\dot A,\\
X(\nabla^{0\mu}F_{\mu\nu})&=
 \nabla^{0\mu}(\mathrm d_{\nabla^0}\dot A)_{\mu\nu}
 +[\dot A^\mu,F_{\mu\nu}],\\
XG&=-G\bigl[X\not D+2(XB)^\dagger B+2B^\dagger(XB)\bigr]G,\\
XD_m&=-4\bigl[(XB)GB^\dagger+B(XG)B^\dagger+BG(XB)^\dagger\bigr].
\end{aligned}
$$
Here $XB$ differentiates both the center fiber identification and the radial parallel transport. In the bordered matrix differentiate $u^\dagger$ and $v$ as well. Thus for the [separated current](supercurrent_channels.md) the row with $f\nabla^{0\mu}F_{\mu\nu}$ has both terms in the second line and the column with $h F_{12}$ has $h(\mathrm d_{\nabla^0}\dot A)_{12}$. For the current written with $\partial^\mu f$ the row instead uses $(\partial^\mu f)(\mathrm d_{\nabla^0}\dot A)_{\rho\sigma}$.

For a skew matrix $M$ in its given order, the differential of its Pfaffian along $X$ is
$$
X\operatorname{Pf}(M)=
\sum_{\substack{j<k\\\text{ordered matrix positions}}}
(-1)^{j+k+1}(XM)_{jk}\operatorname{Pf}(M_{\widehat j\widehat k}).
$$
Positions start at one and hats delete a row and its column. The formula follows from grouping perfect matchings by the differentiated pair. Applied to the displayed border, its expansion uses site Pfaffians with zero, two, or four positions deleted. Include the derivative of the scalar gapped weight by the product rule. The formula remains valid at every rank. On a charge-zero field with four zero modes, the first derivative can involve a four-position minor even though the two-source coefficient itself vanishes. In a nonzero-charge component the massless two-source coefficient vanishes identically by the index and hence so does its link derivative within that component.

At fixed $N$ these source coefficients and their first link derivatives are bounded uniformly for $0\le m\le1$ for the tests above. The positive operator $(\not D+2B^\dagger B+m)^\dagger(\not D+2B^\dagger B+m)$ has the uniform fine gap. Its subtracted heat trace and its first link derivative have integrable bounds in proper time. At short time, differentiate the parametrix for the local Dirac square through its constant heat term on bounded charts. The coefficient and the residual bounds follow by differentiating the finite recursion and Duhamel remainder, giving $C_N t$ after the three massive subtractions. Adding the smooth finite-rank difference of squares preserves this order. Indeed along their convex interpolation the heat difference is $-t$ times an integral of traces of the smoothing difference against the heat semigroup. On differentiation the smoothing derivative has finite trace norm. In the differentiated semigroup the first-order differential perturbation on a time $v$ factor has norm at most $C_N(1+v^{-1/2})$, integrable for $0<v<t$. At long time the fine gap gives exponential decay, also with one derivative by cyclicity and elliptic smoothing. These estimates are uniform down to $m=0$ on the compact closure inside the reconstruction domain. The bordered site dimension is finite there and the fine inverse and its derivative are continuous at $m=0$. Thus the differentiated expression passes to the link Haar integral by domination at fixed $N$. [Gapped determinant and link variation](gluino_gauge_response.md) · [Uniform gap and massive subtraction](fermion_refinement.md)

Use the original cutoff $s_p=2-\operatorname{tr}_{\mathbf 2}U(p)<\delta$ and the smooth product $\zeta_e$ of [the six incident-plaquette cutoffs, §5](supercurrent_channels.md). It is one if all six $s_p\le\delta/2$ and zero when any $s_p\ge3\delta/4$. With $Z_0(g)$ the massless partition function, $g$ the bare coupling and $\mathrm dH$ product Haar probability on the admissible links, the exact massless change of variables is
$$
\frac{1}{g^2Z_0(g)}
 \int e^{-S_g/g^2}\zeta_e(XS_g)\mathcal T_0(u,v)\,\mathrm dH
=
\frac{1}{Z_0(g)}
 \int e^{-S_g/g^2}
 \big[(X\zeta_e)\mathcal T_0(u,v)+\zeta_e X\mathcal T_0(u,v)\big]\,\mathrm dH .
$$
For positive $m$, extend the product by zero across the collar of the boundary in the varied link and integrate its left Haar derivative. Take the limit just proved, using the fixed positive denominator $Z_0(g)$ on both sides. The rank-four directions need no excision or internal boundary.

## 2. The curvature force in the same expectation

Write $v_\nu=f\gamma_\nu\lambda$ for the adjoint one-form with one external spinor output in the current. This $v$ is now the field variation, with the output evaluated componentwise. Write $\mathcal O(h)$ for the row spectator with $hF_{12}$ of the current identity. Use the Pauli metric, the Euclidean one-form metric, and the bilinear integral pairing $(\, ,\,)$ in the order displayed. Since $-2\operatorname{tr}_{\mathbf2}(T_iT_j)=\delta_{ij}$ and $(\mathrm d_{\nabla^0}^*F)_\nu=-\nabla^{0\mu}F_{\mu\nu}$, the gauge-equation side of the current identity is
$$
\big\langle (v,\mathrm d_{\nabla^0}^*F)\,\mathcal O(h)\big\rangle_{g,0}.
$$
Sample $v_\nu$ with the same $B$ at the initial site of the link $e$ pointing along $\nu$. Its Pauli component $(Bv)_e^i$ is a legitimate left link variation since it transforms at the initial site. Write $X_{e,i}$ for differentiation in direction $T_i$ there. In $\mathrm d\nabla^0[\zeta Bv]$ take the differential of the reconstruction in the direction with link components $\zeta_e(Bv)_e^i$, freezing those components during this differential. This prescription chooses a test of the gauge equation. The formula below holds componentwise for this particular choice, without assuming a lattice supersymmetry transformation.

Let $\mathcal T_e^i$ denote the unnormalized two-gluino coefficient of $(Bv)_e^i\mathcal O(h)$ from §1. The row of its bordered Pfaffian includes the radial average of $f\gamma_\nu\lambda$, so $X_{e,i}$ acts on this average too. Then
$$
\begin{aligned}
\big\langle (v,\mathrm d_{\nabla^0}^*F)\,\mathcal O(h)\big\rangle_{g,0}
={}&\big\langle
 (v-\mathrm d\nabla^0[\zeta Bv],\mathrm d_{\nabla^0}^*F)\,
                 \mathcal O(h)\big\rangle_{g,0}\\
&-\sum_{\substack{e\\\text{oriented positive links}}}
 \left\langle\zeta_e(Bv)_e^i\,
 X_{e,i}\!\left(S_g-\tfrac12\|F\|_2^2\right)
                 \mathcal O(h)\right\rangle_{g,0}\\
&+\frac{g^2}{Z_0(g)}
 \sum_{\substack{e\\\text{oriented positive links}}}
 \int e^{-S_g/g^2}\big[(X_{e,i}\zeta_e)\mathcal T_e^i
                      +\zeta_e X_{e,i}\mathcal T_e^i\big]\,\mathrm dH .
\end{aligned}
$$
In the second line the Pauli vector evaluates the link derivative covector. To prove the identity use $X_{e,i}(\|F\|_2^2/2)=(X_{e,i}\nabla^0,\mathrm d_{\nabla^0}^*F)$ and then the Haar identity in §1. A change of the differentiating bundle isometry adds an infinitesimal gauge variation to $X_{e,i}\nabla^0$ whose pairing with $\mathrm d_{\nabla^0}^*F$ vanishes by gauge invariance. Each term is a two-source integral or the derivative of one.

The action difference is explicit. For $Y=K_{\nabla^0}\mathrm d_{\nabla^0}^*F$, the one-form subtracted in the [original action](gauge_block.md), it is
$$
S_g-\tfrac12\|F\|_2^2=
-(\mathrm d_{\nabla^0}^*F,Y)+(F,Y\wedge Y)
 +\tfrac12\|\mathrm d_{\nabla^0}Y-Y\wedge Y\|_2^2
 +\tfrac12\|L_{s,U}P\|_2^2 .
$$
Here $P$ is the skew part of the based plaquette and $L_{s,U}$ its covariant scalar convolution. The equality follows by expanding the curvature of $\nabla^0-Y$ and integrating by parts on the closed torus. Its link variation is retained on the entire admissible set.

## 3. The collar under the same gluino integral

Let $s$ denote the least positive lattice singular value of $\not D$ on the invertible fields of full massless probability. For $N\in3\mathbb N$ sufficiently large, $g^2=K/\log N$ at fixed $K>0$, and every $0\le r\le2$,
$$
\big\langle s^{-r}\mathbf1_{\{\zeta_e\ne1\}}\big\rangle_{g,0}
+\big\langle s^{-r}|X_{e,i}\zeta_e|\big\rangle_{g,0}
\le C_{K,\delta}g^2\big\langle s^{-r}\big\rangle_{g,0}
$$
uniformly in the link, direction, period and $r$. In particular the source collar in §1 divided by $Z_0(g)$, including the gauge exponential, has absolute integral at most
$C_{K,\delta}g^2\langle s^{-1}\rangle_{g,0}\sup_U(\|u\|_2\|v\|_2)$ in cell units.

For the proof insert $s^{-r}$ into the unnormalized massless gauge weight on the invertible set and set this product to zero on its complement. The fourfold singular-value multiplicity and the [proper-time bound, §3](separated_gluino_spectrum.md) bound that weight before the gauge exponential by $e^{CV}$ for $V=N^4$. A unit spinor cut off in a single chart has $\|\not D\psi\|_2\le C$ in the uniformly bounded local frame. Thus $s\le C$ throughout the invertible set and $s^{-r}\ge\min(1,C^{-2})$. The tilted partition function at $g$ is bounded below by this constant times $Z_0(g)$. Integrating the preceding upper weight at $\sqrt2g$ in the tree plaquette coordinates and dividing by the [massless lower bound](sector_normalization.md) bounds the log of the partition ratio by $C_KV$. Jensen gives mean $S_g\le C_KVg^2$ under the normalized tilted measure. Site translations and even coordinate permutations preserve $s$, and are transitive on elementary plaquettes. Coercivity therefore gives mean $s_p\le C_Kg^2$ for every fixed plaquette also under this measure. Both collar factors are bounded and vanish unless some incident $s_p\ge\delta/2$. Markov's inequality and undoing the tilt prove the display. The absolute estimate for $\mathcal T_0$ follows from the inverse norm $s^{-1}$ and its zero value on Dirac kernels. It controls a fraction of a spectral majorant. An absolute physical limit also requires control of the majorant or cancellation in the signed integral.

## 4. Interpolation on a low Dirac mode at a fluctuating field

For each unit cell $Q$ choose a concentric box $Q^+$ of fixed size containing the links used to differentiate its reconstruction, every site average of those links, all plaquettes used for their collars, and fixed tree fillings for the links on those paths. Enlarge by a fixed margin to take the tree gauge and spatial frames. Put $r_Q=\max_{p\subset Q^+}\sqrt{s_p}$. The boxes have bounded overlap independently of $N$ for all sufficiently large periods. For any smooth adjoint one-form $v$, componentwise also with an external spinor output,
$$
\|v-\mathrm d\nabla^0[\zeta Bv]\|_{L^2(Q)}
\le C_\delta\big(\|\nabla^0 v\|_{L^2(Q^+)}
                  +r_Q\|v\|_{L^2(Q^+)}\big).
$$

To verify the constant term at flat links, perturb all links in direction $\mu$ by the same infinitesimal potential $v_\mu$. Each short transport from $j$ to $i$ has variation $(j-i)^\mu v_\mu$. Craig's flat frame has rows $\phi_i\mathbf1$, with $\rho_i=\phi_i^2$ of total weight one and first vertex moment $y$. The variation of the weighted transport matrix acting on the flat frame has row $\phi_i(y-i)^\mu v_\mu$. Its compression to the frame is zero. The projector contour and the polar Gram normalization therefore give precisely this row as the frame derivative. In the derivative of the frame connection the two terms involving $\mathrm d\phi_i$ cancel by skew adjointness. The terms $\rho_i\,\mathrm d y^\mu v_\mu$ add to the original constant one-form pointwise. The flat average $B$ returns its constant input. [Craig, Eqs. (137)–(153)](https://arxiv.org/html/2610.09093v1#A1.SS2) · [Projector derivative and vertex moments](plaquette_coercivity.md)

Freeze the local vertex tree rotations at the field being tested. When $r_Q$ is sufficiently small all tree-gauge edge logarithms in the requisite neighborhood are bounded by $Cr_Q$, using their fixed plaquette fillings. Identify the reconstructed bundle there with the flat bundle by the polar isometry. In this frame the connection coefficients are bounded by $Cr_Q$. The composed map $v\mapsto\mathrm d\nabla^0[Bv]|_Q$ differs from its flat value by at most $Cr_Q$ in operator norm from $L^2(Q^+)$ to $L^2(Q)$. In fact each of the finite number of left-link derivative columns, expressed in these frames, has a bounded first derivative in the local link logarithms by the twice-differentiated contour and Gram formulas. Each averaging row varies by the same bound by its finite transport equation and smooth fiber identification. At flat links subtract the constant mean of $v$ on $Q^+$ before applying the error map. The box Poincaré inequality bounds the remainder by $C\|\mathrm d v\|_{L^2(Q^+)}$, which is at most $C(\|\nabla^0 v\|_2+r_Q\|v\|_2)$ in the chosen frame. If $r_Q$ is above the fixed chart threshold, the uniform reconstruction derivative and averaging norms give the bound by increasing its constant. The omitted collars change the result only when $r_Q\ge\sqrt{\delta/2}$ and then cost at most $C\|v\|_{L^2(Q^+)}$. This proves the estimate.

Let $\psi$ be a unit eigenvector of $\mathrm i\not D$ in cell units of eigenvalue of absolute value at most $b$. For a fixed smooth physical test $f$ set $f_a(y)=f(ay)$, where $a=\ell/N$. Take $(v_\psi)_\nu=f_a\gamma_\nu\psi$. For every $0<\tau\le1$ the preceding inequality gives
$$
\begin{aligned}
\|v_\psi-\mathrm d\nabla^0[\zeta Bv_\psi]\|_2^2
\le C_\delta\bigg[
 b^2\|f_a\psi\|_2^2+a^2\|\mathrm df\|_\infty^2
 +\|f\|_\infty^2
 \left(\tau+
   \sum_{\substack{Q:\ r_Q>\tau\\\text{lattice cells}}}
                \|\psi\|_{L^2(Q^+)}^2\right)\bigg] .
\end{aligned}
$$
Indeed the squared Dirac formula bounds $\|\nabla^0(f_a\psi)\|_2^2$ by $\|\not D(f_a\psi)\|_2^2+C\int |F|\,|f_a\psi|^2$. The Dirac product rule bounds the first term by $2b^2\|f_a\psi\|_2^2+2a^2\|\mathrm df\|_\infty^2$. On $Q$ one has $|F|\le Cr_Q$ by the same local tree and the flat value of the curvature. For the squared interpolation error sum $r_Q^2\|v_\psi\|_{L^2(Q^+)}^2$ over cells. On the good cells $r_Q\le\tau$ use bounded overlap, and on the other cells use the original fixed admissibility threshold. The Clifford matrices contributing to the four components have unit norm.

At $g^2=K/\log N$ the expected fraction of cells with $r_Q>\tau$ is at most $C_Kg^2/\tau^2$, by Markov's inequality on the finitely many plaquettes in each box. Section 3 proves the same estimate under the tilt by $s^{-r}$ for $0\le r\le2$. Thus at $\tau=\sqrt g$ the mean fraction tends to zero. The last sum in the display is the **eigenfunction mass** in those boxes. Small expected box volume alone gives no decay estimate for this sum on the gauge fields selected by the two-source integral.

For each of the two measured curvature rows, open sets of positive massless probability realize a low projected vector with a positive fraction of its squared norm on at most $C$ selected cells, even at extensive plaquette energy in every fixed physical cube. On the original gauge measure a separate band bound places an order $N^4 g^2$ squared norm of each row on small-plaquette cells at physical energies of order $a^{-1}$. The signed inverse weights the relative projections at the two supports. [Two projections, Haar integral and spectral estimates](supercurrent_local_spectrum.md)

## 5. Removing high site modes inside the Haar derivative

The [finite site spectral sum, §5](separated_gluino_spectrum.md) also approximates the **weak link derivative** in §§1–2, to every prescribed inverse power of $N$. Fix disjoint physical supports for $f,h$, $g^2=K/\log N$, and a left derivative $X$ at the link $e$ of the collar. Let $\mathcal T^{\rm site}$ be the unnormalized spectral approximation to the massless source under consideration, including its original factor $\mathcal W(\not D)$. Give it value zero on the excluded set, at kernels, and when the rank exceeds the bound in that result. For the unprojected force use the derivative-on-$f$ expression there. For $\mathcal T_e^i$ use the row from $B(f\gamma_\nu\lambda)$ and the same spectator. Its support is contained in $\operatorname{supp} f$ independently of the field. Its cell $L^2$ norm is bounded by $C\|f\|_\infty$, and the spectator has cell $L^2$ norm at most $C_{h}\sqrt V$. The cell inverse formula is the site formula in cell units with the physical conversion factor $a$ omitted.

Take a smooth link test $A$ with $\|A\|_\infty+\|XA\|_\infty\le C N^j$ for fixed $j\ge0$. For every $P>0$ there is a threshold $b=C_{P,j,K,d,\ell}(\log N)/N$ for which
$$
\frac1{Z_0(g)}
\left|\int e^{-S_g/g^2}\zeta_e A\,
 X(\mathcal T_0-\mathcal T^{\rm site})\,\mathrm dH\right|
\le C_{P,j,K,f,h,\ell}N^{-P}.
$$
Here the derivative of the piecewise-defined spectral rule acts on its smooth test by Haar integration by parts. At fixed $N$ the truncated source is locally integrable. Indeed on invertible fields its absolute value is bounded by a fixed test norm times $\mathcal W(\not D)(1+s^{-1})$, bounded at fixed $N$ by the multiplicity estimate of §3. Discontinuities at the threshold or at the rank cap are included by this definition.

To prove the bound, the exact multiplier against the **undifferentiated** source error is $\zeta_e A\,XS_g/g^2-X(\zeta_e A)$. On all admissible configurations $|XS_g|\le C V$ suffices. The reconstructed curvatures, the averaging rows and their link derivatives are bounded in cell charts. Differentiating each convolution or transport in the shifted curvature and in $L_{s,U}P$ costs at most a fixed polynomial in path length under the exponentially integrable kernel. Thus each cell energy has a bounded single-link derivative, giving the stated crude bound upon summation. The multiplier is at most $C_j N^{j+4}(1+\log N)$. The normalized integral of the absolute source error can be made at most $C_M N^{-M}$ for any fixed $M$ by increasing the coefficient in $b$, by the weighted propagation and rank-overflow estimates of the site spectral theorem. These estimates apply to both types of sources since both pairs of test norms are bounded by fixed powers of $N$. Take $M>P+j+5$. The proof is uniform in the link, so increasing $M$ by five also permits summing all $4V$ links and their three Pauli components in §2. The retained rank stays at most $C_KV/\log N$ for all sufficiently large $N$. Convergence of the resulting low-mode pairings across successive $N$ still requires dynamical estimates.

## 6. A derivative of a vanishing two-gluino coefficient

Take a chiral pair of quaternionic lines with $2$ complex coordinates per line. Let $J$ be the real two-by-two skew matrix with $J_{12}=1$, and use $C=\operatorname{diag}(J,-J)$ in this finite-dimensional check. The anti-Hermitian Dirac matrix has upper-right block $t\mathbf1_2$, lower-left block $-t\mathbf1_2$, and zero diagonal blocks. Its positive Majorana weight normalized by $\operatorname{Pf}(C)$ is $m^2+t^2$. For the standard coordinate columns $e_1,e_3$, take $u=e_1+t e_3$ and $v=e_3+2t e_1$. Direct multiplication gives
$$
(m^2+t^2)\,u^T(\not D+m)^{-1}v=3mt-t+2t^3 .
$$
The value at $m=t=0$ is zero and its $t$ derivative is $-1$. The [exact replay](supercurrent_link_variation.py) also computes this derivative by the bordered-minor formula with a moving, nonconstant block average and with the gapped weight differentiated separately. It tests the closed Haar derivative with a radial collar. The local energy and spectral estimates currently leave the first two expectations of §2 and the differentiated minors without a continuum current bound.
