# A physical spectral window for the separated supercurrent

Use the [two-spinor supercurrent identity, §4](supercurrent_channels.md) on the original, exactly massless compact gauge measure. Take smooth physical test functions $f,h$ with supports at torus distance $d>0$, independent of the spacing $a=\ell/N$. In this identity one can replace the gluino inverse by a **finite, weighted spectral sum** through physical energy $B$, with an absolute error bounded by
$$
\frac{C_{f,h,\ell}}{a^5 B}\,2^{-\lfloor dB/4\rfloor},\qquad B\ge4/d .
$$
The estimate holds at any positive bare coupling. For fixed $P>0$, the choice
$$
B=\frac{4(P+5)}{d\log 2}\log N
$$
gives an error at most $C_{P,f,h,\ell}N^{-P}$ for all sufficiently large $N$. The bound and the retained expectation use the same massless probability. There is no spectral gap hypothesis on its support.

## 1. Exact identity at a positive separation

At an invertible background let $J=\mathrm i\not D$ be its physical self-adjoint adjoint Dirac operator. For spinor tests $u,v$ supported at distance at least $d$, $\langle u,e^{\mathrm i tJ}v\rangle=0$ for $|t|<d$. The characteristic speed is one: the commutator of $J$ with multiplication by a real scalar has norm at each point bounded by the length of its differential by the Euclidean Clifford relations. For a one-Lipschitz distance function $r$ from the second support, conjugating the wave group by $e^{\alpha r}$ thus gives norm at most $e^{\alpha |t|}$ by the bounded perturbation estimate. Since $r=0$ at the source and $r\ge d$ at the other test, letting $\alpha\to\infty$ proves the support statement. One may use Lipschitz multipliers directly on the first Sobolev domain, or smooth them with a vanishing error in the distance. The connection can vary arbitrarily.

Let $m=\lfloor dB/4\rfloor$. Take the sum $T$ of $m$ independent uniform real variables on $[-d/(2m),d/(2m)]$. Its even characteristic function is
$$
\varphi_m(\lambda)=\mathbb E\cos(T\lambda)
=\left[\frac{\sin(d\lambda/(2m))}{d\lambda/(2m)}\right]^m ,
\qquad \varphi_m(0)=1 .
$$
Here $\lambda$ is a signed physical eigenvalue of $J$. The auxiliary average defines a scalar multiplier; $|T|\le d/2$. The identity $(1-\cos(T\lambda))/\lambda=\int_0^T\sin(s\lambda)\,\mathrm ds$ and finite propagation give
$$
\langle u,J^{-1}v\rangle
=\langle u,\varphi_m(J)J^{-1}v\rangle .
$$
The difference multiplier is bounded at zero by continuity, and the identity holds for arbitrarily small positive background gap. At $|\lambda|>B$ its retained filter satisfies $|\varphi_m(\lambda)|\le(2m/(dB))^m\le2^{-m}$. The spectral theorem gives
$$
\left|
\langle u,J^{-1}v\rangle-
\sum_{\substack{0<|\lambda|\le B\\\text{orthonormal eigenspinors }\psi}}
 \frac{\varphi_m(\lambda)}{\lambda}
       \langle u,\psi\rangle\langle\psi,v\rangle
\right|\le \frac{2^{-m}}{B}\|u\|_2\|v\|_2 .
$$
Multiplicities are included, with the inner product linear in its second entry. The physical gluino covariance is $\not D^{-1}=\mathrm iJ^{-1}$. For every fixed physical $\lambda$ the filter approaches one as $B$ increases: $0\le 1-\varphi_m(\lambda)\le \lambda^2\,\mathbb E T^2/2=d^2\lambda^2/(24m)$. The weights near the moving cutoff are part of the formula.

## 2. Integration on the original measure

At each invertible link field, the [separated divergence pairing](supercurrent_channels.md) on the gauge-equation side is a fixed finite sum of these matrix elements, times the spin/color matrices and the coefficient $2$. Its two tests have factors $f\,\nabla^{0\mu}F_{\mu\nu}$ and $hF_{12}$, with $F$ the reconstructed unshifted physical curvature. In cell units admissibility bounds the unshifted curvature and its first derivative uniformly. The corresponding physical bounds are $C/a^2$ and $C/a^3$. Hence $\|u\|_2\|v\|_2\le C_{f,h,\ell}a^{-5}$ at the fixed physical volume. Using physical fields here amounts to applying the change of variables to the Dirac kernel and both tests before evaluating the same finite-cutoff identity. The current side with $\partial f$ and two curvatures costs at most $C_{f,h,\ell}a^{-4}$.

The massless normalized measure gives its full weight to invertible charge-zero fields, and the unnormalized two-insertion covariance has a finite smeared integral at fixed $N$ by the site Pfaffian minor formula. Thus both the full matrix element and the filtered finite sum have well-defined integrals. The error estimate is pointwise and absolute; averaging gives the assertion without division by a small eigenvalue in the discarded part.

Along the sector-estimate sequence $N\in3\mathbb N$, at $g^2=K/\log N$ the first prefactor can also be bounded in mean by $C_{K,f,h,\ell}a^{-5}g^2$. In cell units the integrated squared curvature and squared first derivative are each bounded by $C S_g$ by local reconstruction and global plaquette coercivity. In physical units the second bound acquires $a^{-2}$. Cauchy–Schwarz on the two tests gives $C_{f,h}a^{-1}S_g$ pointwise, and $\langle S_g\rangle\le C_K N^4g^2$. [Local curvature estimates](charge_one_background.md) · [Massless action moment](sector_mass_matching.md)

## 3. The massless probability at the lower end of the window

Let $s$ be the least dimensionless singular value of $\not D$ on an invertible field. The full Dirac square contains $s^2$ with complex multiplicity at least four: the two chiral squares have identical positive spectra and each has quaternionic pairing. In lattice units the absolute value of the subtracted short-time log weight is bounded by $CV$, with $V=N^4$. For $0<s\le1$ the long-time trace includes at least $4e^{-s^2t}$. With the Majorana factor $-1/4$, retain this contribution through $s^{-2}$ and use $e^{-s^2t}\ge1-s^2t$. This gives
$$
\log\mathcal W(\not D)\le CV-\int_1^{s^{-2}}(1-s^2t)\frac{\mathrm dt}{t}
\le CV+1+2\log s .
$$
For $s>1$ the original uniform upper bound suffices. Thus the product of $s^{-2}$ and the gluino weight is bounded by $e^{C'V}$ on invertible fields. Integrate the remaining pure-gauge exponential in the independent plaquette coordinates, and divide by the massless partition lower bound. At $g^2=K/\log N$,
$$
\langle s^{-2}\rangle_{g,0}
\le e^{C'V}\frac{(C g)^{9V-9}}{(c g)^{9V+3}(g/N)^{60}}
\le e^{C_K V}.
$$
The expectation is on the full-probability invertible set. [Short-time weight and multiplicities](fermion_refinement.md) · [Tree integral and massless trial](sector_normalization.md)

For a lower physical cutoff $\beta>0$ the norm of the omitted filtered inverse through $\beta$ is bounded by $a\,\mathbf1_{s\le a\beta}/s\le a^2\beta\,s^{-2}$, since $|\varphi_m|\le1$. The contribution to the separated gauge-force integral in absolute mean is therefore bounded by $C_{f,h,\ell}a^{-3}\beta e^{C_K V}$. For instance $\beta=\ell^{-1}e^{-DV}$ with $D>C_K$ makes this error exponentially small up to the displayed power of $a$. This lower-end estimate has an extensive constant in its logarithm.

The remaining finite spectral sum contains the relative eigenfunction matrix elements of the curvature and its divergence at the two disjoint supports. Its upper threshold in lattice units in the logarithmic choice above is $aB$. The [unconditional spectral counting theorem](gluino_spectral_density.md) covers a higher window. Establishing convergence of these low-energy matrix elements and the renormalized current equation under the gauge integral remains open.

For an explicit check take $J=-\mathrm i\partial_x$ on the antiperiodic circle of length $2\pi$. Two intervals of width $\pi/2$, with centers $\pi$ apart, carry constant tests of integral one. On ordered points in these intervals the inverse kernel is $\mathrm i/2$: the jump is $\mathrm i$ and the endpoint condition reverses its sign. The support distance is $\pi/2$. At $B=8m/\pi$ the retained signed half-integer modes number $10,20,40$ for $m=2,4,8$. Integrating each plane wave over the two intervals adds a squared sinc factor. Rational enclosures of these finite sums lie within $1/32$, $1/256$, and $1/8192$ of the exact inverse matrix element, respectively. [Replay](separated_gluino_spectrum.py)
