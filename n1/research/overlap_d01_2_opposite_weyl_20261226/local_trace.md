# A local inverse-square estimate in the fitted massless vacuum

Issue [908](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/908), D01.2, adjoint overlap. The common parameters, inputs and notation are in [README](README.md). All local source references below use **2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250**. Write $y=x_N$, $\varepsilon=10^{-9}$, $\theta=3-2\varepsilon$, $\alpha=2\theta-4=2-4\varepsilon$,
$b=\lceil(\log y)^2\rceil$, $S=\exp((\log\log y)^2)$ and $\tau=S/\sqrt y$. Distances $\rho$ are periodic maximum distances in **lattice** units. Constants may depend on the fixed physical period $d$ and its deficit. No equality with a different spin law is used.

## 1. Claim and the undivided norm

Let $r=\dim_{\mathbb C}\ker D$, $\Pi$ its kernel projection and $E_u=\mathbf1_{[0,u]}(|D|)$. On $r=4$ let $p_{\rm red}$ be the oriented positive reduced magnitude from the mass polynomial. For a row $f$ put
$$
 H(f)=\mathbf1_{r=0}\sqrt{p_0}\, fD^{-1}
       +\mathbf1_{r=4}\sqrt{p_{\rm red}}\, f\Pi .
$$
This is a piecewise definition. No inverse is taken at $r>0$. Use the squared norm
$\|H\|_{\mu}^2=\mathcal Z^{-1}\int\|H(U)\|_2^2d\mu(U)$, with **no** Pfaffian in $d\mu$. Define $M(u)=\sup_i\|H(e_i)E_u\|_\mu^2$ on individual coordinate rows. Then, eventually at each fixed $d$,
$$
 \boxed{\quad
 M(u)\le C_d y^{2\varepsilon}(1+b)^{2\theta}
                (\sqrt{\tau}+u)^\alpha,\qquad 0\le u\le 1 .
 \quad}                                                        \tag{1}
$$
A second estimate uniform over **all** heights, proved in §5, is
$$
             \boxed{M(u)\le C_d\big(u^2+y^{-49/100}\big).}          \tag{1a}
$$
In particular $M(u)\le C_d y^{-49/100}$ for $u\le y^{-1/4}$, including $u=a\delta$ with bounded physical $\delta$. Uniformly in $i$,
$$
 \mathbb E_0 (E_u)_{ii}\le u^2 M(u),\qquad
 \mathbb E_0\big[ |D|^{-2} E_u\big]_{ii}\le M(u).
$$
The second expression is only taken on the invertible vacuum. A whole site trace costs twelve. Thus the normalized expected local mode count is bounded by $C_d(u^4+u^2y^{-49/100})$. It has a quartic upper bound for $u\ge y^{-49/200}$, with no logarithmic factor. The physical height $a\delta$ at fixed $\delta$ is far below this range. These statements do not give a quartic Wegner law there.

For the proof use the centered full-pair coefficient $P(f,e)$ of [square (1)](../overlap_adjoint_20261205/overlap_division_square_dec24.md). For a chiral first row $f$ use the partner $\bar f J_{\rm spin}$, and sum over the first coordinate $e$ of **every** spin pair of **both** chiralities and all colors and sites. Pointwise,
$$
 \|H(f)\|^2=p_0\|f\|^2+\sum_e P(f,e).                            \tag{2}
$$
On $r=0$ this is [rows (1)](../overlap_adjoint_20261205/overlap_spectrum_rows_dec25.md) and $D^{-1}(D^{-1})^\dagger=1+KK^\dagger$, $K=D^{-1}-1$. The same-chirality centered terms vanish there. On $r>4$ four slots cannot fill the kernel. On $r=4$ the top is exactly the signed determinant of those four restricted rows, times $p_{\rm red}$, by [saturation §1](../overlap_adjoint_20261205/overlap_mixed_saturation_dec25.md). If $f\Pi=0$ all terms vanish. Otherwise choose the normalized $f\Pi$ and its partner as the first kernel line in a paired row frame. In this frame the determinant on the first two rows factors out $\|f\Pi\|^2$. On the other line it is the squared norm of the projection of $e$ onto that line, by the two-by-two quaternionic determinant. Reordering whole lines has positive sign. The chiral signs of the two full pairs cancel the two signs of the kernel lines, also for $(2,2)$. The sum of these squared norms is one, since the sum including partners is two and the partners have equal norms. This includes $(4,0)$ and $(0,4)$, where the second row pair must have the **same** chirality. For nonchiral $f$ sum (2) over its two chiral parts, since both quadratic forms on the left commute with chirality. This proof uses the mod-four index and even multiplicities of [regulator §2](../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md).

## 2. Two consequences of the integrated site estimates

We use [sites (1)–(3)](../overlap_adjoint_20261205/overlap_division_sites_dec24.md), with the four-axis transfer of [measured §2, items 1–3](../overlap_adjoint_20261205/overlap_ap_measured_dec25.md) and [blocking §4](../overlap_adjoint_20261205/overlap_spin_blocking_dec25.md). The flag is the original incident plaquette test at threshold $\tau$ in [startup §1](../overlap_adjoint_20261205/overlap_occupied_startup_dec24.md). We need only two site marks, and at most one flag. For any two coordinate lines at $v,w$,
$$
 \mathcal Z^{-1}\int P(e_v,e_w)d\mu\le
 A(1+\rho(v,w))^{-2\theta},\qquad
 A=C_d y^{2\varepsilon}(1+b)^{2\theta}.                           \tag{3}
$$
Use the positive sum over colors, both radii weights one and $C_*=3$. For each mark take the largest scale $l\le N$ permitted by sites (1), zero if none. Rounding and the cap $L^N=n/(n_0d)$ cost at most $C_d(1+b)^\theta$ per mark. Separation is unnecessary for scale zero. With one extra specified flag the bound is also $C_d y^{3\varepsilon}e^{-cS^2}$ without distance decay, by taking all scales zero. This applies even if the flag coincides with a mark.

Write $\|f(v)\|\le F(v)$ with a deterministic envelope, allowing arbitrary link and history dependence. Polarize (2) **before** projecting on the spectrum. Each full-pair form is positive Hermitian in $f$ and each coordinate has (3). Cauchy–Schwarz for this form and in the integral gives, after summing over the second line,
$$
 \|H(f)\|_\mu^2\le C A\sum_{v,z}
      F(v)F(z)(1+\rho(v,z))^{-\alpha}.                             \tag{4}
$$
Indeed the convolution of two $(1+\rho)^{-\theta}$ is bounded by $C(1+\rho)^{4-2\theta}$ by summing inside half the separation of either end, the remaining region within twice the separation, and the outer doubling annuli. The $p_0$ term is diagonal. Site spin and color expansions cost a constant. If $F$ is supported on $m$ sites, each row sum on that support is bounded by $C m^{1-\alpha/4}$ by summing through $m^{1/4}$ and bounding the rest by its maximum. Thus
$$
             \|H(f)\|_\mu^2\le C A m^{1-\alpha/4}\|F\|_2^2.        \tag{5}
$$

Let $\mathcal B$ be the event of a flag within $6R$ of $i$, $1\le R\le y$. For any fixed $B>0$,
$$
              \|\mathbf1_{\mathcal B}H(e_i)\|_\mu^2
                                      \le C_{B,d}y^{-B}.           \tag{6}
$$
For each flag use the lesser of the two bounds following (3), bounded by the first to power $3/4$ and the second to power $1/4$. The distance exponent $3\theta/2>4$ is summable. The empty term uses the one-flag bound directly. Count at most $C R^4$ possible flags. The exponential absorbs every power of $y$. A small vacuum probability by itself would not give (6).

## 3. A local right inverse up to a summable error

Work in a lifted box about $i$ on $\mathcal B^c$. Use the same gauge and spin frame on all terms of a row. Right unitary changes of its target coordinates preserve its norm. Root the color frame at $i$ and translate the spin cuts away by site signs. Inside radius $4R$ choose paths from the center in increasing axis order, with signed coordinate lengths. Every transformed interior hop differs from the identity by at most $C R\tau$. Indeed appending a step in direction $j$ and commuting it backwards past the later axes crosses at most $12R$ elementary faces. A coincident inverse cancels. Each conjugated face costs at most $2\tau$ in the adjoint. This linear cost improves the rough $R^2\tau$ sufficient for [bonds §3](../overlap_adjoint_20261205/overlap_division_bonds_dec24.md). We use no restriction at all on the exterior.

Let $G$ be the infinite free inverse row at $i$ of [bonds lines 161–187](../overlap_adjoint_20261205/overlap_division_bonds_dec24.md). Its Fourier multiplier is $1-i\gamma\cdot\sin p/(\omega+k)$ with $k=-1+\sum_\mu(1-\cos p_\mu)$, $\omega^2=k^2+|\sin p|^2$. Near zero a smooth annulus of radius $s$ contributes at most $C s^3(1+s|v|)^{-5}$ by five integrations by parts. Elsewhere the symbol is smooth. Thus $|G(v)|\le C(1+|v|)^{-3}$ and $G D_{\rm free}=e_i$ by Fourier inversion. Use a cutoff $\chi$ equal to one through $R/3$, zero from $R/2$, with Lipschitz constant $C/R$, and put $g=G\chi$ in this frame. Then $\|g\|_1\le CR$. Extend by zero on the bad event when estimating a difference there.

On the good event put $B_R=e_i-gD$. We claim
$$
            \|\mathbf1_{\mathcal B^c}H(B_R)\|_\mu
             \le C\sqrt A\,(R^{-\alpha/2}+\tau R^{2-\alpha/2}).
                                                                    \tag{7}
$$
Here and below $R$ is at most $\tau^{-1/2}$ and the box lies inside a common lift after delay. We spell out the envelopes in the common original coordinates. Site rotations preserve each fiber bound.

* The free residual is the commutator row
  $\sum_zG(z)(\chi(v)-\chi(z))D_{\rm free}(z,v)$.
  On $R/8\le |v|\le R$ it costs $CR^{-4}$ per site, using the first exponential moment for $|z-v|\le R/16$ and the exponential tail otherwise. In the interior the jump is long, and outside the box the total tail is $Ce^{-cR}$ after adjusting $c$. Signed periodization adds only an exponentially small total tail. Equation (5) on $O(R^4)$ sites gives the first term of (7). A deterministic $\ell^1$ tail costs its size times $C\sqrt A$ by the triangle inequality.
* For the gauge residual, at $|z|\le R/2$ the actual minus free overlap has envelope $C R\tau\, e^{-c\rho(z,v)}$ plus a term of row sum at most $C e^{-cR}$ in deterministic envelopes. To see this, integrate the difference of the two Wilson resolvents around a common positive-spectrum contour. The uniform gap $1/\sqrt2$ and norm bound $13$ hold on the entire support. Exponential conjugation by a small multiple of distance costs less than half the contour separation, by the bounded nearest-neighbor hops. The resolvent identity inserts one hop difference. Interior hops cost $C R\tau$, with the convolution of two exponentials still exponential at a smaller rate. Every other insertion requires travel to the exterior, giving the stated row-summable tail. The finite free resolvent is the signed image sum of the infinite one, by applying the finite operator to that absolutely convergent sum. This justifies the periodization used above.
* After the $g$ multiplication the resulting principal envelope on a shell $T\le1+|v|<2T$ is at most $C R\tau T^{-3}$ for dyadic $1\le T\le 2R$, by convolution with the exponential. Outside this range the tail has exponentially small total size. Its shell cost in (5), after taking square roots, is at most $C\sqrt A\,R\tau T^{1-\alpha/2}$. The sum is bounded by $C_\varepsilon\sqrt A\,\tau R^{2-\alpha/2}$ since $1-\alpha/2=2\varepsilon>0$. This proves (7). The possibly large geometric-series constant is fixed.

## 4. Projection and consequences

On the good event the following identity holds on every rank in the definition of $H$,
$$
          H(e_i) E_u = H(B_R)E_u +
                \mathbf1_{r=0}\sqrt{p_0}\,g E_u .
$$
Indeed $D\Pi=0$. In the second term, each coordinate has $\|\mathbf1_{r=0}\sqrt{p_0}\,e_j E_u\|_\mu\le u\sqrt{M(u)}$ by normality. Use the deterministic entry envelope of $g$, of sum at most $C_gR$, in the triangle inequality. The rank-four term was retained in the first term. By (6)–(7),
$$
 \sqrt{M(u)}\le C_d y^{-2}+C\sqrt A\,R^{-\alpha/2}
                              +C_g uR\sqrt{M(u)} .
$$
Choose $R=\lfloor c_*/(\sqrt\tau+u)\rfloor$ with $0<c_*<1/(2+2C_g)$. Where this is below a fixed large minimum use (5) directly, increasing the constant. Otherwise absorb the final term. This proves (1), including its value at zero. The factor $S^{\alpha/2}$ and all fixed logarithms fit within the slack from $1/2$ to $49/100$ after delay.

There is also a full-row conclusion. At $R=\lfloor\tau^{-1/2}\rfloor$ the same identity without $E_u$, with $g=0$ on $\mathcal B$, gives
$$
 \big\| H(e_i)-\mathbf1_{r=0}\sqrt{p_0}\,g\big\|_\mu
                  \le C_d y^{-49/200}.
$$
The squared counting norm of $g$ on the good event differs from $\sum_v\|G(v)\|^2$ by $O(R^{-2})$. The bad vacuum probability is bounded by (6). Since $\int p_0\,d\mu/\mathcal Z=1$, the reverse triangle inequality and Parseval give
$$
 \frac{[m^2]Z_m}{n^4\mathcal Z}
   =3\int_{[-\pi,\pi]^4}
       \frac{|\sin p|^2}{(\omega+k)^2}\frac{d^4p}{(2\pi)^4}
         +O_d(y^{-49/200}).                                       \tag{8}
$$
Indeed the coefficient on the left before division is the integral of
$\tfrac14\sum_i(\|H(e_i)\|^2-p_0)$ by [spectral mass §§1–4](../overlap_adjoint_20261205/spectral_mass.md). A positive quartet gives $p_0(1-c^2)/c^2$ on an invertible field. Exactly four zero coordinates give $p_{\rm red}$, and higher nullities give zero in this coefficient. There are twelve slots per site. The free row is a comparison in a shrinking physical neighborhood inside a weighted error estimate. Equation (8) has no implication of a free physical limit.

In particular, counting positive quartets including multiplicity, (1) proves
$$
 \frac{1}{n^4}\mathbb E_0\sum_{0<c\le u}\frac{1-c^2}{c^2}
  +\frac{1}{n^4\mathcal Z}\int_{r=4}p_{\rm red}\,d\mu
        \le 3 M(u).                                                \tag{9}
$$
The estimate on the **sum** includes pure charged kernels. The algebra matches the first coefficient in [PR 600, (2.1)–(2.4)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/d97301a01e6d7752c8983070848995248d1d2c02/n1/research/overlap_adjoint_20261205/claude_c14_20261216/fine_tags_one_variable.md#L48-L80). Here $u=\beta_{\rm bare}^{-1/2}$ qualifies eventually on the present fit. This uses the later four-axis **site** estimates. No uniform statement on that PR's coupling interval, thermal law, higher elementary moments or fine-tag hierarchy is being made.

## 5. Removing the loss at intermediate heights

The estimate $A u^\alpha$ in (1) deteriorates at fixed $u$ as $N$ grows. We prove (1a) using the **full-row** approximation of §4, with $R=\lfloor\tau^{-1/2}\rfloor$. There is no operator norm comparison of the two global spectral projections.

Put $v=\max(u,\sqrt\tau)$. On the good box in the lifted gauge let $T_R$ take any infinite row $b'$ to $(b'\chi)$ on the finite lattice, with the same cutoff as in §3 and the corresponding frame. This map has counting norm at most one. For an infinite square summable row,
$$
       \| T_R(b'D_{\rm free})-(T_R b')D\|_2
                 \le C(R^{-1}+R\tau)\|b'\|_2 .                     \tag{18}
$$
Indeed the infinite cutoff commutator has norm $C/R$ by the two Schur sums of $C|z-w|e^{-c|z-w|}/R$. For the other difference only inputs inside radius $R/2$ occur. In the principal exponential envelope of §3 both Schur sums are $O(R\tau)$. In the remainder the input sum over $O(R^4)$ sites, even using the full tail bound on each, is exponentially small with a smaller exponent. The same reasoning handles the output outside the lift and all wrap corrections. This proves (18) without any regularity restriction beyond the edge estimates in that box.

Write $D_0(p)$ for the free multiplier and $c_0(p)$ for its scalar singular height. Use the row Fourier multipliers
$$
 \widehat G_{\le v}=e_i D_0(p)^{-1}\mathbf1_{c_0(p)\le v},\qquad
 \widehat b_j=e_i D_0(p)^{-1-j}\mathbf1_{c_0(p)>v},
                         \quad j=0,1,2 .
$$
The center is the origin in this frame. The single point $p=0$ is immaterial. By $c_0(p)\asymp |p|$ near zero, a positive lower bound away from zero and four-dimensional radial integration,
$$
  G=G_{\le v}+b_0,\qquad b_0=b_1D_{\rm free},\qquad
  b_1=b_2D_{\rm free},\qquad
  \|G_{\le v}\|_2\le Cv,\quad
  \|b_1\|_2\le C\sqrt{1+\log(1/v)},\quad
  \|b_2\|_2\le C/v .
$$
Applying (18) twice gives on the good event
$$
 \begin{aligned}
   \|g E_u\|_2
      &\le Cv + u^2\|b_2\|_2
          +C(R^{-1}+R\tau)(\|b_1\|_2+u\|b_2\|_2)\\
      &\le C\left(u+\sqrt{\tau}\sqrt{1+\log(1/\tau)}\right).
 \end{aligned}
$$
Only the **actual** $D E_u$ and $D^2 E_u$ were bounded by $u$ and $u^2$. Two applications keep the logarithm off the leading $u$. By §4 the difference from $H(e_i)E_u$ in the weighted norm, with the invertible factor $\sqrt{p_0}$ on the cutoff row, is $O_d(y^{-49/200})$. Since $\tau(1+\log(1/\tau))=o(y^{-49/100})$, squaring proves (1a).

As another consequence, for any threshold $u_N\downarrow0$ the left side of (9) tends to zero in the stated order of limits. This is uniform integrability of the **inverse square per lattice volume** including the reduced term. The proof uses the zero-mass site bound even at a flag. Compare [bulk (3)](../overlap_adjoint_20261205/bulk_spectral_limit.md), where the argument for positive mass needed $\beta_N m_N^2\to\infty$ on a different family.
