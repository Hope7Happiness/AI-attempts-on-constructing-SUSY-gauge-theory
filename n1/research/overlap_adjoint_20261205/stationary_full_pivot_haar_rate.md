# Absolute Haar rate of the gauge-saturated two-pulse neighborhoods

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, input main `fc8617e36b4fded50171ca4344f3a05209478a91`. Use the [positive-volume full-pivot neighborhood](stationary_full_pivot_neighborhood.md), blob `4992b5bf72c293eb149717ad62c36e6da3973b73`. Use the quotient section fixing one marked temporal pivot to the identity before the common left multiplier. At the representative all slab links have total fundamental geodesic displacement at most the fixed constant $c$ from identity. All exterior links have individual displacement at most $c'/N$ from the specified smooth two-pulse seed, including its original temporal seam. Let $\mathcal U_N$ be the set of fields admitting **at least one** such representative after a site gauge transformation and a common multiplier from the specified three-dimensional holonomy box. One may include any nonempty polynomial-size family of compatible lattice translates of the seed and slab of the same length $L$. In particular this includes their full translation orbit. Each included slab has the required macroscopic padding, so $L/N$ stays in a compact subinterval of $(0,1)$. Take the original $V=N^4$, $\beta=3\log N/\pi^2$, $N=32b$, fixed terminal rank, and $Z_0$ the unrestricted massless partition integral.

For either the actual vacuum $J=p_0$ or the physical top $J=T_b$, with their original gauge measure $d\mu_\beta$,
$$
 \left|\log\left[Z_0^{-1}\int_{\mathcal U_N} J\,d\mu_\beta\right]
      +(9+27L/N)V\log N\right|
 \le C\big[V(1+\log(1+\beta))+N^3\log N\big].                       \tag{1}
$$
Thus for $L/N\to\lambda$ the logarithmic rate per $V\log N$ is $-9-27\lambda$. The earlier [alignment estimate, (2)](resonant_exterior_weight.md) already gives an upper rate $-9$: outside the seed's $N^3$ seam links all exterior links are at distance $C/N$ from identity in the specified frame, as are all but $O(N)$ slab links by their displacement sum and the size of the common multiplier. The additional cost in (1) uses that sum on an extensive set of temporal faces.

**Upper bound.** Translate the temporal origin so that the marked temporal bonds start at layers $t=0,\ldots,L-1$. The slab spatial links occupy the layers $0,\ldots,L$, including both ends. For the $q_s=3LN^3$ temporal plaquettes starting at $t=0,\ldots,L-1$ the sum of the fundamental chords $\|1-U_f\|$ is at most $Cc$. Indeed their comparison plaquettes are identity: the two temporal hops carry the same multiplier and the spatial hops are identity. Telescoping the four unitary factors costs at most the sum of their link displacements, independent of the common left multiplier. A temporal link belongs to at most six such plaquettes and a spatial link to at most two. This condition uses only chords of closed plaquettes and survives all site gauge changes.

For $t=L+1,\ldots,N-2$, all four links of each temporal plaquette are exterior. The seed face has chord at most $C/N^2$ by smoothness; at its original seam the neighboring spatial links are identity. The permitted exterior displacements therefore give chord at most $C/N$ on all $q_e=3(N-L-2)N^3$ faces in these layers. This omits $t=L$, adjacent to a perturbed boundary slice, and the wrapping layer $t=N-1$. The estimates apply independently of the spatial location of the seed or of its seam within the complement.

In the bare product Haar integral condition on all temporal links and the spatial links at $t=0$. At each next slice, each new positive spatial link is in one mixed plaquette joining it to its predecessor. Given the preceding slice and the temporal links, the map from the new spatial links to these $3N^3$ plaquettes is a product of Haar translations and possible inversions. Induction gives product Haar law for all $3(N-1)N^3$ mixed plaquette matrices on the nonwrapping steps together. Thus both chosen face sets can be used in the *same* product bound. For a single fundamental Haar matrix $U$ with eigenphases $\pm\theta$, its chord $s=2\sin(\theta/2)$ has density $(2/\pi)s^2\sqrt{1-s^2/4}$ on $0<s<2$. In particular its Laplace transform at $q\ge1$ is at most $Cq^{-3}$ and the probability of chord at most $C'/N$ is at most $C''N^{-3}$. Multiplying $\exp[-q_s\sum_{f\ {\rm slab\ faces}}\|1-U_f\|]$ by $\exp[Cc q_s]$ majorizes the slab indicator. Hence the bare Haar mass of the simultaneous face conditions at a specified translate is bounded by
$$
 e^{Cq_s}(Cq_s^{-3})^{q_s}(CN^{-3})^{q_e}.
$$
Summation over the allowed translates adds only $O(\log N)$ to this logarithm. The original fieldwise bounds $J\le1$, the plaquette maximum $W_\beta(1)$ and the [actual vacuum pressure](typical_patch_covering.md) give
$$
 W_\beta(1)^{6V}/Z_0\le e^{CV}\beta^{9V/2}.
$$
Multiplying these estimates gives the upper half of (1): $\log q_s=4\log N+O(1)$ and $12q_s+3q_e=(9+27L/N)V-18N^3$.

**Lower bound on the stated gauge-saturated set.** It suffices to use one seed placement. Take the common multiplier at the gapped interior angle $(a/2,0,0)$ of the full-pivot box, with identity slab relatives and exterior equal to its smooth seed. The [massless gap calculation](stationary_full_seam_pivot.md) and the gauge equivalence of the slab to the moved temporal seam give $\sigma_{\min}(D)\ge d_a/N$ for some fixed $d_a>0$. The pulse-free slab graph has $(L+1)N^3$ vertices and $(4L+3)N^3$ links: $LN^3$ temporal and $3(L+1)N^3$ spatial. Choose a spanning tree of this connected slab *containing the marked pivot*. Extend it to a tree of the entire connected torus. Precisely
$$
 m_s=(3L+2)N^3+1,\qquad m_e=3V+1-m_s
$$
of the off-tree links lie in the slab and the exterior respectively.

Use site frames to set every tree link equal to its fixed value at the gapped interior field. This is the usual rooted tree gauge change: site frames are obtained by successive Haar translations from parent to child. Conditional on them, every off-tree variable is still independent Haar. In that representative require off-tree chords from the gapped field at most $\delta/V$ in the slab and $\delta/N$ outside, with fixed $\delta>0$ sufficiently small. Every tree link agrees exactly, in particular the marked pivot has *exactly* the prescribed common multiplier. Extracting this multiplier by left division of all marked links returns the same quotient section, without propagating any pivot error to the other $LN^3-1$ marked links. Each geodesic error then costs at most a constant times the corresponding chord on these small balls. The total representative error in the slab is at most $C\delta m_s/V\le C'\delta$. Exterior displacements cost at most $C\delta/N$ per link. Thus the whole tree-frame event belongs to the site-gauge saturation of the specified boxes. The lower bound uses this saturation; an unsaturated tube in a prescribed fixed frame has additional frame-volume costs. Although the extracted angle in this particular tree gauge is fixed, the original fields include all tree frames, with Haar conditional mass one. The restricted gauge-invariant set has bare Haar mass at least
$$
 (c_1\delta^3 V^{-3})^{m_s}(c_1\delta^3 N^{-3})^{m_e}.
$$

It remains to check the original weights on these configurations. The maximum link deviation from the gapped center is at most $C\delta/N$ in the tree-matched frame, so the Wilson stencil and gapped overlap contour change $D$ by at most $C'\delta/N$. Taking $\delta$ small preserves a gap $d_a/(2N)$. The center also has a site frame with every link at chord at most $C/N$ from identity. In coordinates with the original $i\sigma_1$ seam at the wrapping time, use the frames $\exp[-i\pi t T_1/N]$ at the $N$ sites of each temporal column; they replace the seam by a phase of order $1/N$. The pivot rotation lies along $T_1$ and has size $O(1/L)$ on each marked layer. The spatial links, originally smooth holonomies of size $C/N$, are conjugated at fixed time. The original thermal spin sign is retained. Applying the same change to the entire tree-frame ball preserves the deviations. Hence the norm distance from the free thermal overlap is at most $C/N$ there. By singular-value ordering and counting the shifted free momentum grid, the number of singular values below $t$ is at most $C(1+Nt)^4$. The half-overlap singular values lie in $[0,1]$. Their sum of negative logarithms is the layer integral of this count against $dt/t$; it is at most
$$
 C\int_{d_a/(2N)}^1 (1+Nt)^4\,dt/t\le C'V .
$$
Consequently $p_0\ge e^{-CV}$ and $T_b\ge2^{-r/2}p_0\ge e^{-C'V}$ by the [fieldwise terminal inequality](terminal_spectral_probability.md).

Every face in the tree-frame ball has fundamental chord at most $C/N$ by comparison with the smooth center, including the identity faces inside the slab. The collar factor on such faces is bounded below by a fixed positive multiple of its value at identity. The Wilson logarithmic loss is at most $C\beta V/N^2$. Their product is therefore at least $e^{-CV}W_\beta(1)^{6V}$. Using $Z_0\le W_\beta(1)^{6V}$ and the preceding Haar volume proves the lower half of (1), since $12m_s+3m_e=(9+27L/N)V+18N^3+12$.

The conditional tail estimates on these neighborhoods concern physically detected poles. Even the enlarged gauge-saturated union has the vanishing absolute contribution in (1). The unrestricted source on its complement remains open.

Signed by OpenAI Codex, independent calculation `spatial_review`.
