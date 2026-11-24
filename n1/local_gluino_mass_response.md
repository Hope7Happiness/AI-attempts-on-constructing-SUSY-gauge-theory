# Gluino spectral weight in a physical ball and four mass insertions

Use the periodic four-torus of side $\ell$, spacing $a=\ell/N$, and the original untwisted compact $SU(2)$ gauge integral. Its site mass of chirality $\epsilon=\pm1$ and real profile $f$ is

$$
O_{\epsilon,a}(f)=\tfrac a2(B\lambda)^T C P_\epsilon f_a(B\lambda).
$$

Here $B$ averages the reconstructed adjoint gluino $\lambda$ onto sites, $C$ is the Majorana pairing, $P_\epsilon=(1+\epsilon\gamma_5)/2$, and $f_a$ multiplies by $f$ at the site centers. Let $M\ge1$ bound the gapped inverse in cell units in §2. Fix $0<R<\ell/6$. Put congruent balls of radius $R$ at $0,\ell/3,2\ell/3$ along the first circle. Choose smooth radial translates $0\le f_i\le1$ equal to one on the respective balls and supported in disjoint balls of radii strictly less than $\ell/6$. At every positive bare coupling $g$, for $3\mid N$ sufficiently large, every distinct pair $i,j$, and each chirality,

$$
\boxed{\displaystyle
\left\langle O_{\epsilon,a}(f_i)O_{\epsilon,a}(f_j)
                    O_{-\epsilon,a}(1)^2\right\rangle_{g,0}
\ \ge\ \frac13
\left[\left(\frac{R}{1440M^2}\right)^2-\frac{a^2}{4}\right]_+^2 .}
$$

The bracket on the right takes the positive part. The left side is the full massless eight-gluino expectation with the original subtraction of the site contact $1/2$. Two insertions have prescribed separated supports and the other two are integrated over the torus. Craig's local reconstruction and Witten's saturation of a Majorana kernel enter at different steps. The index comparison below uses the eigenvalue method of Vafa and Witten with an auxiliary mass in the comparison operator. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Vafa–Witten](https://doi.org/10.1007/BF01212397) · [Original finite cell-source formula](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino)

## 1. A compact chiral trial spinor for every physical ball

Write $J=\mathrm i\not D_{\rm phys}$ for the self-adjoint periodic Dirac operator of the original gauge field. In any embedded ball of radius $R$, put the rank-two Hermitian projection $p=(1-\gamma(n))/2$ of the [spatial index calculation](position_space_index.md#1-the-chiral-index-in-a-prescribed-ball) inside the concentric ball of radius $R/4$. Here $\gamma(n)$ uses the five auxiliary Clifford matrices and the degree-one map $n$ to $S^4$. Take its radial polar angle to increase from zero to $\pi$ with derivative bounded by $8\pi/R$. For example, normalize the integral of a smooth function equal to one on $[0,R/8]$, taking values in $[0,1]$ and zero on $[R/4,\infty)$, to total angle $\pi$. The angle is linear near the origin. Its radial derivative and the tangential factor $|\sin F(r)|/r$ are both at most $8\pi/R$. Hence $\|\mathrm dp\|_\infty\le4\pi/R$, in the operator norm over physical unit directions. Write $p_0$ for the constant exterior value.

On $\operatorname{im}p$ use the projected auxiliary connection $p\,\mathrm d$ and on $\operatorname{im}p_0$ use the flat connection. Denote the two coupled operators by $J_p,J_0$. The comparison $T:\operatorname{im}p\to\operatorname{im}p_0$ sends $u$ to $p_0u$. For $\mu=64\pi/R$ take the self-adjoint elliptic operator and its grading

$$
\begin{pmatrix} J_p&\mu T^\dagger\\ \mu T&-J_0\end{pmatrix},
\qquad
\begin{pmatrix}\gamma_5&0\\0&-\gamma_5\end{pmatrix}.
$$

They anticommute. At $\mu=0$ the negative-domain index of the first operator is $(8q+3)-8q=3$, where $4q$ is the original adjoint Dirac index. The two auxiliary fibers have equal rank. Their degree-four Chern characters differ by one on the torus, multiplied by the color rank three. Varying $\mu$ gives a continuous bounded perturbation of an elliptic Fredholm map on the same first Sobolev domain. Its index stays three. Choose a unit negative-graded kernel element $(u,v)$.

For a section of $\operatorname{im}p$ the covariant derivative of $T$ in the ambient auxiliary frame is $p_0(1-p)(\mathrm dp)$. In the square of the displayed operator the lower off-diagonal block is $-\mu(J_0 T-TJ_p)$ and the upper block is its adjoint. Their joint operator norm is at most $4\mu\|\mathrm dp\|_\infty$ by Clifford contraction over the four orthonormal torus directions. The gauge connection commutes with every auxiliary coefficient. The diagonal terms of the square give

$$
\|J_pu\|^2+\|J_0v\|^2+
  \mu^2(\|Tu\|^2+\|T^\dagger v\|^2)
\le4\mu\|\mathrm dp\|_\infty .
$$

Outside the inner ball $T$ is the identity, so at most $4\|\mathrm dp\|_\infty/\mu\le1/4$ of the squared norm lies there. Embed both entries in their trivial ambient auxiliary spaces. Applying the original $J$ componentwise to $u$ adds its normal connection term, of norm at most $4\|\mathrm dp\|_\infty\|u\|$, to $J_pu$. For $v$ the derivative is already $J_0v$. Multiply both by a real cutoff equal to one up to $R/4$ and zero from $R/2$, with Lipschitz constant $4/R$. The product rule gives

$$
\|(\chi u,\chi v)\|\ge\sqrt3/2,\qquad
\|(J(\chi u),J(\chi v))\|\le (48\pi+4)/R .
$$

At least one nonzero auxiliary component has the ratio of the second norm to the first at most $180/R$, since $4(48\pi+4)^2<3\cdot180^2$. After normalization it is a unit spinor $\psi$ in the original bundle, of definite chirality and supported in the closed half-radius ball. Its charge conjugate is orthogonal to it and has the same chirality. The antiunitary charge map squares to $-1$ and anticommutes with $J$, so the two Dirac images are also orthogonal and of equal norm. The estimate holds on their whole complex span. The original gauge field, including its charge and curvature, was arbitrary.

## 2. Transfer to the original site operator

Let $L=\not D_f+2B^\dagger B$ in fine cell units, where $\not D_f$ is the unitarily rescaled $a\not D_{\rm phys}$. The original site matrix is $D=2-4BL^{-1}B^\dagger$. Use $\|L^{-1}\|\le M$, $\|B\|\le1$ and the sampling radius $13/4$ cells. In disjoint balls of common radius $r$ the continuum columns constructed in §1 have disjoint supports across balls, as do their Dirac images. For their joint span the exact identities give

$$
\begin{aligned}
\|\not D_f u\|&\le (180a/r)\|u\|,\\
\|Bu\|&\ge \tfrac12(M^{-1}-180a/r)\|u\|,\\
DBu&=2BL^{-1}\not D_f u .
\end{aligned}
$$

The middle inequality follows by applying $L^{-1}$ to $\not D_f u+2B^\dagger Bu$. If $a\le r/(360M)$, each sampled pair stays in its ball and the image of the span has the same dimension. On every vector $w$ of that image,

$$
 \|Dw\|\le(1440M^2a/r)\|w\| .
$$

The sampler preserves chirality and the charge pairing. For the positive matrix $|D|=(D^\dagger D)^{1/2}$ the squared weight of a unit vector from this span on $|D|>2880M^2 a/r$ is at most $1/4$. In particular the complex trace of the spectral projector below or at that threshold, measured on sites in a prescribed ball of radius $r$, is at least $3/2$. This is a fieldwise lower bound in a fixed physical energy window. [Gapped sampling](flat_background_block.md#3-a-gap-for-weak-curvature) · [Weyl kernel and the physical site inverse](physical_dirac_resolvent.md#3-a-deterministic-bound-on-the-lowest-periodic-quartet)

## 3. The neutral four-mass coefficient at zero mass

On the invertible support of the source-free measure let $G=D^{-1}-1/2$. It is skew-adjoint, exchanges chiralities, and $G^\dagger G=|D|^{-2}-1/4$. Let $K=a^2P_\epsilon G^\dagger G P_\epsilon$ on chirality $\epsilon$. For physical mass sources $t_i f_i+t_j f_j$ of this chirality and constant source $v$ of the opposite chirality, the conditioned Pfaffian ratio is

$$
\det\nolimits_{\mathbb C}^{1/2}
\left[1+vK^{1/2}(t_i f_{i,a}+t_j f_{j,a})K^{1/2}\right].
$$

Indeed the original source covariance is $B\not D_f^{-1}B^\dagger=G$. Its two off-diagonal chiral blocks are opposite adjoints. Taking the Schur complement of the unit block for one chirality gives the displayed positive sign. Choose the square root equal to one at zero sources. Each eigenvalue of a self-adjoint quaternionic matrix is counted twice in the complex determinant.

For positive quaternionic matrices $A=K^{1/2}f_{i,a}K^{1/2}$ and $H=K^{1/2}f_{j,a}K^{1/2}$ the coefficient of $t_i t_jv^2$ is

$$
\tfrac14\operatorname{Tr}_{\mathbb C}A\,\operatorname{Tr}_{\mathbb C}H
-\tfrac12\operatorname{Tr}_{\mathbb C}(AH).
$$

This follows by expanding one half the trace logarithm and then exponentiating. It is bilinear and positive on the two positive cones because $H\le(\operatorname{Tr}_{\mathbb C}H/2)\mathbf1$. Hence each profile can be decreased in positive-operator order to give a lower bound. At fixed links take one quaternionic line in each of the three balls from §2. Two have the same chirality. Retain their two line projections in their respective profiles. The coefficient becomes the determinant of the compression of $K$ to these two quaternionic lines, counted once per quaternionic eigenvalue. In an orthonormal two-line basis with diagonal entries $\alpha,\delta$ and off-diagonal quaternion $\beta$, the trace formula gives $\alpha\delta-|\beta|^2$.

For every unit vector $w$ in the two-line span the Cauchy–Schwarz inequality gives $\||D|^{-1}w\|\,\||D|w\|\ge1$. Thus the compressed $K$ has both eigenvalues at least

$$
 \left[\left(\frac{R}{1440M^2}\right)^2-\frac{a^2}{4}\right]_+ .
$$

At every invertible field at least one of the six mixed coefficients reaches the square of this number. All six are nonnegative.

**Kernel strata.** The insertion has four gluinos of each chirality. On the continuum kernel complement $\not D_f^{-1}$ exchanges chiralities, and $B$ preserves them even with site-dependent profiles. Every zero mode must be saturated and all remaining contractions pair opposite chiralities. Thus the two kernel dimensions coincide, so $4q=0$. They are even by the charge pairing. To check positivity there, choose a quaternionic unitary $V$ between the two chiral kernel spaces. Replace $D$ on their direct sum by the inverse of $1/2+\left(\begin{smallmatrix}0&bV\\-bV^\dagger&0\end{smallmatrix}\right)$ for real $b>0$, keeping the complement fixed. Call the resulting site matrix $D_b$. It obeys the Majorana transpose, charge pairing and Ginsparg–Wilson chirality. On the full site space put $G_b=D_b^{-1}-1/2$. Along $(1/2+sG_b)^{-1}$, $0\le s\le1$, the skew-adjoint chiral $G_b$ has opposite imaginary eigenvalue pairs, so the determinant is positive. The Pfaffian ratio is its continuously chosen normalized square root and starts at one. As $b\to\infty$ the replacement returns to the zero block. After multiplication by the source-free site Pfaffian, the mixed coefficient is polynomial in entries of the finite site matrix, including the fixed source contact. Its limit is the original saturated coefficient. The gapped factor is positive. [Witten's kernel prescription](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Polynomial source identity](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino)

Integrate the sum of the six coefficients. The invertible fields already carry the full source-free partition. Translation through $\ell/3$ cycles the unordered pairs and the transposition of axes two and three fixes the three profiles while exchanging chiralities. These are symmetries of the original based plaquettes and of the positively oriented Majorana integral. Thus each integrated coefficient is at least one sixth of the fieldwise bound for their sum. Differentiating twice with respect to $v$ multiplies by two, giving $1/3$ in the opening inequality. [Original chirality exchange](position_space_index.md#8-coordinate-permutations-and-the-ordered-two-point-function)

## 4. A logarithmic local response throughout refinement

Keep $0\le f\le1$ equal to one on one ball $B_R$. At uniform positive physical measurement mass $m$, the same-chirality block of the sampled covariance in physical units is $mK_mP_\epsilon$, where

$$
 K_m=\left[m^2+\frac{(|D|/a)^2}{1-|D|^2/4}\right]^{-1}.
$$

At site singular value two its multiplier is zero. At zero it is $m^{-2}$. At invertible massless backgrounds this follows from $aG(1+amG)^{-1}$ and $-G^2=|D|^{-2}-1/4$. At every field the massive covariance also equals

$$
 a(1-D/2)\,[D+am(1-D/2)]^{-1}
 =aB(\not D_f+am B^\dagger B)^{-1}B^\dagger .
$$

The identity follows from the finite-rank resolvent formula relative to $L$ and includes the kernel endpoints. Vary the original reconstructed Dirac operator by $at B^\dagger P_\epsilon f_a B$, with $t$ the physical chiral source. The negative second $t$-derivative of the logarithm of its Majorana weight at zero is exactly

$$
 \frac{m^2}{2}\operatorname{Tr}_{\mathbb C}
 \left[\left(\sqrt{f_a}\,K_m P_\epsilon\sqrt{f_a}\right)^2\right].
$$

Indeed the relative response is one half the trace logarithm of one plus the localized source times the massive covariance. The two localizations occur before the trace of the square.

For physical $E$ in $E_0\le E\le 1/a$, take $E_0=\max(m,11520M^2/R)$ and $r=2880M^2/E$. A cube of side $R$ inside $B_R$ contains $\lfloor R/(2r)\rfloor^4$ disjoint open balls of radius $r$. On their joint sampled span §2 gives weight at least $3/4$ on $|D|\le aE\le1$ for every unit vector. The positive compression $\sqrt{f_a}K_m\sqrt{f_a}$ therefore has, by min–max, at least $2(RE/(11520M^2))^4$ eigenvalues of size at least $(3/4)/(m^2+4E^2/3)$. Here $f_a=1$ on the span and $\lfloor R/(2r)\rfloor\ge R/(4r)$. The count includes both chiralities. Integrating the eigenvalue count against the differential of the squared threshold gives

$$
\begin{aligned}
 \operatorname{Tr}_{\mathbb C}\!\left[(\sqrt{f_a}K_m\sqrt{f_a})^2\right]
 &\ge 6\left(\frac{R}{11520M^2}\right)^4
       \int_{E_0}^{1/a}\frac{E^5\,\mathrm dE}{(m^2+4E^2/3)^3}\\
 &\ge \frac{162}{343}\left(\frac{R}{11520M^2}\right)^4
                    \log\frac1{aE_0}.
\end{aligned}
$$

This bounds the sum of the two conditional chiral responses after multiplication by $m^2/2$, also after expectation under the original zero-sea-mass gauge law. For a dynamical positive sea mass the negative second derivative of the log partition function equals the mean conditional negative second derivative **minus** the gauge variance of the first derivative. The bound above is on the conditional term. [Original physical mass convention](chiral_pair.md#7-two-original-site-masses-at-fixed-physical-separation) · [Exact quaternionic checks](position_space_index.py)

## 5. Comparing dynamical masses with a massless endpoint

Let $Z_N(m)$ and $\mu_{N,m}$ be the unnormalized partition and normalized gauge probability with physical scalar site mass $m$, the original gauge action and zero theta angles. For $t=am$ the weight relative to the gapped factor $\mathcal W(L)$ is the complex determinant to the power $1/4$ of

$$
 \frac{|D|^2+t^2(1-|D|^2/4)}4 .
$$

Indeed the finite-rank perturbation of $L$ gives the site matrix $[t+(1-t/2)D]/2$. Its square in the Hermitian norm is the displayed operator by $D+D^\dagger=|D|^2$. At $t=2$ the original weight equals the positive gapped weight in every sector. Along strictly positive $t$ the determinant has no zero. This fixes the positive branch on all sectors, and continuation gives its value at $t=0$. [Scalar site source and quartets](chiral_pair.md#7-two-original-site-masses-at-fixed-physical-separation)

For $0<h\le m^2$ take $m_\pm=\sqrt{m^2\pm h}$. The geometric mean of the two field weights divided by the midpoint weight equals $\det_{\mathbb C}(1-h^2K_m^2)^{1/8}$. Each scalar determinant factor is affine in $m^2$. At $h=m^2$ a kernel makes this geometric mean zero. Denote by $\mathrm dH$ the product Haar probability on links. Integrating the pointwise inequality $\det_{\mathbb C}(1-h^2K_m^2)^{1/8}\le\exp[-h^2\operatorname{Tr}K_m^2/8]$ against $\mu_{N,m}$ gives

$$
\boxed{\displaystyle
\frac{\sqrt{Z_N(m_+)Z_N(m_-)}}{Z_N(m)}
\int\sqrt{\frac{\mathrm d\mu_{N,m_+}}{\mathrm dH}
          \frac{\mathrm d\mu_{N,m_-}}{\mathrm dH}}\,\mathrm dH
\ \le\ (aE_0)^{(81/1372)h^2(R/(11520M^2))^4}.}
$$

Here $aE_0\le1$ and §4 is applied with $f=1$. The integral of the geometric mean of the probability densities is their Hellinger affinity. The formula also holds when every integral is restricted to charge zero. With $m=1/[\ell(\log N)^{1/8}]$ and $h=m^2$ the endpoints are the original massless law and a positive mass tending to zero. The upper bound tends to zero because $m^4\log(1/(aE_0))$ diverges. Multiplying each partition by $\exp(c_0(a)+c_1(a)m^2)$ cancels from the ratio. Multiplication by $\exp(c_2(a)m^4)$ changes that ratio by $\exp(c_2(a)h^2)$ while preserving the normalized laws. A separate lower bound for the partition ratio would be necessary to infer vanishing affinity.

## 6. The vacuum subtraction on bounded physical connections

At the flat field use the original smooth site weight $\rho_0$ of unit integral, with Fourier transform $\widehat\rho_0$. In the centered Brillouin zone the Bloch covariance is $-\mathrm i\gamma\cdot w(k)$ at nonzero momentum $k$, with

$$
 w(k)=\sum_{\substack{l\in\mathbb Z^4\\\mathrm{reciprocal\ images}}}
 |\widehat\rho_0(k+2\pi l)|^2\,\frac{k+2\pi l}{|k+2\pi l|^2}.
$$

The physical image has real even weight of value one at zero. Every other weight vanishes there and has rapid decay on its translated cell. Hence $|w(k)-k/|k|^2|\le C|k|$ near zero. The remainder of the zone is bounded, and $s_0(k)=(1/4+|w(k)|^2)^{-1/2}$ is the free site singular value, extended by zero at $k=0$. In particular $s_0(k)\ge c|k|$ throughout the centered zone. [Free physical image](quartic_compatibility.md#5-the-fourth-order-identity-on-every-real-momentum)

At $k=2\pi n/N$ the vacuum multiplier of $K_m$ differs from $(m^2+|2\pi n/\ell|^2)^{-1}$ by at most $Ca^2$. Apply the function $x/(1+m^2x)$, of Lipschitz constant one on $x\ge0$, to $a^2|w(k)|^2$ and $a^2/|k|^2$. At $k=0$ both massive multipliers equal $m^{-2}$. At fixed $m>0$ the total error for the trace of the square is bounded by $C_{m,\ell}(a^2N^2+N^4a^4)$. Indeed the sum of $(m^2+|2\pi n/\ell|^2)^{-1}$ over the centered integer cube is at most $C_{m,\ell}N^2$. The sum of $|n|^{-4}$ over that cube away from zero differs from $2\pi^2\log N$ by a bounded amount. The gradient on unit cubes off the pole costs at most $C|n|^{-5}$, and the enclosing and enclosed four-balls have radii in a fixed ratio. Restoring the twelve complex spin-color states gives

$$
\left|\operatorname{Tr}K_m^2-\frac{3\ell^4}{2\pi^2}\log N\right|
  +\operatorname{Tr}K_m^4\ \le C_{m,\ell}\qquad (U=1).
$$

Suppose Craig's reconstructed connection admits a global orthonormal color frame with physical connection matrix of operator norm at most $H$ on every unit direction. Use the induced site frames at their centers. Relative to the vacuum, the cell Dirac operator changes in norm by at most $4aH$, and $B$ by at most $13aH/4$ by integrating parallel transport along its sampling segments. Thus $L$ changes by at most $17aH$. In the two gapped inverses both norms are at most $M$. Expanding $D=2-4BL^{-1}B^\dagger$ gives a difference at most $(26M+68M^2)aH$. By singular-value min–max this bounds the difference of each pair of ordered site singular values.

For physical energy $x=s/a$ the derivative of the squared $K_m$ multiplier is

$$
 -\frac{4x(1-a^2x^2/4)}
         {[m^2+(1-a^2m^2/4)x^2]^3},\qquad 0\le ax\le2 .
$$

For $am\le1$ it is bounded in absolute value by $C_{m,\ell}(1+\ell x)^{-5}$. The derivative for the fourth power obeys the same bound with exponent nine. Let $d=(26M+68M^2)H$. The vacuum count through energy $y$ is at most $C_\ell(1+\ell y)^4$ by $s_0(k)\ge c|k|$. The vacuum energies up to $2d+1/\ell$ contribute at most $C_{m,\ell,M}(1+\ell H)^4$ to the two trace differences. Above that threshold each ordered eigenvalue changes by at most $d$, so the derivative bound costs at most $C_{m,\ell}d(1+\ell x)^{-5}$ per vacuum energy $x$. Summing on dyadic shells gives a bounded total there. Consequently the vacuum display holds on this whole class with right-hand side $C_{m,\ell,M}(1+\ell H)^4$.

For fixed $0<h<m^2$, the difference between $-\tfrac18\operatorname{Tr}\log(1-h^2K_m^2)$ and $h^2\operatorname{Tr}K_m^2/8$ is bounded by $C_{m,h}\operatorname{Tr}K_m^4$. The log of the inverse geometric mean in §5 thus has coefficient $3\ell^4h^2/(16\pi^2)$ in front of $\log N$ whenever $(1+\ell H)^4/\log N\to0$. At $h=m^2$ the exact flat field has a massless kernel. Under the original logarithmic massless gauge law the class of fields with such a global frame has probability at most

$$
 \exp\left(C_K N^4-
    \frac{c_K N^4\log N}{(1+4\ell^2H^2)^2}\right)
 \qquad\big(4\ell^2H^2\le\sqrt{\log N}\big).
$$

Indeed a constant unit adjoint scalar in that frame tests the physical covariant Laplacian with Rayleigh quotient at most $4H^2$. The bound is the original moving-loop estimate. A full-measure comparison for a range of spectral values follows in §7. [Scalar Laplacian under the original measure](local_color_direction.md#4-the-scalar-laplacian-of-the-physical-gluino-connection)

## 7. Subtracting the high part in the original massless gauge law

Take $g^2=K/\log N$ for fixed $K>0$. Here $H=\gamma_5D$ denotes the Hermitian site matrix. Choose the even smooth filter $0\le\chi\le1$ which vanishes on $[-1,1]$ and equals one outside $[-2,2]$. In the chiral response of §4 keep $\chi(H/b)K_m$ on each of the two propagators, with $b=g^{1/15}$. For $m=0$ extend the filtered multiplier by zero on the kernel. For either chirality and any fixed smooth $0\le f\le1$, the following difference has absolute mean at most $C_{K,\ell,f,m_*}g^{2/15}\sqrt{1+|\log g|}$ under the original exactly massless gauge probability, uniformly for $0\le m\le m_*$:

$$
\begin{aligned}
&\operatorname{Tr}_{\mathbb C}
 \left[\left(\sqrt{f_a}\,\chi(H/b)K_m P_\epsilon\sqrt{f_a}\right)^2\right]\\
&\quad-
\int_{T^4}f(x)^2\,\mathrm d^4x
\left\{\frac{3}{4\pi^2}\log(1/b)
+\frac{6}{(2\pi)^4}\int_{[-\pi,\pi]^4}
 \left[|w(k)|^4-\frac{\mathbf1_{|k|<1}}{|k|^4}\right]\mathrm d^4k
+\frac{3}{4\pi^2}\int_1^2\frac{\chi(t)^2-1}{t}\,\mathrm dt\right\}.
\end{aligned}
$$

The integral in braces uses the actual site sampler of §6. The finite term depends on that sampler and on the filter. The divergent term per chirality is $\log(\log N/K)/(40\pi^2)$ times the integral of $f^2$.

**Gauge comparison.** In independent tree frames on boxes the [site comparison](site_mass_contact.md#2-a-comparison-of-the-high-matrix-with-the-free-covariance) gives $\mathbb E\|H-H_0\|_{\rm HS}^2/N^4\le C_K g^{2/3}$, with $H_0$ the vacuum matrix. These site color rotations commute with $P_\epsilon$ and $f_a$. At spectral value $s$ of $H$ the scalar function for $\chi(H/b)K_m/a^2$ is

$$
 \chi(s/b)\frac{1-s^2/4}{(am)^2+[1-(am)^2/4]s^2},\qquad |s|\le2 .
$$

For $am_*\le1$ it has Lipschitz constant at most $Cb^{-3}$. In eigenbases of $H$ and $H_0$, the entries of the difference of two scalar functions are those of $H-H_0$ times the divided differences of the function. Their squared Hilbert–Schmidt norm is thus bounded by the squared Lipschitz constant times $\|H-H_0\|_{\rm HS}^2$. Restoring $a^2$, the root mean squared Hilbert–Schmidt error in the filtered physical matrix is at most $C_{K,\ell}g^{1/3}b^{-3}$. The two chiral projections and profile factors are contractions. The corresponding vacuum matrix has squared Hilbert–Schmidt norm at most $C_\ell(1+\log(1/b))$ by the momentum count in §6, summing over shells from $b$ to the edge of the zone. For any two such matrices $X,Y$, $|\|X\|_{\rm HS}^2-\|Y\|_{\rm HS}^2|\le\|X-Y\|_{\rm HS}^2+2\|Y\|_{\rm HS}\|X-Y\|_{\rm HS}$. These inequalities control the absolute mean difference of the two traces.

**Two position multipliers.** For the vacuum let $Y=\chi(H_0/b)K_m P_\epsilon$, with $K_m$ here evaluated at that field. Cyclicity gives

$$
 \operatorname{Tr}[(\sqrt{f_a}\,Y\sqrt{f_a})^2]
 =\operatorname{Tr}(f_a^2 Y^2)-\tfrac12\|[f_a,Y]\|_{\rm HS}^2 .
$$

In the Fourier basis the commutator multiplies each Fourier coefficient of $f_a$ by the difference of the vacuum symbols at momenta separated by that coefficient's momentum. The symbol of $Y$ has Lipschitz constant $Ca^2 b^{-3}$ on the Brillouin torus, by §6 and smoothness off zero. With the normalized discrete Fourier coefficients $\widehat f_a(k)$, Parseval applied to one-step differences gives

$$
 \sum_{\substack{k\\\mathrm{lattice\ momenta}}}|k|^2|\widehat f_a(k)|^2
 \le C_f a^2
$$

in the centered zone. Here $|k|^2$ is bounded by a constant times the sum of squared one-step difference symbols. Thus $\|[f_a,Y]\|_{\rm HS}^2\le C_{f,\ell}a^2b^{-6}$. The vacuum diagonal is constant, giving $\operatorname{Tr}(f_a^2Y^2)=(N^{-4}\sum_{\substack{i\\\mathrm{lattice\ sites}}}f(ai)^2)\operatorname{Tr}Y^2$.

**Finite term.** The sum for $\operatorname{Tr}Y^2$ is $6\ell^4$ times the grid mean of

$$
 \frac{\chi(s_0(k)/b)^2 |w(k)|^4}
      {[1+(am)^2|w(k)|^2]^2}.
$$

It vanishes near $k=0$. The Riemann-sum error against the normalized zone integral is at most $C/(Nb^5)$ by its first derivative. Dropping the mass in that integral costs at most $C(am_*)^2 b^{-6}$. The difference $|w(k)|^4-|k|^{-4}$ is bounded by $C|k|^{-2}$ near zero. Removing the filter on this difference costs at most $Cb^2$. In the singular radial part one can replace $s_0(k)$ by $|k|$: they differ by at most $C|k|^3$, so the filter change is at most $Cb^2$ on an annulus of radii between $cb$ and $Cb$ and zero elsewhere in the unit ball for small $b$. The radial integration gives exactly

$$
 \int_0^1\chi(r/b)^2\frac{\mathrm dr}{r}
 =\log(1/b)+\int_1^2\frac{\chi(t)^2-1}{t}\,\mathrm dt
 \qquad (2b<1).
$$

The unit three-sphere area is $2\pi^2$, and a chiral site fiber has six complex spin-color components. The Riemann error in the mean of $f^2$ times the log is at most $C_{f,\ell}N^{-1}(1+|\log b|)$. With $b=g^{1/15}$ the gauge-comparison error and the continuum remainder $Cb^2$ give the stated rate.

## 8. The cross terms of the unfiltered physical response

From the full trace of the squared local compression in §4 subtract the corresponding trace with $(1-\chi(H/b))K_m$ on both legs, **at the same field**. For $g^{1/2}/\ell\le m\le m_*$ the resulting difference obeys the estimate in §7 with the same error and with $\chi(t)^2$ replaced by $2\chi(t)-\chi(t)^2$ in the one-dimensional finite term. For constant $f$ the claim includes $m=0$ on the original source-free law. The subtraction in this statement precedes the gauge integration.

**Proof.** In the complementary propagator retain first the part containing the extra factor $\chi(4H/b)$. This part has singular orders in $[b/4,2b]$, has the same Lipschitz estimate as the high propagator, and has bounded free Hilbert–Schmidt norm since the ratio of the two cutoff energies is eight. Pairing it with the high propagator has the same absolute mean error as in §7 by the Hilbert–Schmidt Cauchy–Schwarz inequality. In the vacuum the cross trace after two local compressions differs from the one-position trace with $f_a^2$ by at most half the product of the two commutator Hilbert–Schmidt norms. This follows by polarizing the commutator identity of §7 for Hermitian matrices. Both commutators cost at most $C_{f,\ell}a b^{-3}$. At equal momentum the sum of the high square and the two cross terms has filter

$$
 \chi(t)^2+2\chi(t)(1-\chi(t))\chi(4t)=2\chi(t)-\chi(t)^2 .
$$

For the remaining cross terms let $P_{\rm high}$ select $|H|\ge b$ and $P_{\rm low}$ select $|H|\le b/2$. The two propagators in each term are confined to these subspaces. Uniform exponential locality of $H$ in cell units gives $\|[H,f_a]\|\le C_f a$ by summing the kernel after the scalar Lipschitz estimate for $f$. Split the high projector by the sign of $H$. For the positive high interval, let $H_1$ be its restriction of $H$ and let $H_2$ be the restriction to the low interval. With $P_1,P_2$ the two projectors,

$$
 P_1 f_a P_2=\int_0^\infty
 e^{-tH_1}P_1[H,f_a]P_2e^{tH_2}\,\mathrm dt .
$$

The integrand is bounded by $e^{-bt/2}\|[H,f_a]\|$. Use $-H$ for the negative high interval. It follows that $\|P_{\rm high} f_a P_{\rm low}\|\le4 C_f a/b$. The high propagator has norm at most $a^2/b^2$. Each remaining cross trace is nonnegative and is bounded by $C_f a^4 b^{-4}\operatorname{Tr}K_m$, using the positive low propagator and inserting the two projectors on either side of $f_a$.

For positive $m$ the [original site count](site_mass_contact.md#1-the-site-count-and-the-inverse-square-sum) through $s\le1/2$ is at most $C(1+S_g+N^4s^4)$, where $S_g$ is the matched gauge action before division by $g^2$. The multiplier of $K_m$ is at most $C a^2/[(am)^2+s^2]$. The count integrated against its decreasing majorant costs at most $C[(1+S_g)/m^2+N^4a^2]$: for the $s^4$ term the derivative integral uses $s^5/[(am)^2+s^2]^2\le s$. Above $1/2$ every multiplier costs at most $4a^2$. Since $\mathbb E S_g\le C_K N^4 g^2$, the cross error is at most

$$
 C_{K,f,\ell}\, b^{-4}\left(a^2+\frac{g^2+N^{-4}}{m^2}\right).
$$

This is bounded by the error of §7 throughout the stated range. At $m=0$ and constant $f$, the disjoint spectral projectors give zero exactly in these cross terms. For general $f$ at zero mass the same fieldwise bound integrates to at most $4 C_f a^4 b^{-4}\mathcal C_a(0)$ per remaining cross trace. Indeed $\mathcal C_a(0)$ is the full uniform opposite-chirality mass susceptibility, containing $\mathbb E\operatorname{Tr}K_0/4$ and the nonnegative saturated term. Its required growth bound and the square of the complementary physical propagator enter the unfiltered massless limit. [Susceptibility in the original measure](position_space_index.md#9-the-susceptibility-inside-one-neighboring-cube)

## 9. Subtraction at exactly zero mass using the source spectrum

There is a subtraction for nonconstant profiles at zero sea and measurement mass which requires no susceptibility estimate. Use the positive matrix occurring in the actual neutral source determinant of §3. At an invertible field and on the chosen chirality put

$$
 X_f=a^2\sqrt{f_a}\,(|D|^{-2}-1/4)\sqrt{f_a}.
$$

For physical sources $t f$ and $v$ on opposite chiralities the Pfaffian ratio is $\det_{\mathbb C}^{1/2}(1+tvX_f)$. The negative second derivative of its logarithm in the product $tv$, at zero, is $\operatorname{Tr}X_f^2/2$. The formulas below apply to this fixed-field trace on the full-probability invertible set. A gauge cumulant also differentiates the gauge average.

First take smooth $f$ with fixed bounds $0<c\le f\le C$. On the refinement $3\mid N$, $g^2=K/\log N$, let $T_f=2(1+4X_f/a^2)^{-1/2}$ and take $b=g^{1/21}$. The part of $\operatorname{Tr}X_f^2$ left on $T_f\le2b$ with multiplier $1-\chi(T_f/b)$ is denoted here by $\operatorname{Tr}[X_f^2(1-\chi(T_f/b))]$. The difference between the full trace and this low contribution, taken before gauge integration, satisfies

$$
\begin{aligned}
\mathbb E_{g,0}\Bigg|\,\operatorname{Tr}[X_f^2\chi(T_f/b)]-
\int_{T^4} f(x)^2\Bigg\{&
  \frac3{4\pi^2}\left[\log(1/b)-\tfrac12\log f(x)
                        +\int_1^2\frac{\chi(t)-1}{t}\,\mathrm dt\right]\\
 &+\frac6{(2\pi)^4}\int_{[-\pi,\pi]^4}
 \left[|w(k)|^4-\frac{\mathbf1_{|k|<1}}{|k|^4}\right]\mathrm d^4k
 \Bigg\}\,\mathrm d^4x\,\Bigg|\le C_{K,\ell,f}\,g^{2/21}.
\end{aligned}
$$

The expected dimension supporting the low contribution is at most $C_{K,f}(1+N^4b^4+N^4g^2)$. No uniform inverse moment is needed to subtract the displayed part.

**A bounded matrix for the source spectrum.** Set $S=|D|^2$. On the chosen chirality,

$$
\begin{aligned}
 1+4X_f/a^2&=\sqrt{f_a}\,(4S^{-1}+f_a^{-1}-1)\sqrt{f_a},\\
 T_f&=|Y_f|,\qquad
 Y_f=2\,[4+|D|(f_a^{-1}-1)|D|]^{-1/2}|D| f_a^{-1/2}.
\end{aligned}
$$

Square the second equality by multiplying $Y_f^\dagger Y_f$ and use the first line. The operator in square brackets in $Y_f$ is at least $4/\max(1,C)$ and has an upper bound depending only on $c$, since $\|D\|\le2$. This expression defines $|Y_f|$ even at the vacuum and on kernel strata. Both outer factors in $Y_f$ are boundedly invertible, so each singular value of $Y_f$ is at least a fixed positive multiple of the corresponding singular value of $D$ on this chirality. The site count in §8 proves the low-rank assertion.

For two site Hermitian matrices $H=\gamma_5D$ and $\widetilde H$, and two multipliers in $[c,C]$, the Hilbert–Schmidt distance of their $T_f$ matrices is bounded by $C_{c,C}$ times the sum of the Hilbert–Schmidt distances of the corresponding inputs. To see this, use $|D|=|H|$, the divided-difference inequality of §7 for the absolute value, and the Lipschitz functions $s^{-1},s^{-1/2}$ on the positive intervals above. Expand each product difference leaving only one difference per term. For the absolute value of the possibly nonnormal $Y_f$ use the Hermitian matrix with off-diagonal entries $Y_f,Y_f^\dagger$. Its absolute value has diagonal blocks $|Y_f^\dagger|,|Y_f|$, giving a bound $\sqrt2\|Y_f-\widetilde Y_f\|_{\rm HS}$.

The scalar multiplier for the trace divided by $a^4$ is $\chi(s/b)(s^{-2}-1/4)^2$ at $s=T_f$, continued by zero at the origin. Its Lipschitz constant on $[0,2]$ is at most $Cb^{-5}$. Since $|\operatorname{Tr}A|\le\sqrt{6N^4}\|A\|_{\rm HS}$ on one chirality, the box-frame comparison of §7 bounds the absolute mean change from the vacuum with the **same position profile** by $C_{K,\ell,f} g^{1/3}b^{-5}$. The measured trace is invariant under the choice of vertex color frames.

**Vacuum with a nonconstant profile.** Partition each physical circle in lattice coordinates into intervals of integer lengths between $L$ and $2L$, where $L=\lfloor N^{2/3}\rfloor$ for sufficiently large $N$. Replace $f$ by its value at the center of each product box, and compare the period-$N$ free matrix $H_0$ with the direct sum of periodic free matrices on these boxes. The profile error in operator norm is at most $C_f aL$. The free matrix is the periodized exponentially decaying vacuum kernel. At a site at cell distance $d$ from the faces, terms in both periodizations with displacement of length less than $d$ agree. The two row tails have norm at most $C e^{-c d}$ by absolute summation. Summing squares over sites gives a normalized Hilbert–Schmidt error at most $C L^{-1/2}$ after division by $\sqrt{N^4}$. Thus the error in the physical trace comparison is at most $C_{\ell,f}b^{-5}(aL+L^{-1/2})$. This argument compares bounded kinetic matrices before taking their scalar functions.

In a box with constant profile value $\nu$, the free singular multiplier is $(1/4+\nu |w(k)|^2)^{-1/2}$. On that box's reciprocal grid the trace density per complex spin-color component is the mean of

$$
\nu^2 |w(k)|^4
\chi\!\left(\frac{1}{b\sqrt{1/4+\nu |w(k)|^2}}\right).
$$

At $k=0$ its value is zero. The first spatial momentum derivative is bounded by $C_{c,C}b^{-5}$, so replacing each grid mean by the same normalized zone integral costs at most $C_{c,C}/(Lb^5)$. Near the origin the singular multiplier differs from $|k|/\sqrt{\nu}$ by at most $C_{c,C}|k|^3$. As in §7 the integrable part of $|w(k)|^4$ costs at most $C_{c,C}b^2$ on the discarded ball. Replacing the filter in the radial part costs the same on its transition annulus. For $2b\sqrt{\nu}<1$,

$$
 \int_0^1\chi\!\left(\frac{r}{b\sqrt{\nu}}\right)\frac{\mathrm dr}{r}
 =\log(1/b)-\tfrac12\log\nu+\int_1^2\frac{\chi(t)-1}{t}\,\mathrm dt .
$$

Each box is weighted by its physical volume. Replacing its constant $\nu$ by $f(x)$ in this last expression times $\nu^2$ costs at most $C_f aL(1+|\log b|)$ in the sum. Now $g^{1/3}b^{-5}=b^2=g^{2/21}$, while $N^{-1/3}b^{-5}$ is smaller for large $N$. This proves the displayed estimate.

**Profiles that vanish.** For $0\le f\le1$ the actual trace is quadratic in $f_a$ by cyclicity. The exact identity

$$
 \operatorname{Tr}X_f^2
 =2\operatorname{Tr}X_{f+1}^2-\operatorname{Tr}X_{f+2}^2
     +2\operatorname{Tr}X_1^2
$$

holds on the invertible set. Apply the strictly positive-profile estimate to these three traces with the indicated coefficients. All subtraction errors then satisfy the same absolute mean bound. The coefficient of the logarithm is still $(3/(4\pi^2))\int f^2$. The finite term containing the profile logarithm is obtained by the same combination of $(f+1)^2\log(f+1)$, $(f+2)^2\log(f+2)$ and $1^2\log1$. The three low contributions are spectra of the original mass-source matrices at these profiles. This algebraic subtraction applies to smooth sources of compact support. The surviving low inverse moments and the gauge cumulants of the physical measure still enter a continuum construction.
