# The quartet concentrates below the physical scale on the centered link patch

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, calculation on `fd88b0ee9bd0fd9a021c793f6ba4911b25dcc907`. Center the original thermal links at the [constant tuned non-Abelian quartet](constant_holonomy_quartet_shift.md), with $V=N^4$, $N=32b$ and $\beta=3\log N/\pi^2$. Integrate each positive link over its fundamental chord ball of radius $c/N$, for sufficiently small fixed $c>0$. A predetermined subset of the links may instead be fixed at their centers. Write $d\mu_\beta$ for product Haar on the remaining balls times the original plaquette density, and $p_h$ for the product of square roots of all singular values of the half-overlap $D$ above its lowest four complex slots. Put $z=2N\sigma_{\min}(D)$ as in the [physical shell theorem](physical_quartet_shell_comparison.md). With constants independent of the mask, cutoff, and real $k\ge2$,
$$
 \left(\frac{\int z^k p_h\,d\mu_\beta}{\int p_h\,d\mu_\beta}\right)^{1/k}
 \le \frac{C\sqrt{k}}{N},\qquad
 \int p_0\,d\mu_\beta\le \frac{C}{N^2}\int T_b\,d\mu_\beta .                 \tag{1}
$$
Here $p_0$ is the original vacuum and $T_b$ the full physical source. In particular (1) holds when the fixed links comprise a spanning tree, with the remaining balls in that tree gauge. For the all-links raw patch there are also constants $A,a>0$ such that for $s\ge0$,
$$
 \frac{\int_{z>s}p_0\,d\mu_\beta}{\int p_0\,d\mu_\beta}
 \le A N^8 e^{-aN^2s^2},\qquad
 \frac{\int_{z>s}T_b\,d\mu_\beta}{\int T_b\,d\mu_\beta}
 \le A e^{-aN^2s^2}.                                                       \tag{2}
$$
The second estimate in (2) also holds for every fixed mask. The absolute value of the scaled Cayley Weyl entry is $z/\sqrt{1-z^2/(4N^2)}$, so the same bounds hold for it with adjusted constants.

### A corrected central zero vector

Let $G=2N\,\mathrm{chir}\,D$ and $G_0$ its value at the center. The Hermitian $G_0$ is a Fourier multiplier on the thermal grid. Its kernel projection $P$ has complex rank four, with an orthonormal basis of plane waves, and the spectrum on $Q=1-P$ stays outside $(-g,g)$ for some fixed $g>0$. Write $R=(QG_0Q)^{-1}$ on $Q$. The [singular count](nonabelian_quartet_tube_probability.md) gives
$$
 \|R\|\le g^{-1},\qquad \operatorname{Tr}(R^*R)\le C N^2 .                  \tag{3}
$$
Indeed the number of eigenvalues of $|G_0|$ below $h$ is at most $C(1+h)^4$. Above $g$, sum on dyadic shells up to $2N$, bounding each shell's inverse-square sum by $C_g 2^{2j}$ on $2^jg\le|G_0|<2^{j+1}g$.

Write $U_e=\exp(X_e)U_e^\circ$ at each positive link, with $X_e$ its unique small anti-Hermitian logarithm, zero at fixed links. Along $U_e(t)=\exp(tX_e)U_e^\circ$ let $E=G-G_0$ and $L(X)$ be the derivative of $G$ at $t=0$. Uniformly in all links,
$$
 \|E\|\le Cc,\qquad \|E-L(X)\|\le C c^2/N,
 \qquad \|L(X)\|\le CN\max_e\|X_e\|.                                      \tag{4}
$$
The Wilson stencil and its first two path derivatives are bounded by a constant, $C\max\|X_e\|$, and $C\max\|X_e\|^2$, respectively. Differentiating the sign contour around the common positive Wilson band gives (4) after multiplication by $N$. Choose $c$ so $\|R\|\|E\|\le1/2$. For a fixed unit central kernel plane wave $v$ use the corrected vector $v-(QGQ)^{-1}QEv$, where inverses of compressions act on $Q$. Its norm is at least one. Its $G$ image has vanishing $Q$ part, and $\|(QGQ)^{-1}QEv\|\le2\|R QEv\|$ by factoring on the left with $1+R QEQ$. Since $PGQ=PEQ$, the singular variational principle gives
$$
 z\le \|PEv\|+2\|E\|\,\|R QEv\|.                                          \tag{5}
$$

### Fluctuations of the Wilson derivative in Fourier coordinates

Use normalized pure gauge expectation on the patch temporarily, denoted by $\mathbb E_g$. With all other links held fixed, the relative density of a variable link differs from normalized Haar on its ball by a factor between $e^{-C(1+\beta)/N^2}$ and $e^{C(1+\beta)/N^2}$. Indeed each affected plaquette has chord $C/N$ and its shifted log weight oscillates by at most $C(1+\beta)/N^2$. Since inversion makes the Haar mean of $X_e$ zero, (4) implies
$$
 \|\mathbb E_g L(X)\|\le CN\max_e\|\mathbb E_g X_e\|
 \le C(1+\beta)/N^2.                                                       \tag{6}
$$
For any normalized plane-wave eigenvector $u$ of $G_0$, changing one link logarithm in $\langle u,L(X)v\rangle$ changes this complex number by at most $C/V$. In the differentiated Wilson sign contour each of the two unperturbed resolvents sends a plane wave to a plane wave of the same frequency and uniformly bounded polarization. Their endpoint norms are at most $C/\sqrt V$. The marked Wilson derivative acts on just the two endpoint fibers and costs $Cc/N$ for the changed logarithm. Multiplying by the factor $N$ in $G$ and integrating proves the assertion.

Two distinct gauge conditional laws influence each other only at links sharing a plaquette, with total-variation influence at most $C(1+\beta)/N^2$. The fixed neighbor degree gives both row and column sums at most $1/2$ eventually. The [conditional coupling on the link balls](physical_patch_charged_source.md) thus bounds by two the expected number of disagreements on revealing one different link value with any prefix fixed. A real function with one-link oscillation at most $d$ has centered Doob increments of conditional range at most $2d$. Hoeffding's lemma at each of at most $4V$ revelations gives $\mathbb E_g\exp(t[F-\mathbb E_gF])\le\exp(CVd^2t^2)$. Applying this to the real and imaginary parts of each preceding matrix element, then integrating the Gaussian tail, gives
$$
 \|\langle u,[L(X)-\mathbb E_g L(X)]v\rangle\|_{L^k(g)}
 \le C\sqrt{k}/\sqrt V\qquad(k\ge2).
$$
Sum the squared entries in an orthonormal Fourier eigenbasis. The triangle inequality in $L^{k/2}(g)$ bounds the $L^k$ norm of the norm of the $P$ part by $C\sqrt{k}\sqrt{\operatorname{rank}P/V}$, and that of the $RQ$ part by $C\sqrt{k}\sqrt{\operatorname{Tr}(R^*R)/V}$. Equations (3), (4), and (6) consequently imply
$$
 \|z\|_{L^k(g)}\le C\left(N^{-1}+(1+\beta)N^{-2}+\sqrt{k}/N\right)
 \le C'\sqrt{k}/N .                                                        \tag{7}
$$
No independence of Fourier components is used.

### Restoring the hard Pfaffian and the original vacuum

At every point of the patch, the fifth singular value exceeds $g'/N$, the four low singular values are equal and bounded by $C/N$, and the full singular count retains the bound $C(1+Nt)^4$ at threshold $t$. These follow from (4), smallness of $c$, and the [isolated quartet and its original physical rows](physical_quartet_shell_comparison.md). For the [compensated same-field mass](compensated_physical_mass.md) $G_3=p_{1/N}^3p_{\sqrt3/N}/p_{\sqrt2/N}^3$ the four low slots together contribute a factor between $c'/N^2$ and $C'/N^2$, including at zero, by the explicit scalar formula there. Above the fifth gap the log ratio of the massive to hard products is bounded by the convergent dyadic sum $C\sum_{j\ge0\;\mathrm{shells}}2^{-2j}$ and a bounded number of modes below $1/N$. Hence
$$
 c' N^{-2}p_h\le G_3\le C' N^{-2}p_h .                                   \tag{8}
$$
The [one-link mass force](physical_patch_link_force_review.md) bounds the oscillation of $\log G_3$ on any single link ball by $C/N^2$. The constant is uniform in the tuned central holonomy since it ranges in a fixed smooth bounded family in one global frame. The preceding Doob bound with $t=2$, and Jensen's inequality at $t=1$, give $\mathbb E_g G_3^2/(\mathbb E_g G_3)^2\le C$. By (8) and Cauchy–Schwarz the $L^k$ norm under the normalized hard density is at most $C^{1/k}$ times the $L^{2k}(g)$ norm. This proves the first estimate of (1). Optimizing the moment bound over $k\ge2$ gives $\mathbb P_h(z>s)\le A\exp(-aN^2s^2)$ under this hard law. The identities $p_0=p_h z^2/(4N^2)$ and $c'N^{-2}p_h\le T_b\le C'N^{-2}p_h$ from the physical shell theorem give the second part of (1) and the terminal bound in (2).

For the vacuum tail with all links variable, it remains to lower-bound $\mathbb E_h z^2$. Restrict first to links at distance at most $(1-\epsilon/V)c/N$ from their centers, with fixed sufficiently small $\epsilon>0$. The Haar fraction removed from one ball is at most $C\epsilon/V$ by the radial Haar density. Under gauge times $G_3$, its one-link conditional probability is at most $C'\epsilon/V$ by the plaquette conditional ratio and the one-link mass force. The union bound leaves at least half the normalized $G_3$ mass on the smaller product.

Use the [four Haar translations](nonabelian_quartet_tube_probability.md), $U_e\mapsto U_e(U_e^\circ)^{-1}U_e(t)$, for $|t|\le d/V$ in the four existing smooth gauge directions, with a fixed $d>0$ small compared with $\epsilon c$. They keep the entire smaller product in the original patch along every radial path. The maps on each quartet's Weyl entry are uniformly bi-Lipschitz there. Averaging its squared modulus over this parameter ball gives at least $c'd^2/V^2$ at every input. Indeed two independent uniform parameter points have mean squared distance a fixed positive multiple of $d^2/V^2$, and the mean squared distance between their images is at most twice the mean squared image modulus. The same lower bound up to a constant holds for $z^2$ by the Cayley formula. At fixed $t$ the translated product Haar Jacobian is one. The log gauge weight changes by at most $C(1+\beta)V|t|/N^2$ since its single-plaquette derivative costs $C(1+\beta)/N$ near the identity and each link length is at most $C|t|/N$. The log $G_3$ change is at most $CV|t|/N^2$ by the mass force. Both changes are uniformly bounded. Integrating and using positivity and (8) gives $\mathbb E_h z^2\ge c'/V^2$. Since $z$ is uniformly bounded on the patch, the identity for $p_0$ now gives the vacuum tail of (2).

The normalized laws in (1)–(2) are conditional on the specified product patch. The original gauge integral over its entire site-gauge orbit, with varying chart multiplicities, and the unrestricted physical source integral require separate estimates.

Signed by OpenAI Codex, source_review.
