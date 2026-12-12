# Wilson supercurrent normalization and the complete weak Ward defect in a short-distance limit

Li Botao (李博滔), operator. ChatGPT GPT-6, internal AI worker /root/wilson_uv.
Issues [270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) and
[16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16),
Wilson–Majorana E09 and E11. Input main 96521ccab2fe4edeb7b144998da93f2a101f5bf7.
Use the [original conventions (1)–(5), (13), (15), (18)–(22)](../../../stage30_20261124/wilson/ward/current_and_ward.md), the [signed law](README.md) and its [simultaneous estimate](rates.md). The questions here are whether a physical row contact really resolves the current coefficients, and whether the full breaking insertion tends to zero in normalized readings including collisions with that current. The latter is proved below for elementary separated spectators in the stated ultraviolet regimes. It includes the genuine derivative of the compact-link variation, with all other terms retained via the finite Ward identity.

## 1. Gluino equation contact on the running measure

Let $p=(r,s)$, $r<s$, label any of the six planes in directions $0,1,2,3$. Use $\gamma^p=\gamma^r\gamma^s$ on these ordered planes. Put
\[
 G_{pq}(x)=\sum_{a=1}^3 F_p^a(x) F_q^a(x)/g^2,\qquad
 J_\mu(x)=\sum_{a,p} M_{\mu p}(F_p^a(x)/g)\lambda^a(x).
\]
The constant spin matrices $M_{\mu p}$ are initially arbitrary. This spans the local dimension-$7/2$ one-gluino singlets of these elementary fields since a lone differentiated adjoint has zero trace and the two-adjoint color invariant is the scalar contraction. In particular it permits mixing between all clover spin structures.

For the sequence (1) of the signed law and $m\to0$, any cubical mean of $G_{pq}$ of growing side inside the torus tends in $L^1$ of the **variation of the normalized gauge law** to $\kappa\,\delta_{pq}$, where
\[
 \kappa=3\int_{[-\pi,\pi]^4}
 \cos^2(k_1/2)\cos^2(k_2/2)
 \frac{\sin^2(k_1/2)+\sin^2(k_2/2)}
 {\sum_{\mu=0}^3\sin^2(k_\mu/2)}
 \,\frac{d^4 k}{(2\pi)^4},\qquad
 1/240\le\kappa\le 3/2.                                      \tag{1}
\]
In fact the fixed-pattern limit is the Gaussian (10) of that proof with the four translated leaves giving multiplier $(1+e^{-ik_r})(1+e^{-ik_s})/4$. The squared modulus and the curl projection give (1), the off-diagonal means vanish by reflecting one unshared axis, and the upper bound drops the cosines and permutes axes. On $\pi/3\le |k_1|,|k_2|\le2\pi/3$ the two cosine squares are at least $1/4$, the quotient at least $1/5$, and the volume fraction is $1/9$. Products are uniformly integrable by §6 of the signed law. For a fixed cube of side $M$ its mean absolute deviation therefore converges to the Gaussian one. The variance there is at most $C/M^4$. Indeed the two cross pairings of a quadratic Wick covariance each give products of two Fourier coefficient sequences of bounded multipliers. Their absolute sums are bounded by Parseval and Cauchy–Schwarz. Tile the larger cube by translates of this cube. Translation invariance of the actual variation measure and the triangle inequality bound its mean deviation by the fixed-cube one plus $CM$ divided by the large side for uncovered strips. Let $N\to\infty$ and then $M\to\infty$. The same proof works with a growing rectangle in any subset of axes using the restricted absolutely summable sequence.

In particular one may multiply the averaged error by an arbitrary single gauge spectator $h$ of absolute value at most one, even depending on the cutoff, before signed expectation. The same holds for compact continuous test-weighted averages on a scale growing inside the torus, by approximating the test by steps on finitely many cubes and using the uniform first moment. The spectator in this assertion is common to the entire sum.

The right equation probe at $y$ obeys exactly
\[
 \left\langle h J_\mu(x)
  \left[\sum_a (F_q^a(y)/g)(D_W\lambda)^a(y)\right]^T\right\rangle
   =\delta_{xy}\sum_p M_{\mu p} C^{-1}\langle h G_{pq}(x)\rangle .
                                                               \tag{2}
\]
Indeed (13) of the Wilson input gives $C^{-1}$ with the equation row first. Exchanging odd rows transposes and negates it, giving $-(C^{-1})^T=C^{-1}$. This is a Berezin polynomial identity on the whole compact integral. No inverse on any singular field is needed. Delta is continued antiperiodically where required.

Use the physical variation (15) on the principal Wilson kinetic derivative. For a commuting parameter $\xi$ the one-gluino normalization is
\[
 \xi^T C J_\mu=\sum_a (Q_\xi\lambda^a)^T C\gamma_\mu\lambda^a,\qquad
 Q_\xi\lambda^a=-\sum_p\gamma^p(F_p^a/g)\xi .                 \tag{3}
\]
The derivative coefficient is one, since differentiating the quadratic in (17) combines the two halves and the odd symbol of $D_W$ is $i\gamma_\nu\sin k_\nu$. By $(\gamma^p)^T C=-C\gamma^p$, probing the difference in (3) gives
\[
 \sum_p(M_{\mu p}-\gamma^p\gamma_\mu)\langle G_{pq}(0)\rangle=0
\]
for $h=1$, all $\mu,q$, with the invertible spin factors removed. The matrix of means tends to $\kappa I_6$, so for all sufficiently large $N$ the unique solution is the original $S_\mu/g$ and the inverse norm tends to $1/\kappa$. The averaged limiting coefficients have the same uniqueness with spectators of nonvanishing mean by (1). This reads the coefficient of the lattice contact. The dimensions $7/2$ and $9/2$ give a factor of inverse spacing to power four even after integrating the collision. It is no assertion of a finite coincident physical distribution for the unsubtracted equation probe. The independent weak contact test in §5 below uses separated external fields instead.

## 2. A second order of limits with all curvature powers

There is a supplementary unrestricted version at even fixed $N\ge4$, $g\downarrow0$, any real $m(g)\to0$, followed by $N\to\infty$ at fixed lattice patterns. All degrees including arbitrary uncapped clovers are allowed in this order. We specify the transfer from the [flat-holonomy proof, §§1–4](../../graded_1212/ward/central_holonomies.md) and its [coefficient calculation](../../graded_1212/ward/coefficient.md). Only their gauge geometry is used.

The gauge weight there after removing its constant peak and setting the collar identically one is exactly $e^{-S_W/g^2}$. In particular the action Hessian, the codimension $9V-3$ of the noncentral flat locus, the sixteen central seam choices and the normalized Haar density are identical. Every Wilson Berezin numerator with a fixed number of rows has a uniform bound for this **fixed** torus and $|m|\le1/2592$ by compactness and polynomiality. With $j$ scaled clovers the bound is $C_{N,j}(1+\sqrt{S_W}/g)^j$. Thus the noncentral contribution is bounded in absolute value by $C_{N,j}g^{9V-3}$ in the cited normal charts. This includes any zeros and sign changes there.

In a central chart the rescaled transverse field $v$ contributes $g^{9(V-1)}$ and the constant modes contribute $g^6dr/r$ for $\sqrt g<r<\delta_0$ by (2)–(4) of that calculation, with $\delta_0$ a fixed small chart radius. The part below $\sqrt g$ costs at most $C_{N,j}g^{9V-3}$ as well. In the main part, the rescaled constant commutator is
$n\times(t_iw_j-t_jw_i)+(g/r^2)w_i\times w_j$ with $t_m=1,w_m=0$ for the longest column label there. The bound by a fixed polynomial in $|v|,|w|$ times $\exp[-c_N |v|^2-cV|w|^2]$ remains valid by the Wilson minor bound. Writing $r=\delta_0(\sqrt g/\delta_0)^s$ gives $dr/r$ of absolute mass $\log(\delta_0/\sqrt g)\,ds$, and $r,g/r^2\to0$ at every $0<s<1$.

The Wilson operator at the center is free with its thermal seam intact, since center signs act trivially on the adjoint. In (12) of the signed law the only possible zero is $k=0$, absent at $k_0=(2j+1)\pi/N$. In fact $W$ is strictly positive here. The original Pfaffian at the center therefore tends to $P_0(1)>0$. Each minor tends by continuity to this same value times the Wick coefficient with **positive** $D_W^{-1} C^{-1}$, evaluated at the free massless operator. Dominated convergence with the Haar, transverse and constant factors of the cited coefficient calculation gives exactly
\[
 \lim_{g\downarrow0}\frac{Z_{m(g)}}{g^{9V-3}\log(1/g)}
 =\frac{256\pi^6 V^{3/2}(2\pi)^{9(V-1)/2}}
 {(16\pi^2)^{3V+1}(\det'\Delta)^3}\ P_0(1),                   \tag{4}
\]
where $\Delta$ is the positive scalar periodic lattice Laplacian and the prime omits its constant mode. The lattice Wilson normalization here has no additional peak factor.

The transverse curvature in that ratio is the projected periodic Gaussian curl. The extra constant curvature has squared length with $k$th moment $V^{-k}\prod_{j=0}^{k-1}(6+2j)$ by the conditional six-dimensional Gaussian in §4 of the cited proof. It disappears in every fixed moment. The periodic curl sums converge to (10) of the signed law. For the free spinor the norm is bounded by $C/|k|$ near zero. The shell $j/N\le |k|<(j+1)/N$ contains at most $C(j+1)^3$ points by enclosing each in its momentum cell. The temporal half-shift bounds the sum divided by $V$ inside radius $\epsilon$ by $C(\epsilon^3+N^{-3})$. Hence all free entries and their finite Wick products converge with the stated sign. Adjoint paths have the identity limit in the central frame. No uniformity in the first limit of (4) is required.

## 3. Separated kernels

In either order evaluate the elementary fields at sites $[R x]$ (componentwise integer parts) with factors
\[
 R^2 F/g,\qquad R^{3/2}\lambda,\qquad R^{7/2}S/g.
\]
In the running order one may use the [simultaneous scale](rates.md), or first take the local limit, remove any curvature projections and then dilate. In the fixed-torus-first order take (4), remove the torus and then dilate. Arbitrary finite products at distinct macroscopic points, with all colors contracted in singlets via fixed paths at each $R$ (length $O(R)$ in the simultaneous estimate), converge to ordered Wick products with kernels per color
\[
 G(x)=1/(4\pi^2|x|^2),\qquad
 \langle A_\mu(x) A_\nu(y)\rangle=\delta_{\mu\nu}G(x-y),\quad F=dA,\qquad
 \langle\lambda(x)\lambda(y)^T\rangle
     =-\gamma_\rho\partial_\rho G(x-y)C^{-1}
     =\gamma_\rho\partial_\rho G(x-y)C.                       \tag{5}
\]
The auxiliary potential specifies the curvature covariance only. $S_\mu=\sum_a:\gamma(F^a)\gamma_\mu\lambda^a:$ in this limit. There is no internal contraction in this product. Other composites at separate base points are allowed if one subtracts internal contractions by the finite free-lattice Wick expansion before dilation.

For the derivative assertion use the dyadic argument of [§3 of the kernel calculation](../../graded_1212/tangent.md) with the Wilson multiplier (12) of the signed law. For $k=r u$ on a rescaled annulus the pair multipliers times $r$ for spinors and one for curls have smooth limits $-i\gamma\cdot u\, C^{-1}/|u|^2$ and the double curl of $\delta_{\mu\nu}/|u|^2$. Each extra difference divided by $r$ has a smooth derivative limit too. Integrating by parts $M$ times bounds the annular Fourier coefficients at displacement $z$ by
$C_M r^d(1+r|z|)^{-M}$ with $d=3,4$ respectively plus the number of differences. After multiplication by $R^d$, the tails $Rr<\epsilon$ and $Rr>L$ on compact separated sets are bounded by $C\epsilon^d$ and $C_M L^{d-M}$ for $M>d$. The intervening smooth integral converges by $k\mapsto Rk$. This proves uniform convergence away from coincident points with any fixed finite number of scaled differences. Products follow by the exact difference rule $(fg)_+-fg=(f_+-f)g_++f(g_+-g)$.

Expanding $\gamma^{\rho\sigma}\gamma^\mu$ as in (12) of the original current identity yields, on this separated domain,
\[
 \partial_\mu S_\mu
 =\tfrac12\gamma^{\rho\sigma\mu}:(\partial_\mu F_{\rho\sigma}^a)\lambda^a:
 -\gamma^\nu:(\partial_\mu F_{\mu\nu}^a)\lambda^a:
 +:\gamma(F^a)\gamma_\mu\partial_\mu\lambda^a: .
\]
The first term vanishes since two derivatives in the curl commute. For a second curvature the longitudinal term in the second contraction cancels by the same symmetry, and $-\Delta G=\delta$ has no separated support (here $\Delta$ is the continuum sum of second derivatives). The third contracts to $-\Delta G\, C^{-1}$. Hence the divergence vanishes for every allowed ordered pairing, in all four components and both Weyl sectors.

## 4. Convergence through collisions with the current

Take an ordered external word of elementary fields at pairwise distinct points $y_i$. Positions may also be smeared with compact tests separated from each other. The current position $x$ can coincide with any of them. In the simultaneous order, with a smooth compact current test, the error bound in [rates (1)](rates.md) is uniform all the way to these collisions. When using capped longer words leave the current itself uncapped. In the other orders apply the local comparison at each fixed $R$ before taking the sums. It suffices to prove the distributional assertion on the free infinite lattice.

Use a partition of unity into disjoint small neighborhoods of the external points and the remaining region. In a neighborhood of one row only the contraction with that row can be singular in $x$. The other factors and all their needed scaled differences converge uniformly by §3. For a spinor pair the scaled kernel is bounded by $C R^3(1+|z|)^{-3}$, hence its mass in a ball of radius $\epsilon$ in scaled units is at most $C(\epsilon+R^{-1})$ by summation with cell volume $R^{-4}$. It converges locally in the distributional sense by (5).

For a curvature pair write its lattice covariance as two differences of the scalar kernel of symbol $[4\sum\sin^2(k_\mu/2)]^{-1}$, averaged over the four leaves at each end. The latter scalar kernel multiplied by $R^2$ is bounded by $C R^2(1+|z|)^{-2}$ by the same annuli with $d=2$, and has mass at most $C(\epsilon+R^{-1})^2$ there. A difference at the second endpoint is a reversed difference of the displacement. Transfer both scaled differences by discrete summation by parts onto the test times all remaining factors. The two reversed signs for the integration are exactly those of ordinary distributional differentiation and the second-endpoint reversal gives $\partial_y=-\partial_x$ on $G(x-y)$. The finite leaf shifts vanish after scaling. The compact supports, uniform second-difference convergence of the smooth factors, and the scalar mass bound give the double distributional derivative of $G$. This fixes the entire contact prescription by the actual lattice limit. There is no multiplication of two singular kernels in the current variable. The argument gives no such conclusion for a collision with a composite external row.

## 5. Transformation, uniqueness and the original breaking term

For the class in §4 the limiting current satisfies
\[
 -\int(\partial_\mu\xi)^TC\,\langle S_\mu(x)O\rangle\,d^4x
 =\langle Q_\xi O\rangle,\quad
 Q_\xi\lambda^a=-\gamma(F^a)\xi,\quad
 Q_\xi F_{rs}^a=
 \partial_r(\lambda^{aT}C\gamma_s\xi)
 -\partial_s(\lambda^{aT}C\gamma_r\xi).                       \tag{6}
\]
Indeed the differentiated spinor covariance is $+\delta C^{-1}$ and the coefficient $\xi^T C\gamma(F) C^{-1}=-(\gamma(F)\xi)^T$. For the other pairing,
\[
 \langle-\partial_\mu F_{\mu\nu}(x)F_{rs}(y)\rangle
 =(\delta_{\nu s}\partial_{y_r}-\delta_{\nu r}\partial_{y_s})\delta(x-y).
\]
Here $-\partial_\mu F_{\mu\nu}=-\Delta A_\nu+\partial_\nu\partial_\mu A_\mu$, and the last two longitudinal derivatives give opposite copies of $\partial_\nu\partial_{y_r}\partial_{y_s}G$. The derivative acts on the full remaining coefficient $\xi^TC\gamma_\nu\lambda=\lambda^TC\gamma_\nu\xi$. Hitting a gluino crosses the preceding odd rows, and hitting a curvature moves the remaining gluino across exactly the preceding odd rows. This proves the graded Leibniz signs without changing the order in (21) of the Wilson input.

This also tests uniqueness independently of (2). Use the singlet $\sum_a\lambda^a(y)F_q^a(z)$, $y\ne z$, and subtract two solutions with the same physical shift. With $N_{\mu p}=M_{\mu p}-\gamma^p\gamma_\mu$, the term of homogeneity $-4$ near $y$ in their divergence difference is
\[
 -3\sum_{\mu,p}\langle F_p^1(y)F_q^1(z)\rangle
       N_{\mu p}\gamma_\rho\partial_\mu\partial_\rho G(x-y) C^{-1}.
\]
It vanishes as a distribution, including its delta, by testing with $\varphi((x-y)/\epsilon)$ and sending $\epsilon$ to zero. Replacing the smooth curvature factor by its value at $y$ costs at most $C_\varphi\epsilon$, since the spinor is locally integrable of degree $-3$, the smooth difference is bounded by $C\epsilon$, and the test derivative costs $\epsilon^{-1}$. For $z-y$ along direction zero the curvature covariance is diagonal with entries $1/(\pi^2|z-y|^4)$ on spatial planes and their negatives on temporal planes. Indeed the Hessian of $G$ has diagonal $(-2+8\delta_{\mu0})/(4\pi^2|z-y|^4)$ there and each plane entry is minus the sum of the two corresponding derivatives. Thus each $p$ is resolved. Fourier transformation away from zero gives $-k_\mu k_\rho/|k|^2$ for the Hessian. Taking $k$ along each axis forces $N_{\mu p}\gamma_\mu=0$ without summing $\mu$, hence $N_{\mu p}=0$. This is uniqueness in the displayed clover family. Identically conserved divergences of antisymmetric tensors would be invisible to (6). A singlet polynomial of dimension $5/2$ with one gluino would need a lone differentiated adjoint, whose trace vanishes.

Finally use the **actual** $Q$ and $B$ of (15), (19)–(21) of the Wilson input. In the fixed-$N$-first order let $O_R$ be any elementary singlet word of §4 with the scaling factors of §3. In the running order allow any number of gluinos and **at most one external clover**, all uncapped. Put $\xi_x=R^{1/2}\xi(x/R)$ for smooth compactly supported commuting $\xi$, continued antiperiodically beyond a fundamental patch. Then in the specified orders, including the simultaneous scale,
\[
 \boxed{\displaystyle
 \lim\sum_x R^{-4}\xi(x/R)^T C\,
       \langle R^{9/2}B(x) O_R/g\rangle=0 .}                  \tag{7}
\]
To prove this, divide the finite identity (21) by $g$. The left side tends to the left side of (6) by §4 since $R\partial^c \xi(x/R)$ and its first two scaled differences converge to the corresponding derivatives. It remains to verify the variation of the whole external word.

* On a gluino, $Q_{\xi_{\rm cell}}R^{3/2}\lambda=-\gamma(R^2 F/g)\xi$ exactly. This produces at most two uncapped curvatures in the running case.
* On a clover, at identity links a positive edge contributes $g$ times the average of its two endpoint values $\lambda^T C\gamma_\nu\xi_{\rm cell}$ and an inverse edge contributes its negative. Differentiating $U_p-U_p^{-1}$ gives twice the sum, so the $1/8$ gives the four-leaf average. Writing $l_\nu(x)=(R^{3/2}\lambda_x)^T C\gamma_\nu\xi(x/R)$ and $\bar l_\nu(x)=[l_\nu(x)+l_\nu(x+\nu)]/2$, the result for the scaled clover at this coefficient is
\[
 \frac14\sum_{b=0,-r,-s,-r-s} R\big[
 \bar l_s(x+b+r)-\bar l_s(x+b)
 -\bar l_r(x+b+s)+\bar l_r(x+b)\big],
\]
where $r,s$ in site arguments denote the corresponding unit steps. Each difference has its separated kernel limit by §3. At the actual links use the differentiated coefficients at the end of [the simultaneous estimate](rates.md), with the explicit powers of $R$ outside the estimate. The $g$ in the edge variation cancels $1/g$ exactly. At fixed $N$ first, the central chart gives the same identity coefficients because center signs cancel around each plaquette. Thus this part tends to the second transformation in (6).
* Differentiating a transport inserts the two endpoint gluino contributions times $g/2$ at every occurrence, with the adjoint generators and signs prescribed by differentiating the inverse. There are at most $C R$ such terms in the simultaneous order. They are bounded by $g$ times a fixed power of $R$ using (7) of the signed estimate, §2–3 there for the bad set, and the bounded first moment of the one possible external clover. This tends to zero since $g=2/\sqrt\beta$, $R=\lfloor\exp(\sqrt{\log T})\rfloor$, $T\le\beta$. In the fixed-$N$ order the same factor goes to zero before dilation by the integrable bounds in §2. For the iterated running order take each path fixed at its given $R$ first.

These actions have the ordered signs of the finite derivation. Therefore the actual $\langle Q_{\xi_{\rm cell}}O_R\rangle$ tends to the right side of (6), proving (7). This is weak convergence against each specified test, including the collision terms. It treats the combined breaking polynomial containing the Wilson, product, Bianchi, force, mass and split cubic contributions. It does not resolve those terms separately. Neither the physical mass trajectory nor finite interacting mixing nor common macroscopic estimates for arbitrary coincident spectator products have been established.
