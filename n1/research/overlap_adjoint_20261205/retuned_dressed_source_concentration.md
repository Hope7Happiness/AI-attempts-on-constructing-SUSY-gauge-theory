# Concentration at the actual Gaussian-dressed zero under the gluino measure

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, input __fd88b0ee9bd0fd9a021c793f6ba4911b25dcc907__. Li Botao, operator. OpenAI Codex, derivation. Take the [retuned Gaussian-dressed neutral crossing](gaussian_neutral_subphysical_pole.md) at $N=32b$, $V=N^4$, $\beta=3\log N/\pi^2$. Write $A\le C(1+\sqrt{\log L})$ for its edge-log bound at cell side $L\le\beta^{1/16}$. Write $z=2N\sigma_{\min}(D)$ for the scaled **dressed** gap. On the [gauge saturation $S_c$ of the centered spanning-tree slice](neutral_concentration_tree_gauge_events.md), take the patch coefficient $c>0$ sufficiently small, uniformly in $N$. Use the original plaquette measure $d\mu_\beta$, vacuum $p_0$, product $p_h$ above the lowest four complex singular slots, physical centered quadratic numerator $Y$ and full terminal density $T_b$.

For every fixed $m>0$ there is $C_m$ independent of the cutoff such that, with $F=p_0,Y,T_b$,
$$
 \frac{\int_{S_c\cap\{Nz>C_m[1+A\sqrt\beta+\sqrt{\log N}]\}}
                  F\,d\mu_\beta}{\int_{S_c} F\,d\mu_\beta}\le N^{-m}.         \tag{1}
$$
The physical quadratic and terminal integrals satisfy
$$
 \min_{F=Y,T_b}
 \frac{\int_{S_c} F\,d\mu_\beta}{\int_{S_c}p_0\,d\mu_\beta}
 \ \ge\ \frac{c' N^2}{1+A^2\beta+\log N}
 \ \ge\ \frac{c'' N^2}{\beta(1+\log\beta)}.                              \tag{2}
$$
Everything in (1)–(2) is integrated on the same event. The absolute vacuum mass of that event has the logarithmic rate in the [tree calculation](neutral_concentration_tree_gauge_events.md).

### The resolvent on a single site

Let $G=2N\,\mathrm{chir}\, D$ at the dressed central field or anywhere in its product chart of twice the chosen radius. For the site projection $P_x$,
$$
 \|(1+G^2)^{-1/2}P_x\|_{\rm HS}\le C/N.                                 \tag{3}
$$
Indeed the graph comparison by the site multiplication $B_N$ of [the Gaussian patch calculation](gaussian_patch_conditional_susceptibility.md) gives
$\|G_s f\|+\|f\|\le C(\|G B_N f\|+\|B_N f\|)$, where $G_s$ is the constant smooth scaled operator. The error on the graph there can be absorbed for all sufficiently large $N$ and the extra link-noise perturbation is bounded. Inverting the squared positive form gives $(1+G^2)^{-1}\le C B_N(1+G_s^2)^{-1}B_N^*$. For the translation-invariant smooth operator, the trace against any one site projection is its full trace divided by $V$. Its singular count below $u$ is at most $C(1+u)^4$, and $\|G_s\|\le 2N$. The zero-to-one interval costs $C$ in the full trace, and the dyadic shells $2^j<|\lambda|\le2^{j+1}$ cost at most $C2^{2j}$, hence $C N^2$ in total. $B_N$ is a uniformly bounded site multiplication, proving (3). The [dressed single-link force calculation](gaussian_source_opening_square_tail.md) independently obtains this graph bound.

Write $G_h^{-1}$ for the inverse on the hard space extended by zero on the quartet. The hard gap in scaled units is bounded below. Hence $\|G_h^{-1}P_x\|_{\rm HS}\le C/N$ by (3). On a unit link tangent the derivative of $\log p_h$ is $\tfrac12\operatorname{Tr} G_h^{-1}\partial G$. This follows from the trace of the log absolute value on a separated Hermitian spectral cluster, and extends through all internal degeneracies of that cluster. In the Wilson contour for $\partial G$, the two resolvents have exponentially summable site kernels, the middle stencil has fixed rank on the link endpoints, and the prefactor is $2N$. For either marked site, applying $G_h^{-1}$ after the exponentially localized resolvent column costs $C/N$ by summation of (3). The trace therefore costs at most $C$ on every unit link tangent throughout the patch.

### Revealing the links under the actual gauge and hard Pfaffian density

In a product chart use $X_e$ for the Lie-algebra log of the left increment from the dressed center; a frozen link has $X_e=0$. The law in this paragraph is the normalized original gauge weight **times $p_h$**, with all unpinned links inside their prescribed balls. Each link has $\|X_e\|\le C c/N$. Every incident plaquette is within $C(A/\sqrt\beta+1/N)$ of identity. In this neighborhood the smooth positive central collar factor has bounded log derivative and the Wilson log derivative costs at most $C\beta\|1-U_p\|$. Along a single link ball the full log-weight oscillation is therefore at most $C(1+A\sqrt\beta)/N$, including the hard force just proved; here $\beta/N$ is bounded. The conditional density given all other links lies between $\exp[\pm C(1+A\sqrt\beta)/N]$ times normalized Haar on this ball. The latter has zero mean log by inversion. By conditional expectation the same mean bound holds given only the preceding links in *any fixed reveal order*. Let $m_e=\mathbb E[X_e\mid\text{preceding links}]$. Then
$$
 \|m_e\|\le C(1+A\sqrt\beta)/N^2,\qquad
 \|X_e-m_e\|\le C/N.                                                       \tag{4}
$$

Now use $G$ at the exact dressed center only, and choose a deterministic unit vector $v$ in its four-dimensional kernel. If $E$ is the full change in $G$, let $\mathcal L(X)$ be its derivative at these central links applied to the log array $X$. Taylor expansion of the gapped Wilson contour along $\exp(t X_e)$ gives
$$
 \|E\|\le Cc,\qquad
 \|E-\mathcal L(X)\|\le C/N,\qquad
 \|\mathcal L(m)\|\le C N\max_e\|m_e\|\le C(1+A\sqrt\beta)/N .           \tag{5}
$$
Each stencil derivative uses bounded vertex degree; a second derivative uses either one second stencil derivative or two first derivatives inside the contour. The last bound is deterministic for every realized array of conditional means.

For one link set $\mathcal L_e$ to its term in the linearization. On the sign contour its right Wilson resolvent applied to $v$ has norm at the two endpoints of $e$ at most
$$
 l_e=C\sum_{x\ {\rm sites}} e^{-k d_N(e,x)}\|v(x)\|,\qquad
 \sum_{e\ {\rm links}}l_e^2\le C .
$$
The second bound is the convolution estimate for the exponentially summable kernel and $\|v\|=1$. Its left resolvent from the endpoints, followed by $(1+G^2)^{-1/2}$, has Hilbert norm at most $C/N$ by (3) and the same exponential summation. Consequently the vectors
$$
 (1+G^2)^{-1/2}\,\mathcal L_e(X_e-m_e)v
$$
are successive Hilbert-space martingale differences, each of norm at most $C l_e/N$. All matrix coefficients here are deterministic. No independence of the physical links is assumed.

For completeness, for a conditionally centered Hilbert vector $u$ of norm at most $a$, and a vector $w$ fixed by the past, one has
$\mathbb E[\cosh(\lambda\|w+u\|)\mid{\rm past}]\le\cosh(\lambda\|w\|)\cosh(\lambda a)$ for $\lambda\ge0$. Bound the squared norm by $\|w\|^2+a^2+2\operatorname{Re}\langle w,u\rangle$. The function $y\mapsto\cosh(\lambda\sqrt y)$ is increasing and convex on $y\ge0$ by its power series. Bound it by its secant in the real inner product between $-\|w\|a$ and $\|w\|a$. The mean of that inner product is zero, giving the stated product. The case $\|w\|a=0$ follows directly. Iterate, use $\cosh v\le e^{v^2/2}$ for real $v$, and optimize the exponential tail. Together with (4)–(5) this yields on every raw patch, for $u\ge0$,
$$
 {\mathbb P}_h\!\left\{\|(1+G^2)^{-1/2}Ev\|
      >\frac{C(1+A\sqrt\beta+\sqrt u)}{N}\right\}\le 2e^{-u}.              \tag{6}
$$

Let $P$ be the central quartet projection and $Q=1-P$. Use the trial vector $v-[Q(G+E)Q]^{-1}QEv$, with the inverse on the hard subspace. It has norm at least one and zero hard output. By (5) the hard block remains invertible and
$\|[Q(G+E)Q]^{-1}QEv\|\le C\|G_h^{-1} Ev\|$, by factoring the inverse with $1+G_h^{-1}QEQ$ on the left of $G_h^{-1}$. The low output has norm at most $\|PEv\|+C c\|G_h^{-1}Ev\|\le C\|(1+G^2)^{-1/2}Ev\|$. Thus (6) holds for $z$ after increasing $C$. The argument starts from the exact zero of the dressed operator; the graph comparison enters only to bound the one-site resolvent.

### Returning to gauge-invariant sources and the vacuum

The root mesh for $S_c$ has at most $C N^{15}$ points. The enlarged hard mass is at most twice the original chart mass, and (6) is uniform on that enlargement. Gauge invariance therefore transfers (6) to $S_c$ at cost $C N^{15}$. Integrating the resulting tail starting at $u=16\log N+C$ gives
$$
 \frac{\int_{S_c}z^2p_h\,d\mu_\beta}{\int_{S_c}p_h\,d\mu_\beta}
 \le \frac{C(1+A^2\beta+\log N)}{N^2}.
$$
Almost everywhere on this saturation the [physical sources](gaussian_neutral_subphysical_pole.md) $Y,T_b$ are bounded above and below by fixed positive multiples of $p_h/N^2$; $p_0=p_h z^2/(4N^2)$ exactly. This proves (2) and the two source tails in (1).

For the vacuum tail a polynomial lower bound on the hard mean of $z^2$ suffices. Shrink each of the $3V+1$ free balls on the centered tree slice by $\delta/(NV)$ with small fixed $\delta>0$. The one-link conditional density estimates and the Haar annulus bound show that the shrunken product keeps at least half the hard mass. Use the four actual [Haar parameter translations](gaussian_neutral_subphysical_pole.md) on this product with $|t|\le a/V^2$, for small fixed $a>0$. Each link moves by at most $C|t|/N$ before regauging. Returning the tree to its central transports costs at most $CV|t|/N$ in each off-tree chord by following the unique root paths, of length at most $V-1$. Choosing $a$ sufficiently small puts every image inside the original chart. At each fixed $t$ the output tree is deterministic and its restoring gauges are deterministic. The map on the free links is a product of Haar translations from the two sides with Jacobian one. Before regauging the full gauge and hard log weight changes by at most $CV(1+A\sqrt\beta)|t|/N$ by the one-link force throughout the enlarged chart. The weights are gauge invariant.

At each input the noisy Weyl parameter map on these four real variables is uniformly bi-Lipschitz and the scaled gap is uniformly comparable to its modulus. The mean squared distance of two independent uniform parameters in this ball is a fixed multiple of $V^{-4}$. Applying the inverse Lipschitz bound and the identity that half the mean squared distance of two independent identical samples is their variance gives a lower bound $c'V^{-4}$ for the parameter mean of $z^2$. Integrate over the shrunken product, then use the Jacobian and the force bounds. This gives $\int_{A_c}z^2p_h\,d\mu_\beta\ge c'V^{-4}\int_{A_c}p_h\,d\mu_\beta$ on the tree slice. Its full saturation has hard mass at most $C N^{15}$ times the chart hard mass. Thus on $S_c$ the hard mean of $z^2$ is at least $c'N^{-15}V^{-4}$. Since $z$ is uniformly bounded on the whole event, passage from its hard tail to its vacuum tail costs at most $C N^{15}V^4$. In (6) a sufficiently large multiple of $\log N$ for $u$ absorbs every one of these polynomial factors, proving (1).

The large conditional susceptibility in (2) occurs on an event of vanishing absolute source weight. A bound for the unrestricted first moment still requires the complement in the original vacuum units.

Signed by OpenAI Codex.
