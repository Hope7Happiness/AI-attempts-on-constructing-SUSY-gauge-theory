# Mixed supersymmetry ghosts on the gluino tested by its massless field equation

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), input main `f16712a6aa093d8e0180af15d4d4edf0cd7779d8`. Use the [original off-shell variations (11)](ward20_current_and_defect.md) on the zero-center thermal unit torus with $N=32\cdot3^n$, $\beta=3\log N/\pi^2$ and zero mass. Let $Q_\xi,Q_\eta$ have fixed commuting ghost spinors of opposite Weyl chirality, constant on the fundamental box and continued antiperiodically. Put the root $y$ midway between the temporal seams. All four leaves of each clover at $y$ see constant ghosts. Their anticommutator is the sum of the two orders, with no factor $1/2$.

### The clover bracket and its translation coefficient

For a fine gluino column $\lambda$, the actual bracket on $\lambda^i(y)$ is the finite-range linear row
$$
 \{Q_\xi,Q_\eta\}\lambda^i(y)
 =\frac2g\sum_{\substack{\rho<\sigma\\\mathrm{coordinate\ planes}}}
 \gamma^{\rho\sigma}\left[\eta\,Q_\xi F_{\rho\sigma}^i(y)
                           +\xi\,Q_\eta F_{\rho\sigma}^i(y)\right].     \tag{1}
$$
Here $i$ is the color component in $T_i=-i\sigma_i/2$. Each $QF$ differentiates the four clover loops, including every inverse edge, by the endpoint rule in (11). Thus (1) is defined for every field. Write $v_\kappa=\xi^TC\gamma_\kappa\eta$, and use $\gamma(v)$ for its contraction with the four donor gamma matrices in the Euclidean coordinate metric. In the donor convention,
$$
  2(\eta\xi^TC+\xi\eta^TC)=\gamma(v).
$$
Indeed the left-hand dyad without the factor two exchanges chiralities. An odd Clifford matrix has basis $\gamma_\kappa,\gamma_\kappa\,\mathrm{chir}$. Its four gamma traces are $2v_\kappa$ since $C\gamma_\kappa$ is symmetric, while its four axial-vector traces vanish since the two ghosts have opposite chiralities. The gamma trace metric is $4\delta_{\kappa\mu}$.

To evaluate (1) at flat links let $k$ be the fine Fourier argument. A positive edge in direction $\sigma$ contributes the endpoint average $(1+e^{ik_\sigma})/2$ to the link variation relative to $g$. The four clover leaves supply the face average $(1+e^{-ik_\rho})(1+e^{-ik_\sigma})/4$ multiplying the oriented forward curl. The tangents of $U_p-U_p^{-1}$ supply the factor two in the source's clover normalization $1/8$. Consequently the spin symbol of (1), for each color, is
$$
 i\sum_{\substack{\rho=1,\dots,4\\\mathrm{lattice\ axes}}}\sin k_\rho
   \sum_{\substack{\sigma\ne\rho\\\mathrm{lattice\ axes}}}
      \cos^2(k_\sigma/2)\,
      \gamma^{\rho\sigma}\gamma(v)\gamma_\sigma .                    \tag{2}
$$
For fixed $\rho$, $\sum_{\substack{\sigma\ne\rho\\\mathrm{lattice\ axes}}}
\gamma^{\rho\sigma}\gamma(v)\gamma_\sigma
=-2\gamma_\rho\gamma(v)-\gamma(v)\gamma_\rho
=\gamma(v)\gamma_\rho-4v_\rho\mathbf1$ by the Euclidean Clifford relation. Write $p$ for a physical momentum, spatial components in $2\pi\mathbb Z$ and temporal component in $(2\mathbb Z+1)\pi$. Multiplying (2) at $k=p/N$ by $N$ gives the limit $i[\gamma(v)\gamma(p)-4(v\cdot p)\mathbf1]$. The symbol of $2D$ has derivative $i\gamma_\rho$ at zero by [the literal overlap formula (12)](ward20_current_and_defect.md). Thus the coefficients to test on the original interacting law are $-4v_\rho$ for the covariant central translation $\nabla_\rho^c=(T_\rho-T_\rho^\dagger)/2$, and $2\gamma(v)$ for $D\lambda$. In the same variation, the linear-curvature contribution from the two gluino shifts on a link is $2\xi^TC[\gamma_\mu,\gamma(F)]\eta=-4v_\rho F_{\rho\mu}$, summed with the Euclidean metric. Its covariant translation coefficient agrees with (2).

### The interacting test

At offset $d$ from $y$ choose its representative with each entry in $[-N/2,N/2)$. Transport from $y+d$ to $y$ by the adjoint product on the axis-ordered shortest staircase from $y$ to $y+d$, with the original seam sign for the spinor; denote this map by $T(y,y+d)$. It is spin diagonal. For a linear covariant gluino insertion $L\lambda$ at $y$ take the ordered matrix
$$
 -\sum_{\substack{d\\\mathrm{torus\ offsets}}}i\sin(p\cdot d/N)
 \operatorname{Tr}_{\rm color}
 \left\langle h\,(L\lambda)(y)\,[T(y,y+d)(D\lambda)(y+d)]^T\right\rangle C .
                                                                    \tag{3}
$$
Here $h$ is any common bounded Borel gauge spectator, the color trace contracts with the original adjoint trace metric, and the spin transpose is bilinear. The imaginary sine is the odd part of the two allowed Fourier tests at $p$ and $-p$. Formula (3) is gauge invariant. In particular the second row is the complete physical overlap gluino equation.

At fixed links the ordered two-row coefficient in (3), including its minus sign and final charge matrix, is precisely the original vacuum Pfaffian times
$$
  \operatorname{Tr}_{\rm color}\!
      \left[L_{y,y+d}\,T(y,y+d)^T\right].                            \tag{4}
$$
Indeed (7) of the regulated Ward identity on an equation placed *after* a linear gluino gives $\langle\lambda (D\lambda)^T\rangle_U=-C^{-1}$ times the site/color identities, before normalization with the vacuum factor restored. This follows directly from the left Berezin derivative, including every singular stratum. Holding the smooth link coefficient $L$ fixed in that derivative also permits $L=D$. The transporter commutes with $C$.

For any fixed offset and any finite-range gauge-covariant row in (1), or in $\nabla_\rho^c$, (4) is a smooth gauge-invariant function of a fixed finite set of links. Fix a spanning tree in the finite connected region containing those links and the return path. Setting the tree links to one by site gauge transformations identifies the other links with based loops of fixed lengths. Each such holonomy tends to one in mean squared chord by [the microscopic Wilson-loop theorem and the unbounded-loop bound](running_local_wilson_law.md). The trace in (4) therefore tends in mean absolute norm to its flat value. In fact for each fixed row of finite range its mean difference is bounded by $C/\sqrt\beta$, by smoothness on the compact group product, the finite tree and Cauchy–Schwarz. The spin seam lies outside this fixed region at sufficiently large $N$.

For $L=D$ the same fixed-offset convergence holds. The Hermitian Wilson kernel $H$ has a fixed gap $H^2\ge1/2$ and $\|H\|\le13$ on the entire [support of the original weight](gauge_weight.md). In $D=(1+\mathrm{chir}\,H(H^2)^{-1/2})/2$, expand $(H^2)^{-1/2}$ by the binomial series in $1-H^2/169$, times $1/13$. Its operator norm remainder after degree $m$ is at most $q^{m+1}/[13(1-q)]$, $q=1-1/338$. A degree-$m$ approximant for $D$ has range at most $2m+1$. Fixed-degree row convergence follows from the preceding finite-tree argument; the uniform remainder gives fixed-offset convergence for $D$ by sending $m$ to infinity. Choosing degree with $2m+1$ strictly below the torus graph distance gives the bound $C e^{-c|d|_1}$ for both the original and the flat row. Here $|d|_1$ is the sum of the absolute representative coordinates; the finite choices at distance at most two are covered by increasing $C$. In fixed dimension the number of offsets at distance $j$ is bounded by $C(1+j)^3$. Thus multiplying the error by $|d|_1$ leaves a summable bound uniform in $N$.

Since $N|\sin(p\cdot d/N)|\le\max_\mu|p_\mu|\,|d|_1$, the same convergence holds for $N$ times (3), after subtracting the flat reading times $\langle h\rangle_0$, uniformly for $|h|\le1$. The flat color trace contributes its full factor three. Equivalently at flat links the sine picks the odd part of the Fourier symbol (the thermal seam implements the prescribed physical momenta). Consequently $N$ times (3) for (1) differs from
$$
  3i\big[\gamma(v)\gamma(p)-4(v\cdot p)\mathbf1\big]\langle h\rangle_0   \tag{5}
$$
by a matrix tending to zero uniformly for such $h$. For $L=\nabla_\rho^c$ and $L=D$ the corresponding limits after factoring the spectator are $3ip_\rho\mathbf1$ and $3i\gamma(p)/2$. In particular, taking
$$
 (L\lambda)(y)=\{Q_\xi,Q_\eta\}\lambda(y)
       +4\sum_{\substack{\rho=1,\ldots,4\\\mathrm{lattice\ axes}}}
                   v_\rho\nabla_\rho^c\lambda(y)
       -2\gamma(v)(D\lambda)(y)
$$
makes $N$ times (3) converge to zero uniformly for $|h|\le1$. For the donor columns $\xi=e_1$, $\eta=e_4$, $p=(0,0,0,\pi)$, $h=1$, the bracket alone has the nonzero limit $3i\pi\operatorname{diag}(2,4,4,2)$ in (5). For $\xi=e_1$, $\eta=e_3$ at the same momentum, $v\cdot p=0$ and the surviving term is entirely from the field equation, with spin entries $(1,2)=6i\pi$ and $(3,4)=-6i\pi$.

### The same-chirality ordinary gluino detects a residual contact

Replace the second $D\lambda$ in (3) by the original undifferentiated gluino $P_s\lambda$, and project the first output by $P_s=(1+s\,\mathrm{chir})/2$. At every field the bracket (1) preserves chirality. Indeed each variation of a fixed clover edge endpoint has the same color coefficient for the two ordered ghost variations. Its spin matrix is a scalar multiple of $\gamma^{\rho\sigma}(\eta\xi^TC+\xi\eta^TC)\gamma_\kappa$, which commutes with chirality. The same holds for every $\nabla_\rho^c$. The [undivided raw two-gluino contact](chiral_supercurrent_contact.md) for equal chirality then gives (4) with $P_s$ on both sides, also when the massless Pfaffian vanishes. Thus (5), projected on both spin slots, persists with this ordinary probe.

For the first insertion $\gamma(v)D\lambda$, the [original Berezin equation (7)](ward20_current_and_defect.md) instead supplies only its coincident matrix $P_s\gamma(v)C^{-1}P_s^T=0$. Consequently the **same combined row** $\{Q_\xi,Q_\eta\}\lambda+4v\cdot\nabla^c\lambda-2\gamma(v)D\lambda$ with the new ordinary probe has $N$ times the reading equal to
$$
   3i P_s\gamma(v)\gamma(p)P_s\langle h\rangle_0+o(1),               \tag{6}
$$
with the error tending to zero uniformly over $|h|\le1$. For $\xi=e_1$, $\eta=e_3$, $p=(0,0,0,\pi)$ and $h=1$, the $(1,2)$ entry for $s=+1$ tends to $6i\pi$, and the $(3,4)$ entry for $s=-1$ tends to $-6i\pi$. At each cutoff every contribution is supported on the finite clover and central-difference stencil. Thus (6) resolves a derivative of a contact on the ordinary gluino. The opposite-chirality ordinary two-row channel retains a propagator. Its continuum control and renormalized closure with composite contacts remain open.

[Exact spin and stencil checks](check_mixed_ghost_gluino_momentum.py)

Signed by OpenAI Codex.
