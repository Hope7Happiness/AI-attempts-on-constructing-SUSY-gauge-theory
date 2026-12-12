# Two residual gauge directions at a corank-one quartet variation

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao, operator. OpenAI Codex, independent derivation. Input main __69a039692849ee3c5f27804495945c37a4eae471__. On an isolated neutral cluster of $q\ge1$ paired quartets the low Weyl map takes values in the $m=4q^2$ real coordinates of a $q$-by-$q$ quaternionic matrix. It suffices that a translated finite pattern of genuine link variations open $m-1$ directions linearly and the last direction with a uniformly definite quadratic form on two remaining parameters. There is no condition on the scalar gradient in this quadratic test. A residual Hessian of signature $(2,2)$ with a uniform spectral gap qualifies. A first derivative of fixed positive size in the last direction gives a second admissible test.

### Which fields are tested

Keep the original massless thermal family $N=32b$, $V=N^4$, $\beta=4\log N/K_0$, the gauge measure $d\mu_\beta$, the single-Majorana vacuum density $p_0$, its unrestricted integral $Z_0$, and the complete physical top density $T_b$. Fix $0<s_0<g$, fixed terminal rank, and a finite pattern of positive fine links, allowing its translates by all lattice sites. A finite collection of such fixed patterns is permitted by adding their bounds. Require all incident plaquettes of the tested pattern to lie in a fixed compact subset of the open positive collar. Work at zero index, with $4q$ low complex singular coordinates of $2ND$ at most $s_0$, the next at least $g$, and $q$ quaternionic lines in each low chirality. Write $P$ for this separated low projection.

At a base field $B$ test one pattern translate with $k$ distinct links. Use all $3k$ real parameters $v$ in its product Lie algebra with the given bi-invariant metric. The variation at each link is $B_e\exp(v_e/N)$, where each $v_e$ is anti-Hermitian. At each *fixed* $v$ this is a product Haar translation. Different input coordinates on the same link enter the same exponential. Choose paired orthonormal chiral frames of $P$ at $B$. At the varied field project those fixed columns onto the moving low subspace and multiply by the inverse square root of their Gram matrix. In these frames let $Y_B(v)$ be the negative-from-positive block of the scaled low Cayley transform $2ND(1-D)^{-1}$, with the inverse restricted to the low space. Quaternionic matrices carry their real Frobenius metric. Their ordered singular values $u_i$ determine the ordered physical Dirac values $z_i$, one per quartet, by
$$
 z_i(Y)=u_i(1+u_i^2/(4N^2))^{-1/2}.
$$

Fix positive thresholds $\eta,\lambda$. The following conditions concern derivatives at $v=0$. Allow an $(m-1)$-dimensional orthogonal input subspace $X$, an $(m-1)$-dimensional real output plane with orthogonal projection $\Pi$, and a unit normal $n$ to that plane. Require $J=\Pi dY_B|_X$ to have least singular value at least $\eta$ as a map onto the plane. Split the input as $x+w$, $x\in X$, $w\in X^\perp$. Use the local inverse in $x$ solving
$$
 \Pi[Y_B(x+w)-Y_B(0)]=\xi,\qquad
 f(\xi,w)=\langle n,Y_B(x(\xi,w)+w)\rangle_{\mathbb R}.
$$
At $(\xi,w)=(0,0)$ require either:

1. On a two-dimensional subspace of $X^\perp$, the quadratic form $\partial_w^2 f$ is at least $\lambda$ times the metric, or its negative is at least that form.
2. On some unit vector of $X^\perp$, the absolute value of $\partial_w f$ is at least $\lambda$.

The Hessian is taken **after fixing the first $m-1$ outputs**. More explicitly, for $h\in X^\perp$ write $s=h-J^{-1}\Pi dY_B h$ and set $L=1-(dY_B|_X)J^{-1}\Pi$ on the real output. The scalar tests use
$$
 (\partial_w f)h=\langle n,dY_B s\rangle_{\mathbb R},\qquad
 (\partial_w^2f)[h,h]=\langle n,L\,d^2Y_B[s,s]\rangle_{\mathbb R}.       \tag{1}
$$
These identities follow by differentiating the solved equation once and twice. In particular at an exact corank-one point the first test can apply when every residual first derivative is zero. Away from that point the same Hessian test tolerates any gradient.

Denote by $E$ the fields where such choices exist for at least one translate. Only the *translate* constitutes a mark. Its witnessing planes, normal and residual directions never select field-dependent Haar translations. A different pair of orthonormal chiral base frames rotates $Y_B(v)$ by constant quaternionic unitaries on the left and right, since the polar projection construction is equivariant under changes of its input columns. This gives one orthogonal real output change. Under a site gauge transformation, the input is also rotated orthogonally by conjugation at each link endpoint. Thus existence of these tests, and $E$, are gauge invariant. On each local low-frame chart the witness spaces and frames range over compact finite-dimensional Stiefel manifolds; the inequalities with fixed positive margins depend continuously on them by (1). Using finitely or countably many charts gives Borel marked sets. The lower bounds can be weakened by fixed factors below without changing these properties.

### Bounded density of the whole matrix

For the marked bases with slightly relaxed spectral, collar and differential margins, the parameter law uniform on a fixed sufficiently small $3k$-ball pushes forward under $Y_B$ to a measure bounded by a cutoff-independent constant times real $m$-dimensional Lebesgue measure. The constant depends on the fixed geometric data, including $\eta,\lambda$, the pattern and the radius. This bound is for the entire matrix before imposing any singular-value restriction.

For the uniformity, all parameter derivatives of order one through three of each individual changed link are bounded by $C_j/N^j$. The finite Wilson stencil, its gapped contour, and the original charge identities give bounded derivatives of $2ND$ through order three (at order $j$ a bound $C_j N^{1-j}$ suffices). The Riesz contour of $2N\,\mathrm{chir}\,D$ separating the retained singular cluster gives bounds for the same derivatives of $P$ and of $(2N\,\mathrm{chir}\,D)P$; use a factor of the spectral parameter in the contour formula for the latter. Polar normalization and the low Cayley inverse then bound the first three derivatives of $Y_B$ uniformly. All bounds apply on a common ball about any field with the relaxed margins. The full operator $2ND$ need not have a bounded norm.

With the witnessing input and output coordinates fixed at this base, $(x,w)\mapsto(\xi,w)$ has a uniform inverse chart since $J^{-1}$ is bounded, and Jacobian bounded above and below. For example solve the $x$ equation by contraction with this fixed $J^{-1}$ on a ball where its derivative differs from $J$ by less than $1/(2\|J^{-1}\|)$. This works jointly on a fixed product of $\xi,w$ balls about zero, with $x(0,0)=0$. Choose the ball used for Haar averaging still smaller: its whole image in $(\xi,w)$ lies inside that product. Both the inverse and $f$ have bounded derivatives through order three there by implicit differentiation. Shrink the product again if needed and choose the averaging radius accordingly; the selected scalar gradient or scalar Hessian margin now persists with the same sign and at least half its initial size. One may enclose the small $w$ domain in an outer product of disks in the selected residual and remaining input coordinates, all inside the inverse chart. This ensures convex residual slices for every fixed $\xi$ and remaining inputs.

In case 1, hold fixed $\xi$ and all residual coordinates except the selected pair. Negate the scalar if needed. On the outer closed two-disk its Hessian is at least $\lambda'1$ for a fixed $\lambda'>0$. Minimize $f$ on that disk at $w_0$, allowing a boundary minimum. On any ray from $w_0$ that enters the disk, constrained minimality gives a nonnegative outward derivative at the start, and the Hessian gives $d f(w_0+r\omega)/dr\ge\lambda' r$. The disk is convex. For any Borel subset $I$ of the real scalar coordinate, polar integration and change of the monotone radial variable for $r>0$ imply
$$
 \int_{\rm disk}\mathbf1_I(f(w))\,d^2w\le \frac{2\pi}{\lambda'}\,|I|.   \tag{2}
$$
In case 2 a one-dimensional change of variable in the selected direction gives the same Lebesgue domination with constant $1/\lambda'$. For a Borel subset of the output take its scalar section at the given first coordinates. Integrate (2) or its one-dimensional version over $\xi$ and the bounded remaining inputs, and use the bounded Jacobian of the solved coordinates. The offset $\Pi Y_B(0)$ and the fixed real output rotation preserve Lebesgue volume. This proves the full density bound, even for nonzero critical values, a critical point outside the averaging ball, and compensated saddles.

### Base changes, multiplicity and the unrestricted vacuum

Changing a marked base by a sufficiently small fixed-radius translation in this same pattern, or its inverse, preserves the tests with relaxed margins. Here the second jet must be compared in coherent frames. Start with the base frame $W$ and choose at the new base its polar projection $W'$ onto the new low subspace. For the two test maps apply the *same* coordinate $v$ in the product Lie algebra at these respective bases. If the base translation parameter is $t$, then the two Wilson stencils differ by $C|t|/N$ and their $v$ derivatives through order two differ by at most $C|t|/N$ on a fixed test ball. This follows directly from $B_e\exp(t_e/N)\exp(v_e/N)$ versus $B_e\exp(v_e/N)$ and the entrywise product rule. The fixed Wilson contour gives the corresponding $C|t|$ bounds for the scaled matrices and their derivatives. The fixed low contour next gives $C|t|$ differences through order two for $P$ and the compressed operator with $P$ inserted, including $\|W'-W\|\le C|t|$. Projecting their respective initial frames at the two test points and differentiating the Gram inverse square roots and the low Cayley transforms shows that the two $Y$ maps have $C^2$ distance at most $C|t|$. Formula (1), the lower margin on $J$, and the same witnessing input/output coordinates therefore preserve both tests at the new base with slightly smaller constants. This comparison uses projected initial frames at both bases, rather than arbitrary independently varying chiral gauges.

Use strict separation from the next singular band and a slightly enlarged compact collar at each of two relaxations. Choose all translation radii small compared to the gap and differential margins. From [the finite-link comparison](local_quartet_source_integrability.md), $\|\Delta D\|_1\le C|t|/N$, and the gauge density changes by fixed bounded factors: only finitely many collar/Wilson factors change, at log cost $C(1+\beta)|t|/N$. Write $p_{\rm hard}$ for the product of square roots of the hard complex singular values. The ordered trace-norm singular-value inequality and their common floor $c/N$ give $|\Delta\log p_{\rm hard}|\le C|t|$. On the relaxed neutral window the [physical weight and complementary-minor estimates](multiple_quartet_gauge_integrability.md) give
$$
 0\le T_b\le C\,p_{\rm hard}N^{-2q},\qquad
 p_0=p_{\rm hard}N^{-2q}\,4^{-q}\prod_{i\ {\rm paired\ quartets}} z_i^2 .       \tag{3}
$$
These are undivided estimates, also at exact zero, and require no terminal detection hypothesis for their upper bounds.

The number of surviving marks at any one field after these relaxations is uniformly bounded. Indeed the lower bound on $J$ and $m-1\ge1$ guarantee at least one of the finitely many actual scaled gauge derivative columns of this translate has fixed positive norm. At a base, projected frames have zero in-plane derivative; its column is the compression of $2\partial_{e,i}D$ (unscaled link generator) between the two bounded restricted Cayley inverses. Squaring the Wilson-contour estimate and summing over all links and three fixed unit directions gives $\sum_{e,i}\|(\partial_{e,i}D)P\|_{\rm HS}^2\le C\operatorname{rank}P$ by bounded overlap of their two-endpoint stencil supports, as in [finite-mark counting (3)](local_quartet_source_integrability.md). Each link belongs to a bounded number of translates of a fixed pattern. This proves the multiplicity estimate without any summability claim for the Hessian entries.

Let $H_{\rm mark}$ be the first relaxed sets chosen to contain every inverse image of a marked eligible field under the first small translations. On each relaxed base the parameter density bound above gives a fixed positive probability of opening *all* paired modes to $z_i\ge\delta$, for some common $\delta>0$. Indeed the image stays in one bounded matrix ball. In that ball matrices with least singular value below a constant times $\delta$ have volume tending to zero with $\delta$ by the quaternionic Jacobian, while the whole parameter probability is one. On these open endpoints (3) bounds the vacuum below by $c p_{\rm hard}N^{-2q}$. Average this inequality over the opening parameters, compare the gauge and hard weights, and change variables at fixed parameters by product Haar translation. At a given endpoint each incoming relaxed mark must have its first-derivative witness with the second relaxation, by the base-change proof. The bounded number of such marks consequently gives
$$
 \sum_{\rm marks}\int_{H_{\rm mark}} p_{\rm hard}N^{-2q}\,d\mu_\beta
 \le C Z_0 .                                                          \tag{4}
$$
The integration on the right is the unrestricted original massless gauge integral.

Finally, sum the marked target integrals, pull back at fixed parameters by the first translations and average. Only the first relaxed bases contribute. On each such base use the full matrix density bound, the comparability of gauge and hard weights and (3). Using (4), for every nonnegative Borel function $F$ of the ordered paired values one obtains
$$
 \begin{aligned}
 Z_0^{-1}\int_E T_b F(z)\,d\mu_\beta
 &\le C\int_{\|Y\|\le C_0}F(z(Y))\,dY,\\
 Z_0^{-1}\int_E p_0 F(z)\,d\mu_\beta
 &\le C\int_{\|Y\|\le C_0}F(z(Y))
              \prod_{i\ {\rm paired\ quartets}}z_i(Y)^2\,dY.          \tag{5}
 \end{aligned}
$$
The integral on the right uses real matrix volume; both inequalities follow first for bounded $F$ and then by monotone convergence. At fixed $q$ the constants are independent of cutoff, translate and $F$. In particular the top integral on $E$ in true vacuum units is bounded. For $0<s_1\le\cdots\le s_k\le s_0+1$, the top on $E\cap\{z_i<s_i,\ 1\le i\le k\}$ has the bound $C Z_0\prod_{i=1}^k s_i^{4(2i-1)}$; in the vacuum each exponent gains two. Mixed inverse powers $\prod_{i=1}^q z_i^{-p_i}$, $p_i\ge0$, obey the same cutoff-uniform integrability conclusion for the top if $\sum_{i=1}^j p_i<4j^2$ for every $1\le j\le q$, and for the vacuum if the right side is $4j^2+2j$. These follow by the [ordered quaternionic volume and prefix sums](ordered_quartet_gauge_moments.md). Conditions in (1) concern a finite translated pattern with fixed quantitative margins. The remaining gauge fields and the full physical source estimate are open.

Signed by OpenAI Codex, investigator __phase_review__.
