# The clover divergence and the four- and six-gluino mass residues

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap E13/E15. Li Botao, operator. OpenAI Codex, calculation. Input main `798dabeac642e787ed73229b653cbe9c64ab2b51`. On the original zero-center thermal torus take zero bare mass, the [November half-normalized overlap and its Ginsparg–Wilson identity](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), and the [regulated supersymmetry changes (11)](ward20_current_and_defect.md). The Wilson kernel is gapped on the admitted collar. The two commuting, opposite-Weyl ghosts $\xi,\eta$ are constant on the fundamental box and extended antiperiodically in time. Their vector $v_\rho=\xi^TC\gamma_\rho\eta$ is periodic. Write $K\lambda=\{Q_\xi,Q_\eta\}\lambda$ for the gluino component and $P_t=(1+t\,\mathrm{chir})/2$ for either Weyl projection, $t=\pm1$.

### The fieldwise clover trace

Let $W_{\rho\sigma}(x)$ denote half the fundamental trace of the positive $\rho\sigma$ plaquette at site $x$. On a site function, $T_\rho^{-1}$ in the following formula means translation by one site backwards, with periodic continuation of this scalar. The trace at $x$ runs over the original spin and adjoint color. On every gauge field,
$$
\operatorname{Tr}\big(P_tK_{x,x}\big)=\frac34
\sum_{\substack{\rho<\sigma\\\rm coordinate\ planes}}
\left[
 v_\rho(1-T_\rho^{-1})(1+T_\sigma^{-1})
+v_\sigma(1-T_\sigma^{-1})(1+T_\rho^{-1})
\right]W_{\rho\sigma}(x).                                             \tag{1}
$$
In particular $\operatorname{Tr}(P_tK)=0$ separately for both Weyl spaces. The trace statement holds on the original torus including the seam.

For a leaf with fundamental holonomy $U_p$, only its first and last edges contain the input gluino at the base. Reversing a link differentiates its inverse with a minus sign. In the color trace the diagonal coefficient from either endpoint of $U_p-U_p^{-1}$, before its signed spin factor, is
$$
-2\sum_{\substack{i=1,2,3\\\rm color\ generators}}
 \operatorname{tr}\big[T_i^2(U_p+U_p^{-1})\big]=6 W_p ,
\qquad T_i=-i\sigma_i/2 .
$$
Here $\operatorname{tr}$ is the fundamental trace and $W_p=\operatorname{tr}U_p/2$. The prefactors $(2/g)(g/2)(1/8)$ give $1/8$. For an edge in direction $\mu$, the Weyl trace of the two spin dyads is
$$
\tfrac12\operatorname{Tr}\big(P_t\gamma^{\rho\sigma}\gamma(v)\gamma_\mu\big)
=\delta_{\rho\mu}v_\sigma-\delta_{\sigma\mu}v_\rho
\quad(\mu\in\{\rho,\sigma\}).
$$
This uses $2(\eta\xi^TC+\xi\eta^TC)=\gamma(v)$ and $\gamma^{\rho\sigma}=[\gamma_\rho,\gamma_\sigma]/2$. The axial trace vanishes because one plane direction repeats. In order of first hop $+\rho,+\sigma,-\rho,-\sigma$, the first and last hops together supply $v_\rho+v_\sigma,-v_\rho+v_\sigma,-v_\rho-v_\sigma,v_\rho-v_\sigma$. The corresponding positive plaquette bases are $x,x-\hat\rho,x-\hat\rho-\hat\sigma,x-\hat\sigma$. This gives (1). At a lifted endpoint the source gluino and its ghost acquire the same seam sign. The diagonal expression only uses the ghost product at $x$. For varying profiles the local formula holds with $v(x)$ outside the differences; the global zero uses constant $v$.

### The homogeneous chiral mass source

Use the fine [centered mass coefficients $F_j$](reflected_chiral_powers.md) with the full projection $P_t$. There are three chiral quaternionic lines at each fine site. For an orthogonal decomposition with line projectors $P_i$ set $S_i=\lambda^T C P_i\lambda/2$. At strength $u$ the source is
$$
\sum_{\substack{0\le j\le 3N^4\\\rm mass\ degrees}} u^j F_j
=\prod_{\substack{i\\\rm Weyl\ lines}}[1+u(S_i-1)].
$$
Thus $F_2,F_3$ have four and six Wick-subtracted gluino rows, including their coincident contacts. On a field whose entire kernel has chirality $t$ and complex dimension $q$, let $\Pi_0$ be its orthogonal projection, $p_{\rm red}$ the oriented reduced Pfaffian, and $\nu=tq$ the signed fine index. In this statement $q=0$ includes invertible fields. With $\mathcal L=\{Q_\xi,Q_\eta\}$, the undivided answer at fixed links is
$$
\int d\lambda\,e^{\lambda^T CD\lambda/2}
\,\mathcal L\!\sum_{\substack{j\\\rm mass\ degrees}}u^j F_j
=p_{\rm red}\,u^{q/2}
\left[\operatorname{Tr}(\Pi_0 K)+
u\operatorname{Tr}\big((P_t-\Pi_0)K\big)\right]
=p_{\rm red}\,u^{q/2}(1-u)\operatorname{Tr}(\Pi_0 K).                \tag{2}
$$
A kernel containing any opposite-chirality vector gives zero throughout (2)'s left side. At $\nu=4t$, $q=4$, the two coefficients are equal and opposite at each field. Neither requires a division by the massless vacuum Pfaffian, which vanishes on that stratum.

To verify (2), at the field being evaluated choose a fixed quaternionic orthonormal frame with its first $q/2$ lines in the kernel. The source is independent of this choice since for $u\ne1$ its product is $(1-u)^{3N^4}\exp[u\lambda^TCP_t\lambda/(2(1-u))]$, and both sides extend as polynomials. Thus the frame can be held constant in the variation. On the complementary Weyl coordinates the ordered Gaussian contraction is $-(P_t-\Pi_0)C^{-1}$, from Ginsparg–Wilson on the invertible complement. Kernel coordinates require full saturation. An off-diagonal line replacement has zero integral: it leaves an odd number of coordinates on two distinct lines, while complementary contractions and kernel top-degree extraction are diagonal in the line decomposition. On a kernel line the original top coefficient is $u$, and varying its two rows multiplies it by the complex trace of the diagonal block of $K$. On a complementary line $S_i$ has Gaussian reading one, so its factor has reading one and its variation gives $u$ times that block trace. Multiplication by the remaining factors yields the first equality. The second follows by summing (1). Equivalently, at $u=1$ the source is the top exterior product of the entire selected Weyl space, whose variation is its trace times that product. A mixed or opposite kernel has an unsaturated coordinate regardless of the row replacements, since $K$ preserves chirality.

The [regulated translation comparison](mixed_ghost_gluino_equation_momentum.md) adds $4v\cdot\nabla^c\lambda$ on each fundamental gluino. The central transports satisfy $(\nabla^c_\rho)^TC+C\nabla^c_\rho=0$, including the thermal sign, and commute with $P_t$. They annihilate the homogeneous quadratic $\lambda^TCP_t\lambda$ by the even product rule, hence every $F_j$ separately. The gluino equation replacement $2\gamma(v)D\lambda$ gives zero after Berezin integration on each $F_j$: integration by parts contracts it with an ordinary same-Weyl row through $P_t\gamma(v)C^{-1}P_t^T=0$. This includes the within-bilinear pairing. The statements also hold after multiplication by any bounded gauge spectator external to the variation and integration in the original $Z_0$ units. Equation (2) is a relation between distinct source coefficients. Closure requires the individual coefficients with their own BV terms.

### Three separated gauge-invariant bilinears

At distinct fine sites the [centered bilinear](mixed_ghost_mass_pair_inversion.md) is $M(x)-3$ with $M(x)=\lambda(x)^TCP_t\lambda(x)/2$, summed over the three colors. Let $x,y,z$ have pairwise torus edge distance greater than two. The clover variation at its base reads gluinos at vertices at distance at most two, so no pair in [the six-row contact formula (4)](mixed_susy_ghost_chiral_bracket_hierarchy.md) connects distinct sites. The only possible contractions lie inside the three individual bilinears. For the one at $x$, contraction of the two varied slots with $-C^{-1}$ gives $\operatorname{Tr}(P_tK_{x,x})$, with a plus sign from the skew charge form. On every admitted field this gives
$$
\begin{aligned}
&\int d\lambda\,e^{\lambda^T CD\lambda/2}\,
 \mathcal L[(M(x)-3)(M(y)-3)(M(z)-3)]\\
&=\sum_{\substack{(x',y',z')\in\{(x,y,z),(y,z,x),(z,x,y)\}\\\rm cyclic\ sites}}
 \operatorname{Tr}(P_tK_{x',x'})
 \int d\lambda\, e^{\lambda^T CD\lambda/2}(M(y')-3)(M(z')-3).
\end{aligned}                                                        \tag{3}
$$
Only the minimal $\nu=4t$ stratum contributes. The four-row factor on the right is the [nonnegative polarized kernel determinant (1)](chiral_bilinear_separation_law.md) for the two site projectors. Central translation has zero on-site diagonal and range one, hence zero six-row reading here. The equation-of-motion replacement vanishes by the same Berezin identity as above. These are undivided equalities for the massless gauge–Majorana integrand. The unrestricted four-row scale relative to $Z_0$ and the BV cancellation for general source profiles remain open.

Signed by OpenAI Codex.
