# Landau multiplicity in the separated neutral two-pole estimate

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, calculation on `95e7903f2900b9fd404f2c638c55fe5337f049c9`. Fix **any** physical cutoff $M>0$ in [the all-degree comparison](separated_soft_source_hierarchy.md), equation (5). Use $N=32b$, $V=N^4$, $\beta=3\log N/\pi^2$, $x_b=2/(b+1)$ and the original massless vacuum density $p_0$. Let $Y_N$ denote its unintegrated neutral $m=1$ comparison, summed over *both* endpoints with no factor from translation removed:
$$
 Y_N=x_b^2\sum_{x,y\;\mathrm{ordered\ sites}}
 {\bf1}_{d_N(x,y)>\max(R_{1,x},R_{1,y})}
 \min(1,[d_N(x,y)/b]^8)\, C_{1,xy}.
$$
Here the radii are the canonical two-endpoint kinetic radii of that comparison, and $Y_N=0$ except on invertible fields. Using just the fixed lower separation eight also gives the conclusions below. There are gauge-invariant open sets $\mathcal O_N$ of positive original Haar mass such that, everywhere on them for sufficiently large $N$,
$$
 \left|\frac{\beta E}{V}-\frac92\right|\le C_M\beta/N,\qquad
 \frac{T_b}{p_0}\le C_{M,r},\qquad
 \frac{Y_N}{p_0}\ge c_M\frac{N^4}{\beta}.                           \tag{1}
$$
Thus the neutral $m=1$ positive upper comparison overcounts even after the adaptive separation and at an arbitrarily small fixed physical cutoff. In original vacuum units its contribution on precisely these sets satisfies
$$
 \log\!\left(\frac1{Z_0}\int_{\mathcal O_N}Y_N\,d\mu_\beta\right)
      =-9V\log N+\tfrac92 V\log\beta+O_M(V).                         \tag{2}
$$
The same formula holds for $p_0$ or the complete physical top $T_b$ there.

### A growing band with a strictly positive physical lower gap

Use the [tiled magnetic cell](magnetic_source_separation.md) in the $12$ plane with one fundamental flux unit per cell, width $n\mid N$, $n^4\le162\pi^2\beta$, and alternating link angle chosen there so that $\beta E/V=9/2$. Keep the third-direction links trivial. Add constant diagonal temporal links of fundamental eigenangles $\pm(\pi-\eta)/(2N)$, where $0<\eta<\pi/2$ will be fixed depending on $M$. They commute with every spatial link; all plaquette weights retain their values. The original antiperiodic spin boundary condition remains in place.

At covariant longitudinal momenta zero, the [two-dimensional index calculation](magnetic_flux_multiplicity_review.md) gives at least $4(N/n)^2$ independent four-spin null directions for each charged color: the charged line has index of absolute value two in every cell character, and the restricted four-spin operator has two copies. With bare $p_3=0$, take bare time momentum $+\pi/N$ on the negative charged color and $-\pi/N$ on the positive one. Their effective temporal momenta are respectively $+\eta/N$ and $-\eta/N$. Moving the temporal phase by this amount perturbs the corresponding Wilson blocks in norm by at most $\eta/N$. The sign-contour estimate on the common Wilson gap changes the half-overlap by at most $C\eta/N$, with fixed $C$. Thus all the indicated test directions, lying in disjoint reducing blocks, have Dirac norm at most $C\eta/N$ times their fine norm. Choose $\eta$ so that $C\eta<M/32$.

Let $D_*$ be this magnetic overlap. The [static thermal lower bound](static_source_review.md), applied with adjoint holonomy margin $\eta$, gives $\sigma_{\min}(D_*)\ge\sin(\eta/N)/14\ge c_\eta/N$. For its full spectral projection $P_*$ onto singular values at most $M/(32N)$, min–max and the preceding test give complex rank at least $8(N/n)^2$. The positive spectral band below one has equally many plus and minus chiral directions, paired by the chiral polar isometry. Hence each chiral subprojection $P_{*,\chi}$ has quaternionic dimension at least $2(N/n)^2$. Since the whole field is static, each $P_{*,\chi}$ commutes with the signed temporal shift. Its trace at each time layer, summed over space, is exactly its total trace divided by $N$.

Choose a fixed small $c_M>0$ and require every actual fine fundamental link to have chord distance less than $c_M/N$ to the indicated magnetic link in the same frame. Let $\mathcal O_N$ be the union of these open sets over all site gauge changes. Every such perturbation is strictly admitted for sufficiently large $N$. The gapped Wilson contour gives $\|D-D_*\|\le Cc_M/N$ in the representative frame. Choose $c_M$ so that this is at most $\min(c_\eta/2,M/32)/N$. Thus $\sigma_{\min}(D)\ge c_\eta/(2N)$ and the exact finite-rank terminal determinant gives $T_b/p_0\le C_{M,r}$. Telescoping the four link changes bounds $|E/V-E_*/V|\le Cc_M/N$. Site gauge covariance gives these conclusions on the entire saturation.

### Opposite chiral sites at macroscopic distance

Let $P_\chi$ be the actual positive spectral projector of chirality $\chi$ below or at $M/N$. By the spectral theorem, applied on the same chirality,
$$
 \|(1-P_\chi)P_{*,\chi}\|
      \le\frac{N}{M}\|D P_{*,\chi}\|\le1/16 .
$$
Let $S$ project to a slab of $N/8$ consecutive time layers. Static translation symmetry gives
$\|S P_{*,\chi}\|_{\rm HS}^2=\operatorname{rank}_{\mathbb H}(P_{*,\chi})/8$, taking the quaternionic Hilbert–Schmidt norm. Since $P_\chi P_{*,\chi}P_\chi\le P_\chi$, the triangle inequality yields
$$
 \operatorname{tr}_{\mathbb H}(S P_\chi)
  \ge\|S P_\chi P_{*,\chi}\|_{\rm HS}^2
  \ge(1/\sqrt8-1/16)^2\operatorname{rank}_{\mathbb H} P_{*,\chi}.
 \tag{3}
$$
No gap at the artificial upper threshold is needed, and fine link noise may mix the magnetic levels.

On an invertible field let $h_\chi(x)$ be the real quaternionic trace of the site projection times the soft spectral weight on chirality $\chi$, the latter giving each selected line of squared singular value $u_i$ strength $v_i=\sqrt{(1-u_i)/u_i}$. For $m=1$ the two different chiralities give orthogonal site evaluations. The exact pair polarization of the all-degree note therefore reduces to
$$
 C_{1,xy}=\tfrac12p_0[h_+(x)h_-(y)+h_+(y)h_-(x)] .                    \tag{4}
$$
Every retained $v_i\ge N/(2M)$ once $N\ge2M$. Equation (3) implies that each slab of this width has $\sum_{x\in S}h_\chi(x)\ge c_M N(N/n)^2$ for both chiralities. Take the first slab on times $0,\ldots,N/8-1$ and the second on $N/2,\ldots,5N/8-1$. Every cross pair has $d_N>b$, and the physical distance weight is one. Summing (4) already gives $c_Mp_0 N^2(N/n)^4$ before $x_b^2$ and the adaptive tests.

To apply both endpoint tests without a bound on the individual radii, start with the nondecreasing weight $\min(1,[(1+d_N)/b]^8)$ on the entire pair sum. It equals one on these cross pairs. The [weighted-escape argument](separated_exact_kernel.md), with the positive-band margin in the [soft-space proof](separated_soft_source_hierarchy.md), retains a fixed positive fraction of this *whole* weighted sum after both adaptive cuts. On the surviving pairs $d_N\ge8$, so replacing $1+d_N$ by $d_N$ costs at most $(9/8)^8$. Multiplying by $x_b^2$ and using the bound on $n^4$ proves (1).

### Every positive neutral degree on the same configurations

For fixed $1\le m\le r/4$, call the old degree term $Y_{m,N}$, with physical power $x_b^{2m}$, distance weight $\min(1,[d_N/b]^{8m})$ and that degree's two adaptive radii. The same fields obey
$$
 \frac{Y_{m,N}}{p_0}\ge c_{M,m}(N^4/\beta)^m .                       \tag{5}
$$
Indeed the old envelope selects its set $I$ of $m$ plus lines and its set $J$ of $m$ minus lines independently, each with weight $v_I=\prod_{i\in I}v_i$ or $v_J$ respectively. For one selected plus space let $\alpha_I(x)=\operatorname{tr}_{\mathbb H}(P_I P_x)$ be its site trace, and use $\alpha_J$ for the analogous minus trace. The site-pair numerator of the combined $2m$-line plane contains $\alpha_I(x)\alpha_J(y)$ with coefficient one: the corresponding crossed trace of a product vanishes by opposite chiralities. The other cross term is nonnegative. Each within-chirality contribution is the corresponding positive pair polarization, zero when $m=1$. The denominator is $2m(2m-1)$.

If $g$ is the actual quaternionic dimension of one soft chirality, then for its slab $S$,
$$
 \sum_{|I|=m\;\mathrm{line\ subsets}}v_I\sum_{x\in S\;\mathrm{sites}}\alpha_I(x)
 \ge (N/(2M))^m\binom{g-1}{m-1}\operatorname{tr}_{\mathbb H}(S P_\chi)
 \ge c_{M,m}N^m(N/n)^{2m}.
$$
Each one-line trace occurs $\binom{g-1}{m-1}$ times. Equation (3) gives both the slab lower bound and $g\ge c(N/n)^2$, so $g\ge2m$ eventually at fixed $m$. Multiply the two independent subset sums on the opposite time slabs. The total initial weighted pair mass is at least their product times $p_0/[2m(2m-1)]$. Its canonical adaptive cuts preserve a fixed fraction, and the surviving conversion from $1+d_N$ to $d_N$ costs at most $(9/8)^{8m}$. Multiplying by $x_b^{2m}$ proves (5). Conversely $Y_{m,N}/p_0\le C_{M,m}V^{2m}$ on this tube: there are at most $(3V)^{2m}$ pairs of subsets and $(x_b\max_i v_i)^{2m}$ is bounded there. Hence the original log-mass rate (2) also holds for every one of the finitely many positive neutral degrees.

### Original gauge integral on the open orbit sets

Remove the common maximum plaquette factor in all integrals. A net of radius $c_M/N$ in each of the $V$ site gauge groups requires at most $(C_M N)^{3V}$ elements in product. In the frames reached by their centers the $4V$ fine links each lie in a ball of fixed multiple of $c_M/N$ around the magnetic links. Product Haar therefore bounds the volume of $\mathcal O_N$ above by $\exp(C_M V)N^{-9V}$. For a lower bound, fix one spanning tree of $V-1$ links to its magnetic values by successive Haar gauge translations. Restrict all remaining $3V+1$ links to the indicated smaller balls. Each resulting orbit belongs to $\mathcal O_N$, so its Haar volume is at least $\exp(-C_M V)N^{-9V-3}$.

On these sets the shifted gauge density is between $e^{-C_MV}$ and one by bounded normalized Wilson energy and uniform positive central collars. The [all-field plaquette count](plaquette_low_mode_count.md) bounds the number of complex singular values below $t$ by $C V(t^4+N^{-4}+E/V)$, since the square of the local maximal face error sums to at most $C E$. Integrating this bound against $dt/(2t)$ from $c_\eta/(2N)$ to one and using $E/V\le C/\beta$ yields $-\log p_0\le C_M V$ throughout. The shifted [massless vacuum pressure](massless_vacuum_pressure.md) has $\log Z_0=-(9/2)V\log\beta+O(V)$. These upper and lower bounds give (2) for the vacuum. For the top use (1) and $T_b\ge2^{-r/2}p_0$. For $Y_N$ its upper integral has the same logarithmic rate: on the positive-gap tube $Y_N/p_0\le C_M V^2$ by (4), the total number of fine quartets and $v_i\le 2N/c_\eta$. The lower bound follows from (1). Thus $Y_N$ dominates the true top by a divergent factor also after integration on these same sets, and their absolute mass in the unrestricted vacuum units tends to zero.

This obstruction applies to the positive sufficient comparison. It determines neither divergence of its unrestricted neutral integral nor failure of the original C14 estimate.

Signed by OpenAI Codex, source_review.
