# Comparing the dynamical gauge integral at two physical spacings

Take a fixed periodic physical four-torus and nested cubic lattices of spacings $a$ and $a/3$. Write $\mu_a$ for the probability on fundamental $SU(2)$ links obtained from the [massless adjoint determinant](fermion_refinement.md) after the auxiliary cutoff is removed, at zero topological angles and positive finite bare coupling. At either spacing use the same bound $\|1-U(p)\|<\varepsilon/2$ on each elementary plaquette $p$, in the fundamental operator norm, with $\varepsilon$ in the reconstruction domain and $\varepsilon/2<1$. The gauge action is finite and continuous inside this domain. Write $\pi$ for multiplication of the three fine links along each oriented coarse edge, in path order.

**Proposition.** If the number of coarse sites in the first direction is even, the projected fine measure gives strictly positive probability to a violation of the coarse admissibility bound on a specified $12$ plaquette. The coarse measure assigns this event probability zero. In particular the relative entropy of $\pi_*\mu_{a/3}$ with respect to $\mu_a$ is infinite at each such finite spacing. Both assertions allow different positive finite couplings at the two spacings.

## 1. An open set of positive massless weight

Let $\theta_*=2\arcsin(\varepsilon/4)$ be the allowed upper eigenangle, and put $\theta=\theta_*/3$. On the fine lattice let the integer function $s$ of the first site coordinate take the cyclic values $0,1,2,3,2,1$ with period six. Take all links equal to one except

$$
U_2(x)=\operatorname{diag}\bigl(e^{\mathrm i\theta s(x^1)},e^{-\mathrm i\theta s(x^1)}\bigr).
$$

The nontrivial fine plaquettes have eigenangles $\pm\theta$. On the coarse plaquette based at the origin the three vertical links at $x^1=3$ give eigenangles $\pm9\theta$, and those at $x^1=0$ are the identity. Thus $\theta<\theta_*<9\theta=3\theta_*<\pi$. The fine inequalities and the coarse violation are strict. The adjoint Dirac operator at this Abelian example has a neutral zero mode.

To show that the violating event has positive **massless** probability, first replace $\theta$ by $r\theta$ with $0\le r\le1$. Multiply all links in positive directions $1,2,3$ on the left by $\exp((1-r)tT_\mu)$ respectively. Here $T_1,T_2,T_3$ are the anti-Hermitian Pauli generators of the [constant-link calculation](constant_quartic.md). At $t=0$ the entire path has a strict fine-plaquette margin. At each finite volume, compactness of the parameter interval preserves this margin for sufficiently small positive $t$. At $r=0$ the three noncommuting links lift all twelve constant gluino modes, and the other modes stay invertible for small $t$. Equivalently the determinant on the constant spinors has first nonzero coefficient $16t^{12}$. The kernel bijection of the covariant block makes this an invertible continuum Dirac background as well. Fix such a $t$.

Along this path the finite site Dirac determinant is real analytic in $r$. To see this in Craig's interpolation, the finite sums of link products and their polar factors are real analytic in the links where their Gram matrices are invertible. The weighted projector is a contour integral of a matrix resolvent with a spectral gap. In a neighborhood of a fixed $r$, the polar map from the image of its projector at that $r$ identifies the varying bundles analytically in every fixed spatial derivative norm. The spatial weights are fixed smooth functions. Parallel transport of the resulting connection along a fixed segment is analytic in $r$ by its convergent ordered integral series. Thus the operators $\not D+2B^\dagger B:H^1\to L^2$ vary analytically in these identifications. The inverse exists by the uniform curvature gap, and the Schur formula gives the asserted analyticity of the finite determinant. This argument only uses analyticity in the path parameter. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Adjoint restriction and zero modes](blocked_gluino.md)

The determinant is nonzero at $r=0$. Its zeros cannot contain the interval near $r=1$ where the specified coarse plaquette is forbidden. Choose an invertible point in that interval. The strict inequalities and invertibility persist on an open set of fine links. Haar measure is positive there, the oriented Pfaffian is positive there, and the gapped heat factor is strictly positive. This proves the proposition. One bounded continuous gauge observable distinguishing the two finite measures is $(\|1-U(p)\|-\varepsilon/2)_+$, where the subscript takes the positive part. The failure of absolute continuity follows from the event itself. This proof supplies a strict positive probability at each finite spacing. Its size along a continuum trajectory is undetermined.

## 2. Exact integrations and a local plaquette bound

Use probability Haar measure on every edge, and extend the unnormalized weight $w_a=e^{-S_g}\mathcal W(\not D)$ by zero outside the admissible set. Its integral is $Z_a$. Hold each coarse link $U$ fixed. Sample the first two fine factors on its edge with independent Haar measure. The last factor is their inverse product in reverse order followed by $U$. Sample every fine link off the coarse edges independently with Haar measure. Write $\int_{\pi^{-1}(U)}\cdot\,\mathrm dH$ for this conditional integration. The coarse paths have disjoint edge interiors. Left invariance of Haar measure in the last factor gives

$$
\frac{\mathrm d(\pi_*\mu_{a/3})}{\mathrm dH_{\rm coarse}}(U)
=\frac{1}{Z_{a/3}}\int_{\pi^{-1}(U)}w_{a/3}\,\mathrm dH,\qquad
\frac{\mathrm d\mu_a}{\mathrm dH_{\rm coarse}}(U)=\frac{w_a(U)}{Z_a}.
$$

Half the integral of the absolute difference is the exact total variation distance. This expression is valid also on the forbidden set. It avoids division by a vanishing coarse weight.

For a coarse plaquette $p$, peel the nine fine plaquettes in its $3$-by-$3$ filling, canceling each internal edge in opposite orientations. This expresses the boundary holonomy as a product of conjugated fine plaquette holonomies. Unitarity gives $\|1-gh\|\le\|1-g\|+\|1-h\|$. Cauchy–Schwarz for the nine terms and $\|1-U\|^2=2-\operatorname{tr}_{\mathbf2}U$ in $SU(2)$ give

$$
(\pi_*\mu_{a/3})\{\|1-U(p)\|\ge\varepsilon/2\}
\le\frac{36}{\varepsilon^2}
 \sum_{\substack{p'\ \mathrm{in}\ p\\\text{nine fine plaquettes}}}
 \big\langle 2-\operatorname{tr}_{\mathbf2}U(p')\big\rangle_{a/3}.
$$

An estimate on the fine plaquette energy thus controls this support discrepancy for a *specified* plaquette. The other term in a physical scale comparison is the change in density where both weights have support. Craig's Proposition 7.1 sums auxiliary refinements of a fixed original field. Appendix F.4 explicitly keeps the physical spacing and the Dirac operator unchanged. Witten §1.2 describes suppression of rough plaquettes at weak coupling as an expectation. Neither estimate bounds the two physical densities in the display above. [Craig, Proposition 7.1 and Appendix F.4](https://arxiv.org/html/2610.09093v1#A6.SS4) · [Witten, §1.2](https://arxiv.org/html/2611.05051v1#S1.SS2)

## 3. The projected density at the exact coarse vacuum

**Proposition.** The conditional fine density in §2 is bounded below by a strictly positive constant on a neighborhood of the coarse identity at every fixed volume. The massless coarse density vanishes at the identity. In particular no bounded multiplicative reweighting of the latter on any vacuum neighborhood can give the projected fine density, even after restricting to the common admissible domain.

Set all fine links on the coarse edge paths to the identity. A fine link in direction $\mu$ belongs to these paths precisely when its three transverse coordinates are multiples of three in fine lattice units. In directions $\mu=1,2,3$ put $\exp(tT_\mu)$ on every remaining fine link. All links in direction $4$ are the identity. The ordered products then give $\pi U=\mathbf1$ identically in $t$. At sufficiently small $|t|$ all fine plaquettes are admissible. In each of the three varied directions exactly $26/27$ of the fine links carry the perturbation.

To see what this does to the continuum gluino on the fine interpolation, project onto the twelve constant spinors at $t=0$ and take the Schur complement of their orthogonal complement. The complementary Dirac operator has a bounded inverse from $L^2$ to $H^1$ at this fixed volume, by its nonzero Fourier momenta and stays invertible for sufficiently small $|t|$. Both off-diagonal blocks vanish at $t=0$. The derivative of the Schur complement is therefore the compression of the first variation of the Dirac operator to constants. It is Clifford multiplication by the mean first variation of the connection acting on adjoint color.

At trivial links this mean depends only on the mean of the infinitesimal links. Indeed average the input over all fine-site translations and use translation equivariance of the reconstructed connection. Any infinitesimal change of continuum frame adds a periodic gradient with zero mean. For a constant single-direction link perturbation the mean is that perturbation itself, by the reproduced flat holonomy. Thus the derivative is exactly $(26/27)d(A)$, with $A_1=T_1,A_2=T_2,A_3=T_3,A_4=0$ and $d(A)=\gamma^\mu\operatorname{ad}(A_\mu)$ in the [constant-spin calculation](constant_quartic.md). In particular, writing $[t^{12}]$ for the degree-twelve coefficient,

$$
[t^{12}]\det(\text{constant-spin Schur complement})
=\left(\frac{26}{27}\right)^{12}\det d(A)
=16\left(\frac{26}{27}\right)^{12}.
$$

The lower coefficients vanish. The full fine Dirac operator is invertible for all sufficiently small nonzero $t$. Fix one of these configurations. In the fiber coordinates of §2 there is a product neighborhood of its independent fine links and of the coarse identity on which the fine weight has a strictly positive lower bound, by continuity and strict admissibility. Integrating just that fine neighborhood gives the claimed lower bound for the projected density.

At the exact coarse vacuum the twelve constant spinors give $w_a(\mathbf1)=0$. More quantitatively, take the three small constant coarse links $\exp(tT_\mu)$ in directions $1,2,3$ and identity in direction $4$. The site Pfaffian on the twelve constant modes has first nonzero degree six. Its squared leading coefficient comes from $\det d(A)=16$ with the fixed spin orientation. All other site modes stay invertible and the gapped heat factor tends to a positive constant. Hence $t^{-6}w_a$ tends to a finite strictly positive constant as $t\downarrow0$ on this path. By continuity there are open sets where $w_a>0$ is arbitrarily small while the projected density has the fixed positive lower bound. The failure of an upper density-ratio bound thus holds in the essential sense. The same continuity argument excludes any exact representation by a bounded prefactor times a continuous bilinear coarse gluino Pfaffian that has a zero at the identity. The strength of this induced vacuum contribution can be calculated by integrating the constrained fine fluctuations. [Weak-coupling coefficient and uniform bosonic fluctuation estimate](vacuum_gauge_integral.md)

## 4. A subsequential gauge law on the nested edges

For spacings $a_j=a_0\,3^{-j}$ with $j=0,1,\ldots$, write $\pi_{j,k}$ for the successive ordered edge products from level $k$ to level $j\le k$. Each space of link variables is compact metrizable. At every fixed $j$ the probabilities $(\pi_{j,k})_*\mu_{a_k}$ therefore have a weakly convergent subsequence. Diagonal extraction over the countable levels gives a single subsequence converging on every fixed level. Continuity and composition of the edge products make the limits consistent. Extending integration from continuous functions of finitely many edges by the uniform norm, Stone–Weierstrass and the Riesz representation theorem give a probability on the inverse limit of the links. Gauge invariance follows by extending any specified coarse site transformation to the fine sites and using the covariance of edge products. Every bounded continuous gauge function of finitely many nested links has an expectation along this subsequence.

For a smooth cylinder function the derivative of integration under a one-parameter rotation of a site is zero by this gauge invariance. The derivative passes under the integral because the cylinder space is compact. This gives the gauge Ward identity at each fixed resolution. The [auxiliary heat estimate](fermion_refinement.md) survives projection since total variation decreases under pushforward. On the same subsequence every choice of auxiliary lengths $h_k$ with $V_kh_k^2\to0$, where $V_k$ counts the gauge sites, gives the same limits of these functions. The argument specifies neither a unique limit nor the short-distance behavior of local gauge and gluino correlations. To obtain a full-sequence measure by this route one needs convergence of the projected integrals at every fixed physical resolution. For the supersymmetric theory one also needs renormalized operator insertions and the joint Ward identities for that measure. [Exact edge-product, constant-spin and group-integration checks](gauge_spacing.py)
