# Small gluino energies near the flat gauge orbits

Use the original periodic, massless, zero-theta $SU(2)$ gauge probability $\mu_N$ on the four-torus of side $\ell$. The fine spacing is $a=\ell/N$, with $N\in3\mathbb N$, $V=N^4$ and $g^2=K/\log N$ for fixed $K>0$. Define $\mathcal U_N$ by requiring that in some vertex gauge every fundamental link has operator distance less than $\epsilon/N$ from the corresponding link of a flat field. Flat means that every plaquette equals one. On a field of positive Majorana weight, let $r_i$ be $\ell$ times the $i$th singular value of the physical adjoint Dirac operator of the unshifted reconstruction, in increasing order with one count per quartet. The two chiralities and the charge antiunitary of square $-1$ account for the four complex states.

For every sufficiently small fixed $\epsilon>0$ there are $C_K,t_0>0$ such that, for all sufficiently large $N$, $1\le j\le3$ and $0<t_1\le\cdots\le t_j<t_0$,

$$
\begin{aligned}
 e^{-C_K V}(Ng)^{-9V}
 \prod_{\substack{1\le i\le j\\\mathrm{ordered\ quartets}}}t_i^{8i-2}
 &\le \mu_N\{\mathcal U_N,\ r_i<t_i\ \text{for }1\le i\le j\}\\
 &\le e^{C_K V}(Ng)^{-9V}
 \prod_{\substack{1\le i\le j\\\mathrm{ordered\ quartets}}}t_i^{8i-2}.
\end{aligned}
$$

The constants may depend on $\ell,\epsilon$ and the regulator. Equal thresholds give respectively $t^6,t^{20},t^{42}$. The fourth quartet has a positive physical lower bound throughout $\mathcal U_N$. The proof uses Craig's reconstruction of a connection from the original links and the real-adjoint Majorana measure with Witten's prescription at a kernel. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Original measure](fermion_refinement.md)

## 1. Compression at a flat connection

A flat orbit is specified by four commuting $SU(2)$ cycle holonomies up to simultaneous conjugation. Parallel transport on the covering lattice gives a vertex gauge taking it to constant commuting links with these holonomies. Around any one such orbit choose local logarithms of the torus angles in a common Cartan. A central cycle sign can instead be put on its closing seam, leaving a small angle near that central holonomy. The seam signs disappear in the adjoint. These representatives vary by at most $C/N$ times the angle displacement, link by link. At a point with four central holonomies take the adjoint connection to be zero in this frame. At any other point take its constant Cartan potential. Its charged Fourier frequencies are the reciprocal momenta shifted by the Cartan angles divided by $\ell$. The neutral nonconstant momenta and all the nonzero charged frequencies are separated from zero at this reference.

Let $P$ be projection onto the reference Dirac kernel, $Q=1-P$. Each chirality of $P$ has quaternionic dimension $k=3$ at central holonomy and $k=1$ otherwise. On a small physical supremum-norm neighborhood of the reference potential, $Q\not DQ$ on $Q$ has a bounded inverse $G_Q$, extended by zero on $P$. The Schur matrix on $P$ and its chiral block $T$ are

$$
 S=P\not DP-P\not D G_Q\not DP
   =\begin{pmatrix}0&-T^\dagger\\T&0\end{pmatrix},
 \qquad T\in\operatorname{Hom}_{\mathbb H}(P_+,P_-).
$$

Here $P_+$ and $P_-$ denote the two chiral subspaces. The right-hand space consists of linear maps commuting with the quaternionic charge structures. For $B=P\not DQ$ and $C=Q\not DP$ the factorization is

$$
 \not D=
 \begin{pmatrix}1&BG_Q\\0&1\end{pmatrix}
 \begin{pmatrix}S&0\\0&Q\not DQ\end{pmatrix}
 \begin{pmatrix}1&0\\G_Q C&1\end{pmatrix}.
$$

The two triangular factors and their inverses are uniformly bounded. The right factor preserves the first Sobolev domain since $G_Q$ maps into that domain. By singular-value min–max, multiplying by these factors changes each ordered singular value by factors between two fixed positive constants. Shrink the neighborhood until $\|S\|$ lies below half the complementary gap. Writing $\sigma_i$ for the ordered quaternionic singular values of $T$, the first $k$ energies then satisfy $c\ell\sigma_i\le r_i\le C'\ell\sigma_i$, and $r_{k+1}\ge c'>0$ on invertible fields. The kernel is the lift $(P-G_Q\not DP)\ker S$ on all fields.

Add $\kappa P$ in physical units with fixed $\kappa>0$. Denote the heat weight with the original cell subtraction by $\mathcal W$. In these units its exact finite-rank relative determinant is

$$
 \mathcal W(a\not D)=\mathcal W(a(\not D+\kappa P))
 \prod_{\substack{1\le i\le k\\\mathrm{quaternionic\ singular\ values}}}
 \frac{\sigma_i^2}{\kappa^2+\sigma_i^2}.
$$

Indeed the chiral Schur pair has eigenvalues $\pm\mathrm i\sigma_i$, each twice. The finite-rank logarithmic variation integrates to the positive square root of the complex determinant ratio, with zero unshifted weight at a kernel. The absolute log of the shifted weight is at most $CV$ in the neighborhoods used below. For cell heat times up to one the original uniform subtracted trace bound is $CVt$. The squared-operator change has trace norm at most $Ca^2$ since $P$ has fixed rank and $\|\not DP\|\le C$. Its Duhamel trace costs $Ca^2t$. The shifted physical singular gap follows from the triangular factors and $S+\kappa P$. Comparison with the free momentum count under bounded perturbation gives the long cell-time bound $Ce^{-ca^2t}+CVt^{-2}$, by separating the finitely many physical frequencies below twice the perturbation norm. Its logarithmic-time integral on $[1,\infty)$ is at most $C(V+|\log a|)$. [Relative determinant](sampled_supercurrent_measure.md#1-a-fixed-smooth-lift-near-each-member-of-the-family) · [Cell heat subtraction](fermion_refinement.md#2-an-extensive-short-time-bound)

## 2. The 36 real directions at central holonomy

Use $J_i=\operatorname{ad}T_i$ for the adjoint matrices of the three Pauli generators $T_i=-\mathrm i\sigma_i^{\rm Pauli}/2$. The four $\gamma^\mu$ are Euclidean Clifford matrices in the orthonormal coordinate frame. At the vacuum, constant variations give $P\gamma^\mu J_iP$. For distinct axes $\mu,\rho,\nu$ and positive reciprocal frequency $L$ along $\rho$, take

$$
 X=\gamma^\mu J_i\cos(Lx^\rho),\qquad
 Y=\gamma^\nu J_j\sin(Lx^\rho).
$$

These are variations of $\not D$. The free inverse sends a constant spin-color vector times cosine to $\gamma^\rho\sin(Lx^\rho)/L$ times that vector, and sine to $-\gamma^\rho\cos(Lx^\rho)/L$. The mixed derivative at the vacuum is consequently

$$
 \partial_X\partial_Y S
 =-P(XG_QY+YG_QX)P
 =\frac{1}{2L}P\gamma^\mu\gamma^\rho\gamma^\nu
       (J_iJ_j+J_jJ_i)P .
$$

Each pure second derivative vanishes. Pairs on distinct reciprocal momenta up to sign have zero cross derivative by Fourier orthogonality. In the Pauli color frame $J_i$ acts by cross product with the $i$th coordinate unit vector. Thus $J_i^2$ has zero in its $i$th diagonal place and $-1$ in the other two. For $i\ne j$ the anticommutator has entries one at $(i,j),(j,i)$ and zero elsewhere. The six anticommutators for $i\le j$ span the real symmetric matrices, and the three $J_i$ span the real skew matrices. The four distinct Clifford triples and four vectors each span four real directions. Their tensor products shown above are independent, by the Clifford trace pairing and the color matrix decomposition. An odd anti-Hermitian matrix is determined by its lower chiral block. Hence the $12+24$ chiral blocks span the entire $4k^2=36$ dimensional real matrix space. [Exact signs and chiral ranks](flat_gluino_spectrum.py)

At a noncentral reference only the neutral color $T_3$ is in $P$. Use $i=j=1$ in the same pairs. On a nonzero Fourier momentum $\pm L\,\mathrm dx^\rho$ the difference of the constant-Cartan inverse from the free inverse has norm at most $C/L^2$ for $L$ above twice the Cartan multiplication norm, by the resolvent identity. Since $J_1^2T_3=-T_3$, the mixed derivative on $P$ differs from $-\gamma^\mu\gamma^\rho\gamma^\nu/L$ by at most $C/L^2$. Both pure derivatives have norm at most $C/L^2$. Fourier orthogonality between distinct momenta is exact. The four chiral triples span the four real entries of $T$ in this chart.

## 3. Integration in the link variables

Fix a reference in §1. Use a smooth affine parameter family $A(u)$ of the Fourier potentials in §2 about that reference, on a small fixed parameter ball centered at zero. Use all constant directions for $k=3$. Put $d=4k^2$. For each of the triple and color choices above use $d+2$ cosine–sine pairs on distinct frequencies, choosing all momenta in the family distinct up to sign. At a noncentral reference take all frequencies sufficiently large for the error bounds of §2. The family has finite size independent of $N$. Let $U(A(u))$ be its links with any seam signs restored.

For independent fixed matrices $E_e$ within $\eta a$ of one on every edge, reconstruct the links $U_e(A(u))E_e$. In the sampling frame the difference from $A(u)$ in physical potential, including all $u$ derivatives up to any fixed finite order $m$, is bounded by $C_m(a^2+\eta)$. The same estimate holds for multiplication by $E_e$ on the left. To see this first take $E_e=1$. In a cell radial frame all parameter derivatives up to $m$ of the edge and short-segment transport remainders after their affine curvature term are bounded by $C_m a^3$. Differentiate the segment transport integral equation on its fixed-length cell interval. The physical radial potential is $a^2$ times a smooth curvature integral with all the required parameter derivatives bounded. The difference of its curvature integrand from its central value costs another $a$, including after those derivatives. The uniformly separated projector contour, fixed weights and inverse square root of the Gram matrix preserve the differentiated affine expansion, including one cell-position derivative. Its connection term reproduces the physical radial potential to cell error $C_m a^3$ by the affine calculation. Changing back to the fixed physical frame preserves these bounds on the difference, with bounded parameter derivatives of the frame. [Affine term and sampling isometry, §1](smooth_gauge_force.md#1-curvature-and-parameter-derivative-in-one-cell)

For general $E_e$ use the same sampling column of true short transports, projecting it with the perturbed projector and normalizing its Gram matrix. In each bounded cell box, the paths involve a bounded number of edges. All matrix operations above, including one cell-position derivative, have bounded derivatives of any of the fixed finite orders through $m+1$ on a common neighborhood of the flat data. In a fixed smooth vertex frame the inputs to these operations and their parameter derivatives are bounded. The perturbed and unperturbed edge arrays differ by at most $C_m\eta a$ through order $m$, since each error is a sampled link multiplied on one side by $E_e-1$. The short transports in the sampling column are the same on both sides. The chain rule and the mean value formula therefore bound the cell connection difference through order $m$ by $C_m\eta a$. Physical units divide it by $a$. This proof allows arbitrary variation of $E_e$ from edge to edge. The resolvent identity on $Q$ and differentiation of $G_Q$ give the same parameter bounds for the Schur difference. All spatial derivatives of link noise beyond those built into the cell reconstruction are unnecessary. [Craig, Eqs. (144)–(153)](https://arxiv.org/html/2610.09093v1#A1.SS2)

For fixed such $E_e$ push a smooth parameter probability density, compactly supported in the ball, forward by $u\mapsto T(u)$. This measure has a Lebesgue density bounded independently of $N,E_e$. For the proof pair $T$ with any unit real covector on its $d$ real entries, writing $\phi$ for the scalar phase. At the central reference the spanning calculation gives a fixed positive lower bound on either a constant first derivative or the pairing with one of the unscaled triple–anticommutator matrices. In the latter case the Hessian on the $n=2(d+2)$ variables of the repeated pair is block diagonal at the center, with each block having zero diagonal and nonzero mixed entry, bounded away from zero over the chosen finite list. At a noncentral reference choose a triple with a uniformly positive absolute pairing. Its blocks have leading off-diagonal magnitude at least $c/L$ and error at most $C/L^2$. This also gives an invertible restricted Hessian with a uniform inverse norm. In either chart only finitely many choices are needed. First reduce the parameter radius and $\eta$, then increase $N$, so that every chosen first derivative retains its lower bound or every chosen Hessian differs from its reference matrix by less than half its least singular value, throughout the ball. These choices can be made uniformly over unit covectors by the finite spanning bound.

At dual radius $R\ge1$ the first-derivative case permits repeated one-variable integration by parts. In the Hessian case fix the other variables, square the absolute oscillatory integral in the selected variables $x$, and write the two integration points $x+h,x$. Convexity of the ball and the Hessian comparison give

$$
 |\nabla_x\phi(x+h)-\nabla_x\phi(x)|\ge c|h|.
$$

Each higher derivative difference is bounded by $C_m|h|$. Integrating by parts along the gradient of the difference phase, divided by its squared norm, gives a bound $C_m(1+R|h|)^{-m}$ on the $x$ integral. Compact support removes boundary terms and the trivial bound handles $R|h|\le1$. Take $m>n$ and use the parameter estimates through $m+2$. Integration in $h$ costs $C R^{-n}$. Taking the square root and integrating the remaining bounded variables gives $C R^{-(d+2)}$. Fourier inversion in $d$ real dimensions proves the density bound. This calculation uses the smooth parameter density as amplitude. The resulting bounded matrix density can be integrated against measurable events and determinant weights.

To apply it to Haar measure, cover flat holonomy moduli by finitely many of the preceding charts. For each center take an inner angle neighborhood sufficiently small that its fixed-frame flat links have distance at most $\eta a/8$ from the center links. Such neighborhoods cover the compact moduli upon selecting finitely many reference points. Central charts retain all three color lines, including for flat angles displaced from their center. Reduce $\epsilon$ and the gauge-net mesh constant so the tube, in a net gauge, is covered by corresponding product link balls of radii at most $\eta a/2$. A mesh of radius $c/N$ for each vertex rotation costs at most $(CN)^{3V}$ choices, by the three-dimensional $SU(2)$ Haar ball volume. Each approximate rotation costs at most twice its mesh on an edge. Gauge invariance returns each net-gauge integral to the fixed-frame ball.

For this ball average the measure-preserving replacement

$$
 U_e\longmapsto U_e(A(u))U_e(A(0))^{-1}U_e .
$$

If the new links are in the ball for any parameter in the support, the base links are within $\eta a$ of the reference on every edge, after first making the support small. Thus $E_e=U_e(A(0))^{-1}U_e$ obeys the preceding bound. The base Haar volume is at most $(C/N)^{12V}$ for the $4V$ independent links. For each base, drop the fixed-frame indicator and apply the bounded density of $T$ to its spectral event and §1's weight. All shifted fields in that enlarged neighborhood are admissible for large $N$ since their plaquette deviations are at most $Ca$. The nonnegative gauge action gives an upper exponential factor one. This proves an unnormalized upper integral bounded by $e^{CV}N^{-9V}$ times the corresponding matrix integral, summed over the finite charts.

## 4. A transverse kernel of twelve complex modes

At the central reference take one distinct frequency for each of the 24 matrices in §2. Give its cosine amplitude $zy_i$ and its sine amplitude $z$, with one parameter $y_i$ per pair. Give the twelve constant variations amplitudes $z^2x_i$. The function $S/z^2$ extends smoothly to $z=0$ by the Schur formula and the vanishing mean of all first-order modes. At $z=0$ it is the sum of the twelve constant directions with coefficients $x_i$ and the 24 mixed derivatives with coefficients $y_i$. The pure terms vanish by the sine–cosine integral, and distinct frequencies have zero cross term. Its derivative in $(x,y)$ at the origin is invertible as a map to the 36 real entries of the chiral block. At $x=y=0$ the potential is a sum of sines, odd under coordinate inversion. The inversion operator fixes $P$ pointwise and anticommutes with both $\not D$ and $G_Q$. Thus $S=-S=0$ there for every small $z$, and the same holds for the exact sampled links by inversion covariance. Continuity of the scaled Jacobian gives a surjective derivative for $T$ at this explicit root whenever $z$ is sufficiently small and nonzero. Fix such a $z$ so that the entire family on a smaller parameter ball has links within $\epsilon/(3N)$ of the central reference. The kernel lift in §1 gives precisely twelve complex zero modes. [Inversion index and sampling](inversion_gluino_modes.md#1-an-index-on-each-chirality)

A parallel adjoint line with a covariantly constant unit generator would supply neutral zero modes in both chiralities. Every first variation of the Dirac operator between two such neutral modes vanishes because the variation is Clifford multiplication by an adjoint commutator. A frame variation adds a commutator with the Dirac operator, which vanishes between kernel states. At a Schur root differentiating the identity $S=(P-G_Q\not DP)^\dagger\not D(P-G_Q\not DP)$ gives exactly that compression in lifted coordinates. Surjectivity onto all quaternionic matrices contradicts the vanishing of the neutral-to-neutral block. The root is therefore irreducible. The same argument applies at the sampled roots since simultaneously Cartan links furnish a parallel neutral color in the reconstruction.

Fix any lattice spanning tree. At each parameter hold its tree links equal to their samples and multiply each of the $3V+1$ other links by independent $E_e$ in balls of radius $c/N$. For a nonnegative gauge-invariant integrand this restricted Haar integral is at most the original one, since arbitrary prescribed tree links can be set to one by vertex rotations and the remaining measures are bi-invariant. Average over a uniform parameter ball around the root, then integrate first in its parameters. At fixed noise the Schur map has a Jacobian uniformly close to its invertible root Jacobian, by the $C^1$ estimates of §3 after shrinking the parameter ball and $c$. For each target in a sufficiently small common ball about $T=0$, subtracting the inverse root Jacobian times the difference from that target contracts the closed parameter ball into itself. The fixed point maps to the target. The Jacobian is also bounded above. Hence the parameter integral dominates a positive constant times Lebesgue measure on that matrix ball. In particular the exact twelve-mode root persists at each sufficiently fine cutoff, even with these free link perturbations held fixed.

Every trial link is within the original $\epsilon/N$ flat tube, and its plaquette distances are at most $C(a^2+c/N)$. By the upper plaquette comparison the gauge exponent satisfies $S_g/g^2\le C_KV$. The Haar balls supply at least $(c'/N)^{9V+3}$. Using the shifted heat lower bound in §1 gives an unnormalized lower estimate $e^{-C_KV}N^{-9V-3}$ times the weighted matrix integral on the common ball. [Rooted Haar integral](sector_normalization.md#1-independent-plaquette-variables-for-the-haar-integral) · [Plaquette comparison](plaquette_coercivity.md)

## 5. The ordered eigenvalue integrals

For a quaternionic $k$ by $k$ matrix with distinct positive singular values, vary its left and right quaternionic unitary factors about a real diagonal singular matrix. Each diagonal variation supplies $\mathrm d\sigma_i$ and three imaginary angular coordinates multiplied by $\sigma_i$. For $i<l$, let $x,y$ be the quaternion entries of the two anti-Hermitian angular variations in that place. The changed $(i,l)$ entry and the negative conjugate of the changed $(l,i)$ entry are $\sigma_l x-\sigma_i y$ and $\sigma_i x-\sigma_l y$. Their real Jacobian has modulus $(\sigma_l^2-\sigma_i^2)^4$. The common diagonal unit quaternions form the stabilizer. The angular quotient is compact and its invariant volume is independent of the singular values. The omitted singular and repeated strata have Lebesgue measure zero, by the determinant and the discriminant of the polynomial with roots $\sigma_i^2$ counted once per quaternionic line. Its coefficients are polynomials in the entries by Newton identities with half the complex trace. Thus matrix Lebesgue volume has radial density, up to a fixed positive constant,

$$
 \prod_{\substack{i\\\mathrm{ordered\ singular\ values}}}\sigma_i^3
 \prod_{\substack{i<l\\\mathrm{ordered\ pairs}}}(\sigma_l^2-\sigma_i^2)^4 .
$$

The weight in §1 contributes two more powers of each $\sigma_i$ on a bounded matrix ball, up to constant factors. For the upper bound use $(\sigma_l^2-\sigma_i^2)^4\le\sigma_l^8$ and integrate each small variable up to $Ct_i/\ell$. The integrated power is $1+3+2+8(i-1)=8i-2$. The other variables are bounded. If $j>k$ take $t_0$ below the complementary gap. For the lower bound use the $k=3$ ball of §4. Put $\sigma_i$ for $i\le j$ in intervals $(c_it_i,2c_it_i)$ with $4c_i<c_{i+1}$ and all $c_i$ sufficiently small for $r_i<t_i$. Put the remaining values in fixed disjoint increasing intervals inside the ball above $2c_jt_0$. Every difference factor is now bounded below by a fixed constant times $\sigma_l^8$, with the fourth power included. This gives the same product for all ordered thresholds.

The original massless normalization obeys $(b g)^{9V+3}(g/N)^{60}\le Z_0(g)\le(Bg)^{9V-9}$ for constants $b,B>0$. Dividing the two Haar estimates by their respective normalization bounds and absorbing fixed powers of $N$ and $g$ into $e^{C_KV}$ proves the theorem. [Partition bounds](sector_normalization.md)

In particular, for $0<p<6$ and $0<\delta<t_0$ the unconditioned contribution obeys

$$
 \mathbb E_{\mu_N}\big[\mathbf1_{\mathcal U_N,\;0<r_1<\delta}\,r_1^{-p}\big]
 \le \frac{6}{6-p}\,e^{C_KV}(Ng)^{-9V}\delta^{6-p}.
$$

Integrate the $j=1$ probability bound against $p\,t^{-p-1}\mathrm dt$ and include its boundary term at $\delta$. The matching lower bound makes this moment infinite for $p\ge6$ at each sufficiently fine cutoff. At fixed final lattice the positive projected spectral measure has mass on each field at most the final spinor dimension since its test map is a contraction. Its inverse-energy integral over a low window is bounded by this dimension times the $p=1$ estimate, with the fixed conversion from torus to final-cell units. This proves uniform integrability on the entire flat tube. The same upper estimate bounds its gauge probability by $e^{C_KV}(Ng)^{-9V}$ after integration over the bounded matrix domain. This tends to zero. The complementary gauge configurations enter the full physical two-point problem. [Physical inverse-moment criterion](infrared_gluino_sources.md#3-a-positive-resolvent-test-in-final-physical-units)

## 6. The physical two-point matrix at separated vertices

Fix the final lattice with $V_b=(N/b)^4$ sites, where the scale ratio $b$ is a power of three. For final vertices $x,y$ write $F_x,F_y$ for the radial fine average followed by the composed rooted site average and restriction to the whole spin-color fiber at the indicated vertex. Work in the unitarily identified physical spinor space. Each row has norm at most one, preserves chirality and intertwines the quaternionic structures. The physical contact-removed propagator in final cell units, evaluated at one fine link field before Haar integration, has negative-to-positive chiral block

$$
 h_{xy}(\delta)=
 \left[F_x(ba\not D)^{-1}\mathbf1_{(0,\delta)}(\ell|\not D|)F_y^\dagger\right]_{+-}.
$$

Here $\delta=\infty$ retains the full inverse. Gauge rotations at the two vertices act by unitaries, so each singular value is gauge invariant, including when $x\ne y$. Let $\sigma_i(h)$ be in *decreasing* order, counted once per quaternionic line. For $1\le j\le3$ and $T_1\ge\cdots\ge T_j\ge T_0$, put

$$
 \mathcal E=\{\mathcal U_N,\ \sigma_i(h_{xy}(\infty))>T_i
                          \text{ for every }1\le i\le j\}.
$$

For a fixed final lattice, with constants allowed to depend on it,

$$
 e^{-C_KV}(Ng)^{-9V}
 \prod_{\substack{1\le i\le j\\\mathrm{ordered\ singular\ values}}}T_i^{-(8i-2)}
 \le \mu_N(\mathcal E)
 \le e^{C_KV}(Ng)^{-9V}
 \prod_{\substack{1\le i\le j\\\mathrm{ordered\ singular\ values}}}T_i^{-(8i-2)}.
$$

In particular the sixth, twentieth and forty-second moments of the first, second and third singular values, respectively, are infinite under the **full massless law** at each sufficiently fine cutoff. These are moments of a conditional propagator as a function of the fine gauge links. The physical multi-gluino insertion uses an antisymmetrized Pfaffian. [Physical two-point formula](physical_gluino_block.md#5-iterating-the-sector-ward-identity-at-arbitrary-physical-resolutions) · [Witten's insertion prescription](https://arxiv.org/html/2611.05051v1#S2.SS3)

**Proof.** Singular-value min–max for a contraction on either side gives $\sigma_i(h_{xy}(\infty))\le (N/b)/r_i$ at every invertible field. For the lower bound use precisely §4's central trial fields. In fine cell units a normalized vacuum constant has value $N^{-2}$ times its unit spin-color vector. Each radial weight has integral one. The rooted row sums $b^4$ sites with coefficient $b^{-2}$. Thus the flat row on constants is $V_b^{-1/2}$ times an isometry at every final vertex.

For any prescribed small $\eta>0$, the trial fields can be taken to have $\ell\|\not D-\not\partial\|<\eta$ and every link within $\eta/N$ of the identity by §3, on first choosing $z$, the trial ball and its noise small enough. The Pauli rotation along each rooted path then differs from one by at most $C\eta$, since that path contains at most $4(b-1)$ fine edges. The radial segment has length at most $Ca$ and uniformly small potential. The finite local polar formula bounds the vertex-frame error by $C\eta$, giving a total radial contribution within $C\eta$ of the flat one in the common frame. Consequently the perturbed row on constants differs from its flat value by at most $C\eta V_b^{-1/2}$. [Rooted paths and weights](rooted_gluino_spectral_weight.md#1-transport-along-the-common-part-of-two-rooted-paths)

The free physical gap above the twelve constants is $2\pi/\ell$. By min–max the lowest twelve perturbed singular values are at most $\eta/\ell$ and the rest are at least $(2\pi-\eta)/\ell$. On the low subspace any unit vector $\psi$ therefore has $\|\not\partial\psi\|\le2\eta/\ell$ and $\|(1-P)\psi\|\le\eta/\pi$. Choose $\eta$ small relative to $V_b^{-1/2}$. The preceding row bound, $\|F_x\|\le1$ and the triangle inequality give $\|F_x\psi\|\ge V_b^{-1/2}/2$ there, for both chiralities and every vertex. Each low chiral space and each final chiral fiber have quaternionic dimension three. Their row maps are thus invertible with uniformly bounded inverses. Restriction to fewer low modes gives an injection with the same lower bound.

On these trials the unfiltered $h_{xy}$ is the sum of the lowest three inverse quartets compressed between these two row maps and a matrix of norm at most $(N/b)/(2\pi-\eta)$. Applying singular-value min–max to the inverse row maps and then subtracting this norm gives

$$
 \sigma_i(h_{xy}(\infty))
 \ge \frac{N/b}{4 V_b r_i}-\frac{N/b}{2\pi-\eta},\qquad 1\le i\le3 .
$$

Use the same ordered shells of §5, now with $r_i<c/T_i$ and $c$ sufficiently small. Their trial integral proves the lower bound simultaneously for every pair of vertices on this final lattice.

For $0<p<6$ the same argument gives a sharp exponent for the low-energy physical source itself,

$$
 e^{-C_{K,p}V}(Ng)^{-9V}\delta^{6-p}
 \le\mathbb E_{\mu_N}\!\left[\mathbf1_{\mathcal U_N}
                              \|h_{xy}(\delta)\|^p\right]
 \le e^{C_{K,p}V}(Ng)^{-9V}\delta^{6-p},\qquad 0<\delta<t_0 .
$$

The upper bound uses §5 and the contraction estimate. Take $t_0<2\pi-\eta$ in the trial. Whenever $r_1<\delta$, the retained negative and positive subspaces consist solely of low modes. The two restricted row maps have left inverses of norm at most $2V_b^{1/2}$ on their images. Their adjoints have right inverses with the same bound. Hence the compressed inverse has norm at least $(N/b)/(4V_b r_1)$. Integrating the $j=1$ trial event proves the lower bound. In particular $p=2$ gives the fourth power of the window width for the mean squared full-fiber matrix on the tube. [Filtered matrix calculation](flat_gluino_spectrum.py)
