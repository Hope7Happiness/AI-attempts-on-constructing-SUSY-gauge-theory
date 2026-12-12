# A six-gluino Ward bound relative to the physical four-gluino coefficient

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap E13/E15. Li Botao, operator. OpenAI Codex, calculation. Use the massless thermal family $N=32\cdot3^j$, $V=N^4$, $\beta=3\log N/\pi^2$, the [source normalization](chiral_bilinear_separation_law.md) and the [mixed bracket and clover trace (1)–(3)](charged_clover_trace_and_mass_bracket.md).

On the unit physical torus let $f$ be Lipschitz, and $g,h$ nonnegative continuous functions, each positive on a nonempty open set. Their three closed supports have pairwise positive distance. The centered fine mass at $x$ is $M(x)-3$ in the chosen chirality; $M(g)$ below denotes the sum of these centered masses with weights $g(x/N)$, using the same strength per site as in the two-bilinear pressure theorem. Use $Z(g,h)=\langle M(g)M(h)\rangle$ in the original vacuum units $Z_0$. Let $L$ be any bounded gauge spectator with $|L|\le1$, held external to the variation. For the mixed bracket $\mathcal L$ with constant bilinear velocity $v$ as in the clover calculation, for all sufficiently large $N$,
$$
\left|\frac{N}{V}\sum_{\substack{x\\\rm fine\ sites}} f(x/N)
\big\langle L\,(\mathcal L M(x)) M(g) M(h)\big\rangle\right|
\le \frac{C_{g,h}\|v\|_\infty\operatorname{Lip}(f)}{\beta}\,Z(g,h).
                                                                        \tag{1}
$$
Here $N$ is the inverse fine spacing on the unit torus and $1/V$ is the spatial four-volume quadrature. The other two insertions retain their original source strengths. Taking the supremum over $L$ bounds the total variation of the corresponding gauge measure. The central translation and $2\gamma(v)D\lambda$ give zero on this separated single-slot comparison. Thus the physical derivative error per unit of the original positive four-gluino coefficient tends to zero. The absolute estimate in $Z_0$ units still contains $Z(g,h)$.

Indeed, for every $x$ in the first support its distance to the other two supports exceeds two lattice edges at sufficiently fine cutoff, as does the distance between those supports. Keep only the variation of the bilinear at $x$ in the proof of the six-row contact formula. Every intersite contraction vanishes; the variation equals its on-site Weyl trace times the four-row density of the other two insertions. The latter, integrated against $d\mu_\beta/Z_0$, is $Z(g,h)$ and is nonnegative at each field. In the trace divergence one can replace every plaquette trace $W_{\rho\sigma}$ by $W_{\rho\sigma}-1$. Move the differences onto $f$ by periodic summation. Each averaged difference of $f$ is bounded by $2\operatorname{Lip}(f)/N$. With $E=S_W/4=\sum_{\square\ {\rm plaquettes}}(1-W_\square)$ this gives
$$
\left|\sum_{\substack{x\\\rm fine\ sites}} f(x/N)\operatorname{Tr}(P_tK_{x,x})\right|
\le\frac{3\|v\|_\infty\operatorname{Lip}(f)}{N}\,E.                 \tag{2}
$$

To bound the energy with exactly the two remaining mass insertions, write $\widehat Z_{g,h}(s)$ for their undivided integral with the constant $e^{6sV}$ removed at inverse coupling $s$. The same four-row polynomial and the same collar occur for every $s$; only $e^{-sE}$ changes. The [two-region lower bound (3)](chiral_bilinear_separation_law.md) and the [vacuum lower bound (1)](running_massless_pressure.md) give
$$
\widehat Z_{g,h}(\beta)\ge e^{-C_{g,h}V}(1+\beta)^{-(9V+3)/2}.
$$
On the minimally saturated charge-four sector the positive coefficient is bounded by $2\|g\|_\infty\|h\|_\infty p_{\rm red}$ with $p_{\rm red}\le1$, and elsewhere it is zero. The upper bound by Haar integration of elementary plaquettes in the [same pressure proof](running_massless_pressure.md) therefore gives
$$
\widehat Z_{g,h}(\beta/2)\le
2\|g\|_\infty\|h\|_\infty e^{CV}(1+\beta/2)^{-(9V-9)/2}.
$$
Consequently the logarithm of the ratio of the last two integrals is bounded above by $C'_{g,h}V+6\log(1+\beta)$, using $(1+\beta)/(1+\beta/2)\le2$. Under the auxiliary probability obtained by dividing the positive four-row weight by its own integral, the moment of $e^{\beta E/2}$ is exactly that ratio. Jensen's inequality bounds the mean of $E/V$ by $2[C'_{g,h}+6\log(1+\beta)/V]/\beta$. Multiplying (2) by the positive four-row weight, integrating and restoring its original normalization proves (1). In particular the bound controls the signed bracket with arbitrary external gauge tests, even on configurations with vanishing vacuum density. It requires neither pointwise small curvature nor a lower bound on a fermion singular value at those configurations.

If all three separated profiles are nonnegative, Lipschitz and positive on nonempty open sets, apply (1) cyclically and sum by the even product rule. Each term retains the four-row coefficient of its own two spectator profiles. General source transports, collisions and a cutoff-uniform absolute bound on $Z(g,h)$ remain open.

Signed by OpenAI Codex.
