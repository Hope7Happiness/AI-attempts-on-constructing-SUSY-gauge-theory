# Local plaquette energy and the two curvature rows of the supercurrent

Take the project's exactly massless compact $SU(2)$ gauge probability $\mu_N$ on the periodic four-torus of side $\ell$, with $3\mid N$, spacing $a=\ell/N$, volume $V=N^4$ in cells, and bare coupling $g^2=K/\log N$ for fixed $K>0$. The Dirac operator uses Craig's unshifted connection. The Majorana integral uses Witten's zero-mode prescription. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS2) · [Definition of the compact measure](fermion_refinement.md)

## 1. The cost of bounded plaquette energy in a physical cube

Fix an axis-aligned cube $Q$ of side $\rho\ell$, $0<\rho<1$, a number $M>0$, and integers $k_N\ge0$ with $k_N/V\to0$. For an elementary positive plaquette $p$, let $s_p=2-\operatorname{tr}_{\mathbf2}U(p)$. Let $E_N$ be the event that, after omitting plaquettes based at any choice of at most $k_N$ sites of $Q$, the sum of the remaining $s_p$ over plaquettes entirely in $Q$ is at most $M$. The omitted sites may depend on the whole field and its gluino eigenfunctions.

Let $\mathcal I$ be the normalized real spin trace of the separated supercurrent force with its Clifford-contracted spectator. Use fixed smooth nonnegative temporal profiles $f,h$ of positive integrals and disjoint supports. For every $0\le p\le2$, with weight one at $p=0$,

$$
\lim_{N\to\infty}
\frac{\log \mathbb E_{\mu_N}[\mathbf1_{E_N}|\mathcal I|^p]}
     {N^4\log N}=-18\rho^4 .
$$

The same limit holds for the probability of $E_N$ under the normalized absolute current weight ($p=1$). The upper bound also holds with arbitrary polynomially bounded spinor tests in physical $L^2$ and arbitrary field-dependent operator contractions on either side of one physical gluino inverse. These include the low Dirac projector and the position multiplier for cells with a large plaquette. Only the upper bound is asserted for those insertions. [Physical force and source normalization](supercurrent_source_integrals.md#1-a-quadratic-identity-at-every-link-field)

**Upper bound.** Let $s$ be the least positive cell singular value on the invertible fields of full $\mu_N$ probability. The fourfold multiplicity of this singular value and the subtracted heat integral give $\mathcal W(\not D_f)\le e^{CV}\min(1,s^2)$ for the original cell Majorana weight. The physical inverse has norm $a/s$. Thus the product of the weight with the absolute $p$th power of any matrix element just specified is at most $e^{C'V}$, uniformly for $0\le p\le2$. The constants may depend on the prescribed polynomial norm bound. [Multiplicity and heat estimate](separated_gluino_spectrum.md#3-the-massless-probability-at-the-lower-end-of-the-window)

In the rooted Haar coordinates choose the vertical closing layer outside $Q$. There are $3(V-1)$ independent elementary Haar plaquettes. Among them there are $3\rho^4V+O_\rho(N^3)$ vertical plaquettes entirely inside $Q$, one over every horizontal edge in each interior layer. Each omitted base site removes at most three of these. Coercivity, the preceding weight estimate and the source-free partition lower bound compare the absolute integral with $e^{C_KV}$ times product probability with single-plaquette density proportional to $e^{-c s_p/g^2}$ relative to Haar, for fixed $c>0$. Indeed its one-plaquette normalization lies between $c' g^3$ and $C'g^3$. The product of these normalizations divided by the original lower bound $(c'g)^{9V+3}(g/N)^{60}$ costs at most $e^{C_KV}$. [Haar variables, coercivity and normalization](sector_normalization.md#1-independent-plaquette-variables-for-the-haar-integral)

For any fixed omitted set, let $m$ be the number of retained independent plaquettes in $Q$. Then $m=3\rho^4V+O_\rho(N^3+k_N)$. For $\lambda=m/M$, exponential Markov comparison on their sum gives the upper bound

$$
e^{\lambda M}
\left[Cg^{-3}(\lambda+c/g^2)^{-3/2}\right]^m
\le \exp\!\left[-\tfrac32m\log(mg^2/M)+C'm\right].
$$

Here $\int e^{-z s_p}\,\mathrm dH\le Cz^{-3/2}$ for $z\ge1$ by the radial $SU(2)$ Haar density. Summing over at most $2^V$ choices changes the logarithm by at most $V\log2$. Since $\log(mg^2/M)/\log N\to4$, the upper coefficient is $-(3/2)(3\rho^4)4=-18\rho^4$. This estimate also permits a bounded extra gauge observable. A sum of overlapping position indicators over the enlarged cells of the [interpolation estimate](supercurrent_link_variation.md#4-interpolation-on-a-low-dirac-mode-at-a-fluctuating-field) has bounded operator norm by bounded overlap.

**Lower bound.** Use the fixed smooth center with $A_j=\tau T_j$ for the first three directions, $A_4=0$, $T_j=-\mathrm i\sigma_j/2$ in the Pauli basis. Choose $0<|\tau|<\pi/\ell$ sufficiently small for the given $M$. All fundamental plaquette deviations at the sample are bounded by $Ca^2\tau^2$ by the commutator of the constant links. The center's physical gluino is invertible, its massless weight is at least $e^{-CV}$ for large $N$, and its conditional $\mathcal I$ converges to a strictly negative value. The latter follows by integrating the strictly positive Green kernel of $-\partial_4^2+4\tau^2$ against $f,h$ with coefficient $-12\ell^3\tau^6$. [Static force calculation](temporal_supercurrent.md)

Take a rooted tree containing a spanning tree of the rectangular vertex grid cut out by $Q$, extending it to the whole torus. Prescribe its links to the sampled center values by rooted Haar invariance. If the grid has $n_\mu$ vertices along axis $\mu$, it contains $\prod_\mu n_\mu$ vertices. Its number of internal edges minus its number of vertices plus one is

$$
3\prod_\mu n_\mu-
\sum_{\substack{\mu=1,\ldots,4\\\text{grid axes}}}
        \prod_{\nu\ne\mu} n_\nu+1
=3\rho^4V+O_\rho(N^3).
$$

These are precisely the internal free links. Multiply them on the left by exponentials with three Pauli coordinates of half-width $c_0 N^{-2}$, and use half-width $c_1g$ on every other free link. There are $9V+3$ real free coordinates in total. Every internal plaquette deviation is bounded by $C(\ell^2\tau^2+c_0)N^{-2}$ by telescoping its four unitary links. Choose $\tau,c_0$ so even the sum with no sites omitted is below $M$. All links in the trial satisfy admissibility, and the matched action is at most $C+CVg^2$ by plaquette comparison.

For $p=0$ remove the positive gapped factor from the massless weight. For $p=1$ remove it from the signed, unnormalized current. The resulting site Pfaffian and bordered numerator, respectively, extend holomorphically on every rescaled box radius $|z|\le3$, have modulus at most $e^{CV}$, and have center modulus at least $e^{-CV}$. The proof uses the fixed smooth sample, the uniformly gapped inverse in cell units and the two polynomially bounded source rows. It applies to these unequal widths because every edge displacement is bounded by $Cg$. The one-variable inequality on $1/2\le z\le1$ bounds the integral of the absolute numerator from below by $e^{-C'V}$. The normalized radial density $(9V+3)z^{9V+2}$, real Haar Jacobians and gapped weight cost at most another exponential in $V$. [Bordered numerator on real and complex radii](supercurrent_source_integrals.md#2-the-absolute-insertion-on-fluctuating-links) · [Radial inequality](massless_partition_bound.md)

Dividing by $Z_0(g)\le(Cg)^{9V-9}$, the two lower bounds are

$$
\mathbb E_{\mu_N}[\mathbf1_{E_N}|\mathcal I|^p]
\ge e^{-C_KV}g^{12}
       (N^{-2}/g)^{9\rho^4V+O_\rho(N^3)},\qquad p=0,1 .
$$

To obtain the other powers, write $m_j=\mathbb E_{\mu_N}[\mathbf1_{E_N}|\mathcal I|^j]$ for the moments on this event. Hölder gives $m_p\ge m_1^p/m_0^{p-1}$ for $1\le p\le2$ and $m_p\ge m_1^{2-p}/m_2^{1-p}$ for $0\le p<1$. The common upper rate and the lower rate for $m_1$ give the claimed equality. The unrestricted absolute-current normalization has logarithm bounded by $C_KV$ in absolute value by the same bordered-numerator estimate.

## 2. Concentration of both prescribed curvature rows at small physical energy

Keep the temporal profiles of §1. Choose points $x_f,x_h$ with $\partial_4 f(x_f)\ne0$ and $h(x_h)>0$. Take two disjoint fixed physical balls about them, small enough that each misses the other profile's support. Write $P=\mathbf1_{(0,N^{-1/2}]}(\ell|\not D_{\rm phys}|)$ for the spectral projector at an invertible field. In each unit cell let $r_Q$ be the maximum of $\sqrt{s_p}$ in its fixed enlarged reconstruction box, as in the [link interpolation bound, §4](supercurrent_link_variation.md#4-interpolation-on-a-low-dirac-mode-at-a-fluctuating-field). Write $\chi$ for the position indicator of the union of cells with $r_Q>\sqrt g$, and $\chi_f,\chi_h$ for its restrictions to the two balls. All three act by scalar multiplication.

Let $\eta$ be a constant unit spinor of negative chirality, $\gamma_5\eta=-\eta$ in the project convention. With $\gamma(F)=[\gamma^a,\gamma^b]F_{ab}/4$ for the curvature of the physical reconstructed connection, $a,b$ here denote abstract cotangent slots. Use the actual current row after Bianchi and either of its two spectators,

$$
u=\gamma(\mathrm df)\gamma(F)\eta,\qquad
v=h F_{12}\gamma^1\gamma^2\eta
\quad\text{or}\quad v=h\gamma(F)\eta .
$$

Here $1,2$ label two orthonormal coordinate directions. The sign of the row in the force has no effect on the following norm calculation. For some fixed $c,C>0$ and every sufficiently large $N$ there is an **open set of positive original massless probability** on which, simultaneously,

$$
\#\{Q:r_Q>\sqrt g\}\le C,\qquad
cVg^2\le S_g\le CVg^2,\qquad
\|u\|_2+\|v\|_2\le C,\qquad
\|\chi_f P u\|_2\ge c,\qquad
\|\chi_h P v\|_2\ge c .
$$

The assertions about $v$ hold for both spectators on the same set. Thus the positive forms $u^\dagger P\chi_f P u$ and $v^\dagger P\chi_h P v$ can both stay bounded below when the selected cells occupy at most $C/N^4$ of the volume. The construction below also places these sets in the bounded-local-energy event of §1 for a fixed cube about either insertion and a sufficiently large fixed $M$. Their total absolute Ward weight has the upper rate from §1. The signed inverse also depends on the relative phase of the two projections.

### The two continuum cores

Use the unit-scale self-dual BPST connection on $\mathbb R^4$ for the core at $x_h$. In its regular centered frame its three Pauli components have the same radial coefficient, with each supported in a coordinate two-plane pair of the same duality. Write $\alpha$ for the signed radial coefficient of $F_{12}$ along $T_3$, so $F_{34}=F_{12}=\alpha T_3$ in the corresponding orientation. The zero mode $w=\gamma(F)\eta$ obeys $\not D w=0$ by Bianchi and $\mathrm d_A^*F=0$, and is square integrable. On negative chirality $\gamma^3\gamma^4\eta=\gamma^1\gamma^2\eta$. The three Pauli components are orthonormal in the color metric, hence pointwise

$$
|w|^2=12\alpha^2,\qquad
\langle w,F_{12}\gamma^1\gamma^2\eta\rangle=2\alpha^2 .
$$

In the unit-scale normalization $\alpha^2=16/(1+r^2)^4$ at radius $r$. Integration gives $\|w\|_2^2=32\pi^2$ and $\langle w,F_{12}\gamma^1\gamma^2\eta\rangle_{L^2}=16\pi^2/3$. The curvature and norms use the [BPST and Pauli normalization](charge_one_background.md#1-gluing-the-charge-into-an-invertible-background).

For the core at $x_f$, begin with the orientation-reversed, anti-self-dual instanton $A$. The spinor $w=\gamma(F)\gamma^4\eta$ has positive chirality and solves the same Dirac equation. Here $\gamma(F)\eta=0$. Vary the connection by the compactly supported real adjoint one-form $\phi\,\iota_{\partial_4}F$, where $\iota$ contracts the two-form with the indicated coordinate vector and $\phi=x^4\theta(r)$. Take a smooth $0\le\theta\le1$ equal to one through radius one and zero from radius two. On the inner ball the first curvature variation is

$$
\mathrm dx^4\wedge\iota_{\partial_4}F
       +x^4\nabla_{A,4}F .
$$

Indeed $\mathrm d_A\iota_{\partial_4}F=\nabla_{A,4}F$ by Bianchi. The second term is anti-self-dual. Reflection of a two-form in the fourth coordinate sends $F$ to $F-2\,\mathrm dx^4\wedge\iota_{\partial_4}F$. On two-forms the Clifford action of this reflection is conjugation by $\gamma^4$. Consequently

$$
\gamma^4\gamma(\mathrm dx^4\wedge\iota_{\partial_4}F)\eta
=-\tfrac12\gamma(F)\gamma^4\eta=-\tfrac12 w .
$$

Only $\mathrm d\phi\wedge\iota_{\partial_4}F$ can act on $\eta$ throughout the cutoff annulus. In the regular frame all three color coefficients of the curvature have a common radial factor. In the angular integral the derivatives of $\phi$ along the first three axes therefore give zero, by oddness of $x^4x^\mu$ for $\mu\ne4$. The angular mean of $\partial_4\phi$ is $\theta+r\theta'/4$. Let $w_t$ continue $w$ in the kernel for $A_t=A+t\phi\,\iota_{\partial_4}F$, without rescaling its value at zero. Since $\gamma(F)\eta=0$, the derivative of $w_t$ drops out. Integrating by parts in $r$ gives the exact derivative

$$
\begin{aligned}
\left.\frac{\mathrm d}{\mathrm dt}
\langle w_t,\gamma^4\gamma(F_{A_t})\eta\rangle_{L^2}\right|_{t=0}
&=-192\pi^2\int_0^\infty\frac{r^3}{(1+r^2)^4}
             \left(\theta+\frac r4\theta'\right)\mathrm dr\\
&=-384\pi^2\int_0^\infty\frac{r^5\theta}{(1+r^2)^5}\,\mathrm dr
\ \in [-16\pi^2,-5\pi^2].
\end{aligned}
$$

The radial integral without $\theta$ is $1/24$ on the half-line and $5/384$ through radius one, by the substitution $r^2/(1+r^2)$. A sufficiently small fixed nonzero real deformation gives a nonzero overlap. On the deformation support $|F_{12}|$ initially has positive minimum, so the parameter can also preserve $|F_{12}|>0$ there. [Exact Clifford and radial calculations](supercurrent_local_spectrum.py)

### Exact modes of the reconstructed cores

The continuations in this calculation can be made on the round $S^4$ obtained by stereographic compactification. In the nonvanishing chirality the round Dirac kernel of the instanton has complex dimension four. The opposite chirality has a gap because its squared Dirac operator is the nonnegative covariant Laplacian plus one quarter of the positive scalar curvature. The remaining curvature term in that chirality vanishes by duality. The adjoint index has magnitude four by the degree-four adjoint Chern character and the zero signature of $S^4$. These facts apply with chiralities interchanged on reversing the charge. A small smooth change of the connection gives a bounded perturbation of the round Dirac operator. A contour enclosing just the original kernel continues its four-dimensional cluster, preserving its chiral ranks. Since the Dirac operator reverses chirality and preserves the cluster, it vanishes there. [Adjoint index and chirality](chiral_pair.md#1-integer-charge-for-the-reconstructed-adjoint) · [Hitchin, *Harmonic Spinors*](https://doi.org/10.1016/0001-8708(74)90021-8)

For clarity on norms at the point at infinity, let $\Omega=2/(1+|x|^2)$ be the stereographic conformal factor. In conformally identified orthonormal spin frames,

$$
\not D_{S^4}(\Omega^{-3/2}w)=\Omega^{-5/2}\not D_{\mathbb R^4}w,
\qquad
\|w\|_{L^2(\mathbb R^4)}^2
=\int_{S^4}\Omega^{-1}|\Omega^{-3/2}w|^2\,\mathrm d{\rm vol}_{S^4}.
$$

The initial $w$ is bounded by $C(1+|x|)^{-4}$. Its round transform extends across the point by testing with a cutoff in a ball of radius $\delta$ there. The cutoff derivative has $L^2$ norm at most $C\delta$ and the round transform is in $L^2$. Elliptic regularity gives a smooth zero mode. Conversely every smooth round zero mode gives a Euclidean zero mode bounded by $C(1+|x|)^{-3}$. Convergence in round $H^1$ implies convergence in Euclidean $L^2$ under this transformation. In a fixed chart about infinity with radial distance $r$, $\Omega^{-1}\le C(1+r^{-2})$. Integrating $\operatorname{div}(x/r^2)=2/r^2$ against the squared norm of a compactly supported test and applying Cauchy–Schwarz gives $\int |w|^2/r^2\le\int|\mathrm dw|^2$ in four flat dimensions. A cutoff and a smooth local frame give the required round bound. The contour resolvent identity bounds changes of the kernel projection from $L^2$ into $H^1$ by $C\|\Delta A\|_\infty$ in the round metric, using the elliptic graph norm on the fixed contour.

Choose a finite inner ball in each core containing as much of its normalized mode's Euclidean squared norm as desired. Then cut the connection off in its exterior singular gauge on a much larger annulus of radius $R'$, retaining its clutching map. There $|A|\le C|x|^{-3}$ and $|\partial A|\le C|x|^{-4}$. Consequently the change of round potential has supremum at most $C/R'$ and the change of curvature has Euclidean $L^2$ norm at most $C/(R')^2$. The preceding gap and contour argument keeps an exact mode with the specified row overlap and inner-ball mass. The deformation in the second core has fixed compact support before this operation.

Sample each of these two fixed connections on $\mathbb R^4$ using a mesh $1/m$ for a sufficiently large **fixed** integer $m$. Use the exterior frame in the flat collar and beyond. Craig's polar identification takes the reconstructed potential to the original uniformly on compact sets, with curvature convergence there in $L^2$. The comparison is exactly flat in the common exterior frame beyond the reconstruction radius. Thus it also gives round supremum convergence of the potentials and Euclidean $L^2$ convergence of the curvatures. The round contour retains both exact modes and their nonzero overlaps. On each chosen inner ball the original $|F_{12}|$ has a positive minimum. The fundamental plaquette expansion with uniform remainder $C/m^3$ gives a strictly positive lower bound on $\sqrt{s_{12}}$ throughout that ball, with a one-cell margin, for the chosen mesh. Dilate the samples to unit cells. Under this dilation both curvature and a unit $L^2$ spinor acquire the factor $m^{-2}$, so all the overlap integrals persist. Each reconstructed connection is flat in the exterior of a **fixed** number of cells. [Smooth sampling in the polar frame](smooth_gauge_force.md#1-curvature-and-parameter-derivative-in-one-cell) · [Local topological templates](local_sector_comparison.md#4-a-fixed-box-changes-the-charge-while-retaining-its-exterior)

### Placement on the torus and the two projections

Put the templates at lattice centers tending to $x_f,x_h$, keeping their exterior frames. Their charges sum to zero. Choose a third physical cube whose closure misses both supports, away from fixed neighborhoods of the two centers. On its interior, in the exterior frame, set the links along axis one to $\exp[c_0g(-1)^{n_2}T_3]$, where $n_2$ is the integer site coordinate along axis two and $c_0>0$ is fixed. Take the other exterior links to be the identity, including links crossing the boundary of this cube. Each interior $12$ plaquette has deviation $2|\sin(c_0g/2)|$ and there are at least $cV$ of them. All plaquettes outside the templates have deviation at most $Cg<\sqrt g$ for large $N$. The two-sided plaquette comparison therefore gives $cVg^2\le S_g\le CVg^2$ and all cells selected by $\chi$ lie in fixed enlargements of the cores. Every cell of the two chosen inner balls is selected for sufficiently large $N$. The two physical curvature rows have bounded norms since only the corresponding fixed template meets each test, with the reconstruction margin. [Plaquette comparison](plaquette_coercivity.md) · [Upper action bound](charge_one_background.md#6-the-same-concentration-on-admissible-lattices-of-bounded-matched-action)

Cut each exact Euclidean mode off at radius $R_N=c_1N$ in cell coordinates with a cutoff equal to one up to $R_N/2$ and gradient at most $C/R_N$. Choose $c_1>0$ small enough that the two cutoff balls are disjoint and miss the third cube. The $C(1+|x|)^{-3}$ bound gives squared norm outside $R_N/2$ at most $C/R_N^2$. After normalization the resulting unit trial $\psi_N$ satisfies

$$
\|\not D_f\psi_N\|_2\le C R_N^{-2},\qquad
\ell\|\not D_{\rm phys}\psi_N\|_2\le C/N .
$$

The second norm uses unitary conversion of the spinor to physical coordinates. On invertible fields the spectral theorem gives $\|(1-P)\psi_N\|_2\le C/\sqrt N$. In those same cell coordinates the physical test $v$ becomes $h(ay)F_{12}^{\rm cell}\gamma^1\gamma^2\eta$ or $h(ay)\gamma(F^{\rm cell})\eta$, while $u$ uses the **physical** derivative $(\partial_4 f)(ay)$ times $\gamma^4\gamma(F^{\rm cell})\eta$. These identities follow from the unitary factor $a^2$ for a spinor test and the factor $a^{-2}$ for physical curvature. On the fixed cores the profiles converge uniformly to $h(x_h)$ and $\partial_4 f(x_f)$.

For the appropriate row $v$ and its mode, let $\mathbf1_{\rm in}$ denote the indicator of the chosen inner ball. The lower bound follows from

$$
\|\chi_h P v\|_2
\ge |\langle\psi_N,v\rangle|
 -\big(\|(1-P)\psi_N\|_2+
       \|(1-\mathbf1_{\rm in})\psi_N\|_2\big)\|v\|_2 .
$$

Indeed $\mathbf1_{\rm in}\le\chi_h$ and $\|\psi_N\|_2=1$. The first term has a positive lower limit for both spectators. The inner balls were chosen large enough, before the outer cutoff and sampling, to make the second tail smaller than one quarter of the limiting overlap divided by a common upper bound on the row norms. Such a bound follows from the $L^2$ curvature of the two initial cores and its convergence under cutoff and sampling. The same argument for $u$ uses the nonzero overlap of the deformed anti-instanton. This proves both inequalities at invertible fields sufficiently near the constructed links. In taking neighborhoods at each $N$, first retain the strict plaquette margins, the norm and overlap bounds, and the cell Dirac residual bound $2C/N^2$ by continuity in the polar frame. This argument for the spectral cutoff allows eigenvalues at its upper endpoint.

To verify that these neighborhoods meet the original massless support, turn off the oscillating links continuously. Dilate the underlying smooth, exterior-flat templates from their fixed cell sizes to small disjoint fixed **physical** sizes with centers at the same vertices. Sample along this path. Integrating curvature over a unit plaquette bounds its deviation by the supremum of the cell curvature, which decreases under dilation from the sufficiently fine initial mesh. At its far end this is a smooth connection on a trivial $SU(2)$ bundle. Enclose the two cores and a joining arc in a four-ball and trivialize inside it. The exterior transition on its boundary has degree zero in $\pi_3(SU(2))$ because the two clutching degrees add to zero. Its null homotopy extends a global frame. In physical coordinates the two centers can first be moved to $x_f,x_h$ at this fixed scale in a smooth bounded family. Join the resulting connection to the static invertible sample by interpolating the two smooth potentials in a global frame. This compact smooth part of the path has uniformly bounded physical curvature, hence admissible samples for large $N$. Vertex frame changes can be joined in the connected site gauge group. The whole path lies in the component containing an invertible sample.

At fixed $N$ the normalized finite site Pfaffian is real analytic in link coordinates on this component. Locally use the analytic finite paths, polar square roots and contour in the reconstruction. In a polar frame relative to the given field the Dirac variation is bounded Clifford multiplication; the gapped fine inverse varies by a Neumann series. Parallel transport in the site average varies by its convergent ordered integral series. This proves real analyticity in the **links** and needs only smooth spatial weights. The Pfaffian is nonzero at the static sample, hence its zero locus has empty interior in the connected component. Each constructed neighborhood contains an open set with positive Haar measure, positive massless weight and all the stated estimates. For a fixed physical cube about either center disjoint from the third cube, its total plaquette sum is bounded uniformly because the template has fixed support. The neighborhoods can retain a slightly larger fixed bound $M$. This proves the asserted application of §1. [Site factor and analytic continuation](massless_partition_bound.md#2-a-holomorphic-site-pfaffian-on-radial-lines-of-link-logarithms)

## 3. The high-energy part of each measured curvature row on the original probability

For each row $w=u,v$ of §2 take a fixed open cube inside its respective test region on which $|\partial_4 f|$ or $h$ has positive lower bound. Write $\mathbf1_{\rm cube}$ for its position multiplier and retain the preceding indicator $\chi$ of large-plaquette cells. For $b\ge0$ in **cell energy units** put $P_b=\mathbf1_{[0,b]}(a|\not D_{\rm phys}|)$. For each $D_*>0$ there are $b_0,c,C>0$, independent of $N$, and a single event on which **both rows and both spectator choices** satisfy

$$
cVg^2\le
\|\mathbf1_{\rm cube}(1-\chi)(1-P_b)w\|_2^2,\qquad
\|w\|_2^2\le CVg^2,\qquad 0\le b\le b_0 .
$$

For all sufficiently large $N$ the complement has $\mu_N$ probability at most $e^{-D_*V}$, and $\mathbb E_{\mu_N}[\mathbf1_{\rm complement}|\mathcal I|^p]\le e^{-D_*V}$ for $0\le p\le2$. The proof gives the same last estimate for a fixed pair of polynomially bounded curvature tests with a position multiplier and a spectral projector inserted on either side of a single inverse. Constants can depend on the tests, $K$, the cubes and $D_*$. Here $b_0/a$ is a physical energy.

**Local row derivative.** Convert $w$ unitarily to cell coordinates. It has the form $k(ay)W(y)$, with $k=h$ or $k=\partial_4 f$ and $W$ respectively $F^{\rm cell}_{12}\gamma^1\gamma^2\eta$, $\gamma(F^{\rm cell})\eta$ or $\gamma^4\gamma(F^{\rm cell})\eta$. For each such row, at the identity there is a variation of one link in a unit Pauli direction for which its factor $W$ has a nonzero derivative of the form $T_i W_e(y)$. Here $W_e$ is a smooth compactly supported spinor, independent of the choice of Pauli generator $T_i$. Equivariance at the identity gives the scalar action on color. Existence follows by applying all link derivatives to affine abelian input of constant $12$ curl: the linearized reconstructed curvature reproduces this two-form, and each of its stated spinor contractions is nonzero. At a fixed point only finitely many link derivatives enter. The derivative for a single link has fixed spatial support by the local reconstruction. [Affine reproduction](plaquette_coercivity.md) · [Craig's projector and frame](https://arxiv.org/html/2610.09093v1#A1.SS2)

In the flat frame set $\phi=-\not\partial W_e$. It is nonzero, since $\not\partial^\dagger\not\partial=-\Delta$ has no nonzero compactly supported smooth null vector. Place $\phi$ in each of the three Pauli directions in a fixed box containing its support with a margin. At a fluctuating field use the local tree gauge omitting $e$ and the polar frame there to define the three test spinors $\phi_i$, extended by zero outside the box. Measure the three real components $\operatorname{Re}\langle\not D_f\phi_i,w\rangle$. At flat links and constant profile $k$ their derivative in the three independent Pauli coordinates of $e$ is the scalar matrix $k\|\not\partial W_e\|_2^2\mathbf1_3$. Indeed $W=0$ at the identity, and

$$
\langle\not\partial(-\not\partial W_e),W_e\rangle
=\|\not\partial W_e\|_2^2 .
$$

In each translated box the change of $k(ay)$ from its value at the center is bounded by $Ca$. The derivative therefore differs from the scalar matrix at that center by a term of norm at most $Ca$. On all boxes with plaquette deviations below a fixed sufficiently small threshold, the local tree logs are small by their fixed plaquette fillings. The link derivative stays uniformly within half the smallest singular value of the flat scalar matrix, by smooth local reconstruction. In comparing values at two choices of $e$, the tree frames at the lattice vertices depend only on the other links. The reconstructed polar frame and $\not D_f\phi_i$ are differentiated as part of the measurement. In the common small log ball the straight segment argument gives a uniform inverse Lipschitz bound. Thus conditional Haar volume for this small-plaquette condition and a measurement of length at most $t g$ is at most $C(tg)^3$. Norms of the measurements and their small-ball conditions are invariant under vertex gauge changes; a change of local root frame rotates the color triple.

**Many disjoint tests.** Pack $n\ge c_{\rm cube}V$ translated boxes into the physical test cube with disjoint enlarged neighborhoods. Use the rooted Haar coordinates with vertical direction different from that of $e$. Keep the chosen horizontal edges away from the closing and base layers, and space them so their two adjacent vertical plaquettes form disjoint pairs. If $H_t$ is the horizontal link at layer $t$ in its column, the two independent plaquettes are $H_{t-1}H_t^{-1}$ and $H_tH_{t+1}^{-1}$. Change coordinates to the first and their product. This is a product Haar change, and with the product fixed varying the first changes only $H_t$. The squared deviation of the product is at most twice the sum of the two squared deviations. Coercivity supplies an independent comparison probability with densities proportional to $e^{-c s/g^2}$ in all the new coordinates, for a smaller fixed $c>0$. Relative to this comparison the massless density, also after inserting the bounded-by-$e^{CV}$ unnormalized numerator of §1, costs at most $e^{C_K V}$. Conditionally, each distinguished link has density at most $C/g^3$ relative to Haar and these links vary independently. The cost of small plaquettes and small measurements on any $j$ specified boxes is at most $(Ct^3)^j$ before the common density comparison. [Two-plaquette change of coordinates](plaquette_distribution.md#3-lower-bound-for-the-curvature-actually-seen-by-the-gluino)

The event $S_g>B Vg^2$ costs at most $e^{-(D_*+2)V}$ in each of the preceding absolute integrals when $B$ is large enough. Retain half the action exponential on this event and compare the rest at coupling $\sqrt2g$ as in §1. On its complement at most $C B Vg$ of the enlarged boxes contain a plaquette with $\sqrt{s_p}>\sqrt g$, by the disjoint neighborhoods and coercivity. For large $N$ these are fewer than $n/4$. All remaining boxes meet the fixed chart threshold, and the support of each $\not D_f\phi_i$ in them lies in $\{\chi=0\}$. The neighborhoods include the boxes defining $r_Q$ for every cell meeting the tests. If fewer than $n/4$ remaining measurements exceed $t g$, at least $n/2$ boxes meet both smallness conditions. Their event has absolute integral at most $e^{C_KV}2^n(Ct^3)^{n/2}$, below $e^{-(D_*+2)V}$ for a sufficiently small **fixed** $t>0$. Intersect the resulting events for the three row types, increasing the rates to absorb this finite union.

**Projection.** Retain the good boxes with measured length above $tg$. The square root of the sum of squares of the three complex measurements in these boxes is at least $c'g\sqrt V$. The map taking coefficients to the corresponding linear combination of the $\phi_i$ has bounded norm by their disjoint box supports and three fixed test norms per box. The same map with columns $\not D_f\phi_i$ is bounded uniformly by the local frame bounds on good boxes. On the low projector use $\not D_f^\dagger=-\not D_f$ and $\|\not D_f P_b\|\le b$. On its complement keep the position restriction, since all the columns are supported there. These two bounds give

$$
c'g\sqrt V
\le C_1 b\|w\|_2+
C_2\|\mathbf1_{\rm cube}(1-\chi)(1-P_b)w\|_2 .
$$

Finally $\|w\|_2\le C\|F\|_2\le C\sqrt{S_g}\le C_3g\sqrt V$ on the same event. Taking $b_0=c'/(2C_1C_3)$ proves the theorem.

In fact the lower bound holds with $1-P_b$ replaced by $P_B-P_b$ for a fixed finite $B>b_0$, after reducing $c$. In cell units the product rule gives $\|\not D_f w\|_2\le C(\|\nabla^0 F^{\rm cell}\|_2+a\|F^{\rm cell}\|_2)\le C'\sqrt{S_g}$. The first spatial derivative of the unshifted curvature obeys the integrated plaquette estimate by the local tree bounds. Thus $\|(1-P_B)w\|_2\le C'g\sqrt V/B$ on the same event. Choose $B$ so the subtracted norm is at most half the preceding lower norm. This places an order $Vg^2$ squared norm of **each prescribed row** inside its own small-plaquette region at physical energies between $b_0/a$ and $B/a$. The signed propagator still requires the relative low-energy matrix elements. [Integrated curvature derivatives and the constant-profile band](electric_curvature.md#3-spectral-weight-of-the-physical-curvature-spinor) · [Separated spectral identity](separated_gluino_spectrum.md#4-moving-the-curvature-derivative-onto-the-physical-test)

This band estimate holds for **all external spinor polarizations simultaneously**, including both chiralities. In the affine $12$ test the three row maps act by $\gamma^1\gamma^2$, $\gamma^1\gamma^2$ and $\gamma^4\gamma^1\gamma^2$, respectively, up to their nonzero real profile factors. All are invertible on the four spin components. Among the finitely many links entering this affine test at an interior point, $\max_e\|\not\partial W_e(\eta)\|_2$ therefore has strictly positive minimum on the compact unit sphere of $\eta$. Otherwise at some unit $\eta$ all these compactly supported spinors would have zero flat Dirac derivative and hence vanish. The chart radii, conditional Haar constants and measuring norms above can consequently be taken uniform in $\eta$. Apply the argument to a fixed finite net on the unit sphere. On $S_g\le BVg^2$, changing $\eta$ by a vector of norm $\delta$ changes any projected, position-restricted row by at most $C\delta g\sqrt V$. Choose the mesh once so this loss is below half of the lower norm, and absorb the finite union into the prescribed exponential rate.

## 4. Concentration with extensive plaquette energy in every physical cube

The lower bounds $\|\chi_f P u\|_2,\|\chi_h P v\|_2\ge c$ of §2 also occur on open sets of positive massless probability with $\|u\|_2^2$ and each $\|v\|_2^2$ between $cVg^2$ and $CVg^2$. The number of large-plaquette cells stays bounded. In **every fixed physical cube** of positive side the remaining plaquette sum after deleting any $o(V)$ base sites is at least $c_{\rm cube}Vg^2$ for sufficiently large $N$. Thus imposing extensive local plaquette energy on both supports still permits concentration of the two projected rows.

Use the two fixed templates of §2. In cell coordinates keep a ball of radius $4R_N$ free of additional links about each core, now taking $R_N=N^{7/8}$. Outside these balls fill a fixed-spacing grid with the following groups of links, dropping groups intersecting a ball or crossing the seam of the grid. All the added links belong to the same subgroup generated by $T_3$. For a single edge $e$ replace the identity by $\exp(gT_3)$. Its reconstructed curvature has fixed support and takes values in the $T_3$ direction. Indeed the short transports and projectors preserve the neutral line of the adjoint, on which the reconstructed frame is the flat copying frame and the induced connection is trivial. In this parallel color frame the curvature of the connection is abelian. Replacing the pulse by $\exp(-gT_3)$ reverses every curvature component exactly, by conjugation with a fixed $SU(2)$ element sending $T_3$ to $-T_3$. Translations copy the curvature profile. When the reconstruction neighborhoods are disjoint, the profiles simply occupy their individual supports.

Take eight such pulses in one group, displaced in the first spatial direction by the eight subset sums of $L,2L,4L$ for a fixed integer $L$ larger than twice the reconstruction diameter. At each displacement give the pulse the sign $(-1)^{j}$ for a subset of size $j$. A larger fixed grid period separates different groups. Include the edge directions used to obtain the three nonzero flat derivatives in §3, in a repeating pattern with positive density of each type. Each pulse induces a fundamental plaquette deviation $2|\sin(g/4)|$ on an incident plaquette. Each fixed physical cube therefore contains at least $c_{\rm cube}V$ distinct such plaquettes, since the discarded holes have volume $O(R_N^4)=o(V)$ and the grid boundary costs $O(N^3)$ cells. A deleted site removes at most six based plaquettes. On the chosen profile subcubes, at least $cV$ pulses also have cell $L^2$ row norm at least $c'g$, by the nonzero first derivative in §3 and the profile lower bound. Disjointness gives the lower bounds on the total row norms. Admissibility, the upper bounds, and the count of large plaquettes follow from the upper plaquette comparison and the fixed template volumes.

**Projection of the added curvature.** Let $w_{\rm osc}$ be the contribution from the groups to any one of the three cell rows, and $w_0$ the sum formed from just the first, positive pulse of every group. On the exterior neutral line write $T_s q(y)=q(y-s e_1)$ for scalar translation in the first spatial direction, with $s$ in cells. The physical scalar profiles depend only on time. Consequently in this frame the exact expression, extended by zero inside the holes, is

$$
w_{\rm osc}=(1-T_L)(1-T_{2L})(1-T_{4L})w_0=\partial_1^3 Z,\qquad
Z=\int_0^L\int_0^{2L}\int_0^{4L}T_{s+t+v}w_0\,\mathrm dv\,\mathrm dt\,\mathrm ds .
$$

Drop a bounded extra grid margin around the balls so that all the translated supports and connecting segments stay at distance at least $3R_N$ from both centers. One has $\|Z\|_2\le8L^3\|w_0\|_2\le Cg\sqrt V$. This identity concerns the curvature in the original Dirac operator and both of the original sources.

For any unit spinor $\xi$ in the range of $P_b$ from §3, its neutral component in the exterior satisfies $\not\partial^j\xi_{\rm neutral}=(\not D_f^j\xi)_{\rm neutral}$ there. The right side has norm at most $b^j$ on this domain. Nested cutoffs vanishing near the two centers give

$$
\|\partial_1^3\xi_{\rm neutral}\|_{L^2(\operatorname{supp}Z)}
\le C\sum_{\substack{j=0,\ldots,3\\\text{derivative orders}}}
 R_N^{j-3}\|\not\partial^j\xi_{\rm neutral}\|_{L^2(\text{exterior of the }R_N\text{ balls})}
\le C'(R_N^{-1}+b)^3 .
$$

For one derivative use $\|\mathrm d(\zeta q)\|_2=\|\not\partial(\zeta q)\|_2$ for a scalar-cutoff spinor in the parallel exterior frame, extended by zero. Take $\|\mathrm d\zeta\|_\infty\le C/R_N$. Iterate on three nested domains using that ordinary spatial derivatives commute with the flat Dirac operator. This proves the estimate uniformly on the punctured periodic torus. Integration by parts against $Z$ and the supremum over $\xi$ give

$$
\|P_b w_{\rm osc}\|_2\le Cg\sqrt V(R_N^{-1}+b)^3
                 \le C'g N^{-5/8},\qquad b\le2N^{-3/2}.
$$

For a core trial cut at $R_N$, the cell residual is at most $C/R_N^2$. At $b=N^{-3/2}$ its norm outside the low projector is at most $CN^{-1/4}$. The core part of each row still has bounded norm, so the inner-ball proof of §2 applies to it. The last display controls the entire added part after projection. In particular, for each of the three rows $w$ on invertible fields in the construction,

$$
c\le\|\chi P w\|_2\le\|P w\|_2\le C,\qquad
\frac{\langle Pw,\chi Pw\rangle}{\|Pw\|_2^2}\ge c^2/C^2 .
$$

This is the gluino mass fraction of the normalized vector selected by the actual curvature row in the vanishing physical energy window.

For the open sets, separate the added row from the core by smooth scalar spatial cutoffs on the torus, equal to one on the added supports and zero on both templates. At each fixed $N$ choose $N^{-3/2}<b'<2N^{-3/2}$ outside the reference cell spectrum. The projection through $b'$ including zero, the curvature rows and the split rows vary continuously near that field. The upper bound on the added row through $b'$ persists with error less than $gN^{-5/8}$, and bounds its projection through $N^{-3/2}$ there. The core residuals and the other strict margins persist after shrinking this neighborhood. Turning off the disjoint abelian pulses gives the admissible path of §2, hence an open subset of invertible fields of positive original probability. Fixing a physical cube away from the cores, the reference links preserve the color $T_3$ there. Neighborhoods can also be taken so small that the mean squared link error for a parallel color is at most $N^{-2}$ on that cube. The [parallel-color Haar estimate](local_color_direction.md) then bounds their absolute separated Ward weight even though their plaquette energy is extensive. A bound on the typical signed inverse pairing still requires information on the relative projections of the two sources.

**The signed matrix element on these fields.** Given any $M>0$, use groups with the $2^q$ subset sums of $L,2L,\ldots,2^{q-1}L$ for a fixed integer $q$ with $7q/8>M+2$. Keeping a larger fixed grid period preserves the positive density and disjointness of the groups. Use $q$ nested exterior cutoffs in the proof above. For any fixed $H>0$ the same proof, now with $q$ spatial derivatives, gives

$$
\|P_b w_{\rm osc}\|_2\le C_{q,H}g\sqrt V(R_N^{-1}+b)^q
\le C'_{q,H}g N^{2-7q/8},\qquad 0\le b\le 2H(\log N)/N .
$$

Writing $u_{\rm core},v_{\rm core}$ for the portions of the rows in the core cutoffs, let $s$ again be the smallest cell singular value on the invertible fields. On open sets with all the preceding concentration properties the actual separated matrix elements satisfy

$$
\min(1,Ns)\,
\big|\langle u,\not D_{\rm phys}^{-1}v\rangle
     -\langle u_{\rm core},\not D_{\rm phys}^{-1}v_{\rm core}\rangle\big|
\le C_M N^{-M}.
$$

Both inverses here use **all** the original links. To prove the bound, apply the finite-propagation formula at the physical support distance of $u,v$, also to the core rows whose supports are contained in the originals. At a cell threshold $b=H(\log N)/N$ choose $H$ large enough that the error of each filtered sum is at most $N^{-M}$ times a constant. This follows from the exponential filter tail and the polynomial bounds on the four test norms. Inside this window the norm of the filtered physical inverse is at most $a/s$ and it commutes with $P_b$. Expanding the difference leaves one or two added rows. Each projected core row has bounded norm and each projected added row satisfies the preceding estimate, so multiplying by $\min(1,Ns)$ costs at most the fixed physical length $\ell$ times their products. Continuity at an endpoint between $b$ and $2b$ gives the same result in a sufficiently small neighborhood exactly as for the lower cutoff. This establishes the estimate for either spectator, including arbitrary changes of the exterior inside that neighborhood. Removing the factor for arbitrarily small $s$ requires control of the inverse-weighted integral. [Physical finite-propagation and filter formula](separated_gluino_spectrum.md#1-exact-identity-at-a-positive-separation)

**Both chiralities on one set of links.** The two overlaps in §2 are scalar multiples of the unit spinor norm squared, including the first derivative on the deformed core. This follows from the Clifford identities there before evaluating a polarization, with the cross-coordinate terms integrating to zero. Contour projection acts linearly on the two-dimensional space of trial modes parameterized by $\eta$. The small-deformation remainder, outer cutoff, sampling and trial residual estimates are uniform on its unit sphere, by finite dimensionality. For positive chirality interchange self-dual and anti-self-dual cores. Reflection of the fourth coordinate interchanges the dualities and $\gamma^4$ interchanges the chiralities. The reflection formula in §2 again gives the coefficient $-1/2$ relative to the squared norm of the undeformed mode.

Place one core of each charge at two distinct spatial centers in the spectator ball, and one deformed core of each charge at two distinct centers in the force ball. At each end take the centers at the same time, and keep all four centers at positive physical separations. The total charge is zero. Each trial tests its own core, and the combined core row norm is bounded. The exterior estimates use four holes of total volume $o(V)$ and the same nested cutoffs. Repeat each of the finite edge types from the compact-sphere argument in §3 at positive density in the added groups to obtain the extensive row norm for all polarizations. For a general external spinor the positive and negative input chiralities give orthogonal output chiralities in either row. Both $P$ and the position multipliers preserve that orthogonality. The two squared lower bounds therefore add. This proves the projected mass-fraction bounds for every unit external spinor on the **same** positive-probability open sets. The signed inverse estimate holds there for each matrix component.
