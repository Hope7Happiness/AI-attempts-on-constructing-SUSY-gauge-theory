# Weak coupling of the full periodic massless gauge integral

Fix the number $N\in3\mathbb N$ of fine cells per direction, write $V=N^4$, and take the bare coupling $g$ to zero. Let $Z_0(g)$ be the original integral with normalized fundamental link Haar measure, the matched gauge action $S_g/g^2$, the fixed fundamental admissibility threshold, and the exactly massless adjoint Majorana weight in the cell heat scheme. Both theta angles vanish. Craig's smooth adjoint interpolation supplies the Dirac operator, and Witten's prescription gives its oriented weight through kernels. Both refer to the same periodic gauge field. [Original normalization](sector_normalization.md) · [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS2)

Let $H_g^\perp$ be the Hessian of the **unit-coupling** gauge action at the identity on mean-zero links orthogonal to lattice gradients, in the site and Pauli inner products. The subscript on this Hessian is the project's gauge label. It is independent of the bare coupling. Its real dimension is $d=9(V-1)$. Write $s(k)$ for the scalar nearest-neighbor Laplacian symbol and $\mathcal W_{\rm reg}(\mathbf1)>0$ for the vacuum Majorana factor with the twelve constant spinors split off in the orthonormal constant-site frame, including the original Pfaffian denominator. Then

$$
\lim_{g\downarrow0}\frac{Z_0(g)}{g^{9V}}
=\frac{512\sqrt2\,\pi^{13/2}(2\pi)^{d/2}}{(16\pi^2)^{3V+1}}\,
 \frac{\mathcal W_{\rm reg}(\mathbf1)}{\sqrt{\det H_g^\perp}}
 \left(\prod_{\substack{k\ne0\\\mathrm{lattice\ momenta}}}s(k)\right)^{3/2}.
$$

Each momentum runs once over the $N^4$ reciprocal-lattice representatives. The sixteen central holonomy choices have equal limiting probability $1/16$ in disjoint fixed neighborhoods containing one central flat orbit each and no others of the sixteen. All nonconstant fluctuations are integrated. [Gauge Hessian](gauge_block.md#3-gauge-invariant-action) · [Definition of the vacuum Majorana factor](vacuum_gauge_integral.md#3-the-first-nonzero-term-of-the-conditional-integral)

## 1. The measure at a central flat orbit

Divide by site gauge transformations equal to one at a chosen root. Each orbit has a unique rooted tree representative, and the normalized Haar measure of the removed group is one. The resulting dimension is $3(3V+1)=d+12$. A flat field has four commuting $SU(2)$ cycle holonomies. If they all belong to the center, each is $+1$ or $-1$. Multiplication by the corresponding flat seam signs preserves all plaquettes, adjoint links and Haar measure. It suffices to compute at the identity. [Tree coordinates](sector_normalization.md#1-independent-plaquette-variables-for-the-haar-integral) · [Center change of variables](center_axial_response.md)

In a neighborhood of this orbit write the links, up to the rooted gauge transformation, as $\exp(A_\mu+Y_\mu(x))$ in direction $\mu$ at site $x$. The four rows of $A$ are the constant link logarithms in the Pauli basis. The link array $Y$ belongs to the $d$-dimensional space of $H_g^\perp$. These coordinates exist by the inverse function theorem. At zero the differential of the parametrization has the three mutually orthogonal ranges of constant links, transverse mean-zero links and gradients. A rooted gradient has zero kernel. The rooted action is free and compact. Shrinking the slice makes the parametrization one-to-one on its saturation, since any sequence of additional identifications approaching the orbit would have a subsequence limiting to an element fixing the reference.

Use Lebesgue measure on the twelve entries of $A$ and any orthonormal coordinates on $Y$. The density of the quotient in this chart is smooth, with value at the origin

$$
(16\pi^2)^{-(3V+1)} V^6(\det\Delta_{\rm root})^{3/2},
\qquad
\det\Delta_{\rm root}=V^{-1}\prod_{\substack{k\ne0\\\mathrm{lattice\ momenta}}}s(k).
$$

Here $\Delta_{\rm root}$ is the graph Laplacian with its root row and column deleted. In the Pauli generators $T_i=-\mathrm i\sigma_i/2$, normalized Haar density at the zero logarithm is $1/(16\pi^2)$, from the unit three-sphere measure with polar angle $|A_\mu|/2$. The $4V$ edges supply this density and the $V-1$ normalized site rotations divide it out. The twelve constant columns have norm $\sqrt V$. In each color the rooted gradient Gram matrix is $\Delta_{\rm root}$. The scalar Laplacian has normalized kernel vector $V^{-1/2}(1,\ldots,1)$, so its adjugate gives the displayed cofactor.

At constant links every nonzero lattice momentum has zero first derivative of the action by translation invariance. The Hessian on $Y$ is strictly positive at zero and remains uniformly positive on a sufficiently small chart at this fixed $N$. Taylor expansion in $Y$ gives

$$
 S_g(A,Y)\ge S_g(A,0)+c_N\|Y\|^2 .
$$

For a rescaled real $4$-by-$3$ matrix $X$ and transverse array $Y$ in bounded sets, the constant-link curvature and the constant-spinor Schur derivative give

$$
\begin{aligned}
\lim_{g\downarrow0}g^{-2}S_g(\sqrt g X,gY)
 &=\tfrac12(Y,H_g^\perp Y)
   +\tfrac V4\big[(\operatorname{tr}X^TX)^2-\operatorname{tr}((X^TX)^2)\big],\\
\lim_{g\downarrow0}g^{-3}\mathcal W(\not D_f[\sqrt g X,gY])
 &=4\mathcal W_{\rm reg}(\mathbf1)\det(X^TX).
\end{aligned}
$$

The notation inside the weight refers to the same chart of exponential links. The first formula uses the quartic coefficient $V\sum_{\mu<\nu}\|[X_\mu,X_\nu]\|^2/2$, with the sum over the orthonormal two-form components. For the second formula the twelve constant spinors have effective matrix $\sqrt g\,d(X)$ to first order in $\sqrt g$, with $d(X)=\gamma^\mu\operatorname{ad}X_\mu$ in the Euclidean Clifford frame. Its normalized Majorana Pfaffian is $4\det(X^TX)$. The complementary factor is continuous and positive at the origin. These limits include rank-deficient $X$. [Constant curvature and Dirac variation](constant_quartic.md) · [Normalized Pfaffian](zero_mode_quantum.md#1-the-pfaffian-and-the-partition-function)

## 2. Integration along the nearly commuting directions

Partition the chart by the choice of a row of $A$ with maximal length $r$, breaking ties in a fixed order. For $r>0$ let $n$ be its unit color direction. Resolve the other three rows into components along $n$ and perpendicular to $n$. Denote the six perpendicular real coordinates by $z$. The four parallel rows give a commuting reference at distance $|z|$ from $A$. Each of the three remaining parallel coordinates has absolute value at most $r$ and $|z|\le\sqrt3 r$. After integrating the parallel coordinates and direction of the longest row in an upper bound, Lebesgue measure costs at most $C r^5\,\mathrm dr\,\mathrm d^6z$. This is the $r^2$ spherical Jacobian of that row and a factor at most $(2r)^3$ for the other three parallel coordinates.

On constant links the fundamental commutator distance is twice the product of the two half-angle sines and the sine of the angle between their Pauli directions. Global plaquette coercivity applied just to pairs involving the longest row yields, throughout a sufficiently small chart,

$$
 S_g(A,Y)\ge c_N\big[r^2|z|^2+\|Y\|^2\big].
$$

Set $w=|z|+\|Y\|$, the size of the perturbation of that commuting connection. Write $s$ for the least singular energy of the reconstructed Dirac operator in **cell** units. Throughout the chart, on the invertible fields,

$$
\begin{aligned}
\mathcal W(\not D_f)&\le C_N(r+w)^2 w^4,\\
\mathcal W(\not D_f)/s&\le C_N(r+w)^3 w^2,\qquad
\mathcal W(\not D_f)/s\le C_N s(r+w)^4 .
\end{aligned}
$$

To prove these bounds, first split off the twelve vacuum constant spinors. The complementary Dirac gap is positive throughout the chart after shrinking it at fixed $N$. The finite-rank relative determinant and the Schur factorization bound the weight by a constant times the product of the squares of the first three quartet energies. Each of the three energies is at most $C_N(r+w)$ by a bounded perturbation of the vacuum operator. The same statements follow by min–max and the site Pfaffian. [Quaternionic Schur factorization](flat_gluino_spectrum.md#1-compression-at-a-flat-connection)

At the commuting reference of size $r$ the neutral color has four constant spin zero modes. The gap on their complement is at least $c_N r$. In a parallel frame on the cover its Fourier momenta are neutral reciprocal momenta or charged momenta shifted by the four Cartan components. Choose the chart small compared with the first reciprocal momentum. The charged zero-momentum norm is the length of the four parallel components, at least $r$. In a smooth real adjoint frame identifying nearby bundles with this reference, the Dirac perturbation is Clifford multiplication by the change in connection, of norm at most $C_N w$. One can use the flat polar frame in the original cell interpolation smoothly throughout the central chart. For $P$ the neutral constant projection at the reference, $P(\not D_f-\not D_{\rm ref})P=0$ exactly. Indeed the color connection change is skew and has zero matrix element from $n$ to $n$ pointwise. This holds also in a frame where the reference neutral unit section varies with position.

For $w<c_N' r$ the complementary inverse is bounded by $C_N/r$. Eliminating the complement gives a neutral Schur matrix of norm at most $C_N w^2/r$. Its graph lift to the full spinor space has norm at least one on unit input, giving $s\le C_N w^2/r$. When $w\ge c_N'r$, use $s\le C_N(r+w)$ from the vacuum estimate. Together these give $s\le C_N w^2/(r+w)$ off the origin. Insert this bound for the first quartet and the vacuum estimate for the other two in the product. Keeping one first energy unevaluated in the last inequality proves all three displays. [Plaquette coercivity](plaquette_coercivity.md) · [Continuum and site singular energies](physical_dirac_resolvent.md#3-a-deterministic-bound-on-the-lowest-periodic-quartet)

For $M\ge1$, the central-chart integral with $M\sqrt g\le r\le r_0$ is bounded by

$$
C_N g^{d+10}\int_{M\sqrt g}^{r_0}r^{-3}\,\mathrm dr
\le C_N\,g^{d+9}/M^2 ,
$$

where an empty interval contributes zero. Indeed, under the displayed Gaussian upper bound for the action exponential, put $Y=gY'$ and $z=(g/r)z'$. Their Jacobian is $g^d(g/r)^6$. In moments $r+w$ costs at most $C_Nr$ times a polynomial in the rescaled variables, and $w$ costs at most $C_Ng/r$ times such a polynomial. Here $g\le r^2$ and $r_0\le1$. Multiplication by $r^5$ gives the integral above. At $r\le M\sqrt g$ the cruder bound $\mathcal W\le C_N(r+\|Y\|)^6$ suffices for dominated convergence in $\sqrt g X,gY$, using the Gaussian in $Y$. Letting $M$ grow proves tightness through the commuting directions.

## 3. Regular flat holonomies and the partition coefficient

Off the sixteen central orbits the flat locus in the rooted quotient is smooth of dimension six. The common Cartan axis gives two directions and the four holonomy angles give four. The simultaneous sign identification is locally free there. The kernel of the linearized plaquettes equals its tangent. To see this, use the cochain complex of the flat covariant differences on lattice vertices, edges and plaquettes. At a flat field the commuting shifts have simultaneous characters. The differential on each Fourier and color character is exterior multiplication by the covector of its four shift eigenvalues minus one. When this covector is nonzero, contraction with its metric dual divided by its squared length gives a contracting homotopy. Only the neutral constant character survives in degree one, giving dimension four. The unrooted gradients have dimension $3V-1$; rooted gradients have dimension $3V-3$. This gives the stated kernel in the quotient. Every noncentral reference has at least one nontrivial charged holonomy.

On a compact regular patch, take $z$ now to be the normal coordinate to the flat manifold. There are $d+6$ real normal directions. The plaquette estimate and the transverse derivative give $S_g\ge c_N |z|^2$ there after shrinking the tube. The neutral Schur argument of §2 uses a fixed positive complementary gap on this patch, yielding $s\le C_N|z|^2$ and $\mathcal W\le C_N s^2$. The unnormalized patch contribution is bounded by $C_N g^{d+10}$. Away from the union of the central charts and these regular tubes the sum of squared plaquette distances has a strictly positive minimum on the compact complement. The global weight bound and coercivity give exponential suppression there. [Massless weight bound](fermion_refinement.md)

Inside one central chart the Jacobian of the two dilations is $g^{d+6}$ and the leading Pfaffian supplies $g^3$. The nonconstant Gaussian integral is $(2\pi)^{d/2}/\sqrt{\det H_g^\perp}$. In the normalization of §1 the integral over $X$ is

$$
\int_{\mathbb R^{4\times3}}4\det(X^TX)
 \exp\!\left[-\tfrac V4\big((\operatorname{tr}X^TX)^2-\operatorname{tr}((X^TX)^2)\big)\right]\mathrm d^{12}X
=32\sqrt2\,\pi^{13/2}V^{-9/2}.
$$

This follows from the Krauth–Nicolai–Staudacher integral with the Pauli and spin normalizations above, or by the direct two-column Gram integration. Multiplication by the rooted Haar density and the sixteen equal contributions proves the partition formula. The powers $V^6$, $V^{-3/2}$ from the cofactor, and $V^{-9/2}$ cancel. The tail estimate proves convergence of bounded continuous tests of the rescaled constant and nonconstant coordinates in these charts to the product of this normalized matrix density and the normalized transverse Gaussian. [Gram integral and conversion to the published measure](zero_mode_quantum.md#1-the-pfaffian-and-the-partition-function) · [Krauth, Nicolai and Staudacher](https://arxiv.org/abs/hep-th/9803117)

For real $u>-1$, the Laplace transform of the gauge action under the original normalized law therefore satisfies

$$
\lim_{g\downarrow0}\mathbb E_{g,0}\exp(-uS_g/g^2)
=\lim_{g\downarrow0}\frac{Z_0(g/\sqrt{1+u})}{Z_0(g)}
=(1+u)^{-9V/2}.
$$

Thus $S_g/g^2$ has limiting gamma law of shape $9V/2$ and rate one, with convergence of every fixed positive integer moment. For moment convergence use the finite limiting exponential moment at any fixed $-1<u<0$. In particular the limiting mean action per site divided by $g^2$ is $9/2$.

## 4. Both curvature insertions in the signed supercurrent

Let $\mathcal I_{<t}(f,h)$ be the separated physical two-gluino gauge-force pairing after the Bianchi integration by parts, restricted to $0<\ell|\not D_{\rm phys}|<t$ on the physical torus of side $\ell$. Thus $t$ is in torus units and a cell energy $s$ has torus energy $Ns$. Its two rows contain $-\gamma(\mathrm df)\gamma(F)$ and $hF_{12}$, with the project's spin and color factors. The proof also applies to the spectator with the full Clifford contraction of $F$. The fixed smooth profiles have disjoint supports. Write $t=\infty$ for the full inverse. At each fixed $N$, for all sufficiently small $g>0$,

$$
\begin{aligned}
\mathbb E_{g,0}\|\mathcal I_{<t}(f,h)\|
 &\le C_{N,f,h,\ell}\min(g,t/g),\\
\lim_{g\downarrow0}\;\sup_{0<t\le\infty}
 \frac1g\left\|\mathbb E_{g,0}\mathcal I_{<t}(f,h)\right\|&=0 .
\end{aligned}
$$

The expectation integrates every admissible field in the original massless gauge probability. The second estimate keeps the two curvature matrix elements and their relative sign. It permits a fixed bounded continuous gauge-invariant multiplier in the expectation. [Physical rows and contact sign](separated_gluino_spectrum.md#4-moving-the-curvature-derivative-onto-the-physical-test) · [Infrared cutoff in the physical Ward pairing](infrared_gluino_sources.md#7-removal-of-a-polynomial-infrared-window-in-the-separated-ward-insertion)

**Absolute integral.** The product of the two physical row norms is bounded by $C_{f,h,\ell} S_g$ by the curvature estimate. The norm of the restricted inverse is at most $(\ell/N)\mathbf1_{Ns<t}/s$ on the full-probability invertible set. Absorb the factor $S_g$ in the exponential with $S_g e^{-S_g/g^2}\le (2/e)g^2e^{-S_g/(2g^2)}$. For the unnormalized integral the estimates from §§2–3 give the following bounds; each $C_N$ may also depend on the fixed physical tests.

| Region | Bound using $\mathcal W/s$ | Bound retaining $Ns<t$ |
|---|---|---|
| Central chart, $r\le\sqrt g$ | $C_Ng^{d+21/2}$ | $C_Nt g^{d+10}$ |
| Central chart, $\sqrt g\le r\le R\le r_0$ | $C_Ng^{d+10}\int_{\sqrt g}^R\mathrm dr$ | $C_Nt g^{d+8}\int_{\sqrt g}^R r^3\,\mathrm dr$ |
| Compact regular tube | $C_Ng^{d+10}$ | $C_Nt g^{d+8}$ |

In the first row the twelve constant variables have volume bounded by $C g^6$, and the three low quartets give $\mathcal W/s\le C_N(r+\|Y\|)^5$ or $C_N(t/N)(r+\|Y\|)^4$. In the second row insert $(r+w)^3w^2$ or $(t/N)(r+w)^4$ before the $z,Y$ integrations of §2. In the third use $\mathcal W/s\le C_N\min(|z|^2,t/N)$. Away from these tubes the gauge exponential suppresses the integral by every positive power of $g$, also with a factor $t$ when $t\le1$, since $\mathcal W/s^2$ is bounded at fixed $N$ by quartet saturation. Dividing by §3's partition function gives the absolute bound. In particular the contribution from $r\le R$ to the normalized absolute integral is bounded by $C_N(g^{3/2}+Rg)$ for $0<R\le r_0$, with $C_N$ independent of $R$. [Global inverse-weight bound](separated_gluino_spectrum.md#3-the-massless-probability-at-the-lower-end-of-the-window)

**Signed integral on a regular patch.** Work before dividing out the normalized gauge group, in normal coordinates to the smooth regular flat manifold for the product bi-invariant link metric. Its normal dimension is again $d+6$. At the flat reference choose a vertex frame in which the links are constant and commuting, with central seam signs removed if needed. Choose a Cartan unit $n$ on this patch and use the reference parallel neutral section in the continuum. The tangent and normal spaces split orthogonally into neutral and charged parts under constant rotations about $n$. The quadratic gauge action has the same splitting by this symmetry, so the neutral and charged parts of its normal Gaussian are independent.

Dilate the normal coordinates by $g$. Denote a fixed unscaled normal vector by $Y$, with $Y_{\rm ch}$ its charged part. In a smooth real reference identification write $\dot D[Y]$ for the first variation of the cell Dirac operator. For $P$ the neutral constant projection, $Q=1-P$, and $G_Q$ the inverse on $Q$ of the reference Dirac operator extended by zero on $P$, the second-order effective operator on $P$ is

$$
 -P\dot D[Y_{\rm ch}]G_Q\dot D[Y_{\rm ch}]P .
$$

Here $P\not D_f P=0$ throughout the identified neighborhood by pointwise color skewness. A neutral variation leaves the neutral spinors parallel in a Cartan frame and has $\dot D[Y-Y_{\rm ch}]P=0$. One may use the polar isometry from the reference cell frames to the varying real adjoint bundle. It is equivariant under the stabilizer and sends the parallel neutral line to itself on Abelian links. Equivalently pull the nearby connections back to the reference real bundle before differentiating. This also makes the splitting valid for arbitrary charged and neutral lattice momenta.

For the hard spectral cutoff use the actual four-dimensional complex low subspace of $\not D_f^\dagger\not D_f$, isolated from its complement on the patch. Let $P_g$ denote its spectral projector and identify it with $P$ by the isometry $E_g=P_gP(PP_gP)^{-1/2}$ on $P$. It commutes with the chiral and charge structures in the sense of an intertwiner. At $g=0$ the derivative of $E_g$ on $P$ is $-G_Q\dot D[Y]P$. This follows by differentiating invariance of the low subspace under $\not D_f$, and the polar normalization sets the component of the derivative in $P$ to zero. Expanding $E_g^\dagger\not D_f E_g$ through order two gives $g^2$ times the displayed operator with an error divided by $g^2$ tending to zero. Indeed the two differentiated outer columns contribute $-2P\dot D G_Q\dot D P$, and their product with the reference Dirac operator contributes $+P\dot D G_Q\dot D P$. No direct diagonal term survives. Denote the displayed coefficient by $S^{(2)}$ in this calculation.

On this single quaternionic quartet the anti-Hermitian low operator has square $-s^2\mathbf1$. Thus $s^2(E_g^\dagger\not D_f E_g)^{-1}=-E_g^\dagger\not D_f E_g$ wherever $s>0$. The ratio $\mathcal W/s^2$ tends to a positive smooth-reference factor, by splitting this isolated quartet from the heat weight. The two projected curvature rows, each divided by $g$, tend to their linearized neutral components. Indeed $F=0$ at the reference and the neutral projection of its first variation depends only on the neutral part of $Y$, by covariance under rotations about $n$. The part of the weighted pairing on the complementary modes is bounded by a constant times $\mathcal W\|F\|_2^2$ on the patch, since their inverse has a fixed bound, uniformly in the spectral cutoff.

It follows that the leading weighted integrand divided by $g^4$ is the two linearized neutral rows paired through $-S^{(2)}$, times the reference factor and the fixed cell-to-physical conversion. For any sequence of thresholds take a subsequence with $t/(Ng^2)$ converging to $\tau\in[0,\infty]$. The low-quartet contribution also has the indicator $\mathbf1_{\|S^{(2)}\|<\tau}$. For $0<\tau<\infty$ the boundary has zero Gaussian measure since $\|S^{(2)}\|^2$ is a homogeneous quartic polynomial on the normal space, and cannot be identically $\tau^2$. At $\tau=0$ the coefficient vanishes wherever the boundary condition holds. At $\tau=\infty$ there is no upper restriction. These conclusions hold when the quadratic lift is identically zero as well.

Invert all four spatial coordinates and conjugate color by a half-turn about an axis perpendicular to $n$. Their combination fixes the flat reference in its constant-link frame. On the neutral constant spinors it acts by $-\gamma_5$, where $\gamma_5$ is Euclidean chirality. It sends $S^{(2)}$ to $-S^{(2)}$ since the effective Dirac matrix exchanges chiralities. Equivariance here follows either from the spectral isometry or from the two variations in the displayed Schur formula. The charged Gaussian is invariant under this transformation. In detail the reconstructed curvature part of the gauge action is inversion invariant. In the Hessian of the based-plaquette term only $L_{s,U_{\rm flat}}$ acting on the *linearized* plaquette enters. Moving the corner under inversion is a covariant translation for each orientation; all covariant shifts commute at a flat field. Their unitary corner changes preserve the squared norm and commute with the scalar convolution. Thus its Hessian is invariant at the chosen reference. The full nonlinear based-plaquette action has a known inversion defect. [Corner change and inversion defect](plaquette_rotations.md) · [Spin lift of lattice inversion](inversion_gluino_modes.md)

Change only the charged Gaussian variable by this isometry. Both projected physical rows, the other factors, and the indicator are fixed. The limiting signed integral is therefore zero. Normal tubular Jacobians and any fixed continuous multiplier tend to their reference values. The regular-patch absolute estimate before integration is bounded after rescaling and division by $g^4$ by a polynomial in $\|Y\|$ times a Gaussian, using $\mathcal W/s\le C_N |gY|^2$ and the smooth curvature bound $\|F\|\le C_N|gY|$. This justifies taking the limit including at accidental kernels. A finite smooth partition covers every compact regular part off the central cores. Its unnormalized normal volume is $g^{d+6}$, so the regular contribution divided by $g^{d+10}$ tends to zero along the subsequence. At the centers the absolute bound gives, after normalization and division by $g$, a limit superior at most $C_N R$. Send $R$ to zero. The subsequence argument for arbitrary thresholds proves the supremum assertion.

At fixed $N$ every open $1/N$-width neighborhood of the flat orbits has limiting probability one by §3. Along $g^2=K/\log N$ the same flat tube of sufficiently small fixed width parameter has probability at most $e^{C_KV}(Ng)^{-9V}$, which tends to zero. In particular the fixed-$N$ Ward cancellation does not bound its complement on this physical sequence. The remaining integral is on rough gauge fields with the original two curvature rows. [Flat-tube probability](flat_gluino_spectrum.md#5-the-ordered-eigenvalue-integrals) · [Physical Ward estimate at logarithmic coupling](infrared_gluino_sources.md#7-removal-of-a-polynomial-infrared-window-in-the-separated-ward-insertion)
