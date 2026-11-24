# The contact term of the two opposite-chirality site masses

Use the periodic $SU(2)$ gauge integral at zero gluino mass, $a=\ell/N$, $V=N^4$, $3\mid N$, and $g^2=K/\log N$ with fixed $K>0$. The two site bilinears $O_{-,a}(f),O_{+,a}(h)$ use the covariant average $B$ and fixed smooth nonnegative physical profiles $f,h\le1$. Their individual means vanish. At an invertible gauge background the conditional mixed coefficient equals

$$
 \frac{a^2}{2}\left\|\sqrt{f_a}\,P_-(D^{-1}-\mathbf1/2)\sqrt{h_a}\right\|_{\rm HS}^2 .
$$

Here $D$ is the dimensionless site Dirac matrix, $P_-=(1-\gamma_5)/2$ is the negative-chirality projector, $f_a,h_a$ are the sampled profiles, and the squared Hilbert–Schmidt norm sums the squared singular values with complex multiplicity. The subtraction $\mathbf1/2$ comes from the original source polynomial for $B\lambda$. At a kernel with two complex zero modes of each chirality use the positive saturated Gram product. All other singular fields give zero for this insertion. The source-free probability $\mu_N$ is supported on invertible fields, while the full four-source integral also includes this saturated term. [Site source polynomial](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Mixed Majorana contraction](chiral_pair.md#6-a-cutoff-independent-lower-bound-for-opposite-chiralities)

Let $H=\gamma_5D$ be the Hermitian site matrix. Choose an even smooth real function $0\le\chi\le1$ that vanishes on $[-1,1]$ and equals one for $|x|\ge2$. Take a dimensionless threshold $b=b_N\downarrow0$ with $g/b\to0$. Insert $\chi(H/b)$ on the right of $D^{-1}-\mathbf1/2$ in this covariance. The value of this high-energy matrix at a zero eigenvalue is defined by continuity. Then

$$
 \lim_{N\to\infty}\frac{1}{2V}\,\mathbb E_{\mu_N}
   \big\|\sqrt{f_a}\,P_-(D^{-1}-\mathbf1/2)\chi(H/b)\sqrt{h_a}\big\|_{\rm HS}^2
 =\frac{1}{4(2\pi)^4}\int_{[-\pi,\pi]^4}
     \operatorname{tr}_{\rm spin,color}\!\left[(D_0(k)^\dagger D_0(k))^{-1}-\mathbf1/4\right]\,\mathrm d^4 k
       \;\ell^{-4}\int_{T^4} f(x)h(x)\,\mathrm d^4x .
$$

Here $D_0(k)$ is the project's free one-cell Bloch matrix, at dimensionless momentum $k$, with the same $B$ and contact coefficient. The momentum integral is finite and strictly positive. The full unfiltered mixed correlation satisfies

$$
 \liminf_{N\to\infty}
  \frac{\langle O_{-,a}(f)O_{+,a}(h)\rangle_{g,0}^{\rm conn}}{\ell^2N^2}
  \ \ge\ \frac{\ell^{-4}\int_{T^4} f(x)h(x)\,\mathrm d^4x}{4(2\pi)^4}
 \int_{[-\pi,\pi]^4}\operatorname{tr}_{\rm spin,color}\!\left[(D_0(k)^\dagger D_0(k))^{-1}-\mathbf1/4\right]\,\mathrm d^4 k .
$$

For fixed separated supports, keeping the complementary multiplier $1-\chi(H/b)$ in the covariance and the full saturated term changes the **square root** of the physical correlation by at most $C_{P,f,h,K,\ell}\ell N^{-P}$ for every $P>0$. At $b=(\log N)^{-1/4}$ the mean rank of this remaining site subspace is at most $C_K V/\log N$. Its size after multiplication by the inverse singular values still enters the separated limit. For cell distances $R\to\infty$ with $R g^{1/9}\to0$, the full mixed integral outside physical radius $aR$, multiplied by $(aR)^2/\ell^4$, has lower limit at least $3/(4\pi^2)$. Sections 4–5 compute the corresponding two-site coefficient and include the low-mode interference in this lower bound.

## 1. The site count and the inverse-square sum

The Ginsparg–Wilson relation and $\gamma_5$-Hermiticity give $D^\dagger D=DD^\dagger=D+D^\dagger=H^2$. On the invertible set $D^{-1}-\mathbf1/2$ is skew Hermitian, exchanges chiralities, and has squared singular operator $H^{-2}-\mathbf1/4$. It commutes with $H^2$. The high covariance therefore retains skewness and exchanges chiralities. Its two chiral blocks have equal squared Hilbert–Schmidt norms by pairing their nonzero singular vectors. The chiral half and the Majorana half give the factor $1/4$ in the integral. [Craig, Eqs. (3)–(6)](https://arxiv.org/html/2610.09093v1#S1.SS1) · [Blocked gluino](fermion_refinement.md)

For $t\le1/2$ let $n(t)$ count all site singular values at most $t$. In cell units put $L=\not D_f+2B^\dagger B$ for the gapped lift of the reconstructed continuum Dirac operator $\not D_f$. On the entire right singular subspace construct $v=2L^{-1}B^\dagger u$. Since $D=2\mathbf1-4BL^{-1}B^\dagger$,

$$
 Bv=(\mathbf1-D/2)u,\qquad \not D_f v=B^\dagger D u,\qquad
 \|v\|\ge(1-t/2)\|u\|,\qquad \|\not D_f v\|\le t\|u\| .
$$

The contraction $B$ and the variational principle therefore bound $n(t)$ by the full continuum count through $t/(1-t/2)$. On the invertible set the two chiral counts coincide. The curvature counting inequality and the gauge-action estimate give

$$
 n(t)\le C(1+Vt^4+S_g),\qquad
 V^{-1}\mathbb E_{\mu_N}n(t)\le C_K(V^{-1}+t^4+g^2).
$$

For $0<b<\eta<1/8$ sum $s^{-2}$ over site singular values in $[b,2\eta]$. On the shell $[2^j b,2^{j+1}b)$ bound the summand by $(2^jb)^{-2}$ and use the count at twice its lower edge, stopping at the last shell meeting $2\eta$. The two geometric series yield

$$
 V^{-1}\mathbb E_{\mu_N}
 \sum_{\substack{b\le s\le2\eta\\\mathrm{site\ singular\ values}}}s^{-2}
 \le C_K\big[\eta^2+(g^2+V^{-1})/b^2\big].
$$

The same right side bounds the mean squared Hilbert–Schmidt difference per site between the high covariances at $b$ and $\eta$. The $g^2/b^2$ term tends to zero on the stated sequence. [Continuum chiral count](chiral_spectral_count.md) · [Mean gauge action](sector_normalization.md#5-the-remaining-relative-normalization)

## 2. A comparison of the high matrix with the free covariance

Partition each coordinate circle into integer intervals of lengths between $L$ and $2L$, with $1\ll L\ll N$. In each product box choose a coordinate-ordered tree from its lower corner, and fix its tree links to identity. For an interior link $e$ along axis $\mu$, append its single step to the ordered path from the corner. Move this last step left past the steps on axes $\nu>\mu$. This gives exactly the ordered tree path to the endpoint. At most $6L$ adjacent exchanges are needed, with one transported elementary plaquette per exchange. The telescoping bound for products of unitary matrices, Cauchy–Schwarz and the original mean plaquette estimate therefore give $\mathbb E_{\mu_N}\|1-U_e\|^2\le C_K L^2 g^2$ in these frames. Each boundary link has squared distance at most four. There are at most $C V/L$ such links. [Plaquette mean](plaquette_distribution.md) · [Rooted path fillings](projected_gluino_fluctuations.md#4-a-comparison-with-the-independently-defined-coarse-gauge-measure)

Use the site frames just chosen to compare $H$ with its periodic vacuum matrix $H_0$. The one-cell comparison gives $\|H-H_0\|_{\rm HS}^2\le C\sum_{\substack{e\\\mathrm{lattice\ edges}}}\|1-U_e\|^2$. To compare different bundles, restrict the reference projection to the other reconstructed fiber. Its local commutator with the Dirac operator lies between two exponentially decaying gapped inverses. The source and target averaging maps have the same local difference bound. Taking $L=\lceil g^{-2/3}\rceil$ gives

$$
 \frac1V\,\mathbb E_{\mu_N}\|H-H_0\|_{\rm HS}^2
 \le C_K(L^2g^2+L^{-1})\le C'_K g^{2/3}.
$$

Here the norm compares matrices in the box tree frames. Every position-block norm of the covariance and each profiled Hilbert–Schmidt norm is invariant under the frame change. [Two-bundle matrix estimate](projected_gluino_fluctuations.md#2-comparing-two-fine-connections-without-identifying-their-bundles) · [One-cell version](projected_gluino_fluctuations.md#4-a-comparison-with-the-independently-defined-coarse-gauge-measure)

For Hermitian matrices $H,H_0$ and a scalar Lipschitz function $p$, the squared Hilbert–Schmidt distance between $p(H)$ and $p(H_0)$ is at most $\operatorname{Lip}(p)^2\|H-H_0\|_{\rm HS}^2$. In the two respective eigenbases each entry is the basis overlap times the difference of the two scalar function values. The high covariance at $\eta$ is $[\chi(H/\eta)/H]\gamma_5-\chi(H/\eta)/2$. The first scalar multiplier, extended by zero at the origin, has Lipschitz constant at most $C\eta^{-2}$. The second costs at most $C\eta^{-1}$. Thus the root mean square difference from the vacuum high matrix, divided by $\sqrt V$, is at most $C_K g^{1/3}\eta^{-2}$.

The full periodic free site covariance in cell units with constants removed equals $B_0\not\partial^{+}B_0^\dagger$, where $B_0$ is the average at the vacuum and the superscript denotes inversion on the orthogonal complement of the continuum constants and zero on the kernel. At site momentum zero $B_0^\dagger$ sends a constant site vector to the same constant continuum vector by the partition of unity. On every other Bloch fiber the Schur inverse identity gives the asserted free matrix. The nonzero free site singular values at momentum $k$ are at least $(1/2+1/|k|)^{-1}$ on the centered Brillouin zone, since the norm of the compressed free continuum inverse is at most $1/|k|$. Consequently at most $CV t^4$ strictly positive singular values lie below $t\le1/2$. None appear before $c/N$. Descending dyadic shells show that dropping the free covariance below $2\eta$ costs at most $C\eta$ in Hilbert–Schmidt norm per $\sqrt V$.

Set $\eta=\max(b,g^{1/9})$. For $b<\eta$ the shell bound in §1 gives the cost of replacing $b$ by $\eta$ on the interacting fields. The two preceding comparisons now give

$$
 \left(\frac1V\mathbb E_{\mu_N}\|(D^{-1}-\mathbf1/2)\chi(H/b)-B_0\not\partial^{+}B_0^\dagger\|_{\rm HS}^2\right)^{1/2}
 \le C_K\left(b+g^{1/9}+\frac{g+V^{-1/2}}{b}\right).
$$

All terms tend to zero under $g/b\to0$, $b\downarrow0$. The right side is at most $C_K g^{1/9}$ at $b=(\log N)^{-1/4}$. The bound is also valid after multiplying both matrices by the same site profiles and chirality projectors of norm at most one.

**The free diagonal coefficient.** The infinite-space free Dirac Green kernel is Clifford multiplication by $x/(2\pi^2|x|^4)$ in the separation vector $x$. Indeed $-1/(4\pi^2|x|^2)$ is the fundamental solution of the scalar Laplacian, and applying the Dirac operator gives this kernel. On a torus of period $N$ in cell units the constant-removed continuum kernel is $N^{-3}$ times the unit-torus kernel evaluated at $x/N$. Subtraction of the infinite-space kernel leaves a smooth remainder near zero by elliptic regularity. Smearing both ends by the smooth compactly supported translates of Craig's site weight yields a periodic site block bounded by $C(1+|n|)^{-3}$ at displacement $n$ in centered period representatives. Its difference from the corresponding infinite-lattice block is at most $C N^{-3}$ there. For $|n|\le N/4$ this uses the local smooth remainder. Farther away the scaled unit-torus kernel is smooth at positive torus distance from zero, and both kernels obey that bound. [Free cell covariance](blocked_gluino.md) · [Site weights](flat_background_block.md#2-a-covariant-background-family)

The squared site block has an absolutely summable first displacement moment, uniformly in $N$, since the four-dimensional sum of $|n|(1+|n|)^{-6}$ is finite. In the normalized profiled square one may replace $h(a(i+n))$ by $h(ai)$ at cost $C_{f,h,\ell}/N$. The sum of squared infinite-lattice blocks beyond the period box is at most $C N^{-2}$. Inside it the above difference bound changes the squared sum by at most $C N^{-3}\sum_{\substack{n\\\mathrm{period\ representatives}}}(1+|n|)^{-3}+CVN^{-6}\le C'N^{-2}$. The remaining site mean of $f_a h_a$ converges to its physical mean. By Parseval, the sum of infinite-lattice squared chiral blocks with the Majorana half is the displayed Bloch integral. Near zero momentum the zero reciprocal image has averaging weight tending to one and inverse norm $1/|k|$. The other images are bounded by smoothness of the averaging weight. Thus the nonnegative integrand is strictly positive on a punctured ball and bounded above there by $C/|k|^2$. Off zero momentum the free site and continuum kernel correspondence gives invertibility. This proves the contact coefficient and its strict positivity.

**The lower bound for the original unfiltered correlation.** At each invertible field the difference of its profiled chiral matrix from the profiled high matrix has rank at most $n(2b)$. Project the input onto the kernel of that difference. Its orthogonal complement contributes at most $n(2b)b^{-2}$ to the squared high norm since the high matrix has norm at most $b^{-1}$. Hence the normalized loss in the full lower bound is at most $C_K[b^2+(g^2+V^{-1})/b^2]$. It tends to zero, and all saturated terms are nonnegative. Finally $a^2 V=\ell^2N^2$.

## 3. Removing the high matrix at positive physical separation

Let $d>0$ be the torus distance of the two profile supports and work in cell units. For fixed small $\lambda>0$ put $W=\exp(\lambda\operatorname{dist}(\cdot,\operatorname{supp}h_a))$ on the sites. Exponential block decay and the row and column estimates give $\|WHW^{-1}-H\|\le C\lambda$, uniformly in $N$ and the links. The variation of constants formula for the unitary group of the Hermitian $H$ gives

$$
 \|\mathbf1_{\operatorname{supp}f_a} e^{\mathrm i tH}
      \mathbf1_{\operatorname{supp}h_a}\|
 \le\min\big(1,e^{-\lambda d/a+C\lambda |t|}\big).
$$

Use the two scalar functions $\chi(x/b)/x$ and $\chi(x/b)$ from §2, continued by zero at zero and multiplied by a fixed smooth cutoff equal to one on $[-2,2]$ and supported in $[-3,3]$. For each such scalar function the $L^1$ norm of its $j$th derivative is at most $C_j b^{-j-1}$ for $0<b<1$. In its Fourier representation split at $|t|=d/(2Ca)$. On the inner interval the displayed exponential bound applies and the Fourier $L^1$ norm is at most $C b^{-3}$ by the zeroth and second derivatives. On the outer interval integrate by parts $j\ge2$ times in the scalar Fourier transform. This bounds the localized site operator norm by

$$
 C b^{-3} e^{-\lambda d/(2a)}+C_{j,d,\ell} b^{-j-1}N^{1-j}.
$$

Eventually $b\ge g=\sqrt{K/\log N}$. Taking $j$ large proves decay faster than any fixed inverse power of $N$ on every admissible field. The Hilbert–Schmidt norm costs at most $\sqrt{12V}$ and multiplication by $a$ restores physical units. On the invertible set apply the triangle inequality in the space of square-integrable matrices over $\mu_N$. Keep the positive saturated term identical on both sides, using $|\sqrt{x^2+z}-\sqrt{y^2+z}|\le|x-y|$ for $x,y,z\ge0$. This proves the square-root comparison without an upper bound on the low inverse. The rank statement follows from §1 at $2b$. The gauge integral of this low matrix at separated positions is the outstanding part of this correlation.

## 4. The two-site coefficient at a growing lattice separation

Put $b=(\log N)^{-1/4}$. Let $n\in\mathbb Z^4$ be a site displacement with Euclidean length $|n|$. Restriction to $(0,n)$ takes the spin-color matrix from site $n$ to site zero. For any sequence with $|n|\to\infty$ and $|n|^3g^{1/9}\to0$,

$$
 \lim_{N\to\infty}\frac{|n|^6}{2}\,\mathbb E_{\mu_N}
              \|\left.P_-(D^{-1}-\mathbf1/2)\chi(H/b)\right|_{(0,n)}\|_{\rm HS}^2=\frac{3}{4\pi^4}.
$$

For every fixed $K>0$ this permits $|n|/(\log N)^{1/54}\to0$. The physical separation $a|n|$ tends to zero. In physical units the site-pair coefficient has a factor $a^2$, and the two mass densities per cell each carry $a^{-4}$. Multiplication by the sixth power of the physical separation thus gives exactly the displayed quantity. The spectral cutoff is applied to the measured gluino covariance and the gauge law stays massless and fully integrated.

**Proof.** By translation invariance the mean squared norm at $(0,n)$ equals the average over all $(i,i+n)$. These blocks are part of the sum defining the full Hilbert–Schmidt norm. Apply the triangle inequality to this array of translated blocks in the tree frames of §2, using invariance of their individual norms under site rotations. The absolute difference between the square root of the mean half-trace and the corresponding free block norm divided by $\sqrt2$ is at most $C_K g^{1/9}$, uniformly in $n$.

In the infinite-volume free block, the Dirac Green kernel is averaged at $-n$ plus the difference of two independently sampled offsets of the same site weight. The offset difference has mean zero, a scalar multiple of the Euclidean metric as its covariance, and vanishing third moments. These follow from the identical product weights on the four axes, their reflection symmetry, and exchange of the two offsets. The trace of the Green kernel's Hessian vanishes away from zero, since every component is the derivative of a harmonic scalar there. The Taylor terms through degree three therefore average to the value at $-n$. For $|n|$ larger than twice the diameter of the weight support the fourth derivative on every intermediate segment has norm at most $C|n|^{-7}$. The periodic correction in §2 adds at most $C N^{-3}$. Consequently the square root of the site-pair coefficient in cell units satisfies

$$
 \left|\left(\tfrac12\mathbb E_{\mu_N}\|\left.P_-(D^{-1}-\mathbf1/2)\chi(H/b)\right|_{(0,n)}\|_{\rm HS}^2\right)^{1/2}
       -\frac{\sqrt3}{2\pi^2 |n|^3}\right|
 \le C_K\big(g^{1/9}+|n|^{-7}+N^{-3}\big).
$$

The squared Clifford vector is $|n|^2\mathbf1$ in the Euclidean frame. The chiral spin-color trace has dimension six and the Majorana factor is $1/2$. Multiplying by $|n|^3$ and squaring proves the limit. The full covariance additionally contains the modes below $2b$, whose unweighted mean rank is controlled in §1. Its inverse-weighted two-site contribution remains undetermined. [Craig's product weight](constant_quartic.md) · [Exact Clifford and site checks](site_mass_contact.py)

## 5. A lower bound outside a shrinking physical ball for the full correlation

Let $R=R_N\to\infty$ be a distance in fine cells with $R g^{1/9}\to0$. Thus $aR\to0$ and the physical exclusion radius contains an increasing number of lattice spacings. Write $\mathbf1_i$ for the indicator of site $i$ and use periodic Euclidean distance. For the **original**, unfiltered, massless site insertions,

$$
 \liminf_{N\to\infty}\frac{(aR)^2}{\ell^4}
 \sum_{\substack{i,j\ \mathrm{lattice\ sites}\\
                \operatorname{dist}(ai,aj)>aR}}
   \langle O_{-,a}(\mathbf1_i)O_{+,a}(\mathbf1_j)\rangle_{g,0}^{\rm conn}
 \ \ge\ \frac{3}{4\pi^2} .
$$

The right side is the exact limit for the high covariance alone. The lower bound for the full theory includes the cross term with the low modes at each invertible field, and all kernel strata. In particular, deleting the increasing ball of coincident and nearby sites still leaves a quadratically divergent lower bound in its physical radius.

**The high covariance.** Since $(aR)^2 a^2/\ell^4=R^2/V$, use the squared chiral block norms in cell units with their factor $1/2$. At $b=(\log N)^{-1/4}$ the error in the square root of **any selected sum of these squared blocks divided by $2V$** against the same free sum is at most $C_K g^{1/9}$ by §2. The blocks may be selected by an arbitrary deterministic subset of ordered site pairs. In the free periodic matrix translation invariance reduces each displacement sum per site to a single block. The periodic correction to the entire squared sum from its infinite-lattice counterpart is at most $C N^{-2}$, by §2. The leading squared block at $n\ne0$ is $3/(4\pi^4 |n|^6)$ with error at most $C|n|^{-10}$ for sufficiently large $|n|$, by §4. Riemann sums on a fixed scaled annulus and the bound $C/M^2$ on the scaled tail beyond $MR$ therefore give

$$
 \lim_{R\to\infty} R^2\sum_{\substack{n\in\mathbb Z^4,\ |n|>R\\\mathrm{lattice\ displacements}}}
       \frac{3}{4\pi^4 |n|^6}
 =\frac{3}{4\pi^4}\,2\pi^2\int_1^\infty r^{-3}\,\mathrm dr
 =\frac{3}{4\pi^2}.
$$

Since $R/N\to0$ and $R g^{1/9}\to0$, this is also the limit for the original gauge-law expectation with the high covariance. For the annulus $(1+\varepsilon)R<|n|\le MR$, with $0<\varepsilon<1$ and $M>2$, the same calculation gives $3[(1+\varepsilon)^{-2}-M^{-2}]/(4\pi^2)$.

**The unfiltered matrices.** The rank estimate in §2 applies to two position indicators, including disconnected sets depending on $N$. To cover the annulus by such pairs, partition each coordinate circle into intervals of length between $q$ and $2q$ where $q=\lfloor\varepsilon R/8\rfloor$. For large $N$ the boxes have diameter at most $\varepsilon R$. Color the boxes with at most $C_{M,\varepsilon}$ colors so that different boxes of the same color have distance greater than $(2M+2)R$. Indeed the graph joining boxes at distance at most $(2M+2)R$ has this degree bound by packing disjoint boxes of volume at least $q^4$ into a ball of radius $(2M+4)R$. Greedy coloring uses at most one more color than the maximum degree.

For each color let $A$ be its union of boxes. Let $B'$ be the union, over its boxes $C$, of the sites $j$ satisfying $R<\operatorname{dist}(j,C)\le MR$, now in cell units. Every pair in $A\times B'$ has distance greater than $R$, including pairs belonging to two different boxes of the color. Different colors have disjoint source sets. For every ordered pair at distance greater than $(1+\varepsilon)R$ and at most $MR$, the diameter bound places the second point in the collar of the box containing the first. By positivity of the *full* site-pair coefficients their sum over $\operatorname{dist}>R$ bounds the sum over the colored products from below.

On each colored product compress the high and full chiral covariances by the two position indicators. In cell units at every invertible background the squared norm of the full compression is at least the high squared norm minus $n(2b)b^{-2}$, by the input-kernel projection in §2. The remaining saturated term is nonnegative. After summing the bounded number of colors, the normalized loss multiplied by $R^2$ is at most $C_{K,M,\varepsilon}R^2g$, which tends to zero. The high squared norm over the covered annulus gives the coefficient above. Take the lower limit first, then $M\to\infty$ and $\varepsilon\downarrow0$. This yields the full lower bound. It gives no upper bound on the inverse-weighted low modes at fixed physical separation.

**Finite-spacing error.** For all sufficiently large $N$ and $R_0\le R\le g^{-1/9}$, with $R_0$ a fixed numerical radius, the full scaled sum before taking the lower limit is at least

$$
 \frac{3}{4\pi^2}-C_K\left(\frac{\log(2R)}{R^2}+R g^{1/9}\right).
$$

To obtain the radial error, let $r_4(m)$ be the number of ordered signed four-square representations of the positive integer $m$. Jacobi's formula gives $r_4(m)=8\sum_{\substack{d\mid m,\ 4\nmid d\\\mathrm{positive\ divisors}}}d$. In its cumulative sum through $x\ge1$, write $m=kd$. For each $k\le x$ the allowed divisor sum up to $y=x/k$ differs from $3y^2/8$ by at most $C y$. Indeed the sum of all integers through $y$ is $\lfloor y\rfloor(\lfloor y\rfloor+1)/2$, and the excluded sum is four times that expression at $y/4$. Since $\sum_{\substack{k\ge1\\\mathrm{integer\ series}}}k^{-2}=\pi^2/6$, summing over $k$ bounds the difference between the cumulative four-square count and $\pi^2x^2/2$ by $Cx\log(2x)$. In partial summation against $m^{-3}$ above $x$ the main term is $-\pi^2/(2x)+3\pi^2/(2x)=\pi^2/x$. The error is bounded by $C\log(2x)/x^2$, including when $x$ is an integer and the tail excludes it. At $x=R^2$ the scaled lattice tail therefore has radial error at most $C\log(2R)/R^2$. [Hirschhorn, Eq. (1.1)](https://doi.org/10.1017/S144678870002440X)

Use an outer cell radius $L=\lfloor g^{-1/6}\rfloor$. For large $N$ it satisfies $2R<L<N/4$ throughout the stated range. Color individual sites, joining sites at distance at most $2L+2$ in the coloring graph. Its degree costs at most $C L^4$. For a color use all its sites as sources and the union of their annuli $R<\operatorname{dist}\le L$ as targets. The product contains every desired pair from its sources in this annulus. A target attached to another source of the same color has distance greater than $L$ from the first source. Positivity and the same input-kernel projection now cost at most $C_K R^2 g L^4$ in the full scaled lower bound.

The free squared norm beyond $L$ costs at most $C R^2/L^2$ in this scaling. The smeared-kernel remainder and periodization cost at most $C[R^{-4}+(R/N)^2]$ by §§2,4. Its scaled annular root mean square is bounded, so the comparison with the measured high covariance costs at most $C_K R g^{1/9}$ in the lower bound for the square. Both $R^2 g L^4$ and $R^2/L^2$ are at most $C R^2g^{1/3}\le C Rg^{1/9}$ for $R\le g^{-1/9}$. Also $(R/N)^2\le R^{-2}$ throughout this range for large $N$. These estimates prove the finite-spacing inequality. At the explicit cell radius $R=g^{-1/27}$ the error is at most $C'_K g^{2/27}(1+|\log g|)$.
