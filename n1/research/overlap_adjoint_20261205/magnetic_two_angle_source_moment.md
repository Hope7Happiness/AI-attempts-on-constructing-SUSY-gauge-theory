# The sharp two-angle source moment on a noncommuting magnetic tube

Issue #305, C14, adjoint overlap. Li Botao, operator. OpenAI Codex, independent calculation __source_review__. Use the three-flux thermal field of [the magnetic obstruction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/08f110a931964c632b461b592e1fc1d254c34900/n1/research/overlap_adjoint_20261205/magnetic_holonomy_fractional_obstruction.md) and the original chart, normalization and 24-dimensional Schur determinant of [the temporal estimate](magnetic_temporal_source_moment.md), input blob __0d06b248707cd224eb85777f8478cc269efdb233__. On $N=32b$, $b=3^j$, let $p$ denote the original massless Pfaffian, $T_b$ the nonnegative complete terminal source of fixed physical rank $r$, and $d\mu_\beta$ the original gauge weight with chart Haar Jacobian. Set $z=(\alpha_3,\alpha_4)$.

There exist fixed $h,d,c>0$ such that the following holds uniformly at all sufficiently fine cutoffs. Integrate $z$ on $[-h,h]^2$ at every fixed $|\alpha_1|,|\alpha_2|\le d$ and every allowed transverse coordinate with $\|y_\ell^\parallel\|\le c/N$, $\|y_\ell^\perp\|\le c/[N\sqrt{1+\beta+\log N}]$ in the original marked-link chart. These are full-dimensional tubes of positive Haar measure. Write $\mathbb P_{\rm fib}$ for the probability obtained by integrating $p\,d\mu_\beta$ on this square and dividing by its integral. Then
$$
 \mathbb P_{\rm fib}\{T_b/p>t\}\le C_r\min(1,t^{-7/6}),\qquad
 \int (T_b/p)^{1+\eta}\,d\mathbb P_{\rm fib}\le C_{r,\eta}
       \quad (0<\eta<1/6).                                            \tag{1}
$$
All spinors, zero-mode-saturated coefficients and noncommuting fluctuations in the chart are retained. The strong endpoint fails on the central fiber at each sufficiently fine cutoff. For every measurable event $A$ contained in the tube, the unrestricted vacuum partition $Z_0$ and its gauge probability $\mathbb P_0$ obey
$$
 \frac1{Z_0}\int_A T_b\,d\mu_\beta\le C'_r\mathbb P_0(A)^{1/7}.         \tag{2}
$$

### Uniform analytic family on the two-angle plane

Keep the fixed central orthogonal projection onto the 24-dimensional kernel and the complementary projection from the temporal calculation. At the central field $\sigma_{25}(D)\ge g/N$ and the normal overlap $D$ has zero off-diagonal blocks in this decomposition. On a fixed complex ball in $z$, the contour representation of the Wilson sign gives
$$
 \|D-D(0)\|\le C(|z|+d+c)/N .
$$
Here $D(0)$ denotes the field with all deviations zero. Both forward and inverse spectator transporters are holomorphic exponentials, and the norm bound follows by one resolvent subtraction on the fixed gapped Wilson contour. Take the ball small enough that the change is at most $g/(16N)$ even on a slightly larger closed ball. The complementary block $D_{22}$ then has inverse norm at most $2N/g$. Use exactly
$$
 S=D_{11}-D_{12}D_{22}^{-1}D_{21},\qquad f(z)=\det(NS(z)).
$$
The central family $f_N(z)$ varies both spectator holonomies with all other deviations zero. On the complex ball $\|NS\|\le C_g$, and the two Schur matrices differ in scaled norm by at most $C_g(d+c)$: the difference of the middle inverse costs $C_g N(d+c)$ between off-diagonal factors costing $C_g/N$ each. Hence $|f|,|f_N|\le C_g$ and $|f-f_N|\le C_g(d+c)$ by determinant multilinearity in 24 slots.

On the real central plane the two charged spectator sine bounds and the neutral thermal gap give $\sigma_{\min}(D(z))\ge c_1 |z|/N$ for $z\ne0$. The central Schur matrix at $z=0$ vanishes and its scaled norm is at most $C|z|$ there and nearby by the perturbation estimate. Compressing $D(z)^{-1}$ gives $S(z)^{-1}$, and consequently
$$
 c_2 |z|^{24}\le |f_N(z)|\le C_2 |z|^{24}.                            \tag{3}
$$
All constants are independent of $N$. On the entire real perturbed square the same source computation gives
$$
 c_3 |f(z)|^{1/2}\le \rho(z):=p/G_3\le C_3 |f(z)|^{1/2},
 \qquad 0\le\rho\le1,\qquad T_b\le C_r G_3,                           \tag{4}
$$
where $G_3=p_{1/N}^3p_{\sqrt3/N}/p_{\sqrt2/N}^3$ uses the original positive scalar masses. Indeed the triangular factors in the Schur elimination have bounded norms and inverse norms. The first 24 singular values of the diagonalized matrix are those of $S$. Each of their compensated squared-mass factors lies between fixed multiples of $N^{-2}$, while the total logarithmic compensation from the remaining slots is bounded by the four-dimensional count and the sixth-order cancellation. The proof uses the size of the full real perturbation, which is still $C/N$ on the two-angle ball. [Temporal Schur and compensation estimate](magnetic_temporal_source_moment.md)

### The real two-dimensional sublevel estimate

To apply a theorem for real functions directly to this complex determinant, set $F(z)=f(z)\overline{f(\bar z)}$ and $F_N(z)=f_N(z)\overline{f_N(\bar z)}$. These are holomorphic on the complex ball, nonnegative on its real plane, and satisfy $\|F-F_N\|_\infty\le C_g(d+c)$ there. By (3), on the real central plane $c_4|z|^{48}\le F_N(z)\le C_4|z|^{48}$.

I use Karpushkin's stability theorem for two-dimensional real sublevel volumes. If a real-analytic germ has growth index $j$ and logarithmic multiplicity $p'$ at a critical zero, then on a sufficiently small fixed real disk its sublevel area under every sufficiently small holomorphic sup-norm perturbation on the corresponding closed complex ball, real on the real disk, is bounded by $C t^j|\log t|^{p'}$ for small $t>0$. Both the real disk and $C$ are uniform for that perturbation neighborhood. The source is V. N. Karpushkin, *Uniform Estimates of Volumes*, Proc. Steklov Inst. Math. **221** (1998), 214–220. In the Russian original, see Definition 1.2 and Remark 1.1 on p. 226, Theorem 2.3 on p. 227, and the two-dimensional identification of the non-Morse volume and oscillation pairs on p. 225. The germ below has vanishing Hessian. Greenblatt, §1, displayed theorem (1.3), p. 2, states the complex-neighborhood perturbation hypothesis directly. [Karpushkin](https://www.mathnet.ru/eng/tm/v221/p225) · [Greenblatt, theorem (1.3)](https://arxiv.org/pdf/0906.1797#page=2)

Uniformity over cutoffs requires an additional compactness argument. On the closure of a fixed smaller complex ball the family $F_N$ has compact closure in the sup norm, by the common bound on the larger ball and Montel's theorem. Every limit $F_*$ remains holomorphic in the interior, real on its real plane, and obeys the same two-sided bounds by $|z|^{48}$. Its leading real homogeneous Taylor polynomial $P_{48}$ therefore has degree precisely 48 and satisfies $c_4\le P_{48}(\omega)\le C_4$ on the real unit circle. On each sufficiently small disk the rescaling $z=t^{1/48}v$ in the sublevel area yields
$$
 \lim_{t\downarrow0}t^{-1/24}|\{F_*<t\}|
 =\tfrac12\int_0^{2\pi}P_{48}(\cos\theta,\sin\theta)^{-1/24}\,d\theta .
$$
Indeed the rescaled sets stay in a fixed ball and their indicators converge away from the radial boundary $P_{48}(v)=1$, which has area zero. Thus the index for every limiting germ is $1/24$ with logarithmic multiplicity zero.

For each germ in this compact closure choose the radius, sup tolerance and constant of Karpushkin's theorem on an inner ball. The neighborhoods with *half* these tolerances are relatively open in the common sup topology and cover the closure. Choose a finite subcover. Take $[-h,h]^2$ inside all finitely many real disks and $C_g(d+c)$ less than the smallest remaining half tolerance. Applying the theorem in the covering neighborhood of the given $F_N$ now gives $|\{z:F(z)<t\}|\le C t^{1/24}$ on the square, with one constant for every original conditioned field and every sufficiently large $N$. The real identity $F=|f|^2$ and (4) give
$$
 |\{z:\rho(z)<t\}|\le C t^{1/6}\qquad(0<t\le1).                      \tag{5}
$$
In particular the vacuum-null locus on each square has area zero. On the outer square region $h/2\le\|z\|_\infty\le h$, (3) and the sup perturbation bound give $\rho\ge t_0>0$ after a further fixed decrease of $d,c$.

### Haar weight, compensation and the endpoint

The density $G_3\,d\mu_\beta$ in $z$ is between fixed multiples of $C_{N,y}\exp(L_3z_3+L_4z_4)\,dz$ for some positive factor and real slopes depending on the conditioned field. Here is the two-coordinate Hessian check. Scale all off-Cartan generators by $s\in[0,1]$. At $s=0$ the fundamental faces are independent of both spectator holonomies. Each massive log Pfaffian is periodic in each angle by a diagonal large gauge transformation. All ordered fifth angle derivatives are bounded uniformly: each distributed angle derivative costs $C/N$ per order in the stencil and the gapped contour, and every differentiated trace has at most five massive inverses. The count $A(1+Nt)^4$ across the entire real period and $m\ge1/N$ bound the fifth inverse trace by $CN^5$; for $l\le4$ inverses the corresponding trace is at most $CN^4(1+\log N)$. Terms of total derivative order five thus have bounded trace by Schatten Hölder. The count holds throughout the period by a bounded $C/N$ perturbation of the smooth central overlap. For either Hessian index pair, differentiate three more times in an angle already present in that mixed derivative. Successive periodic antiderivative estimates bound the Hessian, because these derivatives have zero mean in that angle.

Let $e=\max_\ell\|y_\ell^\perp\|$. Conjugation by the same diagonal spin-color group rotation at every site sends $s$ to $-s$, so the first $s$ derivative vanishes at zero. For $i,j\in\{3,4\}$ the mixed derivative $\partial_i\partial_j\partial_s^2\log G_3$ costs $CN^2e^2(1+\log N)$ by the same trace bound with at most four massive inverses and differentiated operator factors of total cost $CN^{-2}e^2$. For the log gauge weight the same derivative costs $C(1+\beta)N^2e^2$ by the four links in each face, bounded log collar derivatives near identity, and $6N^4$ faces. Taylor's integral remainder in $s$ gives a uniform full Hessian at $s=1$ by the specified off-Cartan width. The marked Haar Jacobians are independent of both angles by right translation. Taylor expansion on the fixed square proves the stated affine-exponential comparison, without bounding its slope. [Marked-coordinate Hessian calculation](thermal_resonance_noncommuting_fibers.md) · [Magnetic transfer and positive masses](magnetic_temporal_source_moment.md)

Let $Z_{\rm fib}=\int p\,d\mu_\beta$ on the square. The corner with each coordinate of the sign favored by its slope and absolute value in $[h/2,h]$ has area $h^2/4$, has $\rho\ge t_0$, and its exponential density is everywhere at least the maximum exponential density on $\|z\|_\infty<h/2$. For $0<t<t_0$ the sublevel event lies in this inner square. Its vacuum mass has an extra factor $\rho\le t$, so dividing by the corner lower bound for $Z_{\rm fib}$ and using (5) gives
$$
 \mathbb P_{\rm fib}\{\rho<t\}\le C t^{7/6}.
$$
Increasing $C$ includes $t\ge t_0$. Since $T_b/p\le C_r/\rho$ almost everywhere, this proves the first assertion of (1). Tail integration then proves the second: the large-$t$ integral of $t^{\eta-7/6}$ is finite precisely for $\eta<1/6$.

On the central diagonal fiber, $\rho$ is bounded above and below by positive multiples of $|z|^{12}$, and $T_b/G_3$ has a positive lower bound near $z=0$ at each fixed cutoff by detection of all 24 zero modes. The real gauge density and $G_3$ are strictly positive continuous there. The lower test for the strong moment is the radial integral of $w^{1-12\eta}$, divergent for $\eta\ge1/6$. At the same fixed cutoff the conditional tail is bounded below by a positive multiple of $t^{-7/6}$ for large $t$, by integrating $|z|^{12}$ on a disk of radius $c_N t^{-1/12}$. That lower constant may depend on the cutoff. Fatou's lemma also precludes an essentially uniform *strong* endpoint constant on noncommuting data approaching the central fiber.

Finally integrate the first bound in (1) over the remaining chart coordinates with their vacuum marginal in units of $Z_0$. Its integral is at most one, since this restricts the original measure to the tube. For $A$ in the tube, tail integration with $a=\mathbb P_0(A)$ bounds $Z_0^{-1}\int_A T_b\,d\mu_\beta$ by $\int_0^\infty\min(a,C_rt^{-7/6})\,dt=7C_r^{6/7}a^{1/7}$, also at $a=0$ by the fiberwise null-set assertion. This proves (2); bounded original terminal words have the same estimate up to their fixed top-envelope factor. The measure on the complement of the tube and its contribution to C14 remain open.

Signed by OpenAI Codex, independent calculation __source_review__.
