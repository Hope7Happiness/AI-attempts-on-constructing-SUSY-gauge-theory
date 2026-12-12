# Deterministic vacuum and charged odds on an entire physical link cube

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation on main __83eebcf0__. At $N=32b$, $m=1/N$, $V=N^4$, take the [three-mass density](compensated_physical_mass.md) $G_3$ and the physical strength $x_b=2/(b+1)$. Write $\delta$ for the largest fundamental link chord between two admitted fields $U,U'$. There are cutoff-independent constants such that for $N\delta$ sufficiently small,
$$
 \left|\sqrt{p_0(U)/G_3(U)}-\sqrt{p_0(U')/G_3(U')}\right|\le C N\delta .
 \tag{1}
$$
The same inequality, with constant $C_q$, holds with $p_0$ replaced by the [original matched one-sided density](chiral_terminal_zero_modes.md) $W_q$ at index $4q\ne0$, including its physical factor $x_b^{2|q|}$ and extended by zero on all other sectors. Fix $q$ within the finite terminal rank. All links may change concurrently. In particular a positive lower bound on either ratio at just one point propagates to every point of its product cube in maximum link chord, even if their Euclidean product distance grows with $V$.

### Ordered quartet product in the operator norm

At each fine quartet of singular value $s\in[0,1]$, the factor of $\sqrt{p_0/G_3}$ is $f(s)=s/\sqrt{g(s^2)}$, where $g$ is the positive three-mass scalar. For $v=m^2(1-s^2)/s^2$, the [scalar identities](compensated_rough_chart_vacuum_transfer.md) give
$$
 f(s)^2=\frac{(1+2v)^3}{(1+v)^3(1+3v)},\qquad
 1-f(s)^2=\frac{v^3(2+3v)}{(1+v)^3(1+3v)},\qquad
 f'(s)=\frac{6m^2 f(s)v^2}{s^3(1+v)(1+2v)(1+3v)} .
$$
For $s\le1/2$ and $v\le1$, $m/s\le(4v/3)^{1/2}$ gives $m|f'(s)|\le C v^{7/2}\le C(1-f(s))$. At $v\ge1$, $f\le\sqrt{27/32}$ and equation (3) of that scalar calculation gives $m|f'|\le6$, proving the same bound. For $s\ge1/2$, $v\le3m^2$ gives $|f'|\le C m^6$. These statements include the one-sided endpoint limits.

Use any sublist obtained by deleting a fixed number of initial ordered quartets, possibly none. For the product of $f$ on that list the sum of absolute coordinate derivatives is at most
$$
 \frac C m\sum_{\substack{i\\\rm retained\ quartets}}
 (1-f(s_i))\prod_{\substack{j\ne i\\\rm retained\ quartets}} f(s_j)
 +C(3V)m^6
 \le C/m .
$$
The sum is the probability of exactly one failure in independent Bernoulli trials with the displayed success probabilities. The high-slot term uses $V=m^{-4}$. Integrate along the segment between the two ordered lists. Each coordinate changes by at most $\|D(U)-D(U')\|$ by the singular-value perturbation inequality, retaining one copy of each fourfold slot. On the two admitted endpoints the Wilson sign resolvent identity bounds this operator difference by $C\delta$, since the Wilson stencil has bounded incidence. This proves (1). For small $\delta$, the analogous bound on the Wilson stencil also guarantees equality of the indices, by interpolation of the gapped Hermitian Wilson matrices.

### The exact physical reading cancels the spectral-projection denominator

At index $4q$, omit the first $|q|$ zero quartets from the product and denote the remaining product of $f$ by $F(U)$. It is zero at every nonminimal kernel. At a minimal kernel let $\Pi_0$ be its orthogonal projector and $\sigma_i$ the decreasing complex singular values of the actual coisometry $Q_b$ restricted to that kernel, including zeros. They occur in pairs by the quaternionic structure. The chiral identity and $g(0)=3m^2/8$ give
$$
 \sqrt{W_q/G_3}
 =\left(\frac{x_b^2}{3m^2/8}\right)^{|q|/2}
 F(U)\prod_{\substack{1\le j\le 2|q|\\\rm quaternionic\ kernel\ readings}}\sigma_{2j}.
 \tag{2}
$$
The prefactor is bounded above independently of $N$ at fixed $q$. Each reading belongs to $[0,1]$. If a kernel is nonminimal its density is zero, and comparison with any other endpoint follows directly from the Lipschitz estimate for $F$ and its zero value at that endpoint.

Suppose both kernels are minimal. Write $s_*$ for the first positive singular value of $D(U)$. On the kernel of $D(U')$,
$$
 \|(1-\Pi_0)\Pi_0'\|\le \|D(U)-D(U')\|/s_* .
$$
The left side equals $\|\Pi_0-\Pi_0'\|$ for equal finite ranks, by the principal-angle decomposition. Each reading is a singular value of $Q_b\Pi_0$ on the same input space. Its change is at most $\|Q_b-Q_b'\|+\|\Pi_0-\Pi_0'\|$. Along a normalized averaging row, telescoping a path of at most $4b$ links costs $Cb\delta$. Cauchy–Schwarz on its normalized cell, followed by disjointness of output cells, gives the same $Cb\delta$ for the row operator norm. Finally
$$
 0\le F(U)\le f(s_*)\le C s_*/m ,
$$
since the [sharp scalar bound](compensated_mass_sharp_constants.md) gives $g(s^2)\ge(3/8)[s^2+(1-s^2)m^2]\ge3m^2/8$. In the difference of (2), use $F(U)$ times the difference of the reading products, and the other reading product times $F(U)-F(U')$. Telescoping the at most $2|q|$ readings cancels the inverse gap by the last estimate. This gives $C_q N\delta$ and applies also to a missed kernel reading.

### Consequences on the original charts

On any of the [admitted product cubes](compensated_rough_chart_vacuum_transfer.md) of maximum chord diameter at most $c/N$, let $H$ denote either $p_0/G_3$ or $W_q/G_3$. Let $m_B$ be its mean with respect to the normalized $G_3\,d\mu_\beta$ on that cube. Then for every point
$$
 |\sqrt{H(U)}-\sqrt{m_B}|\le C_qc.
 \tag{3}
$$
Indeed the square root of the mean lies between the extreme square-root values. Thus for $C_qc<\sqrt a/2$ the previously estimated event $\{m_B<a/4,\ H\ge a\}$ is empty. On every cube with $m_B\ge a$ and the same chord bound, the full physical top $T_b\le C_r G_3$ satisfies $T_b\le(4C_r/a)p_0$ pointwise for the vacuum choice and $T_b\le(4C_r/a)W_q$ for the charged choice. Arbitrary nonnegative spectators or measurable subsets inside that cube preserve the respective inequalities.

On the charged cube with $m_B\ge a$, (2) gives at each field $F\ge c_q\sqrt a$ and each $\sigma_i\ge c_q\sqrt a$, as the prefactor is bounded. It also gives $Ns_*\ge c_q'\sqrt a$. Thus the same field qualifies as a witness for both requirements of [the intrinsic charged opening test (1)](intrinsic_charged_opening.md). The original charged source on high-odds cubes still needs a comparison to $Z_0$, which vanishes locally on each such cube in the sense that the cube's massless vacuum integral is zero. The unrestricted total mass of the other cubes also remains open.

Signed by OpenAI Codex, independent calculation __phase_review__.
