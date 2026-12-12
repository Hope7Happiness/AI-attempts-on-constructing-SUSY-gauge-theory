# A mixed antifield that works for every linear gluino probe

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), input `59808711413dc34795517db69bf58b530545f926`, adjoint overlap, E06/E13. Li Botao, operator. Use the original thermal massless lattice, spin structure and positive Berezin exponent of [the undivided Ward identity](ward20_current_and_defect.md). The November chiral source defines the half overlap and proves its Ginsparg–Wilson identity using the square of the polar sign under the safe Wilson-kernel hypothesis. The actual plaquette support provides that gap here. The factor $1/2$ in $D$ fixes its free derivative $i\gamma_\mu/2$. [November definition and proof](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64) · [actual support](gauge_weight.md).

### The gauge identity at one site

Fix an interior site $y$. For $T_k=-i\sigma_k/2$ in the original color basis, $t_k=\operatorname{ad}T_k$ is its real three-dimensional adjoint matrix. Let $G_k$ differentiate a site gauge rotation of the links at $y$, multiplying outgoing links on the left and incoming links on the right by the inverse rotation. It holds gluinos fixed. Let $R_k$ rotate only $\lambda_y$ by $t_k\lambda_y$ as an even Grassmann derivation. The original unintegrated Haar–Berezin density $\rho$ includes the gauge weight and gluino exponential. Gauge invariance gives $(G_k+R_k)\rho=0$ pointwise. Each $G_k$ has zero Haar divergence, and $R_k$ has zero Berezin divergence since $\operatorname{tr}t_k=0$. All weighted formulas use the smooth extension across the gauge collar.

For any original odd gauge-covariant gluino column $F$ at $y$ bilinear in the two global SUSY ghosts, $(G_k+R_k)F=t_kF$. The adjoint Casimir is $\sum_{\substack{k=1,2,3\\\mathrm{color\ generators}}}t_k^2=-2\mathbf1$, as each $t_k$ is the cross product with the $k$th basis vector. It follows in the Grassmann algebra that
$$
 \frac12\sum_{\substack{k=1,2,3\\\mathrm{color\ generators}}}G_k(\rho t_k F)
 =-\rho F-\frac12\sum_{\substack{k=1,2,3\\\mathrm{color\ generators}}}R_k(\rho t_k F).                    \tag{1}
$$
This is the gluino-output component of one mixed antifield polynomial. In the [Haar BV convention (1)](mixed_ghost_gauge_antifield_contacts.md) pair the link antifield with $G_k$ and multiply it, on its right, by the even gluino antifield at $y$ contracted with $t_k F/2$. Sum over $k$. In this formula the sign corresponds to $+\Delta(\rho B)$ for the polynomial $B$; reverse the sign of $B$ for $-\Delta(\rho B)$. The variable frame contributes its divergence, zero for $G_k$. The construction uses the gauge vector fields on the original links and introduces no gauge ghost.

For any ordered polynomial $O$, multiply (1) on the right by $O$ and integrate over gluinos only. The last term becomes
$$
 +\frac12\sum_{\substack{k=1,2,3\\\mathrm{color\ generators}}}
  \int d\lambda\;\rho(t_k F)\,R_k O .                                  \tag{2}
$$
The companion link output has coefficients $\partial_{\lambda_y}(\rho t_k F)/2$ along $G_k$. Its contribution to the variation of any smooth word, added to the first output acting on the word's gluino slots, integrates to zero by Haar and Berezin integration by parts: $G_k$ commutes with the left coordinate derivative at fixed gluinos. Thus (1) redistributes contact terms between the variations of a composite observable.

### Removing the coincident coefficient

Use $A\lambda=\{Q_\xi,Q_\eta\}\lambda+4v\cdot\nabla^c\lambda$ of [the mixed bracket](mixed_ghost_gluino_equation_momentum.md). Delete its spin-color diagonal **site block** by taking $A^\circ_{y,z}=A_{y,z}$ for $z\ne y$, $A^\circ_{y,y}=0$. Take
$$
 F=(A^\circ D\lambda)_y .
$$
This is a gauge-covariant row of the original exponentially local operator, bilinear in the opposite commuting ghosts. Let $p_0$ be the Berezin integral of the pure gluino exponential and $W_\beta$ the original gauge weight. The undivided equation of motion, valid on every kernel stratum, gives
$$
 \int d\lambda\;\rho F\lambda_w^T=-W_\beta p_0 A^\circ_{y,w} C^{-1},
 \qquad \int d\lambda\;\rho F\lambda_y^T=0.                          \tag{3}
$$
For any linear probe $O=L(U)\lambda$ with coefficients held fixed under $R_k$, $R_k O=L_{\cdot,y}t_k\lambda_y$. Equation (3) kills (2) exactly at every field, before any spin projection, color trace, path choice or gauge expectation. For such a probe, the first output of the mixed antifield therefore inserts precisely $-F$. This also holds for $O=D\lambda$ and for parallel-transported gluinos with arbitrary paths. For a longer word (2) gives its extra contacts explicitly. For example, applying the left Berezin equation to $(t_kF)R_k O$ differentiates $R_k O$ at sites other than $y$ with coefficient $-t_k A^\circ C^{-1}$. The term differentiating the explicit $\lambda_y$ vanishes by $A^\circ_{y,y}=0$.

Apply the result to the original bare bracket row $[A-2\gamma(v)D]\lambda$. For an ordinary probe at $w\ne y$ of the same chirality, the projected undivided $A\lambda$ contact agrees with that of $(A^\circ D\lambda)_y$ by (3) and the [raw same-chirality identity](chiral_supercurrent_contact.md). The term $\gamma(v)D\lambda$ has zero such contact. Consequently the first-output corrected ordinary row vanishes **at every offsite pair**, with all spin and color slots retained and every bounded gauge spectator. The diagonal block of the original row is retained at $w=y$; its odd Fourier weight is zero.

For the full equation probe of (3) in [the mixed bracket](mixed_ghost_gluino_equation_momentum.md), the previous $N$-scaled odd reading of $A-2\gamma(v)D$ tends to zero. It suffices to compute the reading of $A^\circ D$. At flat links the symbol of $A$ is odd by the clover formula (2) there and the central translation; its coincident block is zero (the thermal Fourier grid is invariant under sign). Thus both $\widehat{A^\circ}(0)$ and $\widehat D(0)$ vanish on the infinite flat lattice. Their product has zero first derivative. For fluctuating links a finite polynomial approximation to $D$ gives convergence of each path-closed fixed-offset $A^\circ D$ coefficient in mean to its flat value along the original law. The uniform exponential bound for $D$ on the gauge support times the bounded, fixed clover stencil dominates the first moment of the offsets, as [proved for $AD$](mixed_ghost_quadratic_antifield.md). This proves zero limiting equation-probe reading at fixed allowed physical momentum uniformly over common gauge spectators $|h|\le1$, for the original staircase prescription or a fixed bounded-length path at each fixed offset with orthogonal transports. The latter assertion uses only norm one at large offsets and convergence to flat for the chosen paths at fixed offset; for cutoff-dependent paths the fixed-offset lengths must be uniformly bounded. The exact ordinary identity (3) needs no path-length condition.

On every source word containing no gluino coordinate at $y$, $R_k O=0$ and (2) vanishes exactly, irrespective of degree. More generally the only extra contacts in (2) require a gluino at $y$ and one in an offsite slot of $A^\circ$. This follows by differentiating $R_k O$ in (3); the commutator of $R_k$ with a coordinate derivative is supported at $y$.

For every pure gauge Wilson trace $W$, the companion link output acts by a sum of multiples of $G_k W=0$ at every site and field. The gluino output also annihilates $W$. Thus this same correction preserves the [temporal plaquette response and its growing-separation coefficient](growing_separation_wilson_ghost_comparison.md), including the gauge spectator. The two tested gluino rows now admit a common mixed BV contact prescription. Its companion changes the link variation of the full source. The renormalized two-ghost identity on complete source words, the opposite-chirality propagator and the supersymmetry QME remain open.

[Finite Haar–Berezin calculations on all 256 source words](check_site_gauge_antifield.py).

Signed by OpenAI Codex.
