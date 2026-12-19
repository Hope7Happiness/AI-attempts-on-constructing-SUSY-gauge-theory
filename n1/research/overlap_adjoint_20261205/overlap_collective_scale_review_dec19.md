# Independent review: inverse-square-root-volume collective scale

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited immutable commit: `09b42d8cf85806feffc16faa7ae03147b7183e6f`\
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_collective_scale_dec19.md`

## Verdict

Conditionally acceptable for fixed $q,h$, fixed coordinate lists, and the strict admitted event with its separated relaxation. Equations (3)--(6) give the intended $V^{-1/2}=N^{-2}$ lift after the collective map, subject to the cited gradient, moving-frame, cluster-opening, quartet-Schur, and charged-comparison inputs. The result is not a complement estimate, a growing-rank estimate, or an unrestricted physical-source theorem.

## Rank-one response and finite induction

Outside the bad event, for every unit quaternionic pair $(u,w')$, the defining quadratic sum is at least $\beta^{-24}$. The four quaternionic rank-one choices $w'eu^*$ give a direction with

$$
 |(w')^*F(t)u|_{\mathbb H}\ge c\beta^{-26}.
$$

The admitted $H_+$ and $H_-$ have fixed least singular value, so solving $H_+tH_-^*=w'eu^*$ has fixed cost; rescaling gives $\|t\|_{\rm F}\le1$. The induction in (4) is a valid finite-dimensional Schur-complement argument for fixed $q,h$: previously opened singular pairs lose only $O(\rho)$, while the new scalar is at least $3\rho d/4$ and the correction is $O(\rho^2/a)$. The choice $\rho=c_2ad$ makes the latter smaller than $\rho d/4$. The accumulated parameter displacement is bounded after finitely many steps. This proves a polynomial-in-$\beta^{-1}$ lower bound for one full-rank minor, but not a growing-rank uniform bound.

The $O(N^{-1})$ remainder between $\sqrt VY(t)R$ and $A(t)$ is smaller than every fixed negative power of $\beta$ for the stated logarithmic scaling, so it does not destroy that minor bound.

## Determinant identity and outgoing singular values

With $R=(1+VY(0)^*Y(0))^{-1/2}$, the complex volume is

$$
 \det_{\mathbb C}\!\left((\sqrt VY(t)R)^*(\sqrt VY(t)R)\right)^{1/2}
 =\prod_{j=1}^{q}\frac{s_j(t)^2}{s_j(0)^2+V^{-1}}.
$$

Each quaternionic direction contributes its two complex partners before the square root. Cauchy--Binet therefore turns the lower bound for one full-column complex minor into a lower bound for $\prod_j s_j(t)^2$ with the factor $\prod_j(s_j(0)^2+V^{-1})$. Since

$$
 s_j(0)^2=\frac{\sigma_j^2}{1-\sigma_j^2}
$$

and the low window has $\sigma_j=O(N^{-1})$, this denominator is bounded above by a fixed multiple of $\sigma_j^2+V^{-1}$. Thus the direction-opening step has the correct sign and yields the factor used in (6), not its reciprocal.

The Schur-to-full comparison is valid after making the singular-value ordering explicit. The complementary block has lower singular bound $g/(4N)$, the low Schur entries are $O(N^{-1})$, and the two triangular elimination factors have bounded norms. Interlacing/merging can therefore move a low entry past complementary entries only by a fixed ratio depending on $g$ and the fixed upper $O(N^{-1})$ constant. The $4q$ complex partners and the $2h$ forced complex zeros must be counted exactly; with that count, the statement $\sigma_j(F_t(U))\ge c,s_j(t)$ is correct for the fixed bottom low list. It is not uniform when $q,h$ grow or when the complementary gap closes.

## Area integration

On the half-ball selected by the sign of the linear density functional, (3) gives a uniform lower density factor because

$$
 \log\frac{\mathcal J_t(U)(wp_{\rm hard})(F_t(U))}{(wp_{\rm hard})(U)}
 =\ell_U(t)+O(1),\qquad \ell_U(t)\ge0.
$$

The full-ball polynomial minor moment is uniformly positive in fixed dimension. Hence the whole-ball integral, rather than a measurable choice of a successful direction, gives (6). For one fixed list and one fixed parameter, injectivity of $F_t$ bounds the image integral by the integral over the relaxed event. Averaging over the finite uniform list law is legitimate because the integrands are nonnegative and the admission fraction is fixed. The bad event is controlled separately by the gradient estimate, with the lifted factors bounded on the fixed low window.

## Charged integration

For $h=0$, the first term in (1) is bounded by the neutral massless integral, so the cluster-opening lift gives $C\beta^C Z_0$.

For $h=2k>0$, pointwise on the fixed charged relaxation,

$$
 p_{\rm red}=p_{\rm hard}\prod_j\sigma_j^2
 \le p_{\rm hard}\prod_j(\sigma_j^2+V^{-2}).
$$

Therefore the charged comparison with the old $V^{-2}$ lift gives

$$
 \int_{\mathcal A'}p_{\rm red}\,d\mu_\beta
 \le C N^{(10-\delta)k}Z_0,
$$

provided that the optional two-plane test is imposed on $\mathcal A$ and on the chosen strict relaxation $\mathcal A'$, and that the collective image preserves this test. The cited variation supplies that preservation. Without this event restriction, or without the imported charged comparison itself, the step to $Z_0$ is not proved here; the whole-sector $Z_{\rm red}/Z_0$ comparison remains separate.

The residual term in (1) is harmless after choosing $m>8q$. Exact accidental zeros cause no contradiction: they are retained in $p_{\rm red}$ and the successful parameter integration supplies full rank at the image points used in the lower bound.

## Scope

The proof establishes an admitted-event, fixed-rank integrated lift at scale $V^{-1/2}$ for each paired singular value. It does not establish control of event complements, large clusters, closing complementary gaps, growing $q$ or $h$, unrestricted charged sources, continuum reconstruction, or final C14/C18/D01/D02 closure.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
