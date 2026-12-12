# Every temporal link has inverse-volume quartet response on the full orbit tube

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao, operator. OpenAI Codex, derivation. Input main __711338ace6871c9688902a2d48390da301a02b10__. In the [orbit tube $\mathcal T_\epsilon$ of radius $\epsilon/N$](nonabelian_quartet_tube_probability.md) about the tuned constant links on $V=N^4$ sites, let $a_e$ be the [intrinsic response of the separated quartet](weighted_local_quartet_response.md) at the positive fine link $e$. Its variation is $\exp(ixX/N)U_e$, maximized over Hermitian fundamental generators with $2\operatorname{tr}(X^2)=1$. For all sufficiently small fixed $\epsilon>0$, every field in this tube satisfies
$$
 Va_e\le C\quad\text{on every link},\qquad
 Va_e\ge \frac{128}{129}-C\epsilon-C/N^2\quad\text{on every temporal link}.      \tag{1}
$$
The constants can be chosen simultaneously for all such $\epsilon$ and all sufficiently large $N$. In particular the sixth-power response sum lies between $cV^{-5}$ and $CV^{-5}$ throughout this full-dimensional event.

### A uniform maximum-norm resolvent for the constant seed

Write $G_*=2N\,\mathrm{chir}\,D_*$ for the tuned Hermitian operator and $P_*$ for its kernel. Its first positive singular value off the quartet stays above a fixed $g>0$ in the scaled units, by [the true-link tuning](constant_holonomy_quartet_shift.md). On the circle $|\zeta|=g/2$ its Hilbert resolvent norm is at most $2/g$. We also claim that
$$
 \sup_{|\zeta|=g/2}\|(\zeta-G_*)^{-1}\|_{\infty\to\infty}\le C .              \tag{2}
$$
Here the maximum norm is the largest spin-color Hilbert norm over lattice sites. Work in the constant seed frame. The spatial momenta are integral multiples of $2\pi/N$ and the temporal grid is translated by $\pi/N$. Momentums in this proof are dimensionless and live on the periodic four-torus with period $2\pi$.

**Wilson corners and the annular gap.** For the free matrix on continuous real momentum $k$, write $w=\sum_{\mu\ {\rm directions}}(1-\cos k_\mu)-1$. The free Wilson numerator is $w+i\gamma^\mu\sin k_\mu$ and its modulus is the scalar $\sqrt{w^2+\sum_\mu\sin^2 k_\mu}$. Its square equals $1+2\sum_{\mu<\nu\ {\rm directions}}(1-\cos k_\mu)(1-\cos k_\nu)\ge1$. The common free overlap singular value is
$$
 \left[\frac12\left(1+\frac{w}{\sqrt{w^2+\sum_\mu\sin^2 k_\mu}}\right)\right]^{1/2}.
$$
It vanishes only when every sine vanishes and $w<0$. At a corner with $j\ge1$ entries equal to $\pi$ modulo $2\pi$, $w=2j-1>0$ and that singular value is one. Neighborhoods of all fifteen nonzero corners therefore have a common strictly positive lower bound. The remaining compact region away from the origin and those neighborhoods also has a positive minimum. Near the origin $w<0$, and rationalizing $1+w/\sqrt{w^2+\sum\sin^2 k_\mu}$ bounds the singular value below by $c|k|$. Thus on the entire Brillouin torus it is at least $c\min(\mathrm{dist}(k,0),1)$.

Each constant fundamental tuned link is $O(1/N)$ from the identity. At every continuous real $k$ the corresponding Hermitian Wilson symbol differs in norm from the free one by $C/N$. The positive/negative Wilson gap consequently persists on the full continuous torus, including all corners. A single fixed Wilson contour gives $D_*(k)-D_{\rm free}(k)=O(1/N)$ there. Derivatives through any fixed order of $D_*(k)$ are uniformly bounded by differentiating that contour: the stencil uses only elementary phases and bounded constant links. Hence on each annulus of radius $h$ between $K/N$ and a fixed small positive radius, the least singular value of $G_*(k)$ is at least $cNh$, upon fixing $K$ sufficiently large. In this inequality use a smaller $c$ to absorb the $O(1)$ scaled perturbation, and choose $K$ so $cK>g$. On the region at fixed distance from the origin including the fifteen corners the lower bound is $cN$. Hermiticity of $G_*(k)$ now bounds its contour resolvent by $C/(Nh)$ on each annulus and $C/N$ in that outer region.

**Summing the Fourier kernels.** Split into the sampled low ball of radius $2K/N$, smooth dyadic annuli with radii $h=2^j K/N$, and the outer region just discussed. Use cutoff derivatives bounded by $C_m h^{-m}$ through order six and cutoffs of fixed finite overlap. Such annular cutoffs follow by differencing dilations of one smooth identity near the origin. In the low ball there are at most $C_K$ allowed grid momenta. At each of these use the actual lattice gap and its bound $2/g$. A single normalized Fourier-mode projection has maximum-norm operator at most one by the triangle inequality on its plane-wave kernel. This part of the argument uses only sampled momenta; intermediate real momenta in the low ball need no contour gap.

On an annulus, the cutoff times $(\zeta-G_*(k))^{-1}$ has its derivative of total order $m\le6$ bounded by $C_m/(N h^{1+m})$. Indeed each term in a differentiated inverse contains a resolvent on both ends and an additional resolvent for each inserted derivative of $G_*$, each insertion costing at most $C_m N$. The cutoff has support volume at most $C h^4$. Consequently its continuous Fourier coefficient at $n\in\mathbb Z^4$ has norm at most
$$
 \frac{C h^4}{Nh}(1+h|n|)^{-6}.
$$
This follows by direct integration for $h|n|\le1$, or six integrations by parts in a coordinate with $|n_\mu|\ge |n|/2$. Its sum over $n$ is at most $C/(Nh)$. The sampled multiplier has lattice convolution norm bounded by the same absolute sum: expand the absolutely convergent Fourier series and act with the corresponding lattice shifts, including their unit-modulus thermal seam factors. The outer region has the identical estimate with $h=1$, using its uniform fixed-radius gap and a smooth periodic cutoff. Summing the annular bounds costs at most $(C/K)\sum_{j\ge0}2^{-j}$. This proves (2) without losing a power of the number of sites.

### Stability of local matrix elements under every allowed perturbation

Within a raw representative of the tube, write $G=2N\,\mathrm{chir}\,D$ for the perturbed operator. On a fixed contour used for the *Wilson* positive projection, the Wilson resolvents of the seed and of the target are uniformly bounded from maximum norm to maximum norm; the same holds for their Hilbert adjoints. To see this, conjugate the nearest-neighbor Wilson matrix by the site weight $\exp(\lambda\operatorname{dist}(\cdot,x))$ for fixed $x$ and either sign of sufficiently small $\lambda$. Adjacent weight ratios differ from one by at most $e^{|\lambda|}-1$, so the conjugated operator changes by $O(|\lambda|)$ in Hilbert operator norm independently of $N,x$. Neumann inversion using the uniform Wilson spectral gap gives a uniform Hilbert resolvent bound after conjugation. Its individual site kernels consequently have norm at most $C\exp(-c\operatorname{dist}(x,y))$. Summing over sites in four dimensions gives the claimed maximum-norm bounds, including across the spin seam.

The change of Wilson stencil has maximum-norm operator bound $C\epsilon/N$ from the link chords. The Wilson resolvent identity, followed by its sign contour, gives $\|G-G_*\|_{\infty\to\infty}\le C\epsilon$. The Hilbert bound is identical, using the bounded number of forward and backward neighbors. By (2), for sufficiently small $\epsilon$ the Riesz contour of the **scaled overlap** also has uniformly bounded maximum-norm resolvent at $G$. Integrating the resolvent identity for its low projection $P$ gives both
$$
 \|P-P_*\|_{\infty\to\infty}\le C\epsilon,\qquad
 \|P-P_*\|_{2\to2}\le C\epsilon .                                      \tag{3}
$$
The projector commutes with chirality and the quaternionic antiunitary. The tuned kernel frame $W_*$ has four orthonormal columns in the two Fourier sectors; its pointwise operator norm is at most $C/\sqrt V$. Project by $P$ and multiply on the right by the inverse square root of the resulting Gram matrix. This Gram matrix differs from identity by $C\epsilon$ in its fixed dimension by the Hilbert bound in (3). For the resulting paired chiral isometry $W$ we obtain uniformly at each site $x$,
$$
 \|W(x)-W_*(x)\|\le C\epsilon/\sqrt V,\qquad
 \|W(x)\|\le C/\sqrt V .                                               \tag{4}
$$
The scaled overlap on this low cluster has norm $C\epsilon$ by the Hilbert perturbation bound from the exact null quartet and singular-value min–max.

At the current field evaluate the intrinsic response using $W$ as its base frame. The chart from polar-normalized projections of this frame has derivative orthogonal to its original low space at the base. The [exact response formula](weighted_local_quartet_response.md) is therefore the negative-from-positive block of the compressed $2N\partial_{e,X/N}D$ with $(1-W^\dagger D W)^{-1}$ multiplying both ends. These two factors differ from identity by $C\epsilon/N$. Apply the fixed Wilson contour to the compressed derivative for an arbitrary generator $X$ of unit norm. Its two Wilson resolvent legs acting on $W$ and on $\mathrm{chir}\,W$ have site norm at most $C/\sqrt V$ by (4). Compared to the two corresponding seed legs the differences are at most $C\epsilon/\sqrt V$, since the Wilson resolvent itself changes by $C\epsilon/N$ in maximum norm. In this two-leg sandwich the differentiated link stencil has only its two endpoint hops. Their norms are $O(1/N)$ in the scaled-link convention and their differences from the seed entries are $O(\epsilon/N^2)$ because the original link differs by $O(\epsilon/N)$. After multiplication by $2N$ and integration on the fixed contour, the compressed derivative matrix changes by at most $C\epsilon/V$, uniformly in the link and direction. The two Cayley factors respect the same error bound. At the seed the upper bound and the explicit $T_3$ matrix element for every temporal link were proved in [the single-link computation, (1)–(2)](tuned_quartet_sparse_link_response.md). This proves (1) throughout the raw tube and, by transforming the generator at its link endpoint, throughout its full gauge orbit.

All touching plaquettes in the tube approach the identity and hence lie in one fixed compact subset of the positive collar for sufficiently large $N$. There are $4V$ positive links and $V$ temporal links. Raising (1) to the sixth power and summing gives the claimed matching bounds. For each measurable $E\subset\mathcal T_\epsilon$ this also gives, in the original vacuum units,
$$
 cV^{-5}\frac{\int_E T_b\,d\mu_\beta}{Z_0}
 \ \le\ \frac1{Z_0}\int_E T_b\!
    \sum_{e\ {\rm positive\ links}}a_e^6\,d\mu_\beta
 \ \le\ C V^{-5}\frac{\int_E T_b\,d\mu_\beta}{Z_0}.
$$
The [physical tube probability](nonabelian_quartet_tube_probability.md) gives positive unnormalized top mass to this event at every sufficiently large cutoff and determines its logarithmic rate. Thus a uniform positive lower bound for the response sum fails on full-dimensional sets of genuine gauge fields. The unrestricted top-to-vacuum upper bound still requires estimates away from this tube.

Signed by OpenAI Codex, investigator __phase_review__.
