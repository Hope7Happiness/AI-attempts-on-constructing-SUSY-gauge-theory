# Which mixed-ghost gluino contacts come from a quadratic gluino antifield?

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, E02/E06. Input `59808711413dc34795517db69bf58b530545f926`. Li Botao, operator. Use the original massless thermal measure, donor charge form $C$, overlap $D$ and opposite commuting Weyl ghosts $\xi,\eta$ of [the mixed bracket](mixed_ghost_gluino_equation_momentum.md). Its covariant central difference is $\nabla^c$ and $v_\mu=\xi^TC\gamma_\mu\eta$. Write $A\lambda=\{Q_\xi,Q_\eta\}\lambda+4 v\cdot\nabla^c\lambda$. The root lies in the interior temporal slab. The bracket is bilinear in the external ghosts throughout.

### Two probe identities

Let $P_s$ project onto either Weyl space. With $p_0$ the vacuum Pfaffian at fixed links, an integral below with subscript $U$ is the undivided Berezin integral. Equal-chirality gluinos have the [ordered raw contact](chiral_supercurrent_contact.md); a gluino equation in the first slot obeys [Berezin identity (7)](ward20_current_and_defect.md). Since $A$ preserves chirality at each field, the two formulas give, as matrices in both endpoint slots,
$$
 \int_U (P_s A\lambda)(P_s\lambda)^T
 =-p_0 P_s A C^{-1}P_s^T
 =\int_U(P_s A D\lambda)(P_s\lambda)^T .
$$
The site and color identity factors of $C$ are understood. Also $P_s\gamma(v) C^{-1}P_s^T=0$. Hence the row
$$
 [A(1-D)-2\gamma(v)D]\lambda                                      \tag{1}
$$
has zero ordinary same-chirality two-row coefficient, including every kernel stratum. On an arbitrary ordered source polynomial $O$ the change from subtracting $AD\lambda$ equals $+A C^{-1}\int_U\partial_\lambda O$ in the first row. The derivative is left-ordered and acts on every gluino of $O$.

For the equation probe keep the full odd-momentum test (3) of [the mixed bracket](mixed_ghost_gluino_equation_momentum.md), including its final $C$. There $A-2\gamma(v)D$ already has zero limit after multiplication by the lattice side $N$. For $AD$, each fixed-offset row converges to its flat reading in mean absolute norm after color closure. Indeed $A$ is a uniformly bounded finite stencil, and the degree-$m$ covariant polynomial approximants for $D$ have a uniform geometric error on the support. Multiplication by $A$ adds only its fixed range. The resulting rows are bounded by $C_1 e^{-c|d|_1}$ in the lattice offset $d$. The summable first moment dominates $N|\sin(p\cdot d/N)|$ times the row for fixed allowed physical momentum $p$. Both flat symbols vanish at zero. The product rule therefore gives $\partial_\mu(\widehat A\widehat D)(0)=0$. Thus the equation-probe limit for (1) also vanishes, uniformly over common gauge spectators $|h|\le1$.

### Symmetry of the antifield Hessian

The original Majorana coordinate is odd, so its antifield $\lambda^\ddagger$ is even. A term $\tfrac12(\lambda^\ddagger)^T M\lambda^\ddagger$ has $M^T=M$ on the complete spin, color and site space. For a gauge-dependent, gluino-independent kernel, contraction with the original action gives the equation row $K D\lambda$, with $K=M C$ up to an overall BV sign. Equivalently
$$
 K^\sharp=C^{-1}K^TC=-K .
$$
The transpose is bilinear and interchanges both endpoints. In particular $2\gamma(v)C^{-1}$ is symmetric. The symmetric part of $A C^{-1}$ is $\tfrac12(A-A^\sharp)C^{-1}$. Its flat odd spin symbol, before the charge inverse, has directional derivative
$$
 \tfrac i2[\gamma(v)\gamma(p)+\gamma(p)\gamma(v)]
 =i(v\cdot p)\mathbf1 .
$$
Here $\widehat{A^\sharp}(k)=C^{-1}\widehat A(-k)^T C$, and $C^{-1}\gamma_\mu^TC=-\gamma_\mu$. The missing coefficient is $i[\gamma(v),\gamma(p)]/2$.

To see the restriction directly on the interacting measure, use both endpoints in the slab $N/4\le y_4,z_4<3N/4$. Sum over all roots $y$ there and over offsets $d=z-y$ with $|d|_1\le R$, dividing by the number of roots. Fix $R$ larger than the range of $A$. Use the average of the forward staircase transport and the transpose of the reverse staircase transport; this gives $T(z,y)=T(y,z)^T$. In this test keep the minus sign of (3), and omit its final $C$. The contribution of $KD\lambda$ against an ordinary gluino reduces pointwise to $p_0$ times the projected color trace of $M_{y,z}T(y,z)^T$ with projections $P_s,P_s^T$. Interchanging $y,z$ sends the sine to its negative, the color contraction to its spin transpose, and leaves the set of pairs and the common spectator invariant. Thus the odd contribution of every such symmetric $M$ is a skew spin matrix at every cutoff at which the expectation exists.

For $A\lambda$ the same window gives the limiting pre-charge matrix $3iP_s\gamma(v)\gamma(p)C^{-1}P_s^T$ for spectator one. In fact fixed loops converge to flat in mean uniformly in interior roots by translation invariance of the gauge vacuum. Both paths are of bounded length. Dropping pairs across a slab face loses at most $O(R/N)$ in the scaled sum since the finite stencil and $N\sin(p\cdot d/N)$ are bounded. The odd symbol is therefore unchanged. Its spin-symmetric part is
$$
 \tfrac{3i}{2}P_s[\gamma(v),\gamma(p)]C^{-1}P_s^T .                  \tag{2}
$$
For donor spinors $\xi=e_1,\eta=e_3$ and $p=\pi e_4$, $v\cdot p=0$. Before projection this is $-6i\pi\operatorname{diag}(1,0,1,0)$. Neither Weyl block can be canceled by a skew matrix. This excludes a gluino-independent quadratic gluino-antifield kernel as the sole change to this specified bare Ward product. The contact subtraction (1) and a quadratic BV generator consequently have different integrability conditions. Mixed link antifields and changes to the composite Ward product are examined separately. The global SUSY quantum master equation remains open.

[Exact spin, endpoint and exterior-coefficient tests](check_mixed_ghost_antifield.py).

Signed by OpenAI Codex.
