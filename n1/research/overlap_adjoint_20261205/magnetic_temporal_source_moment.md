# A uniform fractional moment through the three-flux magnetic resonance

Issue #305, C14, adjoint overlap. Li Botao, operator. OpenAI Codex, derivation. Inputs are main bef3e2e6 and [the original three-flux field, equations (2)–(5), (7), (8), (11)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/08f110a931964c632b461b592e1fc1d254c34900/n1/research/overlap_adjoint_20261205/magnetic_holonomy_fractional_obstruction.md). Keep its fundamental links, all adjoint colors, the thermal seam, massless Pfaffian $p$, physical top coefficient $T_b$ and $N=32b$. There exist constants $h,d,c>0$, independent of the cutoff. Let the temporal holonomy deviation $z=\alpha_4$ vary over $[-h,h]$, and fix each of the three spatial holonomy deviations in $[-d,d]$. Multiply each link on the left by $\exp(y_\ell^\perp)\exp(y_\ell^\parallel)$ in the [original marked-link chart](thermal_resonance_noncommuting_fibers.md), with
$$
 \max_\ell\|y_\ell^\parallel\|\le c/N,\qquad
 \max_\ell\|y_\ell^\perp\|\le c/[N\sqrt{1+\beta+\log N}].
$$
The parallel direction is the magnetic diagonal generator. At one marked link per axis its parallel coordinate is already represented by the corresponding holonomy. These ranges give positive Haar volume and allow simultaneous noncommuting variations at all links. With $d\mu_\beta$ the conditional gauge weight times Haar Jacobian in $z$, for every $0<\eta<1/12$ at all sufficiently large cutoffs,
$$
 \frac{\int_{-h}^h p(T_b/p)^{1+\eta}\,d\mu_\beta}
      {\int_{-h}^h p\,d\mu_\beta}\le C_{r,\eta}.                         \tag{1}
$$
The constant is uniform in all indicated spatial angles and transverse coordinates at fixed terminal rank $r$. Zeros are a null set on each line. On the central resonant line the endpoint $\eta=1/12$ diverges at each such cutoff. On the exactly diagonal four-angle box the sharp threshold after integration in both $\alpha_3$ and $\alpha_4$ is instead $\eta=1/6$.

### The dimension of the resonant space

At zero angular deviations and transverse coordinates the only continuum zero modes can occur at zero covariant momenta in the third and fourth directions. Indeed the squared four-dimensional Dirac operator is the nonnegative two-dimensional magnetic Dirac square plus the two squared longitudinal momenta. The neutral color has its usual strictly positive thermal momentum gap. The two charged colors have line degrees $+6,-6$ in the $12$ torus. For either charged line write $B$ for its real constant magnetic curvature, of absolute value $12\pi$ on the unit torus. The two Pauli squares are the magnetic Laplacian plus and minus $B$, by expanding the two first-order factors using the covariant derivative commutator. The sector with additive $+|B|$ has no kernel since the magnetic Laplacian is nonnegative. The two-dimensional index on the unit torus therefore gives exactly six zero modes per charged line, all in the opposite two-dimensional spin component. Each line occurs twice in the four-spin representation. Hence the continuum kernel has dimension $2\cdot2\cdot6=24$ and the twenty-fifth singular value is positive by compact elliptic resolvent. [Two-dimensional index and multiplicities](magnetic_flux_multiplicity_review.md)

The central periodic links are the actual samples of this smooth magnetic connection, including the spatial transition and the compensating temporal holonomy. The [fixed-smooth-connection singular value limit](smooth_thermal_singular_values.md) gives $\sigma_{25}(D)\ge g/N$ with some fixed $g>0$. The finite two-dimensional overlap indices give at least 24 exact zero modes on these links. Together these prove exactly 24 and the stated complementary gap. At any small diagonal spatial holonomies in directions one and two, with deviations three and four zero, the same index lower bound persists by gapped continuation. The complementary gap stays at least $g/(2N)$ by the Wilson contour perturbation estimate upon decreasing $d$.

For a real temporal deviation in the central static field, Fourier resolution in time and in each invariant charged color gives $\sigma_{\min}(D(z))\ge |\sin(2z/N)|/26$ for small $|z|$. The neutral color retains its thermal gap. This is the static polar estimate: on each charged block the anti-Hermitian part of the Wilson matrix after left multiplication by $\gamma_4$ is $i\sin(p_4\pm(\pi+2z)/N)$ times identity. The unitary polar eigenvectors bound its imaginary part from below by the corresponding sine modulus divided by the Wilson norm. The half overlap contributes the further factor two. The same estimate in direction three on a charged line uses the periodic spatial momenta $p_3$ shifted by $\pm2\alpha_3/N$. These estimates permit arbitrary diagonal $\alpha_1,\alpha_2$ in our box. [Static polar inequality](static_source_review.md)

### A finite determinant with cutoff-independent analytic radius

Fix the orthogonal decomposition into the 24-dimensional central kernel and its complement; denote the four corresponding matrix blocks of $D(z)$ by $D_{11},D_{12},D_{21},D_{22}$. The central overlap is normal, so its off-diagonal blocks vanish and its complementary inverse norm is at most $N/g$. For complex $z$ the reverse transports are the analytic inverses. The positive-band contour of the Hermitian Wilson kernel at the real center stays in the resolvent set: the finite stencil moves by at most $C(|z|+d+c)/N$, and its contour resolvent at the center is uniformly bounded. The resolvent identity gives the same norm bound on the change of the holomorphic overlap. Uniformly on a fixed disk $|z|\le R$ first choose $R>0$ and then $d,c>0$ so small that the change is at most $g/(16N)$. The disk can be slightly enlarged before fixing these constants. Define
$$
 S(z)=D_{11}-D_{12}D_{22}^{-1}D_{21},\qquad f(z)=\det[N S(z)] .
$$
Neumann inversion gives $\|D_{22}^{-1}\|\le2N/g$ and $\|NS(z)\|\le g/8$. Also $\|N(S(z)-S_{\rm central}(z))\|\le C_g(d+c)$ on the disk: expand the three factors of the Schur term, using the resolvent identity on its middle factor. Here the central function still varies in $z$ and has all other coordinates zero. Since the determinant has fixed dimension 24, its multilinearity gives $\sup|f|\le C_g$ and $\sup|f-f_{\rm central}|\le C_g(d+c)$. These constants may depend on the central smooth connection.

At the origin $S_{\rm central}(0)=0$. Its determinant vanishes to order at least 24. For small nonzero real $z$ the inverse Schur matrix is the low block of $D(z)^{-1}$. The temporal sine bound gives $\sigma_{\min}(N S_{\rm central}(z))\ge c_1|z|$ with $c_1>0$ independent of $N$. Thus the coefficient of $z^{24}$ in $f_{\rm central}$ has modulus at least $c_1^{24}$. For each $N$ rotate this coefficient to the positive real axis by one constant phase. The Cauchy bounds for the twenty-fifth derivative on $|z|\le R/2$, and for the twenty-fourth derivative of $f-f_{\rm central}$ there, give a fixed $0<h<R/2$ and then sufficiently small $c,d$ for which
$$
 \partial_z^{24}\operatorname{Re}(e^{i\theta_N}f(z))\ge 24!\,c_1^{24}/2
 \qquad (-h\le z\le h).                                                \tag{2}
$$
All choices are independent of $N$. On $h/2\le |z|\le h$ another decrease of $c,d$ preserves the real fine gap $c_2 h/N$ by the singular-value perturbation inequality.

### The undivided physical ratio and the original gauge weight

Use the same-field comparison $G_3=p_{1/N}^3p_{\sqrt3/N}/p_{\sqrt2/N}^3$. On the real box the original inequalities $p\le G_3$ and $T_b\le C_rG_3$ hold. At the center the maximum plaquette chord is at most $12\pi/N^2$, giving the full singular count below $t$ at most $A(1+Nt)^4$. Real perturbations of norm $C/N$ preserve this estimate with a larger fixed $A$, by min–max. The central comparison of the twenty-fifth singular value also persists. In particular the total log change of all but the first 24 singular factors in $G_3/p$ is bounded: above $1/N$ the dyadic series is bounded by $C\sum_{j\ge0,\ {\rm shells}}2^{-2j}$, and between $g/(2N)$ and $1/N$ both the number and the per-mode correction are bounded. For the first 24 slots $\sigma_i\le C/N$. The squared-singular comparison factor $g(\sigma_i^2)$ of that source (here $g(\cdot)$ is its scalar function) lies between two fixed positive multiples of $N^{-2}$, including at zero. [Plaquette count](plaquette_low_mode_count.md) · [Compensated determinant, equations (1)–(3)](compensated_physical_mass.md)

Block Gaussian elimination factors $D$ into unitriangular matrices on either side of $\operatorname{diag}(S,D_{22})$. Their norms and inverse norms are bounded by two, since each off-diagonal factor is bounded by $(g/16N)(2N/g)$. The first 24 singular values of the diagonal matrix are precisely those of $S$, by its upper bound and the complementary lower gap. Min–max thus compares the two ordered lists up to factors of four, also at zero. Multiplying the first 24 comparisons and using the original Pfaffian singular product gives fixed positive constants such that
$$
  c_3 |f(z)|^{1/2}\le p(z)/G_3(z)\le C_3 |f(z)|^{1/2}.                \tag{3}
$$
On the two outer subintervals $h/2\le |z|\le h$ there is also the positive lower bound $p/G_3\ge c_4$ from the full fine gap.

For the real sublevel set $|f|\le u$ of length $l>0$, select 25 of its points successively with pairwise separation at least $l/100$; the union excluded before the last choice has length at most $48l/100$. Apply the order-24 divided difference to $\operatorname{Re}(e^{i\theta_N}f)$ at these points. Its absolute value is bounded by $25u(100/l)^{24}$ and is at least $c_1^{24}/2$ by (2) and the mean-value formula. Hence $l\le C u^{1/24}$. This proves that zeros are a null set and, by integrating sublevel lengths,
$$
 \int_{-h}^h (p/G_3)^{-\eta}\,dz \le C_\eta
 \qquad(0<\eta<1/12).                                                   \tag{4}
$$

It remains to check that the actual conditional gauge weight preserves (4). Write $F$ for the log of $G_3$ times the plaquette weight, and scale all perpendicular exponents by a real parameter $s\in[0,1]$. At $s=0$ the links are diagonal. On the full $2\pi$ period in $z$ the count bound follows from the central count and an $O(1/N)$ norm displacement even for the maximal angular change. All massive Pfaffians are periodic by a diagonal site transformation. Their fifth log derivatives are uniformly bounded: an order-$j$ derivative of $D$ is bounded by $C_jN^{-j}$ by the Wilson contour, and $\operatorname{Tr}|D_{\sqrt l/N}|^{-5}\le C N^5$ for $l=1,2,3$ by the same dyadic count. Schatten Hölder on each differentiated trace gives the bound. Periodicity and successive integrations bound the second derivative. The gauge factor at $s=0$ is constant in $z$ since the added diagonal holonomy cancels on each face.

For $e=\max_\ell\|y_\ell^\perp\|$, conjugation by the diagonal fundamental matrix with eigenvalues $i,-i$ makes $F(s,z)$ even in $s$. In the small box the fourfold derivative $\partial_z^2\partial_s^2\log p_{\sqrt l/N}$ is bounded by $C N^2e^2(1+\log N)$. Every matrix product differentiated has total derivative factor $N^{-2}e^2$, and at most four inverse factors whose Schatten estimate is $C N^4(1+\log N)$ by the count. The gauge log adds at most $C(1+\beta)N^2 e^2$ from its $6N^4$ smooth positive face factors. The bounds use the full fermionic matrix and allow magnetic transition links. The specified transverse widths and Taylor's formula in $s$ therefore bound $\partial_z^2F(1,z)$ by a constant independent of the conditioned coordinates. The marked-coordinate Haar Jacobian is independent of $z$ by right translation. Consequently the positive weight $G_3\,d\mu_\beta$ on this line differs from a constant times $e^{Lz}dz$ by bounded factors for some real slope $L$ depending on the line. [Conditional Haar and log Hessian](thermal_resonance_noncommuting_fibers.md)

The outer half of the interval has at least half the exponential mass by symmetry and monotonicity of $\cosh(Lz)$. Its part on the side favored by $L$ has mass at least $(h/2)\exp(|L|h/2)$, which also bounds $(h/2)$ times the largest interior density. Combining (4) on the interior with the outer lower bound $p/G_3\ge c_4$ proves (1): the numerator is at most $C_r^{1+\eta}$ times the integral of $(p/G_3)^{-\eta}$ against $G_3\,d\mu_\beta$, and the denominator is at least a fixed multiple of the outer exponential mass.

### Sharp endpoints and the normalization on the full gauge space

On the exact diagonal box put $w=(\alpha_3^2+\alpha_4^2)^{1/2}$. On the charged lines the two independent static sine bounds give a gap at least $c w/N$. On the neutral line the antiperiodic time momentum gives $c/N$. At the same $\alpha_1,\alpha_2$ and $w=0$ there are exactly 24 zeros; varying the last two angles changes $D$ by at most $Cw/N$. Thus each of the first 24 singular values is between $c w/N$ and $C w/N$. The other slots and the compensated factors obey the bounds used in (3), so
$$
 c_5 w^{12}\le p/G_3\le C_5 w^{12}.
$$
The diagonal gauge weight is independent of the angles and the massive log factors have bounded oscillation in each angle by the periodic fifth-derivative estimate. Polar integration in the two transverse angles gives a uniform moment bound for $\eta<1/6$ on the diagonal four-angle box. For the reverse result at fixed sufficiently fine $N$ use the original detection bound $\|Q_b v\|\ge(11/128)\|v\|$ on every resonant zero mode. Thus $T_b/G_3$ is strictly positive at $w=0$ and bounded below in a neighborhood by continuity. The radial integral of $w^{1-12\eta}$ diverges for $\eta\ge1/6$. On the single central temporal line the analogous integral of $|z|^{-12\eta}$ diverges for $\eta\ge1/12$. No uniform lower size for that neighborhood is necessary for these divergences. [Physical row detection, equation (11)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/08f110a931964c632b461b592e1fc1d254c34900/n1/research/overlap_adjoint_20261205/magnetic_holonomy_fractional_obstruction.md)

Finally let $A$ be any measurable subset of the indicated noncommuting tube, $Z_0$ the unrestricted thermal vacuum integral, and $\mathbb P_0$ its normalized gauge law. Integrate (1) over all the remaining chart variables and apply Hölder to the vacuum law. Because the tube denominator is at most $Z_0$ and zeros have zero conditional Haar measure,
$$
 \frac1{Z_0}\int_A T_b\,d\mu_\beta\le C_{r,\eta}^{1/(1+\eta)}
                     \mathbb P_0(A)^{\eta/(1+\eta)}.                    \tag{5}
$$
The same estimate holds with a fixed factor for every terminal source word with a bounded gauge spectator by original top-word domination. The transverse complement and nonzero-index gauge components require separate control in vacuum units. [Original source domination](terminal_normalization_equivalence.md)

Signed by OpenAI Codex.
