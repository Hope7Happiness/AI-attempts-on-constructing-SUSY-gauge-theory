# The two signs of the separated supercurrent

For temporal profiles and the $hF_{12}$ component spectator, the ordinary spin trace has exactly zero signed expectation at every spacing and bare coupling by exchange of the first two axes. Its mean absolute value has a positive $g^{3/2}$ coefficient in the ordered limit of §5. [All-cutoff identity](#4-exact-spin-traces-on-the-full-fluctuating-measure) · [Reduced matrix coefficient](#5-the-order-of-the-cancellation-for-temporal-profiles)

On the physical four-torus of side $\ell$, take smooth, nonzero real profiles $f,h$ of the first coordinate with disjoint supports. Use the component spectator $hF_{12}$ in the original massless $SU(2)$ measure. For chirality $\epsilon=\pm1$, take the real trace on its two complex spin components, divided by two, of the separated force $\mathcal I_{<t}(f,h)$. The spectral window is $0<\ell|\not D_{\rm phys}|<t$. Both signs of this trace contribute at order $g$ when the bare coupling $g$ tends to zero before lattice refinement. The coefficient below includes the integral over all links. [Physical force and factor $1/2$](separated_gluino_spectrum.md#4-moving-the-curvature-derivative-onto-the-physical-test) · [Original Haar integral and its bordered Pfaffian](supercurrent_link_variation.md#1-differentiate-the-source-before-removing-the-mass)

## 1. The charged contribution to the neutral quartet

Let $\alpha\in[0,4\pi)^4$ be the four Cartan holonomy angles, with at least one angle outside $2\pi\mathbb Z$. At this regular flat connection the periodic adjoint Dirac kernel consists of the four constant spinors of neutral color. For $N$ cells per axis the exact gap on its complement, in cell units, is

$$
\frac1N\min\{2\pi,\operatorname{dist}(\alpha,2\pi\mathbb Z^4)\}.
$$

Indeed the neutral nonconstant frequencies are $2\pi j/N$ for $j\in\mathbb Z^4\setminus\{0\}$ and the charged frequencies are $(2\pi j\pm\alpha)/N$. The flat parallel frame on the cover and these boundary conditions follow from the admissible-link interpolation. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Flat chiral compression](flat_gluino_spectrum.md#1-compression-at-a-flat-connection)

In the Gaussian normal integral of the unit-coupling gauge Hessian, let $S^{(2)}$ be the quadratic coefficient of the neutral Dirac matrix in cell units. If $P$ is its flat neutral kernel projection, $G_Q$ is the flat inverse on $Q=1-P$, extended by zero, and $\dot D$ is the Dirac variation in the charged Gaussian direction, then $S^{(2)}=-P\dot D G_Q\dot D P$. The color connection is skew, so the compression of its variation to the neutral line vanishes pointwise to every order in the reference frame. This gives the stated coefficient for the actual spectral quartet as well. [Second-order spectral compression](weak_coupling_measure.md#4-both-curvature-insertions-in-the-signed-supercurrent)

Write $\gamma$ for Euclidean Clifford multiplication, with $\gamma_5=\gamma^1\gamma^2\gamma^3\gamma^4$ in the project's oriented orthonormal frame. There is a real vector $b$ determined in law by the mean-square limit $NS^{(2)}\longrightarrow\gamma_5\gamma(b)$ at each regular $\alpha$. For a real vector $\xi$ dual to $b$ in this frame, its characteristic function is

$$
\mathbb E_\alpha e^{\mathrm i\xi\cdot b}
=\prod_{\substack{p=2\pi j+\alpha,\ j\in\mathbb Z^4\\\mathrm{charged\ momenta}}}
\left(1+\frac{4|\operatorname{proj}_{p^\perp}\xi|^2}{|p|^6}\right)^{-1}.
$$

Here $\mathbb E_\alpha$ averages the limiting normal Gaussian at the specified angle. The product uses one charged color and every indicated momentum. The conjugate color is already included in the factor $4$.

**Derivation.** In the orthonormal Pauli metric, the positive-charge component of a real variation with color coefficients $Y^1,Y^2$ is $(Y^1+\mathrm iY^2)/\sqrt2$. Its Fourier columns at the $N^4$ independent shifted momenta $k\in[-\pi,\pi)^4$ are independent circular complex Gaussians of covariance $H_g(k)^+$, where the superscript denotes the inverse of the gauge Hessian on the complement of its gradient and zero on the gradient. Indeed the two real color actions with coefficient $1/2$ give the single charged action $z^\dagger H_g(k)z$ in each orthonormal Fourier column $z$. Translation of the flat field on the cover gives the reconstruction matrix $J(k_l)$ at $k_l=k+2\pi l$, $l\in\mathbb Z^4$. Thus $A=J(k_l)z$ is the Fourier coefficient of the charged variation there. These columns use normalization $N^{-2}$ for Fourier waves. A change of infinitesimal gauge adds a multiple of $k_l$ to $A$, which drops out of the calculation below. [Gauge Hessian and reconstruction matrix](gauge_block.md#3-gauge-invariant-action) · [Shifted normal Gaussian](flat_mass_correlation.md#2-the-orbit-volume-and-the-fourier-factors)

Put $V=N^4$. The color matrix $\operatorname{ad}Y$ sends the neutral unit to charged coefficient $-\mathrm i z$ before reconstruction. Since $\dot D^\dagger=-\dot D$, the two conjugate intermediate frequencies $k_l,-k_l$ contribute to $NS^{(2)}$ exactly

$$
\begin{aligned}
&\frac{-\mathrm iN}{V|k_l|^2}
\left[\gamma(\bar A)\gamma(k_l)\gamma(A)
      -\gamma(A)\gamma(k_l)\gamma(\bar A)\right]\\
&\hspace{18mm}=\frac{4N}{V|k_l|^2}
       \gamma(\operatorname{Re}A\wedge k_l\wedge\operatorname{Im}A).
\end{aligned}
$$

The $1/V$ is the square of the matrix element from a normalized constant to a normalized Fourier state per unit Fourier coefficient of the potential. Clifford multiplication on a three-form uses the antisymmetrized product. Exchanging the outer factors cancels all metric contractions. On a fixed torus momentum $p=2\pi j+\alpha$, take $k=p/N$ for sufficiently large $N$. The transverse Gaussian satisfies

$$
N^{-1} J(k)z \ \longrightarrow\
\frac{\operatorname{proj}_{p^\perp}(X+\mathrm iY)}{\sqrt2\,|p|},
$$

where $X,Y$ are independent standard real four-dimensional Gaussians, independent between momenta. To obtain mean-square convergence use the positive square root of the covariance on the same standard Gaussians. The matched Hessian in the $J(k)$ coordinates is $(1+|k|^2 E(k))(|k|^2\mathbf1-kk^T)$, with $E$ bounded, $J(0)=1$, and its link gradient direction tends to the line of $p$. Thus the three positive eigenvalues divided by $|k|^2$ tend to one, while the gradient projection tends to the parallel projection. The $l=0$ contribution tends to $2\gamma(X\wedge p\wedge Y)/|p|^4$.

For completeness this limit controls the whole charged Gaussian. The positive transverse eigenvalues satisfy $H_g(k)|_{q(k)^\perp}\ge c|k|^2$ throughout the real momentum box, by the preceding factorization near zero and positivity on the compact complement. The unshifted reconstruction columns are smooth of compact support in cell coordinates. Consequently

$$
\sum_{\substack{l\in\mathbb Z^4\\\mathrm{reciprocal\ images}}}
   \frac{\|J(k_l)\|^2}{|k_l|}\le\frac C{|k|}.
$$

All nonzero images together are bounded by a constant in this last sum. At fixed $p$ their contribution to $NS^{(2)}$ tends to zero in mean square since $(N/V)\mathbb E|z|^2\le C/(N|p|^2)$ and Gaussian fourth moments obey the square of the same covariance bound. For a whole group with the same $k$, its centered contribution has mean square at most $C (N/V)^2|k|^{-6}=C|p|^{-6}$. The sum of the means of these groups is zero. Inversion of the four coordinates combined with a half-turn of color fixing the flat orbit acts by $-\gamma_5$ on its neutral spinors, changes the sign of the quadratic matrix and preserves the normal Gaussian. Equivalently this is the symmetry of the flat gauge Hessian proved in the signed integral. Thus the full matrix equals the sum of the centered independent groups. Uniformly in $N$ and $\alpha$, the portion of this *centered* sum with $|p|>R\ge 10$ has mean square at most $C/R^2$, by counting points of a translated reciprocal lattice in shells of unit thickness. This proves the asserted coupling and gives

$$
\mathbb E\|NS^{(2)}\|
\le C\left[1+\operatorname{dist}(\alpha,2\pi\mathbb Z^4)^{-3}\right].
$$

The right side has finite angle integral in four dimensions. In an oriented frame perpendicular to $p$, the vector dual to the limiting three-form is, up to orientation, $2/|p|^3$ times the cross product of two independent standard real three-dimensional Gaussians. Given the first Gaussian, the characteristic function of its cross product paired with a fixed vector $v$ is $\exp(-|v\times X|^2/2)$. Integrating the two perpendicular coordinates of $X$ gives $(1+|v|^2)^{-1}$. This proves the product formula with $v=2\operatorname{proj}_{p^\perp}\xi/|p|^3$.

## 2. The absolute coefficient in the original Haar integral

Write $\overline{w}=\ell^{-1}\int_0^\ell w(x^1)\,\mathrm dx^1$ for a circle mean and $e_1$ for the first orthonormal coordinate vector. For $\tau\in(0,\infty]$, the full normalized link expectation satisfies

$$
\begin{aligned}
&\lim_{\substack{N\to\infty\\3\mid N}}\lim_{g\downarrow0}
\frac1g\left\langle\left|
\tfrac12\operatorname{Re}\operatorname{tr}_{S_\epsilon}
       \mathcal I_{<g^2\tau}(f,h)\right|\right\rangle_{g,0}\\
&=\frac{\ell\sqrt{\overline{(f')^2}\ \overline{(h-\bar h)^2}}}
                {32\sqrt2\,\pi^{7/2}}
\int_{[0,4\pi)^4}\mathbb E_\alpha\!
\left[|\operatorname{proj}_{e_1^\perp}b|\,
                         \mathbf1_{0<|b|<\tau}\right]\mathrm d^4\alpha .
\end{aligned}
$$

Here $S_\epsilon$ is the constant spin space of chirality $\epsilon$. At $\tau=\infty$ the full inverse is used. The positive part of the real trace and the absolute value of its negative part each give half of this coefficient. The signed trace divided by $g$ tends to zero already in the inner limit. The right side is strictly positive for every $\tau>0$.

**The Haar coefficient.** On a fixed compact regular flat patch write the normal coordinates as $gY$. The cell energy of the isolated quartet divided by $g^2$ tends to $\|S^{(2)}\|$. The Majorana density divided by the squared cell energy tends to the positive primed Majorana weight. On the quartet the cell covariance times its squared energy is minus the compressed Dirac matrix, by anti-Hermiticity and the single quaternionic line in each chirality. The physical inverse supplies $a=\ell/N$. Each curvature contributes one $g$. Therefore the leading unnormalized integrand has $g^4 a/N$ multiplying the primed weight and the two linearized neutral rows paired through $-NS^{(2)}$. The filter retains $\|NS^{(2)}\|<\tau$. At finite $\tau>0$ the boundary at any fixed $N$ is Gaussian null since the squared norm is a homogeneous quartic polynomial and cannot be the positive constant $\tau^2$. On the complement of the quartet the inverse is bounded on this patch, giving zero at this order. At accidental kernels these conclusions pass through the bordered two-source Pfaffian. [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Normal estimates, spectral isometry and domination](weak_coupling_measure.md#4-both-curvature-insertions-in-the-signed-supercurrent)

The normal volume has power $g^{9(N^4-1)+6}$ and the partition function power $g^{9N^4}$. At fixed $N$ the central cores of constant-link radius $R$ contribute at most $C_N(g^{3/2}+Rg)$ to the normalized absolute integral. This permits $g\downarrow0$ followed by $R\downarrow0$ and leaves the entire regular holonomy integral. The Haar and Gaussian factors with this same primed weight were evaluated for two masses, whose prefactor was $a^2$. Replacing that prefactor by $a/N=a^2/\ell$ gives, after division by $g$, the angle density

$$
\frac{\ell}{32\sqrt2\,\pi^{5/2}}\,
       \frac{P_N(\alpha)}{P_N(0)}\,\mathrm d^4\alpha .
$$

Here $P_N(\alpha)$ is the product of the flat fermion, gauge and orbit determinants per Fourier cell. Its displayed ratio converges to one uniformly at exponential rate. This step uses the original Haar normalization and its sixteen central flat orbits. [Angle density, determinant cancellation and normalization](flat_mass_correlation.md#4-the-coefficient)

**The neutral rows.** The normalized parallel physical color-spin wave has constant scalar factor $\ell^{-2}$. Its curvature projection with scalar multiplier $w(x^1)$ in the linearized neutral fluctuation uses only the components $F_{1j}$, $j=2,3,4$, because its surviving Fourier frequencies point along the first axis and the linearized curvature is exact. For two such multipliers $w,v$, the limiting covariance between the projections onto components $1j,1k$ is

$$
\delta_{jk}\,[\overline{wv}-\bar w\,\bar v] .
$$

Here $\delta_{jk}$ is the supplied Euclidean metric in the transverse coordinate frame. To see the normalization, the physical potential from a neutral column $z$ is $a^{-1}N^{-2}J(k_l)z$ times its Fourier wave. Taking its exterior derivative and pairing with $\ell^{-2}w$ leaves exactly $\widehat w(-m)\,\mathrm i k_l\wedge J(k_l)z$ at $2\pi m=Nk_l$. The Fourier coefficient uses circle mean and $m$ here is along the first axis. The zero mode is absent. For each fixed nonzero frequency the transverse covariance tends to the identity by §1. It stays bounded for the $l=0$ image throughout the box. For $l\ne0$ the norm in mean square root per coefficient is bounded by $CN$ since $|k|\ge2\pi/N$ in this neutral sector and $|k_l|\|J(k_l)\|$ is bounded. The sum of $|\widehat w(m)|$ over $|m|\ge N/2$ decays faster than any fixed inverse power of $N$ by smoothness. These bounds yield the stated covariance by Parseval, retaining the conjugacy of opposite neutral modes.

Let $U_j$ be these three projected $F_{1j}$ with multiplier $f'$, and let $V_2$ be the projected $F_{12}$ with multiplier $h$. In the limit $U_2,U_3,U_4$ are independent Gaussians of variance $\overline{(f')^2}$. The variance of $V_2$ is $\overline{(h-\bar h)^2}$. Their cross covariances vanish since $\overline{f'}=0$ and $f'h=0$. The charged quadratic matrix is independent of these neutral Gaussians, already at finite $N$. After removing the two curvature powers of $g$, the incoming row spin factor is $-\gamma^j U_j$ in the transverse orthonormal frame, with $\gamma^1\gamma^1\gamma^j=\gamma^j$. The spectator is scalar on spin. The minus from quartet inversion cancels the row minus. Taking the chiral trace and the fundamental factor $1/2$ gives the real scalar $-\epsilon V_2 U_j b^j/2$ with transverse components only, since $\frac12\operatorname{tr}_{S_\epsilon}(\gamma^j\gamma_5\gamma(b))=-\epsilon b^j$. At fixed $b$ the mean absolute value is therefore

$$
\frac{\sqrt{\overline{(f')^2}\ \overline{(h-\bar h)^2}}}{\pi}
            |\operatorname{proj}_{e_1^\perp}b| .
$$

This uses the mean absolute value $\sqrt{2/\pi}$ of a standard real Gaussian twice. The neutral moments stay bounded under refinement. Independence and the integrable angle bound of §1 dominate the absolute coefficient. The limiting law of $b$ has a continuous density as shown below, so the cutoff sphere is null. Taking the angle limit gives the claimed formula. At finite $N$ the charged inversion makes the leading positive and negative parts equal, including for the hard cutoff.

**The small window.** Denote the density of $b$ at zero by $p_\alpha(0)$. The characteristic function in §1 is positive. For any fixed positive integer $m$, choose $m$ disjoint pairs of shifted momenta near the first and second coordinate directions by taking sufficiently large, distinct integer frequencies along each axis. Uniformly in $\alpha$ the angle between the two lines of every pair stays bounded away from zero. For every $\xi$ one of their perpendicular projections has norm at least $c|\xi|$. The $m$ pairs bound the full product by $C_m(1+|\xi|)^{-2m}$, uniformly in all regular angles. Fourier inversion then gives a bounded continuous density, with all fixed derivatives bounded uniformly, and

$$
p_\alpha(0)=(2\pi)^{-4}\int_{\mathbb R^4}
           \mathbb E_\alpha e^{\mathrm i\xi\cdot b}\,\mathrm d^4\xi>0 .
$$

In particular the integral below controls the infrared part of the coefficient in §2 with both source signs retained before taking the absolute value:

$$
\lim_{\tau\downarrow0}\tau^{-5}
\int_{[0,4\pi)^4}\mathbb E_\alpha
\left[|\operatorname{proj}_{e_1^\perp} b|\,\mathbf1_{|b|<\tau}\right]
                 \mathrm d^4\alpha
=\frac{16\pi}{15}\int_{[0,4\pi)^4}p_\alpha(0)\,\mathrm d^4\alpha .
$$

The unit-ball integral is $4\pi\int_0^1 r^4\,\mathrm dr\int_0^\pi\sin^3\theta\,\mathrm d\theta=16\pi/15$. The bounds on the densities justify the scaling limit under both integrals. The simultaneous logarithmic trajectory is addressed by a separate estimate for the same compact measure. [Gauge fluctuations on the physical trajectory](local_color_direction.md#6-unit-color-sections-and-the-flat-dirac-inverse-on-simultaneous-refinement) · [Exact Clifford and Gaussian checks](flat_supercurrent_measure.py)

## 3. The approach to a central holonomy

The large-$\tau$ tail of the same absolute coefficient has an exact leading constant. The angle integral in §2 satisfies

$$
\lim_{\tau\to\infty}\tau^{1/3}
\int_{[0,4\pi)^4}\mathbb E_\alpha\!
\left[|\operatorname{proj}_{e_1^\perp} b|\,\mathbf1_{|b|\ge\tau}\right]
 \mathrm d^4\alpha
=16\,2^{4/3}\frac{16\pi}{3}\,\Gamma(10/3).
$$

The law is $2\pi$-periodic in each angle by reindexing the momenta, giving sixteen copies of $[-\pi,\pi)^4$. On this box separate $p=\alpha$ from the other modes. At $r=|\alpha|>0$ this contribution is $2W/r^3$, where $W$ lies in the three-plane perpendicular to $\alpha$ and is the cross product of the two standard Gaussians in §1, up to orientation. The remaining independent sum has uniformly bounded second moment since all its momenta have length at least $\pi$ and their inverse sixth powers are uniformly summable.

The length $|W|$ has density $s e^{-s}$ on $s>0$. Indeed the rotationally invariant density $e^{-|x|}/(4\pi |x|)$ in three dimensions has characteristic function $(1+|\xi|^2)^{-1}$ by the radial Fourier integral $\int_0^\infty e^{-s}\sin(|\xi|s)\,\mathrm ds/|\xi|$. Thus $\mathbb E|W|^{4/3}=\Gamma(10/3)$.

Fix $0<r_0<\pi$. On $r\ge r_0$ the scaled tail is bounded by $C_{r_0}\tau^{-2/3}$ by the second moment. On $0<r<r_0$ change variables to $u=r\tau^{1/3}$. The scaled radial integrand becomes $u^3$ times the expectation of $|\operatorname{proj}_{e_1^\perp}(b/\tau)|\mathbf1_{|b/\tau|\ge1}$. For fixed $u>0$ the remainder in $b/\tau-2W/u^3$ tends to zero in mean square. The boundary at $2|W|=u^3$ has zero probability. For $u\le1$ the scaled integrand is bounded by a constant from the first moment. For $1\le u\le r_0\tau^{1/3}$ the second moment bounds it by $Cu^3(u^{-6}+\tau^{-2})\le C'(r_0)u^{-3}$. Dominated convergence permits integration over all $u$. The resulting radial integral is $2^{4/3}\mathbb E[|\operatorname{proj}_{e_1^\perp}W|\,|W|^{1/3}]$ at each angular direction.

Averaging the direction of $\alpha$ uniformly on the unit three-sphere makes the direction of $W$ uniform on the same sphere, independently of its length, by rotation invariance. The integral of the perpendicular length of a unit direction is $4\pi\int_0^\pi\sin^3\theta\,\mathrm d\theta=16\pi/3$. Multiplying by the radial moment and the sixteen angle boxes proves the formula.

## 4. Exact spin traces on the full fluctuating measure

Suppose $f,h$ are invariant under exchange of the first two axes, for example when they depend only on the fourth coordinate. Keep the component spectator $hF_{12}$ with no additional spin matrix. At every finite lattice size and every positive coupling for which the original massless normalization exists,

$$
 \left\langle\operatorname{tr}_S\mathcal I_{<t}(f,h)\right\rangle_{g,0}=0,
 \qquad 0<t\le\infty .
$$

The equality holds also with any bounded gauge observable invariant under this exchange. Indeed the spin lift $L=\mathrm i\gamma_5\gamma((e_1-e_2)/\sqrt2)$ conjugates Clifford multiplication by this reflection, preserves the charge pairing and exchanges the two chiralities. The unshifted reconstructed Dirac operator, its singular spectral projection, the curvature two-form in the force and $\mathrm df$ transform covariantly. The specified component $F_{12}$ changes sign. The pairing after exchange of links is thus $-L\mathcal I_{<t}L^\dagger$. Product Haar, admissibility, the based-plaquette gauge action and the zero-theta Majorana weight are all invariant. The unnormalized coefficient through singular fields uses the original Pfaffian prescription. This proves the identity and equality of the integrals of the positive and negative parts of the real trace in absolute value. With the full Clifford-contracted spectator $2h\gamma(F)$ the pairing transforms by $+L\mathcal I_{<t}L^\dagger$, and it is its $\gamma_5$ trace that has exactly zero signed mean. [Permutation group and spin lift](supercurrent_channels.md#6-two-relevant-spinors-on-the-original-action-and-their-consistency-test) · [Two curvature rows with this spectator](separated_gluino_spectrum.md#4-moving-the-curvature-derivative-onto-the-physical-test)

For temporal profiles, the remaining matrices can be identified explicitly. Both insertions commute with $\gamma_5$ after contraction since the force row and the inverse each exchange chirality and the spectator preserves it. The even Clifford basis consists of the identity, six coordinate bivectors and $\gamma_5$. With the component spectator, only the odd eigenspace of the exchange of axes one and two can survive the average. With the full Clifford spectator, every permutation of the three spatial axes acts by conjugation with positive overall sign. The respective allowed spin spaces are

$$
\begin{aligned}
hF_{12}:\quad&
\operatorname{span}_{\mathbb C}\{\gamma_5,\ \gamma^1\gamma^2,\
       (\gamma^1-\gamma^2)\gamma^3,\ (\gamma^1-\gamma^2)\gamma^4\},\\
2h\gamma(F):\quad&
\operatorname{span}_{\mathbb C}\{\mathbf1,\
       (\gamma^1+\gamma^2+\gamma^3)\gamma^4\}.
\end{aligned}
$$

These bounds hold at every spectral threshold, also with a gauge probe invariant under the respective permutations. For the second line each spatial bivector has zero invariant coefficient under transposition of its axes. Permuting the axes identifies all three mixed space-time coefficients.

If the profiles depend only on the first coordinate as in §§1–3, exchange axes three and four instead. This fixes $F_{12}$ and reverses $\gamma_5$. Thus $\langle\operatorname{tr}_S(\gamma_5\mathcal I_{<t})\rangle_{g,0}=0$ at all cutoffs for those profiles. Moreover the ordinary spin trace on the regular normal Gaussian has zero leading coefficient pointwise, since the trace of a Clifford vector times a three-form is zero. The absolute central-core bound and dominated convergence in §2 give, at each fixed $N$,

$$
\lim_{g\downarrow0}\frac1g
\sup_{0<t\le\infty}\left\langle
       |\operatorname{tr}_S\mathcal I_{<t}(f,h)|\right\rangle_{g,0}=0
\qquad(f,h\text{ depending on }x^1).
$$

Indeed the limiting unfiltered quartet coefficient of this trace is zero on every regular normal direction, so multiplying it by any quartet cutoff still gives zero. The complementary inverse stays bounded on each such patch. The positive coefficient in §2 measures the two separate chiral traces.

## 5. The order of the cancellation for temporal profiles

Take smooth separated profiles of $x^4$, with $\bar h\ne0$ and $\overline{(f')^2}>0$, where circle means now use $x^4$. For the ordinary real spin trace divided by four, the leading absolute contribution is at order $g^{3/2}$. It comes from all sixteen central orbits. To state the coefficient, use $X$ for the real four-by-three reduced gauge matrix in torus units and $X_j$ for its $j$th row regarded as a Pauli color vector using the given Euclidean metric. Integrate $X$ with the published reduced $SU(2)$ measure in the project's normalization

$$
\frac{4\det(X^TX)}{32\sqrt2\,\pi^{13/2}}\,
\exp\!\left[-\tfrac14\big((\operatorname{tr}X^TX)^2
                   -\operatorname{tr}((X^TX)^2)\big)\right]\mathrm d^{12}X .
$$

Denote this expectation by $\mathbb E_{\rm red}$. With the Pauli bracket written as a cross product,

$$
\begin{aligned}
&\lim_{\substack{N\to\infty\\3\mid N}}\lim_{g\downarrow0}
 g^{-3/2}\left\langle\left|
       \tfrac14\operatorname{Re}\operatorname{tr}_S\mathcal I_{<\infty}(f,h)
                      \right|\right\rangle_{g,0}\\
&=\frac{\ell|\bar h|}{4}\sqrt{\frac{2\overline{(f')^2}}{\pi}}\,
\mathbb E_{\rm red}\!\left[
\left(\sum_{\substack{1\le j\le3\\\mathrm{spatial\ frame\ directions}}}
 \left|[(X^TX)^{-1}X_j]\times(X_1\times X_2)\right|^2\right)^{1/2}\right]
 \ \in(0,\infty).
\end{aligned}
$$

Each sign contributes half this value by §4. [Reduced Pfaffian and integral](zero_mode_quantum.md#1-the-pfaffian-and-the-partition-function) · [Krauth, Nicolai and Staudacher](https://arxiv.org/abs/hep-th/9803117)

**Excluding the regular holonomies at this order.** Work first at fixed $N$. In the central slice of the partition proof, $r$ is the longest constant link log, $z$ the six coordinates perpendicular to its Cartan axis, $Y$ the mean-zero transverse fluctuation and $w=|z|+\|Y\|$. Compare to the commuting reference obtained by dropping $z,Y$. Its parallel color unit is $n$ and $P$ projects onto its four neutral constants. On the small chart the perturbation of its reconstructed connection is bounded by $C_N w$. The curvature norm is at most $C_N(r|z|+\|Y\|)$ because its first derivative in constant logs vanishes at the origin, the commuting reference has zero curvature, and $|z|\le\sqrt3r$. Variation in $Y$ adds the stated linear term.

For the physical column $v=hF_{12}$ one has $\|Pv\|\le C_N w^2$. In fact, in the common real bundle let $A$ be the potential change. The linear curvature $\mathrm d_{\rm ref}A$ paired with the parallel $n$ and $h(x^4)\,\mathrm dx^1\wedge\mathrm dx^2$ integrates to zero by covariant integration by parts since the derivatives of $h$ along axes one and two vanish. Only the quadratic bracket of $A$ remains. If $w<c_N'r$, the flat charged complement gap is at least $c_N r$. The low spectral quartet projector differs from $P$ by at most $C_N w/r$ by the resolvent contour for the self-adjoint $\mathrm i\not D_f$. Thus its projected spectator has norm at most $C_N(w^2+(w/r)\|F\|_2)$, and the remaining inverse is bounded by $C_N/r$. A cutoff can retain or drop the entire lowest quartet.

Let $d=9(N^4-1)$. In the annulus $M\sqrt g\le r\le r_0$ with $M\ge1$, the Gaussian majorant integrates $Y$ at width $g$ and $z$ at width $g/r$, yielding volume at most $C_Ng^{d+6}\,\mathrm dr/r$ after integrating their scaled polynomial moments. In those moments $w$ costs $C_Ng/r$, $\|F\|_2$ costs $C_Ng$, $\mathcal W/s$ costs $C_Ng^2r$ and $\mathcal W$ costs $C_Ng^4/r^2$, with $s$ the least cell singular value. These follow from the bounds $\mathcal W/s\le C_N(r+w)^3w^2$ and $\mathcal W\le C_N(r+w)^2w^4$. On $w<c_N'r$ the low weighted pairing therefore costs $C_Ng^5/r$ and the complementary pairing costs $C_Ng^6/r^3$, before the volume factor. On $w\ge c_N'r$ insert $\mathbf1_{w\ge c_N'r}\le w/(c_N'r)$ into the full $\mathcal W\|F\|_2^2/s$ bound, also giving $C_Ng^5/r$. The resulting unnormalized annulus contribution is at most

$$
 C_Ng^{d+6}\int_{M\sqrt g}^{r_0}
             \left(\frac{g^5}{r^2}+\frac{g^6}{r^4}\right)\mathrm dr
 \le C_Ng^{d+21/2}(M^{-1}+M^{-3}) .
$$

On compact regular flat patches away from these charts the perturbation size is the normal radius. Denote it by $u$ here. The low spectator is bounded by $C_N u^2$, the force row by $C_N u$, $\mathcal W/s$ by $C_N u^2$, and the complementary inverse by $C_N$. The regular contribution is at most $C_N g^{d+11}$ using the $d+6$ normal coordinates. Away from flat neighborhoods the suppression is exponential at fixed $N$. These bounds apply to the full matrix in norm, uniformly in its spectral cutoff. [Central chart, Gaussian majorants and partition normalization](weak_coupling_measure.md#2-integration-along-the-nearly-commuting-directions)

**The central integral.** Rescale the constant link logs to $\sqrt g\,X/N$ and the transverse nonconstant links to $gY$. The partition proof gives the product of the stated reduced $X$ law and the centered transverse Gaussian in $Y$. On bounded sets the rescaled curvature is the sum of its constant commutators and its linearized nonconstant curl. The reduced Dirac matrix is $d(X)=\gamma^\mu\operatorname{ad}X_\mu$. On the twelve constants the inverse in physical units, multiplied by $\sqrt g$, tends to $\ell d(X)^{-1}$ at rank-three $X$. The complementary modes stay bounded at fixed $N$. The singular $X$ have Lebesgue measure zero. The bound $\mathcal W/s\le C_N(r+\|Y_{\rm original}\|)^5$ and the curvature estimate of the annular proof give a Gaussian majorant in rescaled $Y$ for bounded $X$. Divide by the partition of order $g^{d+9}$ and then send $M$ to infinity in the annular bound. This justifies the fixed-$N$ leading absolute coefficient. [Pointwise reconstructed constant curvature](constant_quartic.md#1-craigs-connection-to-second-order) · [All-link normalization](weak_coupling_measure.md#3-regular-flat-holonomies-and-the-partition-coefficient)

After division by $g$, the projected spectator is exactly $\bar h[X_1,X_2]$ at this order since the normalized physical constant supplies $\ell^{-2}$, the physical constant curvature supplies $\ell^{-2}[X_1,X_2]$, and the nonconstant $12$ curl integrates to zero against $h(x^4)$. The constant commutator in the force row integrates to zero against $f'$. This leaves the three projected nonconstant $F_{4j}$ with multiplier $f'$ for each Pauli color. Their limiting covariance is the identity in spatial and color components times $\overline{(f')^2}$ by the neutral Fourier calculation of §2, now in all three colors. They are independent of $X$.

For every full-rank $X$, the matrix on real colors $\frac14\operatorname{Re}\operatorname{tr}_S[\gamma^j d(X)^{-1}]$ is real skew by anti-Hermiticity and cyclicity of spin trace. To determine it differentiate $\log\operatorname{Pf}(C d(X))=\log[4\det(X^T X)]$ in a real row direction $\delta X_j$, with the fixed orientation. The derivative is $2((X^T X)^{-1}X_j,\delta X_j)$ in the Pauli metric. On the Dirac side it is one half the full trace of $d(X)^{-1}\gamma^j\operatorname{ad}(\delta X_j)$. For any color vectors $v,w$, $\operatorname{tr}_{\rm ad}[(\operatorname{ad}v)(\operatorname{ad}w)]=-2(v,w)$. Hence the real skew matrix just defined is $-\frac12\operatorname{ad}[(X^T X)^{-1}X_j]$. Contraction with the spectator, the signed force row, and the fundamental prefactor $1/2$ gives the displayed Gaussian absolute mean.

The vector triple product in that mean equals $X_1[X(X^T X)^{-1}X^T]_{j2}-X_2[X(X^T X)^{-1}X^T]_{j1}$. The bracketed matrix is an orthogonal projection, so the square root is bounded by $\sqrt3(|X_1|+|X_2|)$. To bound its first moment in the reduced integral, the largest row $r$ and six perpendicular components $z$ give volume $Cr^5\,\mathrm dr\,\mathrm d^6z$, determinant at most $C r^2|z|^4$ by the color Gram matrix, and exponential at most $e^{-cr^2|z|^2}$. The radial tail after integrating $z$ is bounded by $C r^{-3}\,\mathrm dr$. This same majorant controls the finite-$N$ Gaussian coefficients since their covariance stays bounded. At $X_1,X_2,X_3$ the three orthonormal Pauli vectors and $X_4=0$ the square root is $\sqrt2$. A neighborhood has positive reduced probability. This gives strict positivity and justifies the outer limit.

## 6. Signed cancellation for every polarization of the temporal component test

Keep the temporal profiles and the $hF_{12}$ component spectator of §5. For every fixed $N$ and fixed bounded continuous gauge-invariant observable $O$ on the links, the original massless gauge integral satisfies the full spin-matrix identity

$$
\lim_{g\downarrow0}g^{-3/2}\sup_{0<t\le\infty}
  \left\|\left\langle O\,\mathcal I_{<t}(f,h)\right\rangle_{g,0}\right\|=0 .
$$

Indeed the annular and regular estimates of §5 bound the full matrix uniformly in $t$. In the central rescaling take a subsequence on which $t/\sqrt g$ tends to $T\in[0,\infty]$. The low inverse is now $d(X)^{-1}\mathbf1_{(0,T)}(|d(X)|)$ in the coefficient there. At finite positive $T$ the polynomial $\det(d(X)^\dagger d(X)-T^2\mathbf1)$ is nonzero at $X=0$, so its zero set has zero reduced measure. At $T=0$ or $\infty$ the limit follows at every full-rank $X$. The column depends only on $X$. The force row is linear in the centered Gaussian $Y$ and its constant commutator integrates to zero against $f'$. Also $O$ tends to its value at the central orbit. Integrating in $Y$ therefore kills the whole matrix at every $X$ where the limit is defined. The bounded-core domination and the $M^{-1}+M^{-3}$ tail in §5 apply to every subsequence. This gives the supremum, including tests $O$ which break the axis exchange of §4.

The $\gamma_5$ trace of this component test is allowed by the exchange. Its mean absolute value still has a strictly positive coefficient:

$$
\begin{aligned}
&\lim_{\substack{N\to\infty\\3\mid N}}\lim_{g\downarrow0}
g^{-3/2}\left\langle\left|
\tfrac14\operatorname{Re}\operatorname{tr}_S
          (\gamma_5\mathcal I_{<\infty}(f,h))\right|\right\rangle_{g,0}\\
&=\frac{\ell|\bar h|}{4}\sqrt{\frac{2\overline{(f')^2}}{\pi}}\,
\mathbb E_{\rm red}\!\left[
  \sqrt{1-n_4^2}\,|n_4 X_3-n_3 X_4|\right] .
\end{aligned}
$$

Here $n$ is the oriented unit normal to the three color columns of the full-rank matrix $X$ in the Euclidean spacetime frame, in the orientation with $n=e_4$ for $X_1,X_2,X_3$ the positive Pauli frame and $X_4=0$. To derive the coefficient rotate the spacetime and color frames by proper rotations to make $X_1,X_2,X_3$ the positive diagonal rows of lengths $s_1,s_2,s_3$ and $X_4=0$. The freedom in the fourth spacetime direction permits both rotations to be proper. Write $\Gamma=\gamma^1\gamma^2\gamma^3=\gamma_5\gamma^4$. The inverse equation $d(X)\psi=(0,0,\eta)$ on the color rows gives

$$
\psi_1=(s_1/s_3)\gamma^3\gamma^1\psi_3,\qquad
\psi_2=(s_2/s_3)\gamma^3\gamma^2\psi_3,\qquad
\eta=-(2s_1s_2/s_3)\Gamma\psi_3 .
$$

Thus the third diagonal block is $s_3\Gamma/(2s_1s_2)$ and its off-diagonal blocks in that column are Clifford vectors. Cyclic permutation gives the other columns. Since $\Gamma^2=-1$, rotating back gives the real color matrix

$$
\tfrac14\operatorname{Re}\operatorname{tr}_S
       [\gamma_5\gamma^j d(X)^{-1}]
       =-\frac{n_j X^T X}{2\sqrt{\det(X^TX)}} .
$$

The $123$ and $124$ minors give
$X^TX(X_1\times X_2)=\sqrt{\det(X^TX)}(n_4X_3-n_3X_4)$.
The same independent spatial Gaussian force components as in §5 now give the stated absolute mean. The reduced integrand is bounded by $|X_3|+|X_4|$. It equals one at the positive Pauli rows $X_1,X_2,X_4$ with $X_3=0$, so its expectation is strictly positive. In this permitted channel the two signs cancel to order $g^{3/2}$ by integration over nonconstant gauge fluctuations.

## 7. Closed value of the polarized coefficient

With $G=-\int_0^{\pi/4}\log(\tan u)\,\mathrm du$ Catalan's constant and $\Gamma$ the Euler gamma function, the result of §6 is

$$
\boxed{\displaystyle
\lim_{\substack{N\to\infty\\3\mid N}}\lim_{g\downarrow0}g^{-3/2}
\left\langle\left|\tfrac14\operatorname{Re}\operatorname{tr}_{S}
     (\gamma_5\mathcal I_{<\infty}(f,h))\right|\right\rangle_{g,0}
=\frac{3\Gamma(1/4)(5+2G)}{2^{23/4}\pi^{3/2}}\,
      \ell|\bar h|\sqrt{\overline{(f')^2}} .}
$$

**One reduced color column.** At full rank the distribution of $X$ is invariant under independent proper spacetime and color rotations. Conditional on its singular values, $n$ is uniform on the unit three-sphere. For any unit $w\in n^\perp$ the conditional mean of $|X^Tw|$ at this $n$ and these singular values equals the conditional mean of the length of the first color column. Indeed the coordinates of $w$ in the left singular frame on $n^\perp$ have uniform spherical direction in three dimensions, and the first color unit has that same distribution in the right singular frame. Either squared length is the sum of the three squared singular values weighted by the squared coordinates of that direction. Take $w$ along $n_4 e_3-n_3 e_4$, whose length is $\sqrt{n_3^2+n_4^2}$. Therefore the reduced expectation in §6 factors into the mean length of the first color column and the spherical mean of $\sqrt{1-n_4^2}\sqrt{n_3^2+n_4^2}$.

For the first two color columns $u,v$ let $x=|u|^2$, $y=u\cdot v$, $z=|v|^2$ and $a=xz-y^2$. Integration of the third column gave the density $C a(x+z)^{-2}e^{-a/2}\,\mathrm dx\,\mathrm dy\,\mathrm dz$ in the reduced integral at unit coupling, with a common constant $C$. Substitute $z=(a+y^2)/x$ and integrate in $y$ using $\int_{\mathbb R}(x^2+a+y^2)^{-2}\,\mathrm dy=\pi/[2(x^2+a)^{3/2}]$. The joint $x,a$ density is now a constant times $a e^{-a/2}x(x^2+a)^{-3/2}\,\mathrm dx\,\mathrm da$ on the positive quadrant. With $x=\sqrt a\,t$, the additional factor for the column length $|u|=\sqrt x$ gives

$$
\mathbb E_{\rm red}|u|
=2^{1/4}\frac{\Gamma(7/4)}{\Gamma(3/2)}
    \frac{\Gamma(5/4)\Gamma(1/4)}{2\Gamma(3/2)}
=\frac{3\,2^{3/4}}8\Gamma(1/4).
$$

Integration in $a$ gives the first ratio. The second factor equals $\int_0^\infty t^{3/2}(1+t^2)^{-3/2}\,\mathrm dt$ divided by $\int_0^\infty t(1+t^2)^{-3/2}\,\mathrm dt=1$. The last equality uses Euler reflection at $1/4$. [Three-column integration and Pfaffian normalization](zero_mode_quantum.md#1-the-pfaffian-and-the-partition-function)

**The spherical mean.** For a uniform $n\in S^3$, $s=n_3^2+n_4^2$ is uniform on $[0,1]$, independently of the uniform angle in this coordinate plane. This follows by normalizing four independent real Gaussians whose two squared plane lengths are independent exponentials of the same rate. Write $E(k)=\int_0^{\pi/2}\sqrt{1-k^2\sin^2\theta}\,\mathrm d\theta$ and $K(k)=\int_0^{\pi/2}(1-k^2\sin^2\theta)^{-1/2}\,\mathrm d\theta$ for the complete elliptic integrals in the modulus convention. Put $k=\sqrt s$. The spherical mean is $(4/\pi)\int_0^1 k^2 E(k)\,\mathrm dk$.

For $m\ge0$ let $I_m=\int_0^1 k^m K(k)\,\mathrm dk$, $J_m=\int_0^1 k^m E(k)\,\mathrm dk$. The modulus derivatives are $kE'=E-K$ and $k(1-k^2)K'=E-(1-k^2)K$. The first follows directly under the integral. In the second, equality after differentiation reduces to the vanishing integral of $\partial_\theta[\sin\theta\cos\theta/\sqrt{1-k^2\sin^2\theta}]$ at the two endpoints. Integrate the derivatives of $k^{m+1}E(k)$ and $k^{m+1}(1-k^2)K(k)$ to get

$$
(m+2)J_m-I_m=1,\qquad (m+2)I_{m+2}=m I_m+J_m .
$$

The upper endpoint uses $E(1)=1$ and $(1-k^2)K(k)\to0$, the latter already following from $K(k)\le\pi/(2\sqrt{1-k^2})$. Reversing the two positive integrals in $I_0$ gives $\int_0^{\pi/2}\theta/\sin\theta\,\mathrm d\theta=2G$ by integration by parts. Hence $J_0=(1+2G)/2$, $I_2=(1+2G)/4$, and $J_2=(5+2G)/16$. The spherical mean is $(5+2G)/(4\pi)$. Combining the column length, the spherical mean, and the neutral Gaussian prefactor in §6 gives the boxed coefficient.
