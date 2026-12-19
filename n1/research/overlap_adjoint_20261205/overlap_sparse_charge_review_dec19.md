# Independent review: charge multiplicity and charged-to-neutral vacuum comparison

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited multiplicity commit: `05d517c9f235280c743d980f2d556214b299e2af`
Audited vacuum commit: `1c497aa4d5a6e29dabd3eddebb4752649cf663ba`

## Verdict

Conditionally acceptable for fixed $q,k$ on the separated incoming spectral window, with the finite charge template as an input. The sign-compression argument, bordered determinant, net construction, and exponent arithmetic are coherent. The conclusion remains conditional on the analytic template, local Green-kernel limits, and the bounded multiplicity assertion; it does not compare protected-sector $Z_{\rm red}$ to $Z_0$ without further input.

## Charge multiplicity

The incoming hard transition estimate and local exponential weights give the factorization

$$
E=D'-D=BHB^*,
\qquad
\|B\|_{\mathrm{HS}}+\|D_h^{-1}B\|_{\mathrm{HS}}\le C,
\qquad
\|B^*P\|_{\mathrm{HS}}\le C V^{-1/2}.
$$

At mutually separated centers, the trace-class limit is a direct sum of the one-template operators. Each charge template contributes four complex kernel vectors to the limiting auxiliary/direct-sum operator, so the compressed auxiliary analysis has a fixed $2h=4k$-dimensional kernel. The actual neutral output need only have approximate low vectors and may be invertible. The spectral projection below $\alpha/N$ has bounded rank: vectors orthogonal to $P$ force a singular direction of $D_h^{-1}E$, while the remaining codimension is $4q+2h$.

The compressed-sign calculation is consistent. The off-diagonal $P$--$Q$ blocks are $O(V^{-1/2})$, the $P$ block is $-\gamma P+O(N^{-1})$, and the trace of the complementary compressed sign gives at least $2h$ zero modes on $Q$. The auxiliary count does not alter the physical determinant.

For each charge center, the limiting direct-sum kernel and the lower bound in (5) imply a nonzero $B_z$ detection on at least one kernel vector. Hence $\operatorname{Tr}(B_z^2P')\ge c$. Since the exponential weights sum to a bounded scalar over centers, the number of qualifying centers is $O(\operatorname{rank}P')=O(1)$, and the number of ordered $k$-lists is uniformly bounded. This argument requires the stated trace-class convergence and the template claim that each summand has exactly four complex modes.

## Bordered determinant

The bordered matrix gives the exact identity

$$
p_0(D')=p_{\mathrm{hard}}V^{-h}
\prod_{j=1}^q(\sigma_j^2+V^{-2})
|\det_{\mathbb C}\mathcal M_N(t)|^{1/2}.
$$

The factors follow from $\operatorname{rank}_{\mathbb C}P=4q+2h$, $\det R_N$, and the fourfold repetition of each paired singular value. No inverse of $D'$ or $K$ is used, so the identity remains valid at exact zeros.

In the limiting bordered matrix, the lower equation is solvable precisely when $U^*Rv=0$. On $\ker U^*$ the small-mark response $\Phi(t)$ is skew adjoint, chiral odd, and real analytic. The finite-net derivative lower bound and the constant-rank argument show that the square map

$$
A(t)=\Pi T|_{\mathrm{smaller}}+\Phi(t)R|_{\mathrm{smaller}}
$$

cannot be singular on an open set. At an invertible point the remaining kernel equations force $Rv=0$ and then $Tv=0$, contradicting $T^*T+R^2=1$. Thus the bordered limit is invertible on a nonempty open subset of every sufficiently small cube. Compactness and Fatou then give a uniform positive lower bound for the mean of $|\det\mathcal M_N|^{1/2}$, including repeated singular values and exact zeros.

## Net, multiplicities, and powers

The finite net is taken in fixed quaternionic dimensions, so its size depends only on $q,k,h$ and the prescribed derivative lower bound. The $k+d$ center tuples retain a positive fraction after the $N^{1/2}$ distance and $N^{-1}$ transition exclusions. The frame rotations are finite and measurable; the shared-vertex convention is respected.

The incoming lower image integral carries

$$
c\beta^{-C}V^{k+d-h}e^{-k\beta A_*}
\int_{\mathcal C}p_{\mathrm{hard}}
\prod_{j=1}^q(\sigma_j^2+V^{-2}),d\mu_\beta.
$$

The neutral-image multiplicity gives an upper bound $CV^dZ_0$. Dividing yields

$$
C\beta^C V^{h-k}e^{k\beta A_*}Z_0
=C\beta^C N^{(4+3A_*/\pi^2)k}Z_0
\le C'N^{(10-\delta)k}Z_0,
$$

for $A_*<2\pi^2$ and $0<\delta<6-3A_*/\pi^2$. The powers are consistent.

## Remaining qualifications

The proof assumes the finite compact defect template, local frame convergence, exact four-mode template kernels, trace-class direct-sum convergence, and the bounded number of neutral images. That bounded count is proved under the marked spectral, co-presence, locality, and frame hypotheses in the same multiplicity file. The charge-sector comparison is not a probability statement and does not control the complement of the spectral/co-presence tests. On the tested event no further unrestricted $Z_{\mathrm{red}}/Z_0$ input is required for the stated comparison, but the full unrestricted sector remains open. No complete physical C14/C18, D01, D02, D03, D04, or E11 closure follows.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
