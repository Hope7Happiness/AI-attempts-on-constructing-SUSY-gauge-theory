# The size of a plaquette in the massless gauge measure

Let $s_p=2-\operatorname{tr}_{\mathbf2}U(p)=\|1-U(p)\|^2$ on an elementary fundamental plaquette $p$. On the original $N^4$ torus of the sector estimates, with $N\in3\mathbb N$ sufficiently large, at $g^2=K/\log N$, with $K>0$ fixed and the adjoint gluino exactly massless, there are positive constants independent of $N$ and of $p$ such that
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

## 3. Lower bound for the curvature actually seen by the gluino

With $F_{\nabla^0}$ the unshifted curvature of Craig's reconstruction, for every $D>0$ there are constants $0<c_{K,D}<C_{K,D}$ such that
$$
\mathbb P_{g,0}\!\left\{
c_{K,D}Vg^2\le\|F_{\nabla^0}\|_{L^2}^2\le C_{K,D}Vg^2
\right\}\ge1-e^{-DV}.
$$
In particular $c_K Vg^2\le\langle\|F_{\nabla^0}\|_2^2\rangle_{g,0}\le C_K Vg^2$. The two-form norm integrated in four dimensions has the same value in cell and physical units. This estimate concerns the curvature in the actual Dirac operator and in the [zero-momentum contact, §8](supercurrent_channels.md).

**A single link changes a local curvature measurement in three independent color directions.** Work in cell units. On an affine infinitesimal link array the derivative of $F_{\nabla^0}$ gives its constant input curvature throughout a cell. At an interior point and a specified nonzero component, at least one of the finitely many edge derivatives therefore acts nontrivially. In the flat frame it is a scalar times the identity on the three Pauli colors, by equivariance for constant color rotations. The coefficient is continuous in the spatial point. Integrate this curvature component against a fixed smooth test supported where the coefficient has one strict sign. The derivative with respect to that edge is a nonzero scalar times the color identity. Translate and permute the finite pattern so the edge points along axis one. [Affine reproduction, §2](plaquette_coercivity.md)

Take a fixed contractible box containing the measurement cell, its reconstruction paths, and the distinguished edge. Choose a vertex spanning tree there omitting that edge. In this frame the measurement is a color vector in the near-flat polar trivialization of the reconstructed bundle. Its norm is bounded by the $L^2$ norm of the test times the curvature norm in the cell. If every plaquette of the box has deviation below a fixed $\delta>0$, all tree-gauge links have logarithms bounded by $C_{\rm box}\delta$: their tree loops have bounded plaquette fillings in the box. With all other links fixed, the tree frame is independent of the distinguished link. Choose $\delta$ so small that throughout the log ball of radius $C_{\rm box}\delta$ the derivative of the measurement in this link differs from its flat nonzero scalar matrix by less than half the absolute scalar in operator norm. Smooth finite local reconstruction gives this uniform choice when the other tree-gauge links satisfy the same bound. The straight segment between any two log coordinates in the ball then proves an inverse Lipschitz bound. Thus the Haar volume of distinguished-link values for which the box obeys this plaquette bound and its measured cell has curvature norm at most $rg$ is at most $C(rg)^3$. Indeed the logarithms of all such values have diameter at most $C rg$, and the Haar chart Jacobian is bounded. If there is no admissible choice meeting the box condition the volume is zero. This local condition will be imposed only on individual boxes in an event estimate.

**Independent link changes with a normalized comparison measure.** Use the rooted global tree of §1 with the fourth axis vertical. In a fixed horizontal column of edges let $H_t$ be the horizontal link at layer $t$. Away from the closing layer the selected vertical plaquette matrix is $E_t=H_tH_{t+1}^{-1}$. Choose $n\ge c_*V$ disjoint translates of the preceding boxes, separated by a fixed number of cells, with distinguished edges $H_t$ away from the closing and base layers. This is possible on every sufficiently large torus by a fixed-spacing grid. For each chosen edge replace the pair of independent Haar coordinates $(E_{t-1},E_t)$ by
$$
X=E_{t-1},\qquad R=E_{t-1}E_t=H_{t-1}H_{t+1}^{-1}.
$$
This change preserves product Haar measure. All pairs are disjoint. With $R$ and all coordinates other than the $n$ values of $X$ fixed, varying one $X$ changes only $H_t=X^{-1}H_{t-1}$, since all later horizontal links are determined from $H_{t+1}$. The top and bottom layers, and thus all the closing links, are unchanged. For $s(U)=\|1-U\|^2$, unitarity gives $s(R)\le2[s(E_{t-1})+s(E_t)]$. Coercivity therefore bounds $S_g$ below by a fixed positive constant times the sum of $s$ over the entire new collection of $3(V-1)$ coordinates. This includes the $n$ rectangles $R$.

Use independent densities proportional to $\exp(-c s/g^2)$ on these new coordinates, with a common sufficiently small $c>0$, and Haar on the four cycles. Exactly the normalization estimate in §1 bounds the physical density relative to this comparison by $e^{C_KV}$. Conditionally on the other coordinates, each distinguished horizontal link now has density bounded by $C/g^3$ relative to Haar, and the $n$ links are independent. The local measurement events on their disjoint boxes depend on separate such links. For any given selection of $j$ boxes the joint comparison probability that all obey the small-plaquette condition and have measured curvature norm at most $rg$ is therefore bounded by $(Cr^3)^j$.

**Counting boxes.** By the action exponential moment, the event $S_g>C_{K,D}'Vg^2$ has probability below $e^{-(D+1)V}$ for a sufficiently large $C_{K,D}'$. On its complement, coercivity bounds the number of chosen boxes containing a plaquette of deviation at least $\delta$ by $C_{K,D,\delta} Vg^2$, at most $n/4$ for large $N$. If also $\|F_{\nabla^0}\|_2^2\le n(rg)^2/4$, at most $n/4$ measured cells have curvature norm greater than $rg$. At least $n/2$ boxes then satisfy both constraints. For $Cr^3<1$ their physical event costs at most
$$
e^{C_K V}\,2^n(Cr^3)^{n/2}.
$$
Choose a sufficiently small fixed $r=r_{K,D}>0$ to bound this by $e^{-(D+1)V}$ using $n\ge c_*V$. This proves the lower tail with any prescribed exponential rate. The [local curvature upper bound](chiral_spectral_count.md) gives $\|F_{\nabla^0}\|_2^2\le C S_g$, so the same action moment supplies the upper tail and the mean upper bound. Increasing the chosen rates absorbs the finite sums of exceptional probabilities. The mean lower bound follows by positivity. The cutoff on the original measure is the one fixed in §1.
