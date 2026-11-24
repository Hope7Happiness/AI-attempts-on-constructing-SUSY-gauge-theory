# Localized gluino modes in the massless Haar integral

Keep the compact fundamental-admissible $SU(2)$ regulator at zero gluino mass and zero theta angles on the periodic four-torus of side $\ell$. Write $a=\ell/N$, $V=N^4$, $g^2=K/\log N$ with $K>0$ fixed, and let $\mu_N$ be its source-free gauge probability. On its invertible fields let $r_j$ denote the $j$th increasing physical Dirac singular energy times $\ell$, counted once per quaternionic quartet. There are $c,C_K>0$ such that for $N\in3\mathbb N$ sufficiently large, $0<t\le1$ and every integer

$$
 j\ge1,\qquad [\log(N/t)]^5+j[\log(N/t)]^3\le c V,
$$

one has

$$
 \mu_N\{r_j<t,\ \max_p\|1-U(p)\|\le C_Kg,\
           \#\{p:\|1-U(p)\|\ge cg\}\ge cV\}
 \ \ge\ e^{-C_KV}.
$$

Here $p$ ranges over elementary fundamental plaquettes. In particular at fixed physical threshold $t$ the bound permits $j$ as large as $c_K N^4/(\log N)^3$ for sufficiently small $c_K>0$. It is a lower bound on a spectral event. The proof constructs test spinors supported in separated boxes and integrates their links with the original Majorana weight. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Weight and original cell subtraction](fermion_refinement.md)

## 1. Exact interpolation on the charged line

Work temporarily on the covering space in fine cell coordinates. In a Cartesian frame centered at the origin take the Cartan potential

$$
 A=\frac{B}{2}T_3
   (-x^2\,\mathrm dx^1+x^1\,\mathrm dx^2
    -x^4\,\mathrm dx^3+x^3\,\mathrm dx^4),\qquad
 T_3=-\mathrm i\sigma_3/2,\quad B>0 .
$$

Restrict the complexified adjoint color space to the line on which $\operatorname{ad}T_3=\mathrm i$. For a short coordinate-order path between two vertices, the phase relative to straight transport in each plane is determined by the signed triangular area. For displacement components $d_1,d_2,d_3,d_4$ its two contributions are $\pm B d_1d_2/2$ and $\pm B d_3d_4/2$. Each of the four sign pairs occurs six times among the $24$ coordinate orders. Thus the averaged charged transporter is exactly straight transport times

$$
 \cos(Bd_1d_2/2)\cos(Bd_3d_4/2).
$$

Both factors are positive for all of Craig's short paths when $B$ is sufficiently small. The polar normalization therefore gives straight transport on the charged line. The opposite charge gives its conjugate and the neutral color gives one, so the determinant phase is zero in the real adjoint construction. [Craig, Eq. (144)](https://arxiv.org/html/2610.09093v1#A1.SS1)

Craig's copying weights are products over coordinate axes. The charged weighted transport matrix in Eq. (146) is therefore the tensor product of its two plane matrices. In a bounded cell radial frame each plane matrix differs entrywise from the flat rank-one projector by at most $CB$, and the number of active vertices is bounded. For small enough $B$ this places a single eigenvalue within $1/8$ of one and all others within $1/8$ of zero. Thus the contour in Eq. (148) selects exactly the tensor product of the two rank-one projections. Use the sampling column with entries the corresponding weights times true straight transports from the given point to the vertices. It also factors. Projecting it and dividing by its positive norm gives the tensor product of the two normalized plane columns. Its induced connection is the sum of the two plane connections. [Craig, Eqs. (146)–(149)](https://arxiv.org/html/2610.09093v1#A1.SS2) · [Sampling frame](smooth_gauge_force.md#1-curvature-and-parameter-derivative-in-one-cell)

In each plane the difference between this pulled-back charged potential and the original one is $\mathrm i\alpha$, where $\alpha$ is a real one-form periodic with the unit cell. Indeed a unit lattice translation of the affine potential adds the differential of a linear function. The continuum sampling column and Craig's reconstructed column transform by the same vertex and base-point phases, so their connection difference is translation invariant in this Abelian frame. All cell derivatives of $\alpha$ through any fixed order are uniformly bounded for sufficiently small $B$. Check them in one bounded cell using the finite contour and the Gram norm bounded away from zero, and use periodicity elsewhere.

With the Euclidean orientation of each plane let $*\mathrm dx^1=\mathrm dx^2$, $*\mathrm dx^2=-\mathrm dx^1$ on plane $12$, and use the ordered frame $3,4$ on the other plane. Write $\alpha=h+\mathrm df+*\mathrm dv$ with $h$ a constant real one-form and $f,v$ smooth periodic real functions. To obtain $v$ solve the periodic Poisson equation with source the scalar curl of $\alpha$ and mean zero. The source integrates to zero by periodicity. Fourier division by $-4\pi^2|n|^2$ on each nonzero integer frequency $n$, and the uniform derivative bounds, give $\|v\|_\infty\le C$. Subtracting $*\mathrm dv$ gives a closed form. Subtract its periods $h$ to obtain an exact periodic form $\mathrm df$.

Let $u$ be a unit spinor satisfying

$$
 (\gamma^1-\mathrm i\gamma^2)u=(\gamma^3-\mathrm i\gamma^4)u=0 .
$$

The commuting Clifford products $\gamma^1\gamma^2$ and $\gamma^3\gamma^4$ each have eigenvalue $-\mathrm i$ there, and their joint eigenspace has complex dimension one by the Clifford traces. For the charged color above, the exact Dirac operator of the reconstructed field annihilates the spinor obtained by multiplying $u$ by the scalar

$$
 \exp\!\left[-B|x|^2/4-v_{12}-v_{34}
       -\mathrm i(f_{12}+f_{34}+h_{12}(x)+h_{34}(x))\right].
$$

Here subscripts indicate the plane and $h_{12}(x),h_{34}(x)$ evaluate the corresponding constant covectors on the planar position vectors. After the phase removes the exact and constant one-forms, each plane connection has real magnetic potential $*\mathrm d\varphi$, with $\varphi=B|x_{\rm plane}|^2/4+v$. In the first plane applying the covariant Dirac derivative gives the coefficients $-\gamma^1+\mathrm i\gamma^2$ and $-\gamma^2-\mathrm i\gamma^1$ multiplying the two derivatives of $\varphi$. Both kill $u$. The other plane gives the second Clifford equation. Charge conjugation supplies an orthogonal partner of the same chirality.

In each plane the two coordinate derivatives on $u$ combine as $\partial_1-\mathrm i\partial_2$ and $\partial_3-\mathrm i\partial_4$. Multiplication by any polynomial in $x^1-\mathrm i x^2$ and $x^3-\mathrm i x^4$ therefore preserves the zero-mode equation. Restrict the total degree to $m$. There are $(m+1)(m+2)/2$ independent complex monomials in the positive charge, with their charge partners in the opposite color. This gives the same dimension counted in quaternionic lines.

Multiply by a real radial cutoff equal to one at radii at most $L/2$, supported inside radius $L$ and with gradient at most $C/L$. To bound the residual on the entire subspace, remove the two bounded $v$ factors from *squared norms* by upper and lower constants. Monomials are orthogonal in any radial integral by the two independent plane rotations. For one monomial of total degree $d$ the fraction of its Gaussian squared norm outside $L/2$ is

$$
 \frac{\displaystyle\int_X^\infty s^{d+1} e^{-s}\,\mathrm ds}
      {\displaystyle\int_0^\infty s^{d+1} e^{-s}\,\mathrm ds}
 \le 2^{d+2}e^{-X/2},\qquad X=BL^2/8 .
$$

This is the substitution $s=B|x|^2/2$ in the radial integral. For the inequality insert $1\le e^{(s-X)/2}$ in its numerator. If $m+2\le X/4$, the same upper bound $C e^{-cX}$ holds for every linear combination as a norm fraction, including after restoring the periodic weights. Only the derivative of the cutoff contributes to the Dirac residual. Thus its norm is at most $C L^{-1}e^{-cBL^2}$ times the norm of the cut-off spinor. Charge partners of all these positive-charge functions are pointwise orthogonal in color to the positive-charge subspace. This constructs localized test spaces directly in the interpolated connection.

## 2. Disjoint boxes with arbitrary exterior links

Put $w=\log(N/t)$. Take a fixed $\eta>0$ sufficiently small for the complex link neighborhood in §3, and then a sufficiently large constant $D$. Set

$$
 L=\lceil D w\rceil,\qquad B=\eta/(D w).
$$

Then $BL\le2\eta$ and $BL^2\ge\eta Dw$. Use all monomials through $m=\lfloor BL^2/128\rfloor$ in each packet. For every $1/2\le z\le1$, $m+2\le zBL^2/32$ at sufficiently large $N$. Each packet supplies at least $c_2w^2$ quaternionic lines with the residual bound of §1 for strength $zB$. Write $q=\lceil j/((m+1)(m+2)/2)\rceil$ for the required number of boxes, so $q\le 1+Cj/w^2$. Arrange them on a grid of side $8L+40$ inside the periodic cube, with integer centers. The assumed range gives $qL^4\le C(w^4+jw^2)\le C c V/w$ and $L/N\to0$ uniformly in the nonempty range. Thus the grid fits all $q$ boxes at sufficiently large $N$.

In each box multiply the centered affine Cartan one-form of §1 by a smooth radial cutoff equal to one at radii at most $2L$, zero at radii at least $3L$ and with gradient bounded by $C/L$. Use its exact backward edge transports and denote their Pauli logarithms by $A_e$, zero outside the boxes. Their norms are at most $CBL\le C\eta$. The potential is Abelian everywhere and its curvature has norm at most $CB$, including the cutoff derivative on the annulus. By Abelian Stokes every reference plaquette deviation is at most $CB$. Since $w\ge\log N$, $B\le C_Kg$ at sufficiently large $N$. Each inner ball agrees with the infinite affine sample throughout the reconstruction neighborhoods of the test spinors.

For real $1/2\le z\le1$, replacing $A_e$ by $zA_e$ in the exponent gives precisely the sampled field of strength $zB$ on those neighborhoods, by commutativity. Increasing $D$ ensures that §1's residual is at most $t/(4N)$ throughout this interval. Now change each core link by at most $c_0t/N$ in operator norm, with $c_0$ a sufficiently small fixed constant. The local Dirac multiplication error after polar identification is at most $C c_0t/N$ in cell units. To verify this use the smooth reference sampling column on each packet support, project it by the perturbed contour and normalize its Gram matrix. On each bounded cell the links, their finite paths, the contour and its first cell derivative and the normalized column have bounded link derivatives. In a cell radial frame the reference short transports and their cell derivatives are uniformly bounded. The identified connection difference in cell units is consequently at most a constant times the local maximal link error. This comparison is compatible on overlapping cells of the packet because it uses the same global reference sampling column on that support. [Polar estimates](flat_gluino_spectrum.md#3-integration-in-the-link-variables)

At the reference field the two charge spaces and their residuals are mutually orthogonal in color. The polynomial estimate controls every vector in their combined span. The bounded multiplication estimate transfers it to the entire perturbed span. The different packets and their Dirac derivatives have disjoint supports. Orthonormalizing within this space therefore yields at least $j$ quaternionic lines of one chirality on whose joint span the residual is less than $t/N$ times the norm. Singular-value min–max gives $r_j<t$ on positive-weight trial fields whatever the exterior links. The cube below lies in the topologically trivial component by contraction of its small logarithms. Its two chiral singular spectra agree away from zero.

## 3. Haar integral and the Pfaffian

Take any spanning tree of the original lattice. The exterior and core parameters will enter the same one-dimensional Pfaffian comparison. Use the small invertible seed $H_e=\tau T_\mu$ in directions $1,2,3$ and zero in direction four, with $\tau=c_0t/N$, decreasing $c_0$ if needed. At parameter $z$, prescribe the tree links to be $\exp(H_e+zA_e)$. On each of the $3V+1$ free edges take

$$
 U_e=\exp\big(H_e+z(A_e+\xi_e)\big).
$$

All three real Pauli coordinates of $\xi_e$ independently range in $[-c_0t/N,c_0t/N]$ in the boxes (including the annuli and a fixed buffer) and in $[-c_1g,c_1g]$ elsewhere, with fixed $c_1>0$. Set $\xi_e=0$ on tree edges. The core link error from the reference field $\exp(zA_e)$ is at most $Ct c_0/N$ by the unitary exponential variation formula. At real $z\in[1/2,1]$ the Haar Jacobian in the free variables is at least $e^{-CV}$, including the factor $z^{9V+3}$. Each individual link differs by at most $Cg$ from its Abelian reference at this $z$. The four-link telescope and the reference curvature bound give plaquette deviations at most $C(g+B)\le C_Kg$, admissibility, and $S_g/g^2\le C_KV$. For each such $z$, fixing the prescribed tree links and integrating over the free trial cube gives a lower bound on the unnormalized integral of any nonnegative gauge-invariant event realized there, by the rooted Haar identity. Average these inequalities in $z$. [Tree Haar formula](sector_normalization.md#1-independent-plaquette-variables-for-the-haar-integral) · [Action upper bound](plaquette_coercivity.md)

The ordinary plaquette lower bound can be imposed independently of $z$. Exclude plaquettes in, or touching, all enlarged cores from the following curl norm. At least $3V-CqL^4$ free exterior edges have each incident plaquette in the remaining set. For independent uniform $\xi_e$ in their cubes the expectation of the squared counting norm of the exterior plaquette curl is at least $cVg^2$, since distinct edge coordinates have zero covariance and each such edge has six incidences. Its supremum is at most $CVg^2$. A fixed positive fraction of all trial parameters therefore have squared curl at least $c'Vg^2$ there. On this fraction and for $1/2\le z\le1$, the constant seed has zero linear curl, leaving $z\,\mathrm d\xi$ as the first plaquette term. The higher terms are at most $Cg^2$ per plaquette. Their counting norm is smaller than half the linear lower bound at sufficiently large $N$. At least $cV$ exterior plaquettes exceed $cg$, by the uniform upper bound $Cg$.

Fix any of those good $\xi$. The normalized site Pfaffian along $z$ is holomorphic on $|z|\le3$ with modulus bounded by $e^{CV}$, since every link log has size at most $C(\eta+g+t/N)$ there and $\eta$ was chosen within the volume-independent holomorphic neighborhood. At $z=0$ its value is at least $e^{-CV}(t/N)^6$ by the constant Pauli seed calculation. The real Pfaffian is nonnegative, so the radial interpolation inequality gives integral at least $e^{-CV}(t/N)^{60}$ on $[1/2,1]$. The gapped Majorana factor contributes at least $e^{-CV}$ pointwise. The parameters describing the wide exterior links need no spectral bound in this step. [Seed, holomorphic disk and interpolation](massless_partition_bound.md) · [Gapped factor](fermion_refinement.md)

There are at most $CqL^4$ narrow real coordinates among the $9V+3$ free ones. The original denominator is at most $(C g)^{9V-9}$. The probability in the theorem is therefore at least

$$
 e^{-C_KV}g^{12}(t/N)^{60}
       \left(\frac{t}{Ng}\right)^{CqL^4}.
$$

The last factor costs at most $C q w^5\le C(w^5+jw^3)$ in its negative logarithm. This is at most $CV$ by hypothesis. The seed costs $60w\le CV$ since $j\ge1$ in that hypothesis. This proves the result.

## 4. What the probability lower bound distinguishes

At any fixed $0<t<t_0$, with $t_0$ as in the flat-orbit theorem, and fixed $1\le j\le3$, the probability that a field is in the full flat tube $\mathcal U_N$ conditional on $r_j<t$ satisfies

$$
 \lim_{N\to\infty}\frac{\log\mu_N(\mathcal U_N\mid r_j<t)}{V\log N}=-9 .
$$

The numerator has log ratio $-9$ by the two flat-tube bounds. The conditioning probability lies between $e^{-C_KV}$ and one by §3. Likewise the inversion-tube event with ordinary plaquettes, of rate $-9/2$ on the same scale, keeps that rate after conditioning on $r_j<t$. Section 5 estimates the overlap of these rough low eigenspaces with a specified gluino source. The full-measure upper bound $\mu_N(r_j<t)\le e^{C_KV}(t/N)^{2j}$ and the lower bound above leave a range of multiplicities between $c V/[\log(N/t)]^3$ and $C_KV/\log(N/t)$ when $[\log(N/t)]^5\le cV/2$. [Flat comparison](flat_gluino_spectrum.md) · [Inversion tube](inversion_gluino_modes.md) · [Full spectral penalty](infrared_gluino_sources.md#4-a-joint-bound-on-the-action-and-the-low-spectrum-in-the-full-gauge-law)

## 5. Coupling the localized modes to a fixed physical gluino test

Fix a final lattice with at least two cells per axis, and $b=3^k$ the ratio of its spacing to the fine spacing, so $N/b$ is fixed. Let $F_x$ be the whole spin-color row of the composed rooted average of the radial site tests at a specified final vertex $x$. In fine cell units its coefficients are $b^{-2}$ times rooted parallel transport, integrated with Craig's nonnegative unit-integral weights $\rho_i$. Write $P_t=\mathbf1_{(0,t)}(N|\not D_f|)$ for the physical low-energy projection of the cell Dirac operator $\not D_f$. With a smaller constant $c$ in the theorem, the same event and probability lower bound hold with the additional requirement

$$
 \operatorname{Tr}(F_xP_tF_x^\dagger)\ge c\,b^{-4}[\log(N/t)]^2.
$$

**Proof.** In §§2–3 use the narrower energy parameter $t/b^2$, whose logarithm $\log(Nb^2/t)$ lies between $w$ and $3w$. The packing and probability bounds persist after reducing $c$. Translate the packing grid on the torus to center one packet at $x$. Use its degree-zero test of unit norm, denoted by $\psi$, in the common sampling frame for the noisy links on its support. Its residual is at most $t/(Nb^2)$, so $\|(1-P_t)\psi\|\le b^{-2}$ at every invertible trial field. It suffices to bound the overlap before projection.

Write $\beta=zB$ for the strength of the reference on this packet. It tends uniformly to zero. Before $L^2$ normalization the magnitude is $e^{-\beta |y|^2/4}$ times the cutoff and $e^{-v_{12}-v_{34}}$ for cell coordinates $y$ relative to $x$. The two plane errors $\alpha$ vanish at zero field. The finite Gram and contour formulas bound their strength derivatives on one unit cell through any fixed spatial derivative order $m$, so the corresponding cell derivative norms of $\alpha$ are at most $C_m\beta$. In the Poisson decomposition one can consequently take $\|f\|_\infty+\|v\|_\infty+|h|\le C\beta$ by zero means and Fourier inversion on the two planes. Thus the scalar weight and its extra phase in §1 differ from their vacuum factors by at most $C\beta(1+|y|)$, in absolute error relative to the Gaussian.

At large $N$ the packet has $L+8<b$. In its neighborhood the sites belonging to the chosen final row lie in the positive coordinate orthant relative to $x$, since the cell has its root at the lower corner. The other cells across the periodic seams have distinct roots. For a contributing site $i$ write its nonnegative displacement from $x$ as $(i_1,i_2,i_3,i_4)$. The composed root path from $x$ is monotone and remains in the reference core whenever $\rho_i(y)\ne0$ on the packet. Its charged phase $\theta_i$ in the affine links obeys

$$
 |\theta_i|\le \frac{\beta}{2}(i_1 i_2+i_3 i_4).
$$

Indeed on each projected monotone path, the absolute integral of $y^1\mathrm dy^2-y^2\mathrm dy^1$ is at most the integral of $\mathrm d(y^1y^2)$. The same holds in the other plane. In the true radial frame centered at a vertex, the input paths and short transports differ from their zero-field values by at most $C\beta$. Smoothness of the native vertex-frame formula gives the same bound in the sampling identification. The additional radial segment to $y$ in the reconstructed connection contributes error at most $C\beta(1+|y|)$, since its length is bounded in cells and the affine potential plus $\alpha$ has that bound there. Moving to the noisy links changes the path and these local identifications by at most $CLt/(Nb^2)$ by the link telescope and §2's polar bound. All comparisons use the common fiber of the packet, and the resulting trace is invariant under changes of final color frame. [Rooted paths](rooted_gluino_spectral_weight.md#1-transport-along-the-common-part-of-two-rooted-paths) · [Native vertex frame](https://arxiv.org/html/2610.09093v1#A1.SS2)

For the real component along the chosen spin and charge use $\cos s\ge1-3|s|/4$ on the whole real axis. To check it, $s\ge8/3$ is immediate. On $[0,8/3]$ an interior maximum of $1-\cos s-3s/4$ can only be at $\pi-\arcsin(3/4)$. Its value there is negative since $\sin(7/8)\ge7/8-(7/8)^3/6>3/4$, $\pi>25/8$ and $\sqrt7<11/4$. The endpoint checks and evenness finish the bound.

The continuum integral of the Gaussian on the orthant is $\pi^2/\beta^2$. Under this normalized weight the four coordinates are independent with mean $2/\sqrt{\pi\beta}$. Thus the mean of $\beta(y^1y^2+y^3y^4)/2$ is $4/\pi$, and the resulting real component is bounded below by a fraction $1-3/\pi>0$ of the orthant Gaussian integral, up to errors tending to zero. For precision, replacing the nonnegative $i_\mu$ in the phase bound by $y^\mu$ on the orthant costs at most $C\beta(1+|y|)$ on each weight support. The available weights sum to one outside the strips of width two at the coordinate faces. These strips, taken on either side, have Gaussian fraction at most $C\sqrt\beta$ by a one-dimensional integral. The Gaussian tail beyond $L/2$ contributes at most $C(1+\beta L^2)^2 e^{-c\beta L^2}$ of the integral, also with the quadratic phase bound inserted. The mean of $\beta(1+|y|)$ is at most $C\sqrt\beta$. The noise error $CLt/(Nb^2)$ also tends uniformly to zero since $L=o(N)$. This proves the positive lower fraction for large $N$ without assuming cancellation of any path phases.

The unnormalized test has $L^2$ norm at most $C/\beta$ by Gaussian integration, and the row coefficient is $b^{-2}$. Hence $\|F_x\psi\|\ge c/(b^2\beta)$. Since $\|F_x\|\le1$ and $\|(1-P_t)\psi\|\le b^{-2}$, one obtains $\|F_x P_t\psi\|\ge c' w/b^2$. Its square is bounded above by $\operatorname{Tr}(F_xP_tF_x^\dagger)$, as claimed. [Exact Clifford, path and Gaussian calculations](localized_gluino_spectrum.py)

In particular, write $\nu_N^x$ for the positive spectral measure on torus energies, obtained by taking the expected trace with these two test rows. Use $\nu_{N,\mathcal U}^x$ for the same expectation with the indicator of the full flat tube. At fixed sufficiently small $t>0$,

$$
 \lim_{N\to\infty}
 \frac{1}{V\log N}
 \log\frac{\displaystyle\int_{(0,t)}r^{-1}\,\mathrm d\nu_{N,\mathcal U}^x(r)}
           {\displaystyle\int_{(0,t)}r^{-1}\,\mathrm d\nu_N^x(r)}
 =-9 .
$$

Indeed the denominator is at least $c\,t^{-1}b^{-4}w^2e^{-C_KV}$ by this trial, and at most $12t\,e^{C_KV}/N^2$ by the full spectral penalty and the row contraction. For the numerator the flat upper bound has power $t^5$. On the central transverse trial every normalized low vector has row norm at least $V_b^{-1/2}/2$, where $V_b=(N/b)^4$. On $r_1<t$ the lowest quartet alone contributes at least $1/(4V_b t)$ and its trial probability is at least $e^{-C_KV}(Ng)^{-9V}t^6$. These bounds give the displayed equality. Uniform decay of the denominator as $t\downarrow0$ is the remaining infrared estimate for this positive physical source. [Flat trial and row comparison](flat_gluino_spectrum.md#6-the-physical-two-point-matrix-at-separated-vertices) · [Full spectral penalty](infrared_gluino_sources.md#4-a-joint-bound-on-the-action-and-the-low-spectrum-in-the-full-gauge-law)
