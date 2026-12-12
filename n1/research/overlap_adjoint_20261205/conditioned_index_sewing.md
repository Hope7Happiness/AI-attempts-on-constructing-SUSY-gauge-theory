# Conditional reflection formula for the fine index and a neutral-sector comparison

Issue #305, adjoint overlap C14. Human operator Li Botao. OpenAI Codex, derivation. Input main `b688abac583db6bcc17f6a2c623365d007a5a6bf`. On the original side-$N=32b$ thermal lattice write $h=\nu/4$ for the [integer fine adjoint charge](nonabelian_center_index.md). At mass one the Pfaffian is identically one. For every even side in the stated family and every inverse coupling $\beta$ the pure-gauge integral of any fixed charge is bounded by its charge-zero integral, conditionally on **every** positive-mass pair of spatial boundary arrays at times $0,N/2$. The same ordering holds after integrating the boundary. For the original positive-mass Majorana Pfaffian $p_m$, $0<m\le1$, the corresponding upper factor is $\exp(CN^3[1+\log(1/m)]^2)$. It also applies to $G_3(m)=p_m^3p_{\sqrt3m}/p_{\sqrt2m}^3$ when $\sqrt3m\le1$. All temporal links are integrated.

### One conditional gauge integral

Write $X$ for the spatial links on the two cut slices, with product Haar reference $dX$. Assign each purely spatial face on a cut to the common factor $w_\partial(X)$, the product of its original [plaquette weights](gauge_weight.md). In the positive half, $A$ comprises the spatial links strictly between the cuts and the positive temporal links based at $t=0,\ldots,N/2-1$. Its weight $d\lambda_X(A)$ is product Haar on these links times the spatial face weights on its interior slices and the mixed face weights based at these same $N/2$ times. A mixed face on the last temporal step uses its arriving spatial link from $X$. Use reflection $t\mapsto-t$ to express the complementary half in precisely these coordinates, denoted by $B$. Reflection fixes the spatial links in $X$, inverts reversed temporal transports, and preserves the weights by conjugation and inversion invariance. Thus a full field made of $A$ and the reflection of $B$ has gauge integration element exactly
$$
 w_\partial(X)\,dX\,d\lambda_X(A)\,d\lambda_X(B).
$$
This partitions every temporal bond and each face once, including the step across the periodic gauge boundary. The fermion carries its original antiperiodic temporal seam on every joined history. The two independent half integrations arise from the conditional law of a single history. A second independent full history will be introduced only within this same fiber.

On a boundary with $w_\partial(X)>0$ and $\lambda_X$ of positive total mass choose one half $R$ with strictly positive half weight. All pairs of positive-weight halves have supported joins, by the face product above. The support defined by strict positivity is open in the free links. A first positive-weight member of a fixed countable dense list of half-link tuples gives a Borel choice of $R$ as a function of $X$. Define $k(A)$ to be $h$ on the join of $A$ and the reflection of $R$. The [two-copy index identities](sewn_zero_index_surface.md) imply
$$
 h(A,B)=k(A)-k(B).                                                   \tag{1}
$$
Indeed exchange second halves of $(A,R)$ and $(R,B)$. The resulting joins are $(A,B)$ and $(R,R)$. Their index sum is conserved along the cut-bond rotation, since the incoming copies have the identical spatial array $X$ on each cut. The self-double has index zero by reflection and $h(R,B)=-h(B,R)$. These give (1). Replacing $R$ translates all the labels by the same integer.

### Exact pure-gauge charge distribution

Let $a_k(X)$ be the $\lambda_X$ mass of halves with label $k$. Only finitely many labels occur by the finite spin-color dimension. With the single common boundary factor omitted, the pure sector integral $Z_{1,h}(X)$ is exactly
$$
 Z_{1,h}(X)=\sum_{\substack{k\in\mathbb Z\\\mathrm{half\ charges}}} a_k(X)a_{k-h}(X),\qquad
 0\le Z_{1,h}(X)\le Z_{1,0}(X)=\sum_{\substack{k\in\mathbb Z\\\mathrm{half\ charges}}}a_k(X)^2 .       \tag{2}
$$
The bound is Cauchy–Schwarz against the shifted sequence. For real $\theta$ and any bounded complex reading $F(X,A)$ of a half, (1) gives the stronger conditional identity
$$
 \int e^{i\theta h(A,B)} F(X,A)\overline{F(X,B)}\,d\lambda_X(A)d\lambda_X(B)
 =\left|\int e^{i\theta k(A)}F(X,A)\,d\lambda_X(A)\right|^2.       \tag{3}
$$
In particular the Fourier transform of the pure sector integrals is nonnegative for every real $\theta$, conditionally and after multiplication by $w_\partial(X)$ and integration in $X$. Formula (3) only involves the pure gauge weight.

Let $V=N^4$ and let $\mathbb P_1$ be the normalized unrestricted pure gauge measure on the running trajectory. With $E$ the original Wilson energy, the [index action bound](cubical_index_action.md) gives $|h|\le 5E/(9\pi^2)$. For any fixed $y>9/2$ it follows from (2) after boundary integration that
$$
 \mathbb P_1\{\beta E\le y V\}
 \le \left(2\left\lfloor\frac{5yV}{9\pi^2\beta}\right\rfloor+1\right)\mathbb P_1\{h=0\}.
$$
The [pure-gauge energy law](running_energy_law.md) sends the left side to one. Taking the lower limit and then $y\downarrow 9/2$ gives
$$
 \liminf_{j\to\infty}\frac{V}{\beta}\,\mathbb P_1\{h=0\}\ \ge\ \frac{\pi^2}{5} .
$$

### Positive-mass fermion and the massless terminal source

In the same fiber write $P(A,B)$ for $p_m$ or $G_3(m)$ on its full join. Let $I_{kl}(X)$ be its integral against the two half measures restricted to $k(A)=k$, $k(B)=l$. Take independent $A,C$ of class $k$ and $B,D$ of class $l$ in the unnormalized half measures. Reflect the history $(C,D)$ and exchange the second halves of $(A,B)$ and the reflected history. The output histories are $(A,C)$ and $(D,B)$. Their spatial links at both cuts are precisely $X$. Every input and output is supported, and its physical fermion carries the specified seam. Reflection preserves each positive-mass Pfaffian by its singular values. The [November Wilson-stencil surface comparison](sewn_massive_surface_bound.md), equation (1), gives
$$
 P(A,B)P(C,D)\le e^{C N^3[1+\log(1/m)]^2}P(A,C)P(D,B).
$$
The constant absorbs the absolute exponents $3,1,3$ at the three masses for $G_3(m)$. The gauge weights already factor into the same four half measures on the two sides. Integrating this inequality gives
$$
 I_{kl}(X)^2\le e^{C N^3[1+\log(1/m)]^2}I_{kk}(X)I_{ll}(X).
$$
Write $Z_{P,h}(X)$ for the sum of $I_{k,k-h}(X)$ over all half charges. Taking square roots and applying Cauchy–Schwarz to the shifted sequence $\sqrt{I_{kk}(X)}$ gives
$$
 Z_{P,h}(X)\le e^{C N^3[1+\log(1/m)]^2}Z_{P,0}(X).                 \tag{4}
$$
Here and below $C$ may increase. The sector $h$ is arbitrary. Equations (2) and (4) survive integration against any common nonnegative integrable boundary spectator times $w_\partial(X)dX$. Zero-mass boundary fibers contribute zero. There is no matching-probability factor and no restriction on the interior curvature beyond the original regulator.

For the actual massless terminal top density $T_b$ at fixed rank $r=12\cdot32^4$, the original [finite-rank source bound](compensated_physical_mass.md) gives $T_b\le C_rG_3(1/N)$. On $T_b>0$ the [chiral kernel bound](matched_terminal_history_pairs.md) gives $|h|\le\lfloor r/8\rfloor$. Sum (4) over just these charges and integrate the common boundary. With $Z_T$ the complete terminal integral and $Z_0$ the original massless vacuum,
$$
 \frac{Z_T}{Z_0}\le C_r e^{C N^3(1+\log N)^2}
 \frac{\int_{\nu=0} G_3(1/N)\,d\mu_\beta}{Z_0}.                   \tag{5}
$$
The numerator on the right contains all index-zero fields, including their small positive singular values. The compensated factor bounds the physical Pfaffian from above. Its neutral integral relative to $Z_0$ and removal of the explicit surface loss are open.

Signed by OpenAI Codex, independent derivation `phase_review`.
