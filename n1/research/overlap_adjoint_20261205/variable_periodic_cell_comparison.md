# Preserving the physical low spectrum when a periodic microscopic field is turned off in a macroscopic region

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation. Use the fixed odd period and folded edge logs of the [periodic local-law construction](neutral_local_law_terminal_response.md). In this estimate the period $L$ is fixed as $N\to\infty$ and divides $b=N/32$. Let $Y_e$ denote its bounded Lie-algebra logs, extended periodically; folded reverse links have opposite log. For a real periodic Lipschitz function $h$ on the unit four-torus with $0\le h\le1$, define the positive fine link at site $x$ in direction $\mu$ by
$$
 U_\mu(x)=\exp[h(x/N)Y_\mu(x)/\sqrt\beta].
$$
Reverse edges use actual inverses. Let $V$ be any physical field whose positive links differ from identity by at most $K/N$ in this frame. Then for a site-diagonal spin-color matrix $J$ with $\|J-1\|\le C_L\delta$, where $\delta=\max_e\|Y_e\|/\sqrt\beta$, the actual massless operators satisfy
$$
 \|(D(UV)J-D(V))v\|\le C_{L,h,K}\delta
                 (\|D(V)v\|+N^{-1}\|v\|) .                              \tag{1}
$$
There is no inverse-gap assumption on $D(V)$. The constant is uniform over the full fine spin-color space. The corresponding physical coisometries differ by $O_{L,h,K}(\delta)$.

### The row sum at fixed amplitude

For constant $h=a\in[0,1]$ let $D_a$ be the periodic microscopic half overlap. In the periodic cell at Bloch momentum zero let $P$ keep the twelve constant harmonics and put $F=1-P$. The exact zero of its [Schur matrix](inversion_periodic_thermal_gap.md) means that each constant vector $w$ has a kernel lift
$$
 w-(FD_aF|_F)^{-1}FD_aPw .
$$
Use unnormalized constant components $w$ at every site. The pointwise evaluation of this lift in the cell is a twelve-by-twelve matrix $J_a(x)$ applied to $w$. For all large $N$, $\max_x\|J_a(x)-1\|+\max_x\|\partial_a J_a(x)\|\le C_L\delta$: the complementary inverse costs $CL$, the cross block is $O(\delta)$, and a single derivative of the sign contour costs $C\delta$. Conversion from the normalized cell norm to a site evaluation costs at most $L^2$. Put $J(x)=J_{h(x/N)}(x)$ using the periodic cell extension.

On the infinite lattice the difference kernel
$$
 D_a(x,y)J_a(y)-D(1)(x,y)
$$
has zero sum over $y$ for each $x$ because its two terms annihilate constant columns after the displayed lift. The sum is the evaluation of the zero-periodic-momentum cell operator; the kernel decays exponentially. Its norm at each pair is at most $C_L\delta e^{-c|x-y|_1}$, uniformly in $a$. For this estimate expand $D_a-D(1)$ by the resolvent identity on a fixed contour around the positive Wilson band. Individual contour resolvents have exponentially bounded kernels by conjugation with a small exponential weight in graph distance; the conjugation changes their nearest-neighbor Wilson matrix by $O(\alpha)$ at weight exponent $\alpha$. The perturbing stencil is $O(\delta)$ and supported on nearest neighbors and the diagonal. Summing the two exponential tails gives the indicated bound with a possibly smaller $c$. The other term contains $J_a-1$.

### Freezing in the variable kernel

Evaluate the actual microscopic kernel at row $x$. Compare it with the periodic infinite-lattice kernel at constant amplitude $a=h(x/N)$. At a stencil site $z$ the local Wilson difference is bounded by $C_h\delta(1+|x-z|_1)/N$, since only the initial sites of incident positive bonds enter. Both Wilson matrices are uniformly close to the free operator. Convolving the local difference with the two exponentially decaying contour resolvents bounds the discrepancy at $(x,y)$ by $C_h(\delta/N)e^{-c'|x-y|_1}$. Likewise $\|J(y)-J_{h(x/N)}(y)\|\le C_{L,h}\delta |x-y|_1/N$. Antiperiodically extend spinors in time and periodically in space. The infinite periodic-link evaluation on these spinors is the finite thermal operator by unitary shift periodization and the same sign functional calculus. These bounds therefore apply on the thermal lattice.

The remaining row at $x$ is the preceding zero-sum difference kernel at $a=h(x/N)$ applied to $v(y)-v(x)$. For a displacement $z$ the norm of this spinor difference, over a full period and including the spin seam, is bounded by $|z|_1$ times the sum of the four nearest-neighbor free difference norms, by telescoping unitary translations. The exponential bound is uniform even though $a$ depends on the row. Summing over $z$ and using the [free Fourier singular estimate](inversion_periodic_thermal_gap.md) to dominate the free gradient by $C\|D(1)v\|$ gives
$$
 \|(D(U)J-D(1))v\|
 \le C_{L,h}\delta(\|D(1)v\|+N^{-1}\|v\|).
$$
The mixed contour comparison for $UV,U,V,1$ in the [periodic inverse proof](neutral_local_law_terminal_response.md) uses only the two maximum link chords, so its error is $C_K\delta/N$ here as well. Also $\|D(V)-D(1)\|\le C_K/N$. Adding these perturbations proves (1).

### Spectrum and terminal rows

By multiplying (1) by the resolvent of $N\,\mathrm{chir}\,D(V)$ at $i$, the two rescaled Hermitian resolvents at $i$ differ by $O_{L,h,K}(\delta)$. Indeed the transformed residual is $N\,\mathrm{chir}(D(UV)J-D(V))-i(J-1)$; the reference resolvent and its product with the reference selfadjoint matrix have norms at most one. Both end resolvents have norm at most one. Singular-value min–max in (1), using the invertibility and norm closeness of $J$, gives the count
$$
 \#\{j:s_j(D(UV))\le t\}\le C_{L,h,K}(1+Nt)^4
$$
for all $0\le t\le1$. For example take the inverse image under $J$ of the low singular subspace of $D(UV)$. On it (1) bounds $\|D(V)v\|$ by $(1-C_{L,h,K}\delta)^{-1}[(1+C_L\delta)t+C_{L,h,K}\delta/N]\|v\|$. The perturbation $D(V)-D(1)$ costs $C_K/N$, and the free momentum count has the stated fourth-power bound. Uniform isolated cluster projections, boundary gaps and a positive fifth rescaled gap transfer through the Hermitian resolvents as in the [quartet comparison](typical_wilson_quartet_moments.md).

For the true hierarchical paths in $Q_b$, along a full coordinate period starting at $x$ freeze $h$ at $h(x/N)$. The frozen product is identity by folding; the change from putting back $h$ is at most $C_h L^2\delta/N$ by telescoping. A residual incomplete period costs $CL\delta$. The total length of every hierarchical path is $O(N)$; each completed segment at scales $3^j\ge L$ consists of full periods. At smaller scales the total length is $O(L)$. Consequently every prefix has $U$ transport within $C_{L,h}\delta$ of identity, and the comparison of product transports for $UV$ and $V$ in the [row proof](neutral_local_law_terminal_response.md) gives $\|Q_b(UV)-Q_b(V)\|\le C_{L,h,K}\delta$. These estimates hold also after multiplying $h$ by any constant in $[0,1]$.
