# Retuning the mean quaternionic Weyl entry under the true hard measure

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, derivation. Take the four-parameter [Gaussian-dressed thermal family](gaussian_neutral_subphysical_pole.md) near its finite-cutoff neutral crossing, with $N=32b$, $V=N^4$, $\beta=3\log N/\pi^2$. At each center fix the links of any predetermined spanning tree to their central transports and vary the other links in fundamental Haar balls of radius $c/N$, for small fixed $c>0$. The original gauge and hard density on this chart is $p_h\,d\mu_\beta$, where $p_h$ is the product of square roots of the singular values above the isolated quartet. Use its normalized expectation. Let $z=2N\sigma_{\min}(D)$, $p_0$ be the massless vacuum density, $Y$ the centered quadratic source and $T_b$ the full terminal density.

For every sufficiently large cutoff there is a center in the same fixed smooth parameter ball at which the four real components of the noisy low Weyl entry have zero hard expectation. On its raw tree chart the mean of $z^2$ under the hard law is at most $C/V$. There is a gauge-invariant subset of its gauge saturation carrying at least half the raw chart hard mass on which
$$
 \min_{F=Y,T_b}\frac{\int F\,d\mu_\beta}{\int p_0\,d\mu_\beta}\ge c'V.
                                                                          \tag{1}
$$
On the **entire saturation** $S_c$ of this retuned tree chart one has
$$
 \min_{F=Y,T_b}
 \frac{\int_{S_c} F\,d\mu_\beta}{\int_{S_c}p_0\,d\mu_\beta}
 \ge \frac{c'V}{(1+\log N)^2}.                                           \tag{2}
$$
The parameter changes only the center of a domain of integration. All density ratios here use the original massless action and physical sources.

### Choosing the center

Use a fixed chirality-adapted quaternionic frame at the original exact dressed root. At all the nearby fields, project its columns onto the separated low plane and multiply by the positive inverse Gram square root. Choosing the parameter ball and $c$ sufficiently small keeps those Gram matrices uniformly invertible. This frame respects chirality and the quaternionic pairing. Let $q(t,X)$ be the quaternion entry of $2ND(1-D)^{-1}$ on the plane in this frame, where $t$ is the original four-vector of physical parameters and $X_e=N\log(U_e U_e^*(t)^{-1})$ are the scaled link noises about the central links $U^*(t)$. Then $z=|q|/\sqrt{1+|q|^2/(4N^2)}$, and $q$ has a uniform fixed upper bound. Use the frame of the cited transverse family at its root (constant paired changes of coordinates do not affect the estimates). The map $q(t,0)$ has its isolated zero at $0$, is uniformly bi-Lipschitz on a parameter ball of fixed radius, and has nonzero degree there. This also follows by the original derivative transfer when using the projected root frame: at the root the compression itself vanishes, so frame derivatives do not change its transverse derivative, and all second parameter derivatives stay uniformly bounded.

Write $F_N(t)$ here for the four real components of the expectation of $q(t,X)$ with the normalized hard and gauge density at parameter $t$. Expressing all integrals in the same left-noise balls shows continuity, since the fifth gap, plaquette collar and hard positivity hold on the closed domain. The uniform noise perturbation gives $|q(t,X)-q(t,0)|\le Cc$ by the Wilson and low contours, the finite Gram frames and the Cayley transform on the small cluster. Fix $c$ sufficiently small compared with the lower bound for $|q(t,0)|$ on the boundary of the fixed parameter ball. The straight homotopy between $q(t,0)$ and $F_N(t)$ then avoids zero on that boundary; hence $F_N$ has a zero inside. Choose one such parameter. This argument needs neither uniqueness of that choice nor derivatives of the probability law in $t$.

### Fluctuations of the four actual entries

Let $G=2N\,\mathrm{chir}\,D$, $P$ its low projection, and $W$ the matrix of the paired frame just constructed. On the scaled logarithm balls use the [hard-law Poincaré inequality](gaussian_hard_hessian_poincare.md). Its constant is independent of $N$ on the small parameter family. The [dressed elliptic estimate](gaussian_dressed_quartet_delocalization.md) gives site maximum norm $C/\sqrt V$ for each unit vector of the low plane; its proof only uses the uniformly bounded smooth family, the separated cluster, and the Gaussian cell. For a unit tangent in the three scaled coordinates of a single link $e$, both marked Wilson legs on low vectors have endpoint size at most $C/\sqrt V$. In the contour derivative of $G$ the scale $2N$ cancels the $C/N$ link velocity. Therefore
$$
 \|P\,\partial_{X_e}G\,P\|\le C/V,\qquad
 \|\partial_{X_e}P\|\le C/(N\sqrt V).                                    \tag{3}
$$
For the second inequality $P'$ has only off-diagonal blocks for $P\oplus(1-P)$. In the differentiated Riesz contour for $(1-P)P'P$ the right low resolvent costs bounded norm on the low plane. For every contour point $\zeta$ the hard resolvent $(1-P)(\zeta-G)^{-1}$ has site column norm at most $C/N$ by the [one-site graph inequality](gaussian_source_opening_square_tail.md): on the hard spectrum $|\zeta-\lambda|^{-1}\le C(1+\lambda^2)^{-1/2}$. Composing that site column with the exponentially localized Wilson resolvent from either marked endpoint still costs $C/N$. The other marked leg contributes $C/\sqrt V$. Integration over the fixed contour and taking adjoints prove (3). The estimates include a quartet exactly at zero.

Frame normalization is a smooth finite-dimensional operation on Gram matrices bounded away from singularity, so $\|\partial_{X_e}W\|\le C/(N\sqrt V)$. In differentiating $W^*GW$ the two frame derivatives cost at most $Cz/(N\sqrt V)$ together because $G$ has norm $z$ on that plane. The remaining term costs $C/V$ by (3). The scaled Cayley transform of this compressed matrix has bounded differential: in the normalized chiral frame $2ND$ is obtained by the fixed chirality matrix, and $(1-D)^{-1}$ on the low space has norm at most two. Taking the Weyl entry thus gives
$$
 \|\partial_{X_e}q\|\le C/V+Cz/(N\sqrt V),\qquad
 \sum_{e\ {\rm free\ links}}\|\nabla_{X_e}q\|_{\rm HS}^2
       \le C/V+Cz^2/N^2 .                                                 \tag{4}
$$
Each real coordinate and component has fixed multiplicity. Apply Poincaré to each of the four real entries under the hard law at the chosen center. Their means vanish and $z\le|q|$, so
$$
 \mathbb E |q|^2\le C/V+(C/N^2)\mathbb E |q|^2,\qquad
 \mathbb E z^2\le 2C/V
$$
for large $N$. This is the estimate on the raw tree chart.

### Gauge-invariant integration

Average the raw-chart indicator over the residual root rotation, using normalized Haar and tree fixing, as in [the tree saturation argument](neutral_concentration_tree_gauge_events.md). For its levels between zero and one, integrating their hard masses over the level parameter gives the original chart hard mass. Integrating their hard $z^2$ moments gives at most $C/V$ times this mass. Levels with conditional mean square above $4C/V$ carry at most a quarter of the integrated mass; those with hard mass less than half the raw chart mass carry at most half. A remaining level has both required properties.

For the entire saturation enlarge each free ball by $\delta/(NV)$ with fixed small $\delta>0$. The enlarged hard mass is at most twice the raw chart mass by the one-link force and annulus estimate. The scalar $z$ is Lipschitz with gradient norm at most $C/\sqrt V$ in product scaled link coordinates. Indeed transport the low frame perpendicular to its plane along a single link path and apply the first estimate in (3) to the compressed Hermitian operator. The singular value changes by at most $C/V$ times scaled path length, including across zero. Sum the squared one-link bounds. Thus the [uniform Poincaré inequality](gaussian_hard_hessian_poincare.md) on the enlarged product gives $\operatorname{Var}(z)\le C/V$. Its mean differs from the conditional mean on the original chart by at most $\sqrt{2\operatorname{Var}(z)}$ since that chart carries at least half of its hard mass. Therefore the enlarged mean also costs $C/\sqrt V$.

For the enlarged probability, Poincaré applied to $\exp(\lambda z/2)$ yields
$$
 (1-C\lambda^2/V)\mathbb E e^{\lambda z}
      \le(\mathbb E e^{\lambda z/2})^2.
$$
Choose $\lambda=k\sqrt V$ with fixed small $k$. Iteration on $\lambda/2^j$ costs a bounded factor since $\sum_{j\ge0}2^j\lambda^2/(4^j V)\le 2k^2$. Centering at $\mathbb E z$ in the iteration gives $\mathbb P(z>s)\le C\exp(-k\sqrt V\,s)$. The $CN^{15}$ root mesh covers $S_c$ by rotations of the enlarged chart. Integrating the minimum of one and $CN^{15}\exp(-k\sqrt V\,s)$ against $2s\,ds$ gives conditional hard mean square at most $C(1+\log N)^2/V$.

Throughout these charts the fifth gap and both terminal chiral detections remain bounded below after scaling as in [the transverse calculation](gaussian_neutral_subphysical_pole.md). Take the parameter ball and $c$ small enough for its true one-quartet comparison. Almost everywhere $Y,T_b$ lie between fixed positive multiples of $p_h/N^2$, and $p_0=p_h z^2/(4N^2)$ everywhere. For fixed $N$ the real analytic determinant on a tree chart is nonzero somewhere: an arbitrarily small parameter shift with nonzero Weyl entry can be returned to the central tree by site rotations continuous at zero shift, and remains in the open chart. If the unshifted center already has nonzero entry the center itself suffices. Hence the null set is Haar-null in the connected product; a finite root mesh transfers this assertion to its saturation. These facts prove (1)–(2) with positive denominators. Each center retains the Gaussian fixed-loop limits since the smooth perturbation is uniformly bounded. Its entire saturation still lies in an orbit ball of radius $c/N$, whose **absolute** terminal and vacuum masses divided by $Z_0$ are at most $\exp[-9V\log N+(9/2)V\log\beta+CV]$ by [the orbit-volume estimate](typical_patch_covering.md). This leaves the unrestricted C14 integral open.

Signed by OpenAI Codex.
