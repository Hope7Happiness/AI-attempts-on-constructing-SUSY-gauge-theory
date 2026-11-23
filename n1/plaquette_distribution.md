# The size of a plaquette in the massless gauge measure

Let $s_p=2-\operatorname{tr}_{\mathbf2}U(p)=\|1-U(p)\|^2$ on an elementary fundamental plaquette $p$. On the original $N^4$ torus at $g^2=K/\log N$, with $K>0$ fixed and the adjoint gluino exactly massless, there are positive constants independent of $N$ and of $p$ such that
$$
 c_K g^2\le\langle s_p\rangle_{g,0}\le C_K g^2 .
$$
More precisely, the laws of $\sqrt{s_p}/g$ are tight and every subsequential weak limit is absolutely continuous on the positive real axis and has no atom at zero. For any fixed $M>0$ and physical spacing $a=\ell/N$,
$$
 \mathbb P_{g,0}\{\sqrt{s_p}\le M a^2\}\le \frac{C_{K,M,\ell}}{\log N},
 \qquad
 \lim_{N\to\infty}\frac{\log\mathbb P_{g,0}
    \{\max_p\sqrt{s_p}\le M a^2\}}{N^4\log N}= -18.
$$

## 1. Entropy of a specified plaquette

Let $V=N^4$. In the [triangular tree coordinates](sector_normalization.md) the integration variables consist of $3(V-1)$ independent Haar plaquettes and four Haar cycle links before inclusion of the action and gluino. By [coercivity](plaquette_coercivity.md), choose $c>0$ with $S_g\ge c\sum_{\substack{p\\\text{selected plaquettes}}}s_p$. On these coordinates use a comparison probability with one-plaquette density proportional to $\exp(-c s_p/g^2)$ relative to Haar, independently for every selected plaquette, and retain Haar on the cycles. For $r=\sqrt{s_p}/g$ its probability density is
$$
 \frac{r^2e^{-cr^2}\sqrt{1-g^2 r^2/4}\,\mathbf1_{0\le r\le2/g}}
 {\displaystyle\int_0^{2/g} v^2e^{-cv^2}\sqrt{1-g^2v^2/4}\,\mathrm dv}.
$$
Indeed $g r=2\sin(\theta/2)$ for the fundamental eigenangle $0\le\theta\le\pi$ and the radial Haar density is $2\sin^2\theta/\pi$. The single-plaquette normalization before the change of variables lies between $b g^3$ and $B g^3$ for fixed $0<g\le g_0$. The constants may depend on $c,g_0$.

Write $\mu$ for the actual massless probability in tree coordinates and $\nu$ for this comparison probability. The [uniform upper bound on the gluino weight](fermion_refinement.md) and the massless lower bound $Z_0(g)\ge(bg)^{9V+3}(g/N)^{60}$ give
$$
 \log\left\|\frac{\mathrm d\mu}{\mathrm d\nu}\right\|_\infty
 \le CV+3(V-1)\log(Bg^3)-(9V+3)\log(bg)-60\log(g/N)
 \le C_K V .
$$
The first constant absorbs the exponential upper bound on the gluino. The bound holds with zero density on the excluded fields. All plaquettes have the same radial marginal under $\mu$. Translations and even permutations of the four positive axes preserve the action, periodic spin structure, and Majorana modulus. These permutations are transitive on the six unordered coordinate planes. Reordering the two positive steps inverts the based plaquette and preserves its trace. Tree frame changes also preserve the trace.

For probability measures $\mu,\nu$ let $D(\mu\Vert\nu)=\int \log(\mathrm d\mu/\mathrm d\nu)\,\mathrm d\mu$ denote relative entropy. Apply its variational inequality to a sum of the same bounded real function of $r$ on the selected independent coordinates of $\nu$. The log exponential moment on $\nu$ is $3(V-1)$ times the single-coordinate log moment. On $\mu$ the mean is $3(V-1)$ times the mean at any specified $p$. Taking the supremum over these one-variable functions yields
$$
 D\bigl(\operatorname{law}_{\mu}(\sqrt{s_p}/g)\,\Vert\,
           \operatorname{law}_{\nu}(\sqrt{s_p}/g)\bigr)
 \le \frac{D(\mu\Vert\nu)}{3(V-1)}\le C_K .
$$
For an event of comparison probability $v\in(0,1)$ and physical probability $u$, the two-point entropy is at least $u\log(1/v)-\log2$. The comparison density gives $v=\nu(r\le t)\le C t^3$ for $0<t\le1$. Therefore, whenever $Ct^3<1$,
$$
 \mathbb P_{g,0}\{\sqrt{s_p}\le tg\}
 \le\frac{C_K+\log2}{\log(1/(Ct^3))}.
$$
Choose $t>0$ fixed to make the right side at most $1/2$. This gives the asserted lower energy bound. The upper bound follows from the [gauge exponential moment](sector_mass_matching.md). It gives tightness of $r$ by Markov's inequality. The comparison laws converge in total variation by Gaussian domination to the density $4c^{3/2}r^2e^{-cr^2}/\sqrt\pi$ for $r\ge0$. The entropy variational inequality applied to bounded continuous functions passes to each joint weak limit. Hence each physical limit has finite relative entropy with respect to that density.

## 2. Smooth fields and the quantum integral

At $t=M a^2/g$ the denominator of the preceding probability bound divided by $\log N$ tends to six. For the event that **all** plaquettes meet the constraint, use the full density bound and the independence of the $3(V-1)$ comparison variables. Its probability is at most
$$
 \exp(C_K V)\left[C(Ma^2/g)^3\right]^{3(V-1)}.
$$
For the reverse inequality let $\rho$ denote a positive link-coordinate width with $\rho\le g$. In the rooted trial cube of [the massless lower bound, §3](sector_normalization.md), replace its width $g$ by $\rho$ and its center amplitude by $c\rho/N$. Every plaquette there satisfies $\sqrt{s_p}\le C_0\rho$ for fixed $C_0$, since every rooted free link is within $C\rho$ of the identity. The integral over this cube at coupling $g$ is at least its integral at coupling $\rho$, because $S_g$ denotes the nonnegative unit-coupling action and the massless gluino weight is independent of the coupling. The trial proof, including its zero-mode factor, therefore gives
$$
 \mathbb P_{g,0}\{\max_p\sqrt{s_p}\le C_0\rho\}
 \ge \frac{(b\rho)^{9V+3}(\rho/N)^{60}}{(Bg)^{9V-9}} .
$$
In particular for any $r_N>0$ with $r_N/g\to0$ use $\rho=r_N/C_0$ in the lower bound and $r_N/g$ in the comparison upper bound. Dividing the two logarithmic bounds by $V\log(g/r_N)$ gives the common limit $-9$. Indeed the errors are bounded by a constant times $V+|\log r_N|+|\log g|+\log N$. For $r_N=M(\ell/N)^2$, $\log(g/r_N)/\log N\to2$, giving the stated $-18$. Parallel transports in a fixed bounded-curvature smooth family satisfy such a constraint. The mean bare plaquette energy in curvature-squared units is at least $c_K K N^4/(\ell^4\log N)$. [Action and force on smooth families](smooth_gauge_force.md)

There is also an extensive probability estimate on the configurations outside the small-field event. For every $0<\eta<1$ and $D>0$, there exist $0<c_{K,\eta,D}<C_{K,\eta,D}<\infty$ such that, for all sufficiently large $N$, the probability that at least a fraction $\eta$ of the $6V$ plaquettes have $\sqrt{s_p}/g$ outside this interval is at most $e^{-DV}$. To prove it fix one tree and write $n=3(V-1)$. Under $\nu$ the $n$ radial variables are independent. Their common probability $v$ of falling outside the interval can be made arbitrarily small, uniformly for small $g$, by the displayed radial density. The probability of at least $\eta n$ such variables on this tree is at most $e^{C_K V}2^n v^{\eta n}$ under $\mu$. Translate the selected plaquettes and permute the positive axes evenly. Each plaquette occurs equally often by transitivity. If at least an $\eta$ fraction of all plaquettes fall outside the interval, some one of the at most $12V$ transformed selections has that fraction. A union bound and the choice of $v$ prove the claim.

The marginal entropy, the extensive fraction estimate, and the all-plaquette **upper** probability bound extend to the translation-invariant charge-zero and scalar-mass-saturated charge-one measures in the [mass matching proof](sector_mass_matching.md), including their positive masses up to one in lattice units. Use their uniform upper density bounds after division by the mandatory mass power. Even permutations preserve charge. In charge one the endpoint trial lower bound contains $\exp(-C/g^2)$, whose log cost is absorbed by $C_KV$. The all-plaquette probability lower bound above uses a charge-zero trial cube.
