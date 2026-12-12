# Conditional Haar integration on a four-dimensional box with all exterior links fixed

Issue #305, C14, adjoint overlap. Li Botao, operator. OpenAI Codex, derivation on main `b688abac583db6bcc17f6a2c623365d007a5a6bf`. The [previous charged comparison](charged_fillings_vacuum_units.md) spent a factor $\beta^{3M/2}$ on the neighborhood giving the vacuum denominator for $M$ changed links. A triangular choice of plaquettes in a box cancels the Gaussian powers of $\beta$ in the numerator and denominator. All statements below use the original thermal massless $D$, physical top coefficient $T_b$, gauge measure $d\mu_\beta$ and vacuum partition $Z_0$ at $\beta=3\log N/\pi^2$, $N=32b$.

### The exact conditional group integral

Take an embedded translate of $[0,\ell]^4$ in fine lattice units, $2\le\ell<N-1$. Vary all edges whose relative interiors are in its geometric interior. Fix every other link, including all links lying in its boundary. The number of variable edges is $M=4\ell(\ell-1)^3$. Interior site gauge transformations fix every exterior link. Root each interior spatial column at its bottom boundary site. Fix its first $\ell-1$ temporal links to prescribed reference values by successive site transformations. Integrating the $(\ell-1)^4$ site frames against normalized Haar leaves exactly
$$
 d=M-(\ell-1)^4=(3\ell+1)(\ell-1)^3
$$
independent group variables with product Haar. Indeed, before fixing, the tree links themselves give the frames by successive Haar translations; conditional on them the other links undergo fixed left and right translations. All integrands used below are invariant under these site transformations, including the physical top and kernel index.

Keep all mixed temporal-spatial faces immediately below a variable spatial edge at times $1,\ldots,\ell-1$. Knowing the temporal links up to this height and the spatial links one time step below, its face matrix replaces that edge by left and right translations and possibly inversion. Order these replacements by increasing time, including spatial links joining a boundary column. This uses $3\ell(\ell-1)^3$ distinct faces. There remains one unknown upper temporal link at each of $(\ell-1)^3$ interior spatial columns. On the top temporal step, for each such column use the mixed face joining it to its preceding column in the first spatial direction. The spatial links below and on the top boundary are now known. The temporal link of the preceding column is known by increasing first-coordinate order, starting at its prescribed boundary value. These faces replace each remaining link once. This constructs a triangular, product-Haar-preserving bijection on the quotient for every exterior. No plaquette is used twice. Any axis may be the time direction of this group integration, without moving the physical spin seam.

Let $\mathcal P$ be the faces containing variable edges, $E_{\mathcal P}$ their sum of fundamental deficits $1-\operatorname{Tr}(U_p)/2$, and $z(u)$ the one-face normalized Haar integral of $\exp[-u(1-\operatorname{Tr}(U)/2)]$. Dropping the other nonnegative deficits gives, for any $u>0$,
$$
 \int e^{-uE_{\mathcal P}}\,dU_{\rm box}\le z(u)^d
 \le (C u^{-3/2})^d.                                                    \tag{1}
$$
The last bound uses the $SU(2)$ class density $2\sin^2\theta/\pi$ and $1-\cos\theta\ge2\theta^2/\pi^2$ on $[0,\pi]$. The integration on the left includes all original variable links.

### Two tails in the original vacuum units

Assume the exterior admits an invertible neutral reference $U_0$ satisfying the global and marked-column inverse bounds (1) of [the vacuum comparison](charged_fillings_vacuum_units.md) with constant $A$. Assume each affected reference plaquette lies in a fixed compact neighborhood of identity strictly inside the positive collar. Constants and the first allowed cutoff may depend on this fixed collar margin. Put $E_*=E_{\mathcal P}(U_0)$. Denote by $J_0$ the conditional massless vacuum integral at this exterior and by $I$ the conditional physical top integral restricted to $E_{\mathcal P}\ge H$ or $E_{\mathcal P}\le H$. Both include exactly the same gauge factors. For $H>0$ take the upper tail when $\beta H\ge3d/2$ and the lower tail when $\beta H\le3d/2$. Omitting exteriors with zero common fixed factors, one obtains
$$
 \log(I/J_0)\le C_{A,r}(M+1)+\beta E_*+C\sqrt{\beta M E_*}
   -\beta H+\tfrac32d\left[1+\log\frac{\beta H}{3d/2}\right].          \tag{2}
$$
This inequality holds also for a box of fixed positive physical side. It controls both charged and neutral terminal integrals in the indicated tails.

In quotient coordinates fix the tree links to $U_0$. On any admitted filling, the marked Wilson contour estimate gives $T_b\le p(U_0)\exp[C_A(M+r)]$, with no outgoing inverse. It applies to the [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63). On the denominator vary each of the $d$ free links by logs in a cube of radius at most $\beta^{-1/2}$. The normalized complex Pfaffian on the dilated rays has value one at zero and modulus at most $\exp(C_A M/\sqrt\beta)$ on $|z|\le2$. This follows from the marked trace-norm estimate, which uses the reference inverse and the complex Wilson contour; the perturbation of the Wilson stencil in operator norm is at most $C/\sqrt\beta$ at all $M$. The [positive-ray integral inequality](multiple_charged_fillings.md) followed by contraction of these $3d$ real variables therefore gives a lower integral of at least
$$
 p(U_0)\beta^{-3d/2}\exp[-C_A(M+1)] .
$$
This lower estimate allows accidental zeros on the real cube. Telescoping the four unitary factors of each affected face and applying Cauchy–Schwarz over at most $6M$ faces bounds its total Wilson action by $\beta E_*+C\sqrt{\beta M E_*}+CM$. The ratio of affected collar weights to their common upper bound costs at most $\exp(CM)$ on this cube. The resulting bound on $J_0$ includes the preceding exponential with negative sign in the action.

For the numerator use (1) at $u=3d/(2H)$. The factor $\exp[-(\beta-u)E_{\mathcal P}]$ is bounded by $\exp[-(\beta-u)H]$ on the chosen side of $H$. Taking the ratio to the vacuum lower bound proves (2). In particular, if $\beta E_*\le A_0 M$, then for sufficiently large fixed $K$ depending only on the given constants, both $\beta E_{\mathcal P}>KM$ and $\beta E_{\mathcal P}<M/K$ have top integral at most $e^{-M}J_0$. The latter follows from $d/M\ge3/4$. This statement is conditional only on existence of the reference: multiplying the fiber bound by unchanged exterior factors and integrating over eligible exteriors bounds the same event in unrestricted $Z_0$ units. Using the closed compact reference collar and closed bounds makes the existence event measurable by compact projection.

### The unit-index cost up to $o(\log N)$ changed edges

For a nonzero index filling also suppose the sum of reference cell energies over the union of all incident four-cubes is at most $\eta=(\log\log N)^{-1/2}$. The [cellwise index-change estimate](local_index_change_probability.md) forces $E_{\mathcal P}\ge E_*+9\pi^2/5-2\eta$. Here $E_*\le\eta$. For any sequence $M_{\max}=o(\log N)$ the integral over all such charged fillings in any box with $M\le M_{\max}$ satisfies
$$
 \limsup_{j\to\infty}\frac{1}{\log N}
 \log\left[\frac1{Z_0}\int_{\rm eligible\ charged\ fillings}T_b\,d\mu_\beta\right]
 \le -\frac75 .                                                         \tag{3}
$$
Use (2) at $H=E_*+9\pi^2/5-2\eta$. The residual entropy is bounded by $C M[1+\log(\beta/M)]$ uniformly for these boxes, hence is $o(\beta)$ since $(M/\beta)\log(\beta/M)\to0$ uniformly. The reference cross term is $o(\beta)$ as well. There are at most $N^4(1+M_{\max})$ translated boxes and sizes. Their logarithmic exponent is $4-(3/\pi^2)(9\pi^2/5)=-7/5$.

The same (3) holds at a qualifying [extended neutral quartet](charged_extended_quartet_growing_masks.md), including exact zero modes at the reference. Choose the sweep axis different from the marked opening edge's direction. That edge is then a free quotient coordinate. The link-opening anchor, the charged upper factor $e^{C(1+M)}(1+M)^{14}p_h N^{-8}$, and the real-ray vacuum lower estimate from that proof still apply. Its bounds require $M^{1/2}/\sqrt\beta\to0$, $M^{3/2}/\sqrt\beta\le C M$, and the core/tail estimates at radius $C(1+M)\ll N$; all hold throughout the present range. Freezing the tree entries to the original reference just sets those ray directions to zero. The denominator integration thus supplies $(c/\sqrt\beta)^{3d}p_h\beta^{-1}N^{-8}(1+M)^{-C}\exp[-CM/\sqrt\beta]$. The opening displacement adds at most $C/\sqrt\beta$ to one link on the action cube. The identical $p_h N^{-8}$ cancels before any integration over the exterior. Equation (1) again leaves entropy at most $CM[1+\log(\beta/M)]$, now with an additional $C(\log\beta+\log(1+M))$ from the soft block.

These box estimates improve the size dependence for low-energy neutral comparisons. A diffusely charged smooth connection can have bounded total Wilson action on a physical box with order $N^4$ links. In (2) a reference on the same exterior must still be supplied, and (3) does not give a typical-energy normalization for unrestricted quantum histories.

Signed by OpenAI Codex.
