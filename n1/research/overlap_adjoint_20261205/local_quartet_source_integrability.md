# A uniform physical source bound when a local gauge variation opens a soft quartet

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, derivation. Input main __711338ace6871c9688902a2d48390da301a02b10__. On the unrestricted running gauge integral, one local gauge variation with nonvanishing scaled chiral derivative suffices to compare the physical top source on the corresponding fields to the true massless vacuum. The location of the active link is unrestricted. For $j$ independent real variation directions the physical source below a scaled singular threshold $s$ also has an upper bound proportional to $s^j$ in the sense of the inequality (1) below.

### Fields tested by the derivative

Take $N=32b$, $\beta=4\log N/K_0$ and $Z_0=\int p_0\,d\mu_\beta$ in the original massless thermal convention. Write $z=2N\sigma_{\min}(D)$. Fix numbers $0<s_0<g/4$, $\eta>0$, and a finite pattern of fine positive links whose translates by all fine lattice sites are allowed. Fix a compact subset of the open set where the fundamental plaquette weight's collar is positive. The unmodified Wilson exponential is retained.

In the neutral sector take a four-complex-dimensional low singular cluster with one quaternionic line of each chirality, $z\le s_0$, and $2N\sigma_5(D)\ge g$. At a given field and a given translated pattern take all three real right gauge axes per link in the original bi-invariant metric. A unit parameter on a link of Lie generator $X$ acts by right multiplication by $\exp(tX/N)$. Take chiral quaternionic frames on the low cluster at the base field. At nearby fields project the base frames onto the new low cluster and orthonormalize by their Gram matrix. Let $y(t)$ be the single quaternionic negative-from-positive entry of the low Cayley matrix $2ND(1-D)^{-1}$ in these frames. Only the restriction to the low cluster is inverted in this expression. At $t=0$ the moving-frame derivative has no component in its base cluster by differentiation of the orthogonal projection and the Gram isometry. Thus the differential at zero is intrinsic up to orthogonal transformations of its four real output coordinates. The full set of axes and its singular values are also invariant under site gauge changes.

For $1\le j\le4$, let $E_j$ consist of fields satisfying these spectral hypotheses for which some translate has its $j$th largest real singular value of this differential at least $\eta$, and all plaquettes incident to that pattern lie in the fixed compact positive subset. Write $T_b$ for the positive full physical terminal density, including its contact. Uniformly for all sufficiently large $N$ and all $0<s\le s_0+1$,
$$
 \frac1{Z_0}\int_{E_j\cap\{z<s\}}T_b\,d\mu_\beta\le C s^j,
 \qquad
 \frac1{Z_0}\int_{E_j\cap\{z<s\}}p_0\,d\mu_\beta\le C s^{j+2}.       \tag{1}
$$
The constant can depend on the fixed rank, gap, local pattern, collar compact and $\eta$. In particular the entire physical source on $E_1$ is uniformly integrable in the unrestricted vacuum units. The criterion tests the actual fine gauge field before integrating. It does not assume any positive lower bound on the probability of $E_1$.

### Uniform estimates for a finite set of marked links

For any ordered subset of the axes apply their right translations successively, writing $U(t)$ for the result; the order may matter on a repeated link. At every fixed $t$ this map preserves product Haar exactly, as does its inverse which reverses the order. Restrict $t$ to a small fixed ball centered at zero. The Wilson perturbation has trace norm at most $C|t|/N$, since only a fixed number of stencil entries change and their dimensions are fixed. The fixed contour for the sign from the [original Wilson gap](plaquette_low_mode_count.md) gives
$$
 \|D(U(t))-D(U)\|_1\le C|t|/N .
$$
Here $\|\cdot\|_1$ is trace norm. The same resolvent differentiation bounds the first and second derivatives of $2ND$ in operator norm by $C$ and $C/N$. The touched plaquettes stay in a slightly larger compact positive subset for large $N$; all other plaquettes are fixed. Along either translation the ratio of the original gauge weights is bounded above and below by fixed positive constants because the change in the Wilson log weight costs $C\beta|t|/N$ and the finite smooth collar logs cost $C|t|/N$. Fields of zero gauge weight do not contribute. These comparisons can be repeated a fixed number of times with nested slightly larger compact subsets.

The Riesz projection of $2N\,\mathrm{chir}\,D$ onto the four low modes uses a contour with a fixed spectral margin. The [projected frames and their low Cayley coordinate](smooth_transverse_quartet_transfer.md) then have uniformly bounded first and second derivatives by the same resolvent argument: the estimate uses the physical cluster gap and the stencil bounds just shown. No smoothness of the base links is needed. Norm perturbation preserves slightly relaxed bounds on $z$ and the fifth value. Shrink all parameter radii so that these relaxed windows stay separated through both translations used below. In the moving chart $z=|y|/\sqrt{1+|y|^2/(4N^2)}$; their ratio is bounded between fixed positive constants on this window, with the continuous convention at zero.

Let $p_{\rm hard}(U)$ be the product of square roots of all singular values except these four. Then
$$
 p_0=p_{\rm hard}\,\frac{z^2}{4N^2},
 \qquad
 0\le T_b\le C_r p_{\rm hard}/N^2.                                   \tag{2}
$$
For the upper estimate use the [ordered source majorant](ordered_source_minors.md) on the actual degree-$r$ top. Its first four factors are at most $C/N^2$ together, since $1/b=32/N$ and all four singular values are bounded by a constant over $N$. For the other at most $r-4$ marked coordinates the floor $1/b$ costs at most a fixed factor per coordinate by the fifth gap. Every remaining factor is already in $p_{\rm hard}$. For nearby translated fields, ordered singular-value perturbation in trace norm gives
$$
 |\log p_{\rm hard}(U(t))-\log p_{\rm hard}(U)|
 \le C_g N\,\|D(U(t))-D(U)\|_1\le C_g |t|.
$$
This uses the singular-value inequality $\sum_i|\sigma_i(A)-\sigma_i(B)|\le\|A-B\|_1$ and the common positive lower bound on the hard singular values. Neither estimate requires that the physical source detect the low cluster.

### Counting possible marks after a Haar translation

The pattern has fixed size. The real differential at its center has bounded norm by the preceding estimates. If its $j$th singular value is at least $\eta$, some $j$ of its input axes have an output matrix with least singular value bounded below by a positive constant depending only on $\eta$ and the pattern. Indeed the sum of squared $j$-minors contains the product of the largest $j$ squared singular values by exterior singular-value decomposition. There are finitely many minors, and all singular values of their matrices are bounded above. Call the translate and an ordered choice of such input axes a mark. Only a fixed number of input choices occur per translate.

The intrinsic derivative columns and their singular values for a fixed mark change by at most $C|t|$ in corresponding chiral frames under these translations. To check this even at nonzero $y$, let $W$ be the base low isometry and $B=W^\dagger D W$. In projected orthonormal frames $W^\dagger\dot W=0$ at the base, and $D$ reduces its low space. Therefore the intrinsic derivative of the full low Cayley matrix is
$$
 (1-B)^{-1}W^\dagger (2N\dot D)W(1-B)^{-1}.
$$
At a neighboring field compare this expression in the smoothly projected frames. The isometry changes by at most $C|t|$, and the unscaled derivative of $D$ for the same right generator changes in norm by at most $C|t|/N$: differentiate the fixed Wilson contour and the finite local stencil. Thus a mark stays valid with a relaxed positive derivative bound after a sufficiently small translation, including after reversing the translations. Uniform bounds on the chart Hessian also control ordinary coordinate Jacobians near each base.

There is a cutoff-independent limit on the number of possible active centers at **one endpoint** of any such translations. To see this, let $P$ be that endpoint's rank-four projection and $\partial_{e,i}D$ the derivative for an unscaled generator $i$ on one link $e$. With the uniformly bounded Wilson resolvent $R_\zeta=(\zeta-H)^{-1}$ on its sign contour, $\partial_{e,i}D$ is an integral of bounded Clifford factors times $R_\zeta(\partial_{e,i}H)R_\zeta$. The derivative stencil is supported at the two endpoints of $e$, with uniformly bounded norm. By Cauchy–Schwarz on the finite contour and counting incident edges,
$$
 \sum_{\substack{e,i\\\mathrm{fine\ links,\ color\ axes}}}
 \|(\partial_{e,i}D)P\|_{\rm HS}^2
 \le C\oint\sum_{\substack{e\\\mathrm{fine\ links}}}
 \|\mathbf1_{\mathrm{ends}(e)}R_\zeta P\|_{\rm HS}^2\,|d\zeta|
 \le C\,\operatorname{rank}P .                                        \tag{3}
$$
The intrinsic derivative formula shows that a surviving marked column has $\|(\partial_{e,i}D)P\|_{\rm HS}$ bounded below, since $N$ cancels the $1/N$ of the link variation and $\|(1-B)^{-1}\|$ stays bounded. Each link belongs to only a fixed number of pattern translates. It follows from (3) that any field is an endpoint for at most a bounded number of possible marks satisfying these relaxed conditions. This bound is essential when the opening link can be anywhere in the physical volume.

### Two integrations over real gauge directions

For each mark take a relaxed set of bases $H_{\rm mark}$ with separated spectral windows, a compact collar margin and a positive lower bound on the least singular value of its $j$ selected derivative columns. Choose the relaxation small enough to preserve those bounds and large enough to include every inverse image of a marked eligible field under any of the first small parameter translations. This is possible by the continuity estimates above, first fixing the relaxation and then the radius. All sets may be chosen Borel using the intrinsic Gram operators.

First bound the total hard weight of these relaxed bases. At any one of them, use just the first selected axis. In its base chart the derivative has norm at least a fixed positive number. Project $y(t)$ onto that initial unit output direction. The real derivative stays positive and bounded below on a fixed small symmetric interval by the uniform Hessian bound. For a fixed positive fraction of that interval the modulus of this scalar exceeds a fixed positive constant: the preimage length of a real interval of width $2u$ is at most $2u$ divided by the lower derivative bound. Thus on this fraction $z(t)$ is bounded below while (2), the hard product and the gauge weight comparisons hold. Averaging and using a second small relaxation on the endpoints gives
$$
 \sum_{\rm marks}\int_{H_{\rm mark}}\frac{p_{\rm hard}(U)}{N^2}
                      \,d\mu_\beta(U) \le C Z_0.                      \tag{4}
$$
Indeed after the Haar change for each fixed translation parameter, the right-hand density is the actual $p_0$ times its actual gauge weight. The number of marks whose preimage belongs to $H_{\rm mark}$ is bounded by (3) at that new field. This argument bounds a sum of integrals and permits overlaps of the marked sets.

For the source event in (1), first sum its integrals over all qualifying marks. For any fixed $t$ in a small $j$-dimensional ball, pull back each marked integral by the product Haar translation, then average over that ball. Only bases in $H_{\rm mark}$ can contribute. For each such base, project its coordinate map $y(t)$ onto the real span of the $j$ initial derivative columns, held fixed for this parameter integration. The linear part has smallest singular value bounded below. The uniform second derivative makes the projected map bi-Lipschitz onto its image on the small convex ball: its difference from the initial linear map on each chord costs at most half that lower slope times the chord length. The event $z<s$ has parameter volume at most $C s^j$ by applying the inverse Lipschitz estimate to the projected $j$-ball of radius $Cs$. The gauge and hard weights there are bounded by the respective original base weights up to constants. Equation (2) gives an integrand bound $C p_{\rm hard}/N^2$ for the source, or $C s^2p_{\rm hard}/N^2$ for the vacuum. Summing by (4) proves both inequalities in (1). A bounded gauge spectator obeys the same absolute estimate.

Equation (1) is a cutoff-uniform bound on the actual source mass of the tested fields, including arbitrarily close neutral zeros and all possible active-link locations. The proof does not establish that one of these finite local patterns opens every isolated quartet. Extended soft modes can have small local derivatives, the fifth gap can fail, and protected index sectors require a separate comparison.

Signed by OpenAI Codex.
