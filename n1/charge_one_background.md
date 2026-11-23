# A charge-one torus connection with four adjoint zero modes

On the flat spin four-torus of side $\ell$ with periodic spinors, take the chirality and integer charge of the [chiral mass insertion](chiral_pair.md). There is a smooth $SU(2)$ connection of charge one with exactly four complex negative-chirality zero modes and zero positive-chirality modes. Its sampled links retain these multiplicities under Craig reconstruction at every sufficiently small physical spacing. The construction also supplies the strict lower inequality for two spatially separated bilinears in the compact gauge integral.

## 1. Gluing the charge into an invertible background

Start in a periodic frame at the constant connection with components $\tau(T_1,T_2,T_3,0)$, where $T_i=-\mathrm i\sigma_i/2$ are the three Pauli generators and $0<3\tau<2\pi/\ell$. Call this connection $A_0$. On constant spinors the determinant of its Dirac operator is $16\tau^{12}$. A nonzero momentum has length at least $2\pi/\ell$, while the constant perturbation has operator norm at most $3\tau$ since each $\|\operatorname{ad}T_i\|=1$. Fourier modes are invariant, so $\not D_{A_0}$ is invertible. [Constant spin matrix](constant_quartic.md)

In a coordinate ball of the torus put a self-dual charge-one BPST instanton of scale $\rho>0$. Write $s$ for distance from its center. In singular gauge its potential is the angular pure-gauge form multiplied by $\rho^2/(s^2+\rho^2)$. The angular form and its first derivatives are bounded by $C/s$ and $C/s^2$. Consequently for $s\ge\rho$,

$$
 |A_{\rho}^{\rm inst}|\le C\rho^2/s^3,\qquad
 |\partial A_{\rho}^{\rm inst}|\le C\rho^2/s^4 .
$$

In the Pauli metric the BPST action density is $48\rho^4/(s^2+\rho^2)^4$. For instance, on the fourth axis the three independent spatial curvature components and their three Hodge duals have magnitude $4\rho^2/(s^2+\rho^2)^2$. The density is rotation invariant. Its integral is

$$
2\pi^2\int_0^\infty \frac{48\rho^4 s^3}{(s^2+\rho^2)^4}\,\mathrm ds
=48\pi^2\int_0^\infty\frac{u}{(1+u)^4}\,\mathrm du
=8\pi^2,\qquad u=s^2/\rho^2 .
$$

Use a regular instanton frame at the center and the singular frame on the matching annulus. Their transition is the BPST clutching map on the three-sphere. Attaching its exterior trivial bundle to the punctured torus gives charge one, with orientation chosen so self-duality gives positive charge. Changing the connection on this glued bundle preserves the charge by Chern–Weil theory. [Belavin, Polyakov, Schwartz and Tyupkin](https://www.sciencedirect.com/science/article/pii/037026937590163X) · [Singular-gauge formula, §5](https://doi.org/10.1140/epjc/s10052-015-3529-z)

Use $A_0$ in a smooth radial gauge in the ball, so $|A_0|\le C s$ and $|\partial A_0|\le C$. Put $r=\sqrt{\ell\rho}$. Take the instanton for $s\le r$, the exterior connection $A_0$ for $s\ge2r$, and interpolate their potentials in the exterior frame by a smooth radial cutoff with derivative at most $C/r$. Fix $\rho$ small enough that $2r$ is inside the coordinate ball. On the annulus $\rho^2/r^4=\ell^{-2}$; both potentials are bounded by $C_\ell r$ and their first derivatives by $C_\ell$. The derivative of the cutoff times their difference is also bounded by $C_\ell$. Inside the annulus's inner sphere the anti-self-dual curvature vanishes. Outside its outer sphere the curvature is that of $A_0$. The resulting smooth connection $A_\rho$ therefore obeys

$$
\sup_{0<\rho\le\rho_0}\|F_{A_\rho}^-\|_\infty<\infty,\qquad
A_\rho=A_0\ \text{on the complement of }B_{2\sqrt{\ell\rho}} .
$$

Only the opposite-duality component is bounded uniformly. The interpolating connections need satisfy no field equation.

## 2. A uniform gap in the opposite chirality

There are $\rho_0>0$ and $\delta>0$ such that for every positive-chirality spinor $\psi$ of Sobolev class $H^1$ and $0<\rho\le\rho_0$,

$$
\|\not D_{A_\rho}\psi\|_2\ge\delta\|\psi\|_2 .
$$

Otherwise there are $\rho_j\downarrow0$ and unit spinors $\psi_j$ for which the left side tends to zero. The flat-torus Weitzenböck formula on $P_+$ contains only the anti-self-dual curvature. Section 1 gives

$$
\|\nabla_{A_{\rho_j}}\psi_j\|_2^2
 \le\|\not D_{A_{\rho_j}}\psi_j\|_2^2+C\|\psi_j\|_2^2 .
$$

The scalar inequality $|\mathrm d|\psi_j||\le|\nabla_{A_{\rho_j}}\psi_j|$ and the four-dimensional Sobolev inequality bound $\|\psi_j\|_4$ uniformly. On a ball of radius $d$ about the gluing point, Hölder's inequality gives

$$
\int_{B_d}|\psi_j|^2\le |B_d|^{1/2}\|\psi_j\|_4^2\le C d^2 .
$$

Every compact set away from the gluing point eventually has the same bundle and connection $A_0$. Local $H^1$ compactness and a diagonal subsequence give a strong local $L^2$ limit $\psi$ there, satisfying $\not D_{A_0}\psi=0$ distributionally. The displayed ball estimate gives $\|\psi\|_2=1$ by taking $d\downarrow0$. To test across the missing point multiply a smooth test spinor by a cutoff zero on $B_d$ and one outside $B_{2d}$, with derivative bounded by $C/d$. The extra Dirac term is bounded by $C\|\psi\|_2\|\mathrm d(\text{cutoff})\|_2\le C'd$. Hence the equation extends over the torus. Elliptic regularity contradicts the invertibility from §1. The chiral gap and the index $n_- - n_+=4$ now give $(n_-,n_+)=(4,0)$.

## 3. Sampling a fixed smooth connection

Fix one such smooth connection $A$. Sample its parallel transports on the physical lattice of spacing $a$ using arbitrarily chosen unitary frames at the vertices; the discrete vertex fibers always have frames. Small plaquettes satisfy $\|1-U(p)\|\le C_A a^2$. The real adjoint bundle reconstructed by Craig from these data is isometric to the original adjoint bundle for small $a$. In this identification its connection differs from $A$ in adjoint connection norm by at most $C_A a$ in physical units.

To prove both claims, map the true adjoint fiber at $x$ isometrically into Craig's vertex space by the map $W$ with vertex component $\phi_i(x/a)\mathcal P^A_{i\leftarrow x}$, using straight segments on the cover to the physical vertex $ai$. The weights have sum of squares one. Set $Q=WW^\dagger$. Craig's Hermitian matrix $K$ instead has blocks $\phi_i u_{ij}\phi_j$ built from normalized short link paths. On a ball of radius a fixed multiple of $a$ containing every relevant path, use a radial adjoint frame for $A$. Its connection and first derivatives obey bounds $C_A a$ and $C_A$. Each path transport differs from the identity by at most $C_A a^2$ in these frames. The derivative in $x$ of each straight transport is bounded by $C_A a$, by differentiating the segment equation with coefficients bounded as just stated. The $u_{ij}$ use fixed paths and the smooth polar map at an invertible matrix. The number of active vertices is bounded. Thus on the smaller ball where the paths are defined,

$$
\|K-Q\|\le C_Aa^2,\qquad
\|\mathrm d_x(K-Q)\|\le C_Aa,\qquad
\|\mathrm d_x K\|+\|\mathrm d_x Q\|\le C/a .
$$

A derivative of a rescaled weight costs $1/a$ in these estimates. For $\Pi$ the spectral projector of $K$ inside $|z-1|=1/2$, subtract the two contour formulas for $\Pi$ and $Q$. Their resolvents are uniformly bounded, and their difference inserts one $K-Q$ between the resolvents. A derivative of either resolvent costs at most $C/a$. It follows that $\|\Pi-Q\|\le C_A a^2$ and $\|\mathrm d_x(\Pi-Q)\|\le C_A a$. The bundle isometry onto the reconstruction is

$$
\Phi=\Pi W(W^\dagger\Pi W)^{-1/2}.
$$

Replacing $\Pi$ by $Q$ gives $W$. The Gram inverse square root and its derivative, applied near the identity, yield $\|\Phi-W\|\le C_Aa^2$ and $\|\mathrm d_x(\Phi-W)\|\le C_Aa$. All maps respect the period identifications. In the radial frame $W^\dagger\mathrm d_xW$ has norm at most $C_Aa$ since the sum of weight times weight derivative is zero. Also $\|\mathrm d_x W\|\le C/a$. Consequently the two connections $\Phi^\dagger\mathrm d_x\Phi$ and $A$ differ by at most $C_Aa$; the trace phase in Craig's real oriented block vanishes. The difference is a tensor, so these local estimates give the global bound. [Craig, Appendix A, Eqs. (144)–(152)](https://arxiv.org/html/2610.09093v1#A1.SS2)

The two physical Dirac operators now differ by a bounded multiplication operator of norm at most $C'_A a$. The positive-chirality gap persists, and the index is unchanged under the isometry. Around zero take a fixed circle enclosing no other eigenvalue of the self-adjoint operator $\mathrm i\not D_A$. The resolvent identity on that circle bounds the difference of the two zero-mode projections by $C''_A a$. The projections have four-dimensional ranges; their polar identification also differs from the inclusion by at most $C'''_A a$. Constants here may depend on the fixed $A$.

## 4. Fixed physical profiles on the four modes

In the physical $L^2$ norm a unit spinor $\psi$ corresponds to $a^2\psi(ay)$ in unit-cell coordinates $y$. For smooth $\psi$ in the fixed four-dimensional kernel, each covariant average of this rescaled spinor equals $a^2\psi(ai)$ up to a fiber identification and an error at most $C_Aa^3\|\psi\|_2$. Indeed the averaging weight has integral one, the sampling displacement is at most $13a/4$ and the covariant derivative of $\psi$ is uniformly bounded on the unit sphere of this fixed smooth kernel. Changing the connection used on such a segment by $C_Aa$ changes its parallel transport by at most $C'_A a^2$. Site frame changes preserve the Gram form. Replacing $\psi$ by the polar-identified zero mode of the reconstructed Dirac operator costs at most $C_Aa\|\psi\|_2$ in full site norm since $\|B\|\le1$.

It follows by a Riemann sum on the fixed torus that the [site Gram endomorphism $G_f$](chiral_pair.md) converges in this identification to the compression of multiplication by $f$ on $\ker\not D_A$. Its operator-norm error is at most $C_{A,f} a$ for smooth $f$. In particular the mixed trace expression for two profiles differs from its continuum value at this *fixed background* by at most $C_{A,f,h}a$. For $\psi\ne0$ in this kernel and $f$ strictly positive on a nonempty open set,

$$
\int f(x)|\psi(x)|^2\,\mathrm d^4x>0
$$

by unique continuation for the Dirac operator. The unit sphere in this kernel is compact, giving a strictly positive least Gram eigenvalue. The same proof applies independently to $h$, including disjoint supports. For all sufficiently fine lattices the two sampled Gram forms are positive definite. At fixed spacing, the chiral gap, locally constant index, strictly admissible plaquettes and both Gram inequalities persist in an open neighborhood of those links. The positive mass-lift coefficient there follows from the gapped complement and the four exact zero modes. Open sets of links have positive Haar measure. This proves the strict inequality in the compact dynamical integral. The constants controlling this smooth-background approximation depend on the connection; the integral over arbitrary admissible links requires its own estimate. [Bär and Strohmaier, unique continuation](https://arxiv.org/abs/math-ph/0004002) · [Witten, Eqs. (28)–(30)](https://arxiv.org/html/2611.05051v1#S2.SS3)

## 5. Concentration of the four modes at bounded action

Let the core radius $\rho$ now tend to zero at a fixed center $x_0$. For every fixed $d>0$,

$$
\lim_{\rho\downarrow0}\ \sup_{\substack{\psi\in\ker\not D_{A_\rho}\\\|\psi\|_2=1}}
 \int_{T^4\setminus B_d(x_0)}|\psi|^2\,\mathrm d^4x=0 .
$$

Otherwise take a sequence with positive exterior mass bounded below. On compact sets away from $x_0$ the equation is eventually the fixed equation for $A_0$. Interior elliptic estimates and the global unit $L^2$ bound give a subsequence converging strongly in $L^2$ on each such compact set. Its limit has nonzero exterior mass, finite global $L^2$ norm and solves the punctured-torus equation. The distributional cutoff argument in §2 again produces a global zero mode of $A_0$. This contradiction proves concentration for the entire four-dimensional kernel. In particular the compression of any continuous profile $f$ differs from $f(x_0)$ times the kernel identity by an operator norm tending to zero. Split the quadratic form at $B_d(x_0)$, bound it there by the modulus of continuity of $f$, then let $d\downarrow0$.

For the original continuum Yang–Mills action $S_{\rm YM}$ with Pauli metric and unit coupling, the BPST tail outside $r$ is exactly

$$
8\pi^2\frac{\rho^4(3r^2+\rho^2)}{(r^2+\rho^2)^3}
\le 24\pi^2\rho^2/\ell^2,\qquad r^2=\ell\rho .
$$

The annulus has volume at most $C r^4$ and bounded full curvature there. Removing the same ball from $A_0$ costs at most $C r^4$. Its three spatial commutators each have Pauli norm $\tau^2$. Therefore

$$
\left|S_{\rm YM}(A_\rho)-8\pi^2-\tfrac32\ell^4\tau^4\right|\le C_{\ell,\tau}\rho^2 .
$$

## 6. The same concentration on admissible lattices of bounded matched action

In unit lattice coordinates the matched action satisfies a volume-independent upper bound on the full admissible set,

$$
 S_g[U]\le C\sum_{\substack{p\\\text{elementary plaquettes}}}\|1-U(p)\|^2 .
$$

For its proof, in a unit cell bound the curvature of Craig's $\nabla^0$ and its first two covariant derivatives by $C$ times the largest plaquette deviation on a fixed neighborhood of that cell. In (145), (147), (153) and (154) of Craig's argument, every transporter defect is bounded by plaquettes in that neighborhood, and spatial differentiation acts only on the weights. These bounds give the same statement for ordinary derivatives in the local frame and hence for covariant ones. Summing squared bounds uses bounded overlap, including on the periodized cover. Put $X=\mathrm d_{\nabla^0}^*F_{\nabla^0}$. The $L^2$ norms of $F_{\nabla^0},X,\nabla^0 X$ are thus bounded by $C$ times the square root of the displayed plaquette sum; their suprema are at most $C\varepsilon$. [Craig, Appendix A.2](https://arxiv.org/html/2610.09093v1#A1.SS2)

For the shift $K_{\nabla^0}X$ in the [matched action](gauge_block.md), unitarity gives the $L^2$ and supremum estimates from those for $X$ times $\|K\|_1$. Covariantly differentiating the straight transport with both ends translated inserts one curvature contracted with the displacement $z$, integrated along the segment. This follows by commuting the parameter derivative of the transport equation with its path derivative; the endpoint connection terms give the two covariant derivatives. Taking $L^2$ norms of translates yields

$$
\|\nabla^0(K_{\nabla^0}X)\|_2
\le \|K\|_1\|\nabla^0 X\|_2
 +C\big\||z|K(z)\big\|_1\|F_{\nabla^0}\|_\infty\|X\|_2 .
$$

Both kernel integrals are finite. The quadratic contribution to the shifted curvature is bounded by $C\|K_{\nabla^0}X\|_\infty\|K_{\nabla^0}X\|_2$. The lattice convolution $L_{s,U}$ has $\ell^2$ norm at most the absolute sum of its scalar kernel, by unitarity along each path. The Pauli norm of $P(p)$ is at most $C\|1-U(p)\|$. Squaring these estimates proves the bound for both parts of $S_g$.

For edge samples of any fixed smooth $A$, the plaquette expansion in a radial frame gives a remainder bounded by $C_Aa^3$ after the curvature term of order $a^2$; this follows by integration on the plaquette with parallel transports, or directly by Taylor expansion of its four segment equations. The fundamental operator norm of a Pauli vector is half its color norm. The plaquette sum therefore tends to $S_{\rm YM}(A)/2$. First choose $\rho_j\downarrow0$, then choose nested spacings $a_j$ sufficiently small for the fixed $A_{\rho_j}$ at each $j$. This makes the absolute plaquette-sum error less than $1/j$ and the Gram errors of §4 less than $1/j$ for any fixed finite list of smooth profiles. By §5 the resulting configurations have uniformly bounded $S_g$ and charge one. For unit profiles $G_1$ tends to the four-mode identity in operator norm.

In particular for the disjoint $f,h$ of the theorem, their pointwise ratio of insertion densities on these sampled configurations satisfies

$$
\lim_{j\to\infty}\frac{w_{a_j}^{f,h}}{w_{a_j}^{1,1}}=f(x_0)h(x_0)=0 .
$$

The positive weight and all gauge factors cancel in this ratio. A translation-invariant example follows by averaging over all lattice translates of each sampled configuration. Include in the finite list a smooth nonnegative profile whose only zero is $x_0$. Its vanishing normalized one-point marginal in the limit forces both insertion sites to concentrate at $x_0$ before translation. The translation average of the normalized pair distributions then converges to uniform measure on $(x,x)$, $x\in T^4$, by uniform continuity and Riemann summation. These are explicit test configurations for a uniform estimate. They show that bounded matched action and the exact uniform one-site marginal alone permit concentration on coincident points. The probability assigned to such regions by the dynamical charge-one integral is a further question.
