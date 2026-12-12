# Local chiral curvature insertions for the detected quartet

Issue #305, C14, original thermal adjoint overlap. Li Botao, operator. OpenAI Codex, derivation on main __e45826acf1f28855325cb73babdf33465af52ab6__. Let $I_1$ be the original integral of the minimally saturated charge-four coefficient $x_b^2 B$ with $x_b=2/(b+1)$, $N=32b$, $V=N^4$ and $\beta=3\log N/\pi^2$. Write $Z_0$ for the massless vacuum integral and $Q_b$ for the original transported coisometry. The following comparison uses only a one-chirality local positive source, with a cutoff-uniform strength bound and an expected $O(N^3)$ selected quaternionic lines. Its remaining expectation is in the original gauge measure.

### A local curvature weight with an absolute exceptional error

For each site let $\lambda(x)$ be the least squared adjoint displacement summed over the three rooted positive temporal plaquettes, multiplied by $\beta$, as in [the local curvature moment](terminal_curvature_log_moment.md). On fine spin and color let $W$ be scalar site multiplication by
$$
 W(x)=\frac1{1+\log^+(1/\lambda(x))},
$$
with value zero at $\lambda(x)=0$. Thus $0\le W\le1$ and its value tends to zero where all three faces almost fix a common color direction. The cited extensive negative moment at exponent one gives a fixed $K$ such that outside a field event of absolute original top integral at most $C_r e^{-2V}Z_0$,
$$
 \sum_{\substack{x\\\mathrm{fine\ sites}}}\log^+(1/\lambda(x))\le KV .
$$
Here $r$ is the fixed terminal rank. On this set every $\lambda(x)>0$. Since one terminal block row has squared fine-site coefficient $b^{-4}$ and transport is unitary, $Q_b W^{-1}Q_b^*$ on each terminal site is the average of $W(x)^{-1}$ on its block times identity. Its norm is at most $C_0=1+32^4 K$. Factoring $Q_b=Q_b W^{-1/2}W^{1/2}$ gives the form inequality $Q_b^*Q_b\le C_0 W$ for every fine spinor there. The same estimate holds for every grid translation on the same event. It involves no additive identity error.

Write $\Pi_\chi$ for the projection onto the selected chirality and set $M=C_0x_b W\Pi_\chi$, so $0\le M<1$ for all sufficiently fine cutoffs. For any positive source $S\le1$ supported in this chirality and compatible with the charge form, use the [centered Majorana insertion](parent_child_chiral_sampling.md)
$$
 D_S=S+(1-S)^{1/2}D(1-S)^{1/2}.
$$
On every invertible field its Pfaffian in the positive physical orientation equals $p_0$ exactly. On a pure chiral kernel with orthonormal paired complex columns $E$, it equals $p_{\rm red}\sqrt{\det_{\mathbb C}(E^*S E)}$, where $p_{\rm red}$ is the product of square roots of all nonzero fine singular values. A kernel containing opposite-chirality zero modes has zero density. To check the formula for an arbitrary positive one-chirality source, give the null space eigenvalue $\eta>0$. Its regularized inverse compressed to the selected chirality is identity plus $(\eta^{-1}-1)$ times the matching kernel projection, by [the chiral inverse identity](chiral_terminal_zero_modes.md). For $\|S\|<1$, the factors from the fine determinant lemma with $S(1-S)^{-1}$ cancel the prefactor $\det(1-S)$. The remaining determinant is $p_{\rm red}^2$ times $\det_{\ker D}[\eta\,1+(1-\eta) E^* S E]$, including zero entries on opposite chirality. Let $\eta\downarrow0$ and use the nonnegative orientation. Continuity extends this calculation to eigenvalue one of $S$.

Write $\mathcal I(S)$ for the integral of this centered Pfaffian restricted to fine index four of the chosen sign, including any accidental larger kernel there. Such a larger kernel contains opposite chirality and contributes zero. On the good event compress the form inequality to the actual four-dimensional kernel and use monotonicity of the determinant of a positive matrix. On its complement use $x_b^2 B\le C_r T_b$ for the original complete top $T_b$. This gives
$$
 \frac{I_1}{Z_0}\le C_r e^{-2V}+\frac{\mathcal I(M)}{Z_0}.             \tag{1}
$$
In particular there is no factor proportional to an uncontrolled integral of $p_{\rm red}$ on the right outside the explicit local insertion. The kinetic form can also be used on all sites except those of weak curvature. For any fixed $0<u<1$,
$$
 W\le \frac{24\beta}{u}\sum_{\substack{\mu\\\mathrm{four\ axes}}}\nabla_\mu^*\nabla_\mu
       +W\,{\bf1}_{\lambda<u}.
$$
Indeed on strong sites the temporal three-face squared displacements divided by $u$ dominate identity there; on weak sites keep $W$. The [four-edge telescope](three_temporal_faces.md) bounds their full sum by $24\beta$ times the unhalved gradient form. The right side multiplied by $C_0x_b\Pi_\chi$ has norm below one eventually and also majorizes the measured residue. On the same good event the weak site count is at most $KV/\log(1/u)$. These conclusions concern the original $D$ and its true exact kernel.

### Exact sampling of a positive bounded local replacement

At each site take an independent Haar color frame if a gauge-covariant law for the sampled marks is desired. Within its selected Weyl space this gives three orthogonal quaternionic lines (one spin pair per real color). Conditional on the original field keep each of these lines independently with probability $C_0x_b W(x)$. Let $S_{\rm mark}$ be the orthogonal projection onto the kept lines. Its norm is at most one and the conditional expected number of kept lines is at most $3C_0x_b V=O(N^3)$ on every field. For fixed paired kernel columns the function $\sqrt{\det_{\mathbb C}(E^* S E)}$ of the individual strengths is multiaffine in those strengths: expand the paired terminal exterior calibration into selections of complete quaternionic lines as in [the root-frame identity](charged_root_frame_orders.md). Each corresponding squared volume is nonnegative and each selected line contributes its strength once. Equivalently use the centered Pfaffian expansion in [the positive sampling identity](parent_child_chiral_sampling.md). Independence replaces each random zero-or-one strength exactly by its mean. Consequently
$$
 \mathcal I(M)=\int_{\mathrm{chosen\ index\ four}}
         \mathbb E_{\rm mark}\,p(D_{S_{\rm mark}})\,d\mu_\beta .
$$
This equality holds for every fixed choice of the color frames as well. The same random sources have the exact ordinary weight $p_0$ on neutral fields, including accidental paired kernels where both sides vanish. Equation (1) leaves the one-sided marked charge-four integral divided by $Z_0$ to be bounded. It makes no assertion that the marked probabilities are independent of the input gauge field before conditioning.

### Necessary support on the detected Gaussian-loop patches

On every charged field in [the rough physical patch union](gaussian_local_charge_four_vacuum.md), every unit fine kernel vector $\psi$ satisfies, in unweighted site norms,
$$
 \|\psi\|_{\ell^4}\le C/N,\qquad
 \sqrt{\det_{\mathbb C}(E^*Q_b^*Q_b E)}\ge c>0 .                       \tag{2}
$$
For the first statement put $w=B_N^{-1}\psi$ using the site corrector of that construction and let $D_{\rm sm}$ be its fixed smooth overlap. Both site multipliers $B_N$ and $B_N^{-1}$ have bounded site norm. The rough-center estimate there bounds $\|(D_{\rm rough} B_N-B_N D_{\rm sm})w\|$ by $o(1)\|D_{\rm sm}w\|+o(1)\|w\|/N$. Link noise at most $c_*/N$ on the actual patch changes $D_{\rm rough}$ in norm by at most $C/N$, by its gapped Wilson contour. Since the actual $D\psi=0$, absorption gives $\|D_{\rm sm}w\|\le C/N$. The [smooth-reference Sobolev estimate](thin_terminal_lines.md), equation (2), gives $\|w\|_{\ell^4}\le C/N$ and the site multiplier gives the claim for $\psi$. The second bound is the original uniform terminal detection on that patch.

For any positive one-chirality contraction $S$ supported on a set $\Gamma$ of sites, even if selected after seeing the full field, Cauchy–Schwarz and (2) give
$$
 \langle\psi,S\psi\rangle\le
 \sum_{\substack{x\in\Gamma\\\mathrm{sites}}}\|\psi(x)\|^2
 \le C|\Gamma|^{1/2}/N^2.
$$
This covers a positive local bond insertion with the sites at both endpoints included. On the quaternionic two-line kernel the detected volume is the square root of a four-dimensional complex determinant, hence at most $C|\Gamma|/N^4$. The physical strength times the original volume in (2) is bounded below by $c/N^2$. It follows pointwise on this patch that
$$
 \mathbb E_{\rm mark}p(D_S)\le
 C\,\frac{\mathbb E_{\rm mark}|\Gamma|}{N^2}\ x_b^2 B .
 \tag{3}
$$
In particular the ratio tends uniformly to zero if the conditional expected support is uniformly $o(N^2)$. The same relative bound follows after any nonnegative spectator and integration restricted to that patch, whose absolute weight in vacuum units is [exponentially small](periodic_patch_haar_cost.md).

For independent site selection with conditional probabilities at most $p$, let $q_x$ be the sum of squared site norms of the four orthonormal kernel columns. Then $\sum_x q_x=4$ and $\sum_xq_x^2\le C/N^4$ by (2). The compressed determinant volume is at most $(\sum_{x\in\Gamma}q_x)^2$, by the trace bound for its positive Gram matrix. Distinct site indicators now have joint expectation at most $p^2$, so (3) improves to the pointwise comparison
$$
 \frac{\mathbb E_{\rm mark}p(D_S)}{x_b^2B}
 \le C N^2(p^2+p/N^4).                                                 \tag{4}
$$
The same bound with a fixed changed constant covers independent fixed-range marks with site occupancy bounded by $p$ and independent occupancies beyond a fixed range. For the finitely many nearby offsets the sum of $q_xq_{x+y}$ is at most $\sum_xq_x^2$ by translation and Cauchy–Schwarz. Thus rates $p=o(1/N)$ cannot give cutoff-uniform domination on these actual charged fields. For uniformly and independently sampled sites this requires expected support at least of order $N^3$ for such domination. The local curvature sampling in (1) meets that order as an upper bound. Equations (3)–(4) do not exclude a more economical comparison restricted to the unrestricted unit spectator.

Signed by OpenAI Codex, independent calculation __source_review__.
