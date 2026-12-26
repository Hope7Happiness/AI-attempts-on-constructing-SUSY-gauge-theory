# Pressure of a nonexact external field in the original Haar integral

## 1. Statement and normalization

All repository references use [SYM at 2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250/n1/research/overlap_adjoint_20261205). This analytic argument takes the matched **untwisted** pressure and pure gauge frame estimates listed in section 2 as inputs. No comparison in nonzero flux is assumed.

Use $n=32\cdot3^j$, $N=n\,3^i$, $i\ge0$, $V=N^4$, $v=n^4$, and $\beta/\log n$ in a fixed compact subinterval of $(0,\infty)$. Periods are equal. Spin is AP on **all** axes. For a binary closed plaquette field $B$ put $e=e(B)$ as in [the anchor lemma](anchors.md). Use periodic fundamental SU(2) links, product probability Haar and angle zero. For economy shift all gauge weights by the same constant
$$
 d\mu_B=\prod_p e^{-\beta}W_\beta((-1)^{B_p} U_p)\,dU,\qquad
 W_\beta(G)=e^{\beta\operatorname{Tr}G/2}\!\int f(Y)f(G^{-1}Y)\,dY.
$$
Here $f$ is exactly the bump of [gauge_weight.md, lines 21–77](../../overlap_adjoint_20261205/gauge_weight.md). The unshifted integral is restored by $e^{6\beta V}$. Every shifted face factor is at most one, positive in a fixed neighborhood of one and supported on the corrected chord cap $1/120$.

The single adjoint Majorana exponent is $+\lambda^T C D_m\lambda/2$ in site, spin, color order, $C=\mathrm{spinJ}^{-1}\Gamma$, $\Gamma=\mathrm{chir}$,
$$
 H=\Gamma H_0,\quad D=(1+\Gamma\,\mathrm{sign}H)/2,\quad D_m=m+(1-m)D,\quad 0\le m\le1.
$$
The exact donor definitions and hypotheses are [Gap.lean, lines 21–48](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48), blob `db71bd3e8cf38dc64154e75552717e434acbc64d`, and [Overlap.lean, lines 14–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64), blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`. The shifts are real orthogonal and commute with spin, with the original Clifford relations. The adjoint of a corrected face equals that of the original face and its chord is at most $1/60$. Thus $1/2\le H^2\le13^2$ by [adjoint_full_operator_audit.md, section 2](../../november_majorana_transfer_20261201/adjoint_full_operator_audit.md). For this Safe matrix the donor's `Safe.polar_square` and `Safe.polar_star` follow by spectral diagonalization. Together with `WilsonFrame.overlap` they give unitarity of $2D-1$, hence normality and $|D_m|^2=m^2+(1-m^2)|D|^2$. All $12V$ coordinates are retained.

Write $p_m=\operatorname{Pf}(CD_m)=|\det D_m|^{1/2}$ with the sign fixed from $m=1$ by [overlap_spin_regulator_dec25.md, lines 39–65, 93–113](../../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md). A09 forces $\dim\ker D\equiv2e\bmod4$ by even multiplicities in each chirality. Define
$$
 P_{B,m}=\begin{cases}p_m/m^e&m>0,\\ [m^e]p_m&m=0,\end{cases}
 \quad Z^\#_{B,m}=\int P_{B,m}\,d\mu_B,\qquad Z_{0,m}=\int p_m\,d\mu_0 .
$$
For $e=1$ this is a reduced **external** amplitude. The true partition is $m Z^\#_{B,m}$, identically zero at $m=0$. The polynomial extension follows from [measure_and_chiral.md, lines 170–269](../../overlap_adjoint_20261205/measure_and_chiral.md). Equivalently $P$ is the square root of the product of the singular values after skipping the first $2e$ slots in increasing order. This is a scalar identity for the weight only. All source amplitudes remain the undivided Berezin coefficients even when $P=0$.

**Theorem.** Put $\ell=1+\log\beta$, $q=\ell^4/\sqrt\beta$, $u=1/\beta$, $s=\ell^{33}\beta^{-3/2}$ and $C_m(u)=\prod_{j=1}^{12V}\max(u,\sigma_j(D_m))^{1/2}$. For all sufficiently large $j$ and every $i\ge0$, all 64 period arrays, all representatives, and $0\le m\le1$,
$$
 \boxed{\left|\log\frac{Z^\#_{B,m}}{Z_{0,m}}\right|\le C V s,\qquad
 1\le \frac{\int C_m(u)\,d\mu_B}{Z^\#_{B,m}\max(m,u)^e}
       \le e^{CVs}.} \tag{1}
$$
The left inequality in the second bound uses $C_m\ge\max(m,u)^e P_{B,m}$. Moreover, with $Z_{{\rm g},B}=\int d\mu_B$,
$$
 1\le\frac{Z_{{\rm g},B}\int C_m(u)^2\,d\mu_B}
              {(Z^\#_{B,m}\max(m,u)^e)^2}\le e^{CVs}.                \tag{2}
$$
Constants and the lower threshold for $j$ can depend on the compact interval. There is no upper cutoff on $i$. These bounds are per fine site. The error $Vs$ diverges even at fixed physical side. In particular (1) does not establish a universal finite relative sector weight or convergence of local states.

## 2. A matched integral with good frames

Work on an **auxiliary** untwisted side $n$, with the exact same $\beta,m$. Put $Z_{\rm g}^{(n)}=\int d\mu_0^{(n)}$, and
$$
 A_n=p_{m,\mathrm f,\mathrm T}^{(n)}\exp(v a(m)/\beta),
 \qquad F_n=Z_{\rm g}^{(n)} A_n .
$$
Here $\mathrm T$ is the auxiliary periodic-space, AP-time mesh at identity links and $a(m)$ the momentum integral of [overlap_pressure_variation_dec19.md, lines 20–38](../../overlap_adjoint_20261205/overlap_pressure_variation_dec19.md). These factors will cancel at fixed $\beta,m$. The inputs give, with **AP** clips,
$$
 \int_{\mathcal G} C_m^{(n)}\,d\mu_0^{(n)}
       \ge F_n e^{-Cvs},\qquad
 \int (C_m^{(n)})^p\,d\mu_0^{(n)}
       \le Z_{\rm g}^{(n)} A_n^p e^{Cvs},\qquad p=0,1,2 .             \tag{3}
$$
Here $\mathcal G$ is the original two-requirement event of [overlap_corner_frames_dec19.md, lines 38–176](../../overlap_adjoint_20261205/overlap_corner_frames_dec19.md), before any radial deformation. It has pure probability at least $\exp(-C v q^4)$ by reflection of closed cubes of side $r$ the largest power of three at most $1/q$. The divisibility and $9r$ rectangle grid there hold eventually on $n$. The constructed periodic frames $g_x$ satisfy
$$
 |1-g_x^{-1}U_{xy}g_y|\le Cq,\qquad
 \mathrm{Lip}_\infty(g),\,\|dg\|_{\infty\to\infty}\le Cr .
$$
The Lipschitz bound holds between any two event fields, the differential bound on a neighborhood with normalized frame averages of length before normalization above $2/3$.

For the upper half of (3) use [overlap_corner_pressure_dec19.md, lines 9–70](../../overlap_adjoint_20261205/overlap_corner_pressure_dec19.md) with $p=1,2$. For the lower half, [overlap_vertical_trace_dec19.md, lines 164–186](../../overlap_adjoint_20261205/overlap_vertical_trace_dec19.md) as used in corner pressure lines 45–53 gives
$\log(C_{m,\mathrm T}/p_{m,\mathrm f,\mathrm T}^{(n)})\ge W-Cvs$
outside an event of pure probability $\le e^{-v\ell^4/\beta}$. Its height is the one specified in pressure variation lines 9–18, and $W$ is the full free-subtracted log at that height. Hence the intersection $E$ of its good set with $\mathcal G$ has probability at least $\frac12 e^{-Cv q^4}$. Cauchy–Schwarz gives
$\mathbb E_{\rm g} 1_E e^W\ge\mathbb P_{\rm g}(E)^2/\mathbb E_{\rm g}e^{-W}$.
The $p=-1$ input of pressure variation (1) bounds the denominator by $\exp(-v a(m)/\beta+Cvs)$. Here $q^4=o(s)$. No independence or reciprocal Pfaffian moment is used.

The transfer to the actual spin mesh costs at most $C\beta n^3=o(vs)$ by [overlap_spin_pressure_dec25.md, lines 26–67](../../overlap_adjoint_20261205/overlap_spin_pressure_dec25.md). We will use its underlying comparison more generally. For any two supported endpoint kernels on an identified spin-color-site space,
$$
 |\log C_m(H;u)-\log C_m(H';u)|
    \le \frac{1-m}{2\sqrt2\,u}\|H-H'\|_1 .                          \tag{4}
$$
Indeed subtract resolvents in the sign integral, use the gap $1/\sqrt2$, the factor $1/2$ in $D$, the half product and the $1/u$ Lipschitz constant of the clipped logarithm. The sum of ordered singular differences is at most the trace norm. No path of admissible fields between the endpoints and no rank assertion for a difference of signs is needed.

## 3. Upper comparison by open boxes

Take disjoint tiles of side $h=n/2$ in both side $N$ and side $n$. For $p=0,1,2$ use
$$
 H_p(x)=\frac p2\log\max(u,\min(2,|x|)).
$$
Apply the sign truncation of [overlap_spin_regulator_dec25.md, lines 58–65](../../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md) to $\Gamma D_m$, keeping $k=\lceil C_0\log n\rceil$ terms so the operator error is at most $n^{-3}$. Compress to sites at distance at least $3k$ from every tile face. The open functional $I_p$ integrates the exponential of $\operatorname{Tr}H_p$ on the compressed truncated matrix of one tile against the internal shifted gauge factors and internal Haar. Evaluate retained entries by internal stencil paths only. Even on a tile with no supported extension this is a well-defined positive bounded integrand at each fixed cutoff, since $H_p$ is bounded. On supported configurations the full logarithm $p\log C_m$ differs from the sum of these traces by at most
$$
 C V\{\beta n^{-3}+(1+\log\beta)k/h\}.
$$
The first term is spectral perturbation, the second interlacing against the total variation plus supremum of $H_p$ at the deleted dimensions. Choose the sheet representative on the outer seams. All nontrivial faces then cross a tile seam. Dropping all crossing factors and integrating seam Haar gives the upper bound by $I_p^{V/h^4}$ times this exponential error.

To bound $I_p$ from above reflect it to the **untwisted** $n$ torus, as in [overlap_thermal_boxes_pressure_dec23.md, lines 87–140](../../overlap_adjoint_20261205/overlap_thermal_boxes_pressure_dec23.md). Record tangential boundary links in joint bins of sufficiently small fixed diameter $\epsilon$. One bin carries fraction $\ge e^{-Ch^3}$. Independently draw the 16 tiles from this bin, reflecting alternate tiles in each direction. Reversal in direction $\mu$ conjugates the Wilson stencil with the spin unitary $\Gamma\gamma_\mu$, and gives $\Gamma D_m$ an extra minus. The sign truncation is odd and $H_p$ even. Compression and the internal gauge product respect reflection. Adjacent tangential links match to $\epsilon$ also at the outside seams. Independent seam balls of radius $\epsilon$ at identity give all crossing faces within $4\epsilon$ of one and cost $\le C(1+\beta)h^3$ in negative log including the gauge factors. AP seams lie in the deleted strips. The counting estimate therefore applies in reverse. This proves, writing $K=V/v$,
$$
 \int C_m^p\,d\mu_B\le
 e^{C V [\beta/n+(1+\log\beta)(\log n)/n]}
 \left(\int (C_m^{(n)})^p d\mu_0^{(n)}\right)^K
 \le e^{CVs} (Z_{\rm g}^{(n)} A_n^p)^K.                              \tag{5}
$$
There is no twist in this lower reflection step. Naive reflection directly into a nonzero period would fail at the inconsistent corners.

## 4. A lower integral before undoing the clip

Use disjoint tiles of side **$n$** now. In the matched lower integral (3) separate its $4n^3$ closing links from the other links by Fubini. Freeze one list of closing links at which the integral over the remaining links on $\mathcal G$, including all closing gauge factors and the full matched clip, is at least half the lower bound in (3). The list can depend on $\beta,n,m$. Its values are used only to evaluate the matched objects and frames. This restriction costs no singular conditioning of the physical integral.

Use a copy of those internal variables on each of the $K$ tiles, with the matched event in each, and the frame $g$ evaluated using the frozen list. Integrate all $4V/n$ actual between-tile links freely in balls of chord radius $q$ about $g_x R_{xy} g_y^{-1}$, where $R$ is the **side-$N$** anchor in [anchors.md](anchors.md). This includes the physical closing links even for $K=1$. Their centers depend only on the internal variables. Product Haar gives at least $\exp(-C(V/n)(1+\log\beta))$ conditionally, by the cubic ball volume near one. This produces a measurable set $\mathcal H$ of full-dimensional fields $U$, with
$$
 X_{xy}=\log(R_{xy}^{-1}g_x^{-1}U_{xy}g_y),\qquad
 \max |X_{xy}|\le C q .                                             \tag{6}
$$
For internal links use the matched frame estimate and $|1-R_{xy}|\le C/N$. Every corrected face has chord $\le C(q+N^{-2})$ by telescoping, hence has a positive collar with bounded log derivative eventually. Internal face factors are unchanged and the discarded matched closing factors are at most one. The physical crossing factors cost at most $C(1+\beta)V/n$ in negative log. Changing the direct sum of matched $H$ matrices to the physical $H$ changes only the boundary hops, including the spin signs and the destinations of the hops. There are $O(V/n)$ terms of bounded rank and norm. Both endpoints have the Wilson gap. By (4) the total clip cost is at most $C\beta V/n$. Thus
$$
        \int_{\mathcal H} C_m\,d\mu_B\ge F_n^K e^{-CVs}.              \tag{7}
$$
The frames on $\mathcal H$ inherit the previous $Cr$ differential and two-point Lipschitz bounds in the maximum metric because the frozen closures are the same at both inputs. No small-ball restriction was made on every internal link independently.

## 5. A radial deformation with fixed physical holonomy at the origin

For $z$ real in $I=[1-\beta^{-6},1]$ put
$$
 U_{xy}(z)=g_x R_{xy}\exp(z X_{xy})g_y^{-1}.
$$
Thus $U(1)=U$. The displacement is a product with middle difference $\exp(zX)-\exp X$ whose norm and Lipschitz constant in $X$ are $O(|1-z|)$ on (6). Quaternion multiplication, the smooth local logarithm and the frame bounds give the displacement Lipschitz constant $Cr\beta^{-6}<1/2$ between any two fields of $\mathcal H$. This proves injectivity at each $z$. The same derivative estimate holds in local charts on the smooth frame neighborhood. In right-translated product Haar bases the derivative is $1+B'$ with $\|B'\|_{\infty\to\infty}\le C r\beta^{-6}$, since moving the basis adds only the pointwise displacement. The $12V$ real dimensions give a log absolute Jacobian bound $C V r\beta^{-6}$ by the trace series. One can apply the area formula on disjoint measurable pieces of countably many inverse-function neighborhoods. Their images do not overlap at fixed $z$.

The log gauge change costs $\le C V(1+\beta)\beta^{-6}$ on these real images, where every corrected face remains in the positive core. The log clip changes by at most $C V\beta^{-5}$ by (4) and the sum of hop perturbations. Consequently
$$
 Z^\#_{B,m}\ \ge\ e^{-CV\beta^{-5}}
 \int_{\mathcal H} C_m(U)\,
   \mathbb E_I\!\left[\frac{P_{B,m}(U(z))}{C_m(U(z))}\right]d\mu_B(U). \tag{8}
$$
Only the positive clip is used as a pointwise divisor.

## 6. A minor on the low spectral space

Here is the modification to [overlap_corner_frames_dec19.md, lines 247–332](../../overlap_adjoint_20261205/overlap_corner_frames_dec19.md) that allows an identically singular family. Fix $U\in\mathcal H$ and work in its $g$ frame. Set $A(z)=\Gamma D(R\exp(zX))$. For $|z|\le4$ this matrix has a holomorphic continuation with
$\|A(z)-A(0)\|\le\delta=C_* q$.
Use inverse reverse hops and the positive spectral contour of $H(R)$ with real ends $1/3,14$ and imaginary ends $-1,1$. Its distance to the initial spectrum is bounded below by an absolute constant. Each hop perturbation on the disk is $O(q)$, including across a jump of $R$, so the Neumann resolvent series is uniform for large $\beta$. The sign is continued as twice the contour projection minus one. On the real segment the actual sign is recovered. The gauge density has never been continued to complex arguments.

Let $P=1_{\{|A(0)|\le4\delta\}}$, $r_0=\operatorname{rank}P$, $P_*=P-1_{\{A(0)=0\}}$. By the anchor lemma, $r_0\le 2e+C V\delta^4$. In the splitting by $P$ and $1-P$ write
$$
 S=A_{11}-A_{12}A_{22}^{-1}A_{21},\qquad
 f_*(z)=\det\left(\left.P_* S(z)P_*\right|_{\operatorname{ran}P_*}/(6\delta)\right).
$$
Use 1 for the empty determinant. The high inverse has norm at most $(3\delta)^{-1}$ and $\|S\|\le6\delta$. Thus $|f_*|\le1$, and at zero the nonzero spectral count gives
$$
 -\log |f_*(0)|
 \le \int_0^{6\delta}\#\{j:0<\sigma_j(D(R))\le h\}\frac{dh}{h}
 \le C V\delta^4.                                                   \tag{9}
$$
For real $z$, A09 forces at least $2e$ zeros, all in the Schur factor in the sense of nullity. The two triangular inverses in the Schur factorization have norms at most $4/3$ because the off-diagonal blocks have norm $\le\delta$. Hence each increasing singular value of $A$ is at least $9/16$ times that of $S\oplus A_{22}$. The high block is above $16u/9$ eventually. The determinant of a compression of dimension $r_0-2e$ is bounded in modulus by the product of the largest $r_0-2e$ singular values, by the exterior power norm. With increasing order this yields
$$
 \begin{aligned}
 0\le\log\frac{C_0(u;U(z))}{u^e P_{B,0}(U(z))}
 &\le\tfrac12\sum_{j=2e+1}^{r_0}\log^+\frac{16u}{9\sigma_j(S(z))}
 \ \le -\tfrac12\log|f_*(z)| .                                      \tag{10}
 \end{aligned}
$$
Use $+\infty$ for the loss at additional zeros, which also annihilate the minor. The first $2e$ zeros are removed from **both** products in the ratio. The minor uses the fixed anchor kernel and never requires a frame for the moving zero modes.

Jensen on radius four bounds the number of zeros through radius three by $C V\delta^4$ by (9). Divide out the Blaschke factors $R'(z-\zeta)/(R'^2-\bar\zeta z)$ on some radius $R'\in(2,3)$ missing the zeros on its boundary. The nonnegative harmonic negative log of the residual is bounded on $|z|\le1$ by three times its value at zero, at most $3C V\delta^4$. Each removed factor contributes at most $C+6\log\beta$ in mean on $I$, by integrating $-\log|z-\operatorname{Re}\zeta|$ over the interval of length $\beta^{-6}$. Therefore the mean loss is at most $C V\ell^{17}/\beta^2$. The same bound holds with $0$ replaced by $m$ and $u^e$ by $\max(m,u)^e$, since the singular values after the first $2e$ increase with $m$. Equivalently, at least half of $I$ has
$$
 \frac{P_{B,m}(U(z))}{C_m(U(z))}
 \ge \max(m,u)^{-e} \exp(-C V\ell^{17}/\beta^2)
$$
simultaneously for all $m\in[0,1]$. As $\ell^{17}/\beta^2=o(s)$, equations (7) and (8) give
$$
 Z^\#_{B,m}\max(m,u)^e\ge F_n^K e^{-CVs}.
$$
Pair this with (5) at $p=1$ and then $p=0,2$. For $B=0$ the same proof gives both sides with the identical $F_n^K$. Since $|\log\max(m,u)|\le\log\beta=o(Vs)$, (1) and (2) follow. All divisions used to prove the scalar inequality (10) can be restricted to the full-measure subset of $I$ where $f_*\ne0$. The original integral is unchanged on all zero strata.

## 7. A sharper one-sided comparison to the actual vacuum

For any $1\le t=o(N)$ put $v_t=\max(m,e^{-t})$, choosing $t$ eventually large. The positive mass is only a bound in the proof. Apply the **upper** cut and untwisted lower reflection of section 3 to tiles of side $N/2$ at $v_t$ with $p=1$, clip floor $e^{-t}$, and $k=\lceil C_1t\rceil$ so the operator error is $\le e^{-3t}$. It costs
$$
 \log\frac{\int p_{v_t}\,d\mu_B}{Z_{0,v_t}}
 \le C V\left[e^{-2t}+\frac{t(1+t)+1+\beta}{N}\right].
$$
The clip on each full endpoint is inactive, and on the open comparison one only needs bounded variation. The unclipping theorem [overlap_spin_pressure_dec25.md, lines 171–231](../../overlap_adjoint_20261205/overlap_spin_pressure_dec25.md), from [overlap_frequency_mass_dec20.md, lines 8–21](../../overlap_adjoint_20261205/overlap_frequency_mass_dec20.md) and [overlap_spin_limits_dec25.md, lines 29–37](../../overlap_adjoint_20261205/overlap_spin_limits_dec25.md), applies **only** at $B=0$. Its hypotheses are even sides, $\beta\le N$ and the indicated spin, with the same gauge product. Thus $\log(Z_{0,v_t}/Z_{0,m})\le C[N^3+V(1+\log t)/t]$ by monotonicity (zero when $v_t=m$). The reduced product increases with mass, so $P_{B,m}\le e^{et}p_{v_t}$. With $t=(N\log N)^{1/3}$ this gives
$$
 \boxed{\log\frac{Z^\#_{B,m}}{Z_{0,m}}\le C V N^{-1/3}(\log N)^{2/3}.} \tag{11}
$$
For $m\ge N^{-c}$ with fixed $c>0$ one can instead take $t=(c+1)\log N$ to get $C_c N^3(\log N)^2$. That improved rate does not apply at zero. The fitted family uses $m=0$ at every depth and period, so only (11) applies there.

This same argument controls **all** unnormalized minors in untwisted units. Let $W_{k,m}$ be the largest modulus of a $2k$-row undivided insertion on unit rows at a field. By unitary skew normal form it is the product of the largest $6V-k$ singular pairs. Indeed in a unitary congruence diagonalizing the skew form into two-dimensional blocks its exterior power on the complementary dimension has maximal simple-vector value equal to this product. For an upper bound one may complete an orthonormal row frame to a unitary basis and bound the squared complementary Pfaffian by the product of the largest $12V-2k$ singular values of the full matrix. A nonorthogonal row wedge only decreases the value by the volume of its parallelepiped. Thus $u^k W_{k,m}\le C_m(u)$ and $e^{-kt} W_{k,m}\le p_{v_t}$, simultaneously for $0\le k\le6V$. In particular
$$
 \frac{\int \max_k e^{-kt}W_{k,m}\,d\mu_B}{Z_{0,m}}
   \le \exp(C V N^{-1/3}(\log N)^{2/3})
 \quad (t=(N\log N)^{1/3}).
$$
This is an envelope with a degree price. It is far too large for convergence at fixed physical resolution. Equation (1) at $u=1/\beta$ gives the alternative
$\int\max_k u^k W_{k,m}\,d\mu_B \le Z^\#_{B,m}\max(m,u)^e e^{CVs}$ in each sector's own units. Neither assertion divides a coefficient by a vanishing field weight.
