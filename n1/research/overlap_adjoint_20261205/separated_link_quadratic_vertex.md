# Mixed free overlap Schur response of two separated links

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input main __09adaa8444b7288438968e8df0dbdfe5625c39de__. On $\mathbb Z^4$ take the mass-one Wilson kernel and the original massless **half** overlap. Let $\mu,\nu,\rho$ denote three distinct coordinate axes. Turn on $\exp(sX)$ on the oriented positive link $e=(0,\mu)$ and $\exp(tX)$ on the positive link $f=(R e_\rho,\nu)$, all other links being identity. Here $R$ is a positive integer, $e_\rho$ is the unit coordinate displacement, and $X$ is the same fixed anti-Hermitian fundamental generator on both links. The forward covariant shift uses the adjoint transport acting on the spinor at the positive endpoint.

Take a unit Cartan color $c$ with $\alpha=\|[X,c]\|^2>0$. The color norm is the original invariant one. Let $M_R$ be the mixed derivative $\partial_s\partial_t$ of the Schur complement between constant Cartan external spinors, with the volume normalization specified below. As a four-spin matrix,
$$
 \left\|M_R-\frac{\alpha}{2\pi^2 R^3}\,
                    \gamma^\mu\gamma^\nu\gamma^\rho\right\|
 \le \frac{C_X}{R^4},\qquad R\ge2 .                                   \tag{1}
$$
The three Euclidean gamma matrices are Hermitian unitary and mutually anticommute. Their product is unitary and interchanges chirality. Each chiral restriction of the response, from either chirality to the opposite one, thus has least singular value at least $\alpha/(4\pi^2R^3)$ for every integer $R\ge\max(2,4\pi^2 C_X/\alpha)$. In the [source color normalization](nonabelian_constant_quartet_seed.md), $X=iT_1$, $c=T_3$, $T_i=\sigma_i/2$ and $2\operatorname{tr}(T_iT_j)=\delta_{ij}$ give $\alpha=1$. Replacing $X$ by $2X$ multiplies the response by four.

For arbitrary constant spin-color profiles $u,w$, with no factorization into spin and color required, let $\mathcal M_R$ be the same volume-normalized mixed Schur matrix on the whole constant space. The ordered operator acts as
$$
 \left|\langle w,\mathcal M_R u\rangle
 +\frac{1}{2\pi^2R^3}\left\langle w,
 [\gamma^\mu\gamma^\nu\gamma^\rho\otimes (\operatorname{ad}_X)^2]u
 \right\rangle\right|
 \le C_X R^{-4}\|w\|\|u\| .                                            \tag{4}
$$
The first positive link starts at zero, the second at $+R e_\rho$, and the Fourier kernel has phase $e^{ik\cdot(x-y)}$. Reversing the separation alone reverses the leading sign. In the real adjoint basis $T_i$, if $X=i x_iT_i$ for real color components, $(\operatorname{ad}_X)^2$ is the real color matrix $x x^T-|x|^2 1_3$. It annihilates the generator direction. Its real span as $X$ varies is all real symmetric color matrices: the rank-one matrices $xx^T$ span them by polarization, and $S\mapsto S-(\operatorname{Tr}S)1_3$ is invertible there, acting as $1$ on the traceless part and $-2$ on scalar matrices.

### The derivative and its external normalization

To define a normalized constant external spinor, start on an auxiliary periodic $N^4$ identity-link torus. Let $P$ be its complete constant spin-color plane, $P^\perp=1-P$, and write $D(s,t)$ for the actual link-dependent half overlap. The compression of the zero-energy Schur complement to $P$ is
$$
 PD(s,t)P-PD(s,t)P^\perp
 [P^\perp D(s,t)P^\perp]_{\operatorname{ran}P^\perp}^{-1}
 P^\perp D(s,t)P .
$$
At zero links $DP=PD=0$, with all other free momenta invertible. Differentiate at $s=t=0$. For the normalized external columns $N^{-2}c\otimes\xi$, $N^{-2}c\otimes\xi'$ with spin polarizations $\xi,\xi'$, multiply the resulting matrix element by $V=N^4$. This removes the two normalization factors. At fixed $R$ let $N$ tend to infinity first. Equivalently, in infinite volume take the Cartan compression of the sum over the two external sites of the kernel of
$$
 \partial_e\partial_f D-(\partial_eD)D_f^{-1}(\partial_fD)
                        -(\partial_fD)D_f^{-1}(\partial_eD).             \tag{2}
$$
In (2) $D_f^{-1}$ means the free Green kernel, and the two $\partial$ symbols mean the distinct real link derivatives above. The finite periodic inverse omits the constant mode. Its Fourier coefficients tend at each fixed displacement to the free infinite-volume kernel: the symbol is bounded by $C/|k|$ near the origin and is smooth elsewhere. In a momentum ball of radius $\varepsilon$ its normalized discrete absolute sum, omitting zero, is bounded by $C(\varepsilon+N^{-1})^3$ by summing radial shells of grid points. The same argument bounds all finite inverse-kernel entries uniformly. The gapped free Wilson resolvent kernels converge locally and have uniform exponential tails, so truncation in the localized legs of (2) and dominated convergence prove the equivalence. This defines the local coefficient for use in a separate thermal background. It does not put a constant thermal zero mode into the original finite lattice.

### The true one-link vertex at zero momentum

For the Hermitian Wilson kernel $H$ let the sign contour enclose its positive cluster only. In the half-overlap normalization $D=(1-\chi)/2+\chi P_+(H)$, with spin chirality $\chi$ and positive spectral projection $P_+(H)$. On that contour, $(z-H)^{-1}$ has a site kernel bounded by $C\exp[-a|x-y|]$ for some fixed $a>0$ by the Wilson gap and nearest-neighbor conjugation estimate. Differentiating its Riesz integral once gives a pair of resolvents separated by the hopping derivative on the two endpoints of the marked link. The site kernel of $\partial_eD$ is bounded by
$$
 C_X\exp[-a'(|x|+|y|)] ,
$$
with $e$ anchored at the origin; the same estimate translated by $R e_\rho$ holds for $f$. For distinct links the Wilson mixed derivative vanishes. Its overlap mixed derivative is the contour integral with three resolvents and the two marked hops, summed over their two orders. The middle resolvent crosses distance at least $R-2$ and the outer resolvents are summable in both external sites. Consequently the doubly summed contact term in (2) has norm at most $C_X e^{-a'R}$, with a reduced $a'>0$ if necessary.

It remains to compute the sum of all entries of the one-link kernel, with both external sites summed. Translation covariance gives an exact identification. Sum the marked derivative over all translates of that positive link while fixing one output site and summing the input. Each pair of endpoints relative to an anchored mark then occurs exactly once. Exponential decay permits this reordering. The result is precisely the derivative at zero momentum when *every* link parallel to that axis carries $\exp(sX)$. On a color eigenvector of $\operatorname{ad}_X=[X,\cdot]$ with eigenvalue $i\lambda$ this uniform field shifts $k_\mu$ to $k_\mu+s\lambda$. The original [half-overlap symbol](gaussian_dressed_quartet_delocalization.md) at $k=0$ becomes exactly
$$
 D(s;0)=\frac{1-\cos(s\lambda)+i\gamma^\mu\sin(s\lambda)}{2}.
$$
Indeed the squared Wilson norm along a single momentum axis is one. Differentiating gives the doubly summed link vertex $\gamma^\mu\operatorname{ad}_X/2$. The analogous vertex on $f$ is $\gamma^\nu\operatorname{ad}_X/2$. This fixes the residue with the actual Wilson sign derivative.

### Free Green coefficient and its error

For $k\in[-\pi,\pi]^4$ write $s_\kappa=\sin k_\kappa$, $w=\sum_{\kappa\ {\rm axes}}(1-\cos k_\kappa)-1$ and $h=(w^2+|s|^2)^{1/2}$. With Fourier phase $\exp[ik\cdot(x-y)]$, the inverse symbol away from zero is
$$
 D_f(k)^{-1}=1-\frac{i\gamma^\kappa s_\kappa}{h+w}.
$$
Its only pole is the origin. There $h+w=|s|^2/(h-w)$, $h-w=2+O(|k|^2)$, $s_\kappa=k_\kappa+O(|k|^3)$ and $|s|^2=|k|^2+O(|k|^4)$. Subtract the constant and the singular symbol $-2i\gamma^\kappa k_\kappa/|k|^2$ times a smooth cutoff equal to one near zero and supported inside the Brillouin cube. Each derivative of order $j$ of the remainder is bounded by $C_j|k|^{1-j}$ near zero: write the difference with denominator $|s|^2|k|^2$ and numerator vanishing to order five, and differentiate the quotient. The remainder is smooth away from zero.

Partition a ball about zero into dyadic shells of radii $v$. Integration with six partial integrations along a maximal coordinate of $n$ bounds each shell Fourier coefficient by $C v^5(1+v|n|)^{-6}$. Summation gives $C(1+|n|)^{-5}$; the rest of the smooth periodic remainder has faster decay. For the singular symbol the full continuum inverse transform of $|k|^{-2}$ at $n\ne0$ is
$$
 \int_0^\infty(4\pi u)^{-2}e^{-|n|^2/(4u)}\,du
 =\frac{1}{4\pi^2|n|^2}.
$$
Removing the part of the singular symbol outside the cutoff does not affect the leading power: that part is smooth on $\mathbb R^4$ and each derivative of order five is integrable, yielding a bound $C|n|^{-5}$ away from zero by distributional integration by parts. The multiplier $-2ik_\kappa$ acts as $-2\partial_{n_\kappa}$. Hence the spin part of the true free Green kernel obeys
$$
 \left\|D_f^{-1}(n)-\frac{\gamma^\kappa n_\kappa}{\pi^2|n|^4}\right\|
 \le C |n|^{-5},\qquad n\ne0 .                                       \tag{3}
$$
It acts as the identity on color. Its value at zero is finite by local integrability of the symbol.

### The two orders

For the order $\partial_eD\,D_f^{-1}\,\partial_fD$, sum the two outer external sites. The two remaining endpoint kernels have exponential first moments, one at $0$ and one at $R e_\rho$. Their convolution against (3) equals their respective zero-momentum vertices times the leading Green coefficient at $-R e_\rho$, with error norm at most $C_X R^{-4}$. Indeed when the sum of the endpoint displacements is at most $R/2$, the gradient of $\gamma^\kappa n_\kappa/(\pi^2|n|^4)$ away from zero is bounded by $C R^{-4}$, and the remainder in (3) costs $C R^{-5}$. On the complementary endpoint set the exponential tail times the globally bounded Green kernel costs $C_X e^{-a'R/4}$. The other order has the leading Green coefficient at $+R e_\rho$. Since $\langle c,\operatorname{ad}_X^2c\rangle=-\alpha$, summing these two propagating terms *before* the Schur minus sign gives
$$
 \frac{\alpha}{4\pi^2R^3}
 \big(\gamma^\mu\gamma^\rho\gamma^\nu-
      \gamma^\nu\gamma^\rho\gamma^\mu\big)
 =-\frac{\alpha}{2\pi^2R^3}\gamma^\mu\gamma^\nu\gamma^\rho .
$$
Before taking the Cartan expectation the corresponding two-term sum is $(\gamma^\mu\gamma^\nu\gamma^\rho\otimes(\operatorname{ad}_X)^2)/(2\pi^2R^3)$ up to the same norm error. Every one-link free Wilson insertion has the color factor $\operatorname{ad}_X$ in both forward and backward hopping blocks, with the inverse-link minus sign included in the spin-site coefficient. The free resolvents are color scalar, so the mixed direct derivative and both propagating terms each have the exact common color factor $(\operatorname{ad}_X)^2$. The contact term is exponentially small. Substituting into (2) proves (1) and (4). The result establishes the invertible local free mixed vertex. Transfer to the original finite thermal quartet requires control of its external profiles and hard inverse in that background.

Signed by OpenAI Codex, independent calculation, source review.

