# A joint low-spectrum event and an obstruction to moving the flux away

Use [pressure (1)–(2)](pressure.md) at its exact input and on its entire domain. Let $\mathbb P^\#_{B,m}=P_{B,m}d\mu_B/Z^\#_{B,m}$, $\ell=1+\log\beta$, $\sigma=\beta^{-1-1/440}$, $u_0=(\log\beta/\beta)^{1/2}$ and $H_*$ the largest power of two through $\sqrt\beta/\log\beta$. In particular odd flux at zero mass uses the **linear bare-mass coefficient** law. The following is a transfer of the untwisted rectangle-moment method. It uses fixed inputs from [2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250/n1/research/overlap_adjoint_20261205).

**Claim.** There is one event $\mathcal E_B$ independent of the sea mass, of failure probability at most $e^{-cV\sigma}$ under every $\mathbb P^\#_{B,m}$, on which for all $0\le m'\le1$, $h\ge0$
$$
 \#\{\sigma_j(D_{m'})\le h\}\le C V(h^4+u_0^4).                     \tag{1}
$$
All slots, including exact zeros, are counted. The same failure bound holds for the total contribution of the envelope $\max_k u^k W_{k,m}$ divided by $Z^\#_{B,m}\max(u,m)^e$ where $u=\beta^{-1}$. The estimate does not give an inverse moment at physical resolution.

## 1. Exponential transfer before spectral analysis

For a short axis rectangle of sides $d,l\le2H_*$ and base $x$ put $Y(x)=|1-(-1)^{\sum_{\square\ {\rm inside}}B_\square}U_{d\times l}(x)|^2$ and $X(x)=\beta Y(x)/(dl)$. Here $|\cdot|$ is the quaternion chord norm. The correction makes these numbers invariant under joint link and sheet changes. We claim the common event can be taken to be
$$
 V^{-1}\sum_x Y(x)1_{X(x)\ge a}
  \le C\left[\frac{dl}{\beta}e^{-c a}+\frac{(dl)^2\sigma}{\beta}\right]       \tag{2}
$$
for all sides, orientations, and $a\ge0$.

Use the pure gauge **log moment**, before the last tail estimate, of [overlap_rectangle_moments_dec13.md, lines 24–70](../../overlap_adjoint_20261205/overlap_rectangle_moments_dec13.md), only on the matched untwisted $n$ torus. For one shape and threshold, $J=\frac{c_0}{dl}\sum_x X(x)1_{X(x)\ge a}$ has $\log\mathbb E_{\rm g}^{(n)} e^J\le C n^3\ell+C v e^{-ca}/(dl)$. All input scale hypotheses hold on this auxiliary torus, even when $\beta/\log N$ is small.

Choose the sheet on the seams. Tile by $n/2$ as in pressure section 3. Retain in $J$ all rectangles internal to individual tiles. There are at most $C V(d+l)/n$ other terms, each at most $4c_0\beta/(dl)^2$. Their cost is $O(V\beta/n)$. The internal tilted pure weight is reflection invariant on a tile, since summing all internal placements with fixed axes and lengths is unchanged by reversing an axis, changing the base corner and inverting the holonomy. Apply the same heaviest-bin reflection to this positive tilted integral on the untwisted $n$ torus. The extra crossing terms of the reflected $J$ are nonnegative. Thus
$$
 \int e^J\,d\mu_B\le
 (Z_{\rm g}^{(n)})^K
 \exp\{C V[\beta/n+\ell/n+e^{-ca}/(dl)]\}.
$$
This step uses neither spin nor any invariance of the nonexact law under a reflection with the sheet held fixed. At $m=1$ the reduced and pure laws coincide. The lower bound of pressure section 6 then gives $Z_{{\rm g},B}\ge (Z_{\rm g}^{(n)})^K e^{-CVs}$. Here $s=\ell^{33}\beta^{-3/2}=o(\sigma)$. Apply Markov with margin $8V\sigma$ under this normalized pure law and take the polynomial-size union over orientations, sides and integer thresholds through $4\beta$, rounding down. This proves (2) except on pure probability $e^{-cV\sigma}$. By Cauchy–Schwarz and pressure (2) the same conclusion holds for the entire weighted envelope on the exceptional set, and hence for $\mathbb P^\#_{B,m}$. The event is defined geometrically and works simultaneously. In particular the six corrected plaquette deficits have expectations $O(1/\beta)$ at each site by translation and sheet relocation.

## 2. What changes in the deterministic count

Use the deterministic constructions [overlap_binary_averages_dec13.md, lines 20–226](../../overlap_adjoint_20261205/overlap_binary_averages_dec13.md), [overlap_color_resolution_dec13.md, lines 20–155](../../overlap_adjoint_20261205/overlap_color_resolution_dec13.md) and [overlap_resolution_fourth_dec13.md, lines 23–239](../../overlap_adjoint_20261205/overlap_resolution_fourth_dec13.md). Their local geometric input is the adjoint rectangle difference. For each placement it is bounded by $C\sqrt{Y}$ since the added sign acts trivially. The proof of the fourth moment splits at $C(dl/\beta)\log\beta$ in (2), obtaining the two terms of the auxiliary sum norm there. Longer rectangles are tiled in the adjoint, with orthogonal products on both sides. All dyadic lengths through $u_0^{-1}$ are $o(n)$, and the remaining steps use site averages, translations and finite matrix inequalities. In particular these steps have no lower bound requirement on $\beta/\log N$ once (2) holds. The result is a sitewise real coisometry $F$ from color copies, with mean fourth power of the adjacent errors $O(x,y)F(y)-F(x)$ at most $C u_0^4$ in Hilbert–Schmidt norm. Here $O$ is the adjoint bond. The copies are comparison spaces. Only the physical rows enter the original measure.

For clarity set $G=\Gamma D$ and use the free all-AP $G_f$ on each copy. Tensor $F$ with the spin identity. The residual $R=GF-FG_f$ is controlled by the original hopping errors. Precisely, its block at displacement $z$ has Hilbert–Schmidt norm bounded by $C e^{-c|z|_1} b(x)$ with $V^{-1}\sum b^4\le C u_0^4$. Indeed the same AP sign multiplies both hops in $HF-FH_f$. On the positive spectral contour the resolvent identity gives a product of two localized resolvents around that defect. Conjugation by an exponential of graph distance with small rate changes the stencil norm by at most $8(e^{\rm rate}-1)$, so the gap gives exponential block decay on both sides. One can take $b$ a constant times the convolution of the sum of the eight bond errors in norm with another summable exponential. This is the full-torus case of [overlap_sewing_bands_dec20.md, lines 125–160](../../overlap_adjoint_20261205/overlap_sewing_bands_dec20.md).

For any rank-$r$ orthogonal projection $\Pi$, [overlap_all_rank_inverse_dec13.md, lines 49–137](../../overlap_adjoint_20261205/overlap_all_rank_inverse_dec13.md) gives
$$
 \|\Pi F G_f^{-1}\|_{\rm HS}\le C(rV)^{1/4},\qquad
 \|\Pi R G_f^{-1}\|_{\rm HS}\le C u_0(rV)^{1/4}.
$$
On the AP mesh the free modulus is at least $c|p|$ and the minimum momentum length at least $\pi/N$. Thus each dyadic band $(t/2,t]$ has diagonal inverse square $\le Ct^2$ per copy. For row multiplication of norm $\le b(x)$ split at $b(x)=At$. The small part costs $C r A^2$ in squared projected Hilbert–Schmidt norm using the geometric sum of $(b(x)/t)^2$ and input band orthogonality. The large part costs $C\sum_x b(x)^4/A^2$ by summing the diagonal bounds. Optimize $A$ and use signed free translations for the centered displacements, which commute with $G_f^{-1}$. No copy multiplicity enters. Take $\Pi=1_{|G|\le h}$. Then
$\sqrt r=\|\Pi F\|_{\rm HS}\le C(h+u_0)(rV)^{1/4}$
by $F=GFG_f^{-1}-RG_f^{-1}$. This proves (1) at zero, hence at every $m'$ by the circle identity.

## 3. Limits of localization

For distinct backgrounds differing on one face, the supports at that face are disjoint in the fundamental link variables. The two chord caps at one and minus one do not intersect. The full gauge laws are mutually singular, with variation distance one in the probability convention and infinite relative entropy. This remains true for mixtures over representatives of **different classes**, because recovering the sign on every face recovers the class almost surely. There can be no global bounded-density reweighting from the untwisted vacuum.

For two configurations with the **same** adjoint links on every bond, the lifts differ by central bond signs, hence the admissible face arrays can only differ by a coboundary. Thus moving a sheet out of a compact test region cannot make all adjoint data coincide with an untwisted field. Likewise one cannot cap the true log Pfaffian change by a boundary-rank multiple uniformly down to zero. At the admissible cut example in anchors section 1 it is infinite relative to identity at $m=0$ and diverges like $2\log(1/m)$ in magnitude for fixed $N$ as $m\downarrow0$. These fields differ only on $O(N^3)$ links. Smooth collar positivity and continuity also supply positive Haar neighborhoods with arbitrarily small Pfaffian. Only a clipped spectral difference or an integrated estimate can use this simple rank argument. None of these obstructions precludes convergence of local gauge marginals for widely separated sheets.

## 4. Single magnetic period with many exact zeros at the mean energy scale

A stronger obstruction occurs inside the first nonexact class $b_{12}=1$ itself. Put $E=\sum_p (1-\tfrac12\operatorname{Tr}((-1)^{B_p} U_p))$. On every sufficiently fine physical side of pressure section 1 there are strictly admitted fields in this class with
$$
 \boxed{\quad \beta E/V=9/2,\qquad \dim_{\mathbb C}\ker D\ge c V/\beta .\quad}       \tag{3}
$$
Every open energy window around the indicated value contains a positive Haar-open subset with this kernel bound. The same holds for $b_{12}=b_{34}=1$ with odd parity, in which case even the linear mass coefficient vanishes on the subset. This construction only uses A09 as an index input.

For the single period let $r=16\cdot3^p$ be the smallest such number at least $4\beta^{1/4}$ ($p\ge0$). Use a rectangular **auxiliary cell** of even sides $(2r,2r,r,r)$. For the odd example let $r=32\cdot3^p$ with the same rule and take $(r,r,r,r)$. For large $\beta$, $4\beta^{1/4}\le r<12\beta^{1/4}$ and these sides divide $N$ since $\beta\asymp\log n$, $N/n=3^i$. On the cell put unit binary periods in 12 and 34 by the diagonal links of anchors section 2, with each pair given its own side. The corrected positive face angles are $\phi_{12}=\pi/(2r)^2,\phi_{34}=\pi/r^2$ in the first case and both $\pi/r^2$ in the second. Multiply each direction-2 link by the diagonal rotation of angle $(-1)^{x_1}\theta$. Since the cell sides are even, exactly half the corrected 12 faces now have angle $\phi_{12}+2\theta$ and half $\phi_{12}-2\theta$, including at the seam. Other corrected faces are unchanged.

At zero modulation the deficit per site is at most $\pi^2/r^4<9/(2\beta)$. Solve
$$
 \cos(2\theta)=\frac{2-\cos\phi_{34}-9/(2\beta)}{\cos\phi_{12}} .
$$
The right side is below one and positive for large $\beta$, with difference from one $O(1/\beta)$. Thus $\theta=O(\beta^{-1/2})$. All corrected faces are eventually in the strictly positive core and the desired energy holds. At ordinary real AP spin on the cell A09 gives an integer index $\nu_{\rm cell}\equiv2\bmod4$, hence $|\nu_{\rm cell}|\ge2$.

Repeat the links and background along each direction with multiplicities $k_\mu=N/N_\mu^{\rm cell}$. The period on $ij$ is multiplied by $k_i k_j$ modulo two. For the first case the multiplicities are $(l,l,2l,2l)$ with $l=3^h$ for integer $h\ge0$. For the second they are all $l=3^h$. These give precisely the two claimed classes. Move the resulting sheets to the desired representatives by bond signs if needed. The target lattice always has AP spin on each **full** period, including when some $k_\mu$ are even.

For the index, before moving the sheets use the commuting cell translations on spinors in the AP lift. Translation through a full period is $-1$, so the fiber characters satisfy $z_\mu^{k_\mu}=-1$. Fourier diagonalization gives $\prod_\mu k_\mu$ copies of the cell Wilson stencil with those boundary phases. The spectral sign respects this direct sum. On a cell, varying the four phases through the unit circle preserves every plaquette commutator and the Hermitian Wilson gap, hence preserves the integer index $-\operatorname{Tr}\mathrm{sign}(H)/2$ by continuity. Thus **each** fiber has the same signed $\nu_{\rm cell}$ as AP, with no cancellation. The use of complex phases is confined to the index comparison as in [nonabelian_center_index.md, lines 56–60](../../overlap_adjoint_20261205/nonabelian_center_index.md). No Majorana polynomial is evaluated on a complex phase fiber. Consequently
$$
 \dim\ker D\ge|\nu|=(\prod k_\mu)|\nu_{\rm cell}|\ge 2V/(4r^4)\ge V/(2\cdot12^4\beta).
$$
Continuity on the actual big lattice preserves the index and the strict collar on an open neighborhood, even for perturbations that do not repeat. This proves (3) and the open-window version. Keeping a sufficiently large **fixed** cell and zero modulation instead gives an extensive kernel on the collar, without the energy claim.

In particular the $h=0$ count in (1) cannot be upgraded to a deterministic estimate from $\beta E/V=9/2$ alone, since $\beta^{-1}\gg(\log\beta/\beta)^2$. These counterexamples have zero probability under the reduced massless law. Their positive Haar volume matters for saturation, including the top insertion whose field integral is one, and rules out pointwise domination of all source coefficients by $P_{B,0}$. They do not disprove an integrated bound.
