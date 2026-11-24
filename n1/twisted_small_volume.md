# The magnetic partition function and the half-instanton action

Use the four-corner action on the square four-torus of side $\ell$, with $N$ sites per axis, $3\mid N$, spacing $a=\ell/N$, normalized fundamental link Haar measures and periodic massless adjoint spinors. The coupling is $g$, and both theta angles vanish. Write $Z_0(\sigma;g)$ for the massless partition function with fixed plaquette signs $\sigma$ representing the external center flux. Below, $\sigma_{12}$ denotes unit flux through the $12$ torus alone, and $\sigma_{12,34}$ denotes unit flux through both indicated tori. The spin and supersymmetry representations are unchanged by this background for the center symmetry. All limits in $g$ below are taken at fixed $N$. [Center coupling](center_axial_response.md) · [Four-corner gauge action](plaquette_rotations.md#2-an-exactly-invariant-four-corner-action)

## 1. The single-flux normalization

For some $C,\kappa>0$ independent of $N$,

$$
\left|\log\lim_{g\downarrow0}\frac{Z_0(\sigma_{12};g)}{Z_0(1;g)}\right|
\le C e^{-\kappa N}.
$$

There are four gauge-inequivalent zero-action configurations in the numerator. Anber and Poppitz use the one-flux denominator in Eq. (2.11) of their first calculation. Their subsequent path-integral count distinguishes four configurations for $SU(2)$ by the two center holonomies. The calculation below gives their relative weight against the periodic compact integral in a common Haar and heat normalization. [Anber–Poppitz (2022), §2](https://arxiv.org/abs/2210.13568) · [Anber–Poppitz (2024), §5.3 and Appendix G](https://arxiv.org/abs/2408.16058)

**Flat orbits.** On a contractible covering box the closed plaquette signs are an edge-sign coboundary. Change those signs to apply the curvature–plaquette comparison in that box. Covariant site shifts and all reconstructed adjoint data are unchanged by the edge signs. The global shift commutator is controlled by the sign-corrected fundamental plaquette. The coercivity proof therefore bounds the action below by a positive constant times the sum of $\|1-\sigma_p U(p)\|^2$ over faces, also for the corner average. Hence its zeros are precisely $U(p)=\sigma_p\mathbf1$. Four cycle holonomies determine such a configuration in rooted tree gauge because changing a path on the simply connected cover multiplies its transport by the prescribed product of face signs. The four cycle relations then suffice to descend. [Plaquette coercivity, §§1–4](plaquette_coercivity.md) · [Explicit seam representative](center_plaquettes.md#a-flat-adjoint-sector-of-positive-weight)

The first two holonomies anticommute. In the unit quaternions conjugation of either by the other changes its sign, so both are purely imaginary. Their anticommutator then gives zero Euclidean inner product of their unit axes. Simultaneous conjugation takes the ordered pair to $\mathrm i,\mathrm j$. Their common centralizer is $\{1,-1\}$. The third and fourth holonomies are consequently independent signs. Traces of these two holonomies distinguish all four orbits. Multiplication by flat seam signs preserves the complete density and equates their contributions.

In the parallel adjoint frame the three real color axes have boundary phases

$$
 (0,\pi,0,0),\qquad(\pi,0,0,0),\qquad(\pi,\pi,0,0).
$$

At each phase $\theta$ the physical momenta are $(2\pi j+\theta)/\ell$ for Fourier labels $j\in\mathbb Z^4$. The smallest gluino singular value is $\pi/\ell$. Each lattice momentum has a nonzero gradient covector. The kernel of the linearized plaquette curl on that momentum consists of its gradients, since exterior multiplication by a nonzero covector is exact in degree one. The normal gauge Hessian is positive by plaquette coercivity. Of the $12V$ real link directions, with $V=N^4$, exactly $3V$ are tangent to a gauge orbit. The massless heat weight is positive and smooth near every minimum by the gap. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §2.2](https://arxiv.org/html/2611.05051v1#S2.SS2)

**Gaussian coefficient.** Use $r(k)$ from the [flat determinant calculation, §§2–3](flat_mass_correlation.md#3-cancellation-at-zero-momentum). It is the logarithm of the flat Majorana factor times the square root of the covariant gradient determinant divided by the transverse gauge Hessian determinant, per color and momentum. The four-corner Hessian agrees with the based-plaquette Hessian because, in a flat parallel frame, the linear curl for another corner is a signed covariant translate and the flat convolution commutes with that translation. In the Pauli metric each site group has volume $16\pi^2$. The orbit map has volume Jacobian the square root of the covariant gradient Gram determinant and covers the orbit twice. Integration in its $9V$ normal directions gives

$$
 \lim_{g\downarrow0}g^{-9V} Z_0(\sigma_{12};g)
 =\frac{4}{2}\frac{(2\pi)^{9V/2}}{(16\pi^2)^{3V}}
 \exp\!\left[
 \sum_{\substack{\theta\\\mathrm{three\ color\ phases\ above}}}
 \sum_{\substack{j\in\{0,\ldots,N-1\}^4\\\mathrm{lattice\ momenta}}}
 r\big((2\pi j+\theta)/N\big)\right].
$$

Indeed, in orbit-normal coordinates the density and the gauge action are smooth and the normal quadratic form is nondegenerate. Dilating the normal coordinates by $g$ gives Gaussian domination. The complement of fixed orbit tubes has a positive lower bound on the sign-corrected plaquette sum by compactness, so it is exponentially suppressed at fixed $N$. This also proves $0<Z_0(\sigma_{12};g)<\infty$ at every $g>0$ on these lattices.

In the periodic denominator the sixteen central orbits contribute the reduced matrix integral. The four-corner average preserves its quartic form $\tfrac V2\sum_{\mu<\nu,\ \mathrm{coordinate\ planes}}|[X_\mu,X_\nu]|^2$ for constant Pauli link logarithms $X_\mu$ and the free transverse Hessian. The four-corner action bounds the original action divided by four, so the same central and regular estimates at coupling $2g$ dominate the rescaled integrals. The periodic coefficient is therefore the [previously evaluated one](weak_coupling_measure.md#3-regular-flat-holonomies-and-the-partition-coefficient), including its flat momentum product $P_N(0)$. The ratio of the prefactors equals

$$
 \frac{2(16\pi^2)(2\pi)^{9/2}}{512\sqrt2\,\pi^{13/2}}=1 .
$$

Sampling the absolutely convergent Fourier series of $r$ now gives the exact finite-$N$ correction,

$$
 \log\lim_{g\downarrow0}\frac{Z_0(\sigma_{12};g)}{Z_0(1;g)}
 =-4N^4\!
 \sum_{\substack{m\in\mathbb Z^4,\ (m_1,m_2)\notin(2\mathbb Z)^2\\
                 \mathrm{Fourier\ modes}}}\widehat r(Nm).
$$

In fact the three characters minus the three periodic colors give $(-1)^{m_1}+(-1)^{m_2}+(-1)^{m_1+m_2}-3$. Periodic analyticity of $r$ gives $|\widehat r(n)|\le C e^{-c|n|_1}$, proving §1. The ratio uses identical measures in both sectors. No absolute Hamiltonian index enters it.

## 2. The charge-one-half exponent on the compact links

Let $O_{-,a}(1)$ be the constant-profile negative-chirality site mass insertion with the physical normalization in the [source calculation](chiral_pair.md). In the next display the integral in the numerator is **unnormalized**, with its positive source sign, in the indicated two-flux background. Dividing by $a$ converts the insertion to cell mass units. For all sufficiently large $N$,

$$
 4\pi^2
 \ \le\
 \lim_{g\downarrow0}-g^2\log
 \frac{\left|\displaystyle\int_{\sigma_{12,34}} O_{-,a}(1)\right|}
      {a\, Z_0(\sigma_{12};g)}
 \ \le\ 4\pi^2+C N^{-8}.
$$

The constant depends on the fixed interpolation and torus. In particular sending $N$ to infinity after this inner limit gives $4\pi^2$. The two-flux partition without insertions vanishes identically at zero mass. The normalization in this formula uses the positive one-flux partition of §1. [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Signed mass and saturation](center_axial_response.md#2-a-nonzero-single-chiral-insertion-in-the-two-flux-background)

**Laplace integral.** Let $n_-,n_+$ be the complex dimensions of the two chiral kernels. The site coefficient divided by $a$ is positive exactly on $(n_-,n_+)=(2,0)$ in this integral. There the positive primed weight multiplies $\operatorname{Tr}G_1/2$, where $G_1$ is the site-average Gram operator on the negative kernel. Kernel injection makes this factor positive. The coefficient on all admissible links is bounded at fixed $N$ by the gapped heat factor and the finite site Pfaffian minor. At an active strictly admissible field the gap above the protected kernel, its index, and the source coefficient persist on a neighborhood of positive Haar measure. Consequently the negative logarithm times $g^2$ of the numerator divided by $a$ tends to the infimum of $S_g$ on these fields. Indeed the whole integral is at most a finite constant times the exponential of minus the infimum divided by $g^2$. Every action value within $\delta>0$ of the infimum has a neighborhood with positive integrated coefficient and action at most the infimum plus $2\delta$. Section 1 gives zero for the corresponding logarithmic rate of the denominator.

In this index convention the topological charge on contributing fields is $(n_--n_+)/4=1/2$. The shifted gauge connection $\nabla'$ lives on the same real adjoint bundle as Craig's $\nabla^0$. Chern–Weil and the Pauli metric give

$$
 \tfrac12\|F_{\nabla'}\|_2^2
 =4\pi^2+\left\|\tfrac12(F_{\nabla'}-*F_{\nabla'})\right\|_2^2 .
$$

Here $*$ is the oriented Euclidean Hodge star. Every signed-corner plaquette square in $S_g$ is nonnegative. This proves the lower bound.

**A quantitative upper bound.** Use the reducible $SO(3)$ bundle $\mathbb R\oplus L_{\mathbb R}$ whose complex line $L$ has first Chern periods $c_{12}=c_{34}=1$. The parallel generator is $T_3=-\mathrm i\sigma_3/2$ in the Pauli metric. Sample its constant-curvature connection with physical curvature $(2\pi/\ell^2)T_3(\mathrm dx^1\wedge\mathrm dx^2+\mathrm dx^3\wedge\mathrm dx^4)$. In cell coordinates $y=x/a$ the flux coefficient is $b=2\pi/N^2$. Each sign-corrected plaquette in a fixed corner orientation has constant parallel skew part. Thus every plaquette convolution in the four-corner action vanishes since its scalar symbol has $L_s(0)=0$.

In a fixed covering box in a radial Cartan frame the edge angles are exactly linear in $b$. Craig's local projector and its frame are analytic in these angles with uniform bounds after two spatial derivatives of the curvature. Color rotations about $T_3$ force the reconstructed curvature to be in its parallel real line. On this line the reconstructed neutral vector has the real unit column of Craig weights and zero connection form. Conjugation reversing $T_3$ takes $b$ to $-b$, so the scalar curvature coefficient is odd in $b$, also after spatial differentiation. These Taylor statements are local and require no continuous variation of the quantized flux on the torus. The linear coefficient is the constant two-form by affine reproduction. In the two charged lines the 24 ordered radial coordinate paths give opposite enclosed areas in pairs. In fact, the relative area of each path from its straight segment is half the signed displacement product in the $12$ plane plus half the signed product in the $34$ plane. Each of the four sign pairs occurs six times. The path average therefore has a positive cosine factor near zero flux, so its polar part is analytic there. The derivative estimates in cell units are therefore

$$
 \left\|F_{\nabla^0}-
 bT_3(\mathrm dy^1\wedge\mathrm dy^2+\mathrm dy^3\wedge\mathrm dy^4)
 \right\|_{C^2(\mathrm{cell})}\le C |b|^3 .
$$

The bounds are uniform from cell to cell by the constant curvature and local radial frames. In the parallel neutral line the shift $K_{\nabla^0}\mathrm d_{\nabla^0}^*F_{\nabla^0}$ is ordinary convolution of the divergence with the integrable regulator kernel. The same estimate bounds its first derivative by $C|b|^3$, and the bracket square vanishes in the line. The anti-self-dual part of $F_{\nabla'}$ thus has norm at most $C|b|^3$ on each unit cell. The action of this sampled field lies between $4\pi^2$ and $4\pi^2+C N^4|b|^6=4\pi^2+C' N^{-8}$. [Affine reproduction](plaquette_coercivity.md#2-craig-interpolation-reproduces-infinitesimal-constant-curvature) · [Shift in cell units](smooth_gauge_force.md#2-the-two-covariant-convolutions)

The reducible connection itself has extra neutral zero modes. To pass from its action to the infimum over **contributing** fields, use the smooth charged one-form $v$ of the [kernel-lifting construction](center_axial_response.md#2-a-nonzero-single-chiral-insertion-in-the-two-flux-background). For some fixed small $t_*>0$ the continuum connection $A+t_*v$ has kernels $(2,0)$, as do its sufficiently fine samples. Sample the entire path $A+tv$, $0\le t\le t_*$, using continuous lifts on each edge. Compact smooth-family sampling gives strict admissibility with the same signs throughout for large $N$. Edge transport solves a linear ordinary differential equation analytic in $t$. The separated projector and its polar frames identify the local fine-operator domains along the path. On this fixed domain the gapped inverse is analytic by a Neumann series around each real $t$. The finite site Dirac matrix is consequently real analytic throughout the interval. Its site kernel equals the reconstructed kernel. The sum of squared moduli of the $(12V-2)$-rowed minors is real analytic and positive at $t_*$. It cannot vanish on any interval at zero. The fixed index forces at least two zero modes, so points with this sum positive have kernels $(2,0)$ and approach the unperturbed field. Action continuity gives the claimed upper bound on the infimum. [Craig's sampled reconstruction](https://arxiv.org/html/2610.09093v1#A1) · [Local analytic bundle identification](sector_normalization.md#4-a-lower-trial-integral-for-the-saturated-charge-one-numerator) · [Kernel isomorphism](blocked_gluino.md)

## 3. A positive site determinant for the saturated numerator

The numerator and denominator of §2 can use the same fixed chiral site space in a rational hybrid Monte Carlo calculation. Let $D$ be the dimensionless blocked site Dirac matrix with contact $1/2$, and let $P_+=(1+\gamma_5)/2$ be its fixed site chirality projection. In this section $K_+$ is $D^\dagger D/4$ restricted to that positive-chirality space of complex dimension $6V$. Write $L=\not D_f+2B^\dagger B$ for the gapped fine operator, with $B$ the covariant site average, and $\mathrm dH$ for normalized link Haar measure. At every $g>0$ the ratio is exactly

$$
 \frac{\left|\displaystyle\int_{\sigma_{12,34}} O_{-,a}(1)\right|}
 {a\,Z_0(\sigma_{12};g)}
 =
 \frac{\displaystyle
 \int_{\substack{\sigma_{12,34}\\ n_--n_+=2}}
 e^{-S_g/g^2}\mathcal W(L)\sqrt{\det K_+}\,\mathrm dH}
 {2\displaystyle
 \int_{\substack{\sigma_{12}\\ n_--n_+=0}}
 e^{-S_g/g^2}\mathcal W(L)\sqrt{\det K_+}\,\mathrm dH}.
$$

Each integration includes the indicated admissibility condition. On the positive part of either integrand all eigenvalues of $K_+$ are strictly positive, including in the numerator with two protected **negative** modes.

**Proof.** The Ginsparg–Wilson and adjoint relations give $D+D^\dagger=D^\dagger D=DD^\dagger$. The operator $D-D^\dagger$ interchanges chiralities, commutes with $D^\dagger D$, and its absolute square is $D^\dagger D(4-D^\dagger D)$. Thus each squared singular value strictly between zero and four has equal multiplicities in the two chiralities. At singular value two the normalized singular factor is one. On invertible fields this gives $\operatorname{Pf}(CD)/\operatorname{Pf}(2C)=\sqrt{\det K_+}$ with the positive orientation. Both sides vanish on accidental kernels at index zero. [Majorana factorization](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino)

At index two with minimal kernel, insert a site mass $uP_-$, where $u$ is in cell units and $P_-=1-P_+$. The source contact term for a single bilinear multiplies the empty Pfaffian, which vanishes. The kernel of the normal matrix $D$ is a reducing subspace for both $D$ and $P_-$. The normalized mass Pfaffian has the factor $u/2$ on the two protected modes. Since the complementary normalized singular factors pair as above, its derivative at zero is $\sqrt{\det K_+}/2$. At larger kernels in this sector, surviving positive zero modes kill the insertion and the opposite-chirality determinant. Source saturation excludes all other indices from the numerator, even when $K_+$ is invertible there. Multiplication by the same gapped weight $\mathcal W(L)$ in both integrals gives the formula. [Source polynomial including the site contact](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3)

For a complex pseudofermion $\phi$ on the positive site chirality, the Gaussian integral with quadratic form $K_+^{-1/2}$ gives $\sqrt{\det K_+}$ in normalized complex Gaussian units. For a rational approximation $r(x)=c_0+\sum_{j\in\mathrm{poles}}c_j/(x+d_j)$ with real coefficients and $d_j>0$, differentiation of each shifted inverse gives

$$
 \delta[\phi^\dagger r(K_+)\phi]=-
 \sum_{\substack{j\\\mathrm{rational\ poles}}}c_j
 [(K_++d_j)^{-1}\phi]^\dagger\,\delta K_+\,[(K_++d_j)^{-1}\phi].
$$

If $|\sqrt{x}\,r(x)-1|\le\epsilon<1$ on the spectrum, the exact correction after Gaussian integration is $\det[K_+^{1/2}r(K_+)]$. Its absolute log is bounded by $-6V\log(1-\epsilon)$. The full link action also contains $-\log\mathcal W(L)$ and the compact gauge term. Measurements in two normalized ensembles separately require a relative free-energy measurement to evaluate the ratio. [Clark–Kennedy, RHMC](https://arxiv.org/abs/hep-lat/0608015)

For the denominator one spectral interval has a fixed-$N$ error estimate. At every magnetic flat minimum, $\|D^{-1}\|\le1/2+N/\pi$ by the block inverse identity, the physical flat gap in §1 and $\|B\|\le1$. Thus $K_+\ge(1+2N/\pi)^{-2}$. By continuity, in a neighborhood of all four orbits its least eigenvalue exceeds half this bound. Outside that neighborhood the action is bounded below by a positive constant by §1. The finite upper bound for the heat weight and the $g^{9V}$ vacuum denominator then give

$$
 \mathbb P_{\sigma_{12},g}\!\left\{\lambda_{\min}(K_+)
 <\frac{1}{2(1+2N/\pi)^2}\right\}\le C_N e^{-c_N/g^2}
$$

for sufficiently small $g$ at this fixed $N$. In the numerator the reducible sample has a parallel neutral line with positive-chirality zero modes. Section 2 gives contributing fields arbitrarily close to it. Thus the infimum of $\lambda_{\min}(K_+)$ on the positive numerator support is zero at every sufficiently large fixed $N$.

**Uniform rational interval with a determinant correction.** Replace $K_+$ in the pseudofermion Gaussian by $K_++\delta\mathbf1$ for a scalar $\delta>0$, preserving the index restriction and the physical massless operator. The interval for rational approximation is now $[\delta,1+\delta]$ on every admissible field. Multiply the exact shifted site weight by $\sqrt{\det[K_+(K_++\delta\mathbf1)^{-1}]}$ to recover the original measure, with value zero at an accidental kernel. For a positive rational approximation $r$ used in the Gaussian, the combined correction is $\det[K_+^{1/2}r(K_++\delta\mathbf1)]$. On the full index-two sector,

$$
 0\le \sqrt{\det(K_++\delta\mathbf1)}-\sqrt{\det K_+}
 \le (1+\delta)^{3V}-1 .
$$

Indeed the charge antiunitary commutes with $K_+$ and squares to $-\mathbf1$, so the positive square roots of the complex determinants are products over $3V$ quaternionic eigenvalues in $[0,1]$, with the indicated shift in the first product. Expand the difference and bound each product of unshifted eigenvalues by one. On the entire index-two sector $S_g\ge4\pi^2$, including fields at which the unshifted determinant vanishes. Dropping the determinant correction would therefore give an absolute excess in the unnormalized numerator divided by $a$ at most

$$
 \tfrac12 \sup_U\mathcal W(L)\,e^{-4\pi^2/g^2}
 \big[(1+\delta)^{3V}-1\big].
$$

The supremum is finite at fixed $N$. For every $\eta>0$, §2 supplies a strictly positive lower bound on the same unshifted numerator divided by $a$ of the form $c_{N,\eta}\exp[-(4\pi^2+C N^{-8}+\eta)/g^2]$. Consequently even the **uncorrected** shift $\delta=e^{-t/g^2}$ gives relative excess tending to zero at fixed sufficiently large $N$ whenever $t>C N^{-8}$. Choose $\eta<t-C N^{-8}$ and use $(1+\delta)^{3V}-1\le 3V\delta(1+\delta)^{3V-1}$. This comparison controls the displacement of the determinant in the source integral. A numerical evaluation of the ratio requires the off-flat Dirac and gapped heat factors. The physical condensate also requires the two-flux fluctuation prefactor and the renormalization of the bilinear.

## 4. Recovering one local bilinear from positive masses

Let $Z^{\rm site}_{N,\sigma}(m)$ use the physical scalar site mass $m>0$, at fixed bare coupling $g$, with **all** admissible links at the specified center flux $\sigma$ integrated. The fine insertion is $am B^\dagger B$ in cell units, as in the [constant site mass calculation](chiral_pair.md#7-two-original-site-masses-at-fixed-physical-separation). Put $x=(am/2)^2$. The two mass functions below have continuous endpoint values at $x=0$.

$$
 Z^{\rm site}_{N,\sigma_{12}}(2\sqrt{x}/a),\qquad
 \frac{Z^{\rm site}_{N,\sigma_{12,34}}(2\sqrt{x}/a)}{\sqrt{x}} .
$$

Both are polynomials in $x$ with nonnegative coefficients. At $0<x\le1$ the full normalized squared site operator used in either integrand has spectrum in $[x,1]$, for every gauge field. For a real site profile $f_a$ with arithmetic mean $\bar f_a=V^{-1}\sum_{i\in\mathrm{sites}} f_a(i)$,

$$
 \frac{\left|\displaystyle\int_{\sigma_{12,34}}O_{-,a}(f)\right|}
 {a\,Z_0(\sigma_{12};g)}
 =
 \frac{|\bar f_a|}{4}\,
 \frac{\displaystyle\lim_{x\downarrow0}Z^{\rm site}_{N,\sigma_{12,34}}(2\sqrt{x}/a)/\sqrt{x}}
 {\displaystyle\lim_{x\downarrow0}Z^{\rm site}_{N,\sigma_{12}}(2\sqrt{x}/a)} .
$$

**Determinant.** The [finite-rank mass identity](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino) gives the positive square root of the absolute complex determinant of $\sqrt{x}\mathbf1+(1-\sqrt{x})D/2$ times $\mathcal W(L)$. Its normalized squared operator is

$$
 \big[\sqrt{x}\mathbf1+(1-\sqrt{x})D/2\big]^\dagger
 \big[\sqrt{x}\mathbf1+(1-\sqrt{x})D/2\big]
 = x\mathbf1+(1-x)D^\dagger D/4 .
$$

For $k=n_-+n_+$ complex zero modes the determinant weight, divided by $\mathcal W(L)$, is

$$
 (\sqrt{x})^{k/2}
 \prod_{\substack{0<s<2\\\mathrm{site\ singular\ quartets}}}
 \left[\frac{s^2}{4}+x\left(1-\frac{s^2}{4}\right)\right].
$$

Here each quartet of a singular value $s$ enters once. The eigenvalue $2$ gives a factor one. At fixed $N$ the degree is bounded by the site dimension and at $x=1$ the product is one. In the one-flux background $k/2$ is even, while in the two-flux background it is odd, by the mod-four index and the quaternionic pairing. After extracting the common $\sqrt{x}$ in the latter case every coefficient at fixed links is nonnegative. Integration against $e^{-S_g/g^2}\mathcal W(L)\,\mathrm dH$ proves both polynomial claims and preserves their endpoint values. [Center flux and index](center_axial_response.md#1-the-bundle-obstruction-and-the-exact-sign)

**Source normalization.** The one-flux constant coefficient is exactly $Z_0(\sigma_{12};g)$. The two-flux constant coefficient receives only $k=2$, hence $(n_-,n_+)=(2,0)$ or $(0,2)$. On $(2,0)$ its site factor is $\sqrt{\det K_+}$, twice the one-bilinear site coefficient divided by $a$ in §3. An orientation-reversing lattice reflection exchanges the two chiralities. It preserves the four-corner action and both mod-two fluxes. A reflected representative differs from the original by an edge-sign coboundary, whose change of variables preserves the heat weight, adjoint sources and Haar measure. Thus the other chirality contributes equally, yielding the factor $1/4$. The same coboundary argument with every lattice translation gives identical unnormalized one-bilinear coefficients at every site. Linearity in $f_a$ gives the displayed profile formula, including exact vanishing at zero mean. [Corner reflections](plaquette_rotations.md#2-an-exactly-invariant-four-corner-action) · [Source through kernels](https://arxiv.org/html/2611.05051v1#S2.SS3)

**Finite-mass bounds.** Let $P$ denote either polynomial displayed at the start of this section. For $0<x<y\le1/2$,

$$
 0\le P(0)-\frac{yP(x)-xP(y)}{y-x}
 \le xy P(1),\qquad P(0)\le P(x).
$$

Indeed the secant expression evaluates the constant and linear monomials exactly at zero. For the monomial of degree $j\ge2$ the deficit is $xy\sum_{\substack{0\le h\le j-2\\\mathrm{divided\ difference\ powers}}}y^{j-2-h}x^h$, with $h$ enumerating the powers in the divided difference. The sum lies between zero and $(j-1)2^{2-j}\le1$. Summing with the nonnegative coefficients proves the inequalities. For $y=2x\le1/2$, the secant becomes $2P(x)-P(2x)$ and the deficit is bounded by $2x^2P(1)$. Clipping the lower bound at zero and taking the smaller upper bound gives an explicit interval for each endpoint. Divide the numerator lower bound by the denominator upper bound, and the numerator upper bound by the denominator lower bound when the latter is positive. At fixed cutoff it becomes positive for sufficiently small $x$ because the exact one-flux denominator is positive. Multiply both bounds by $|\bar f_a|/4$.

At $x=1$ the site determinant equals one and each partition still includes its full gapped heat and gauge weights. Positive-mass RHMC can use the full squared operator with the inverse fourth root in the pseudofermion action. The resulting spectral interval is fixed before sampling, including all topological sectors. Ratios of partition functions across center backgrounds still require their relative free energies. The finite-mass error bound involves $P(1)$ in the same unnormalized sector and gives no cutoff-uniform relative variance.

**A common positive reference.** There is an explicit ensemble in which these relative normalizations are sector frequencies. In the union of the two flux classes allow each fundamental face to lie within $\varepsilon/2$ of either center. Its unique nearest sign $\sigma_p(U)$ is closed by the cube identity. Keep configurations whose sign class is either $b_{12}=1$ alone or $b_{12}=b_{34}=1$. Use the signed-corner action evaluated with these actual signs and the density $e^{-S_g/g^2}\mathcal W(L)\,\mathrm dH$, normalized on the union. This is an auxiliary integration law for comparing the two fixed external sources. [Closure of plaquette signs](center_plaquettes.md) · [Change of edge lifts](center_axial_response.md)

For any specified sign representative its domain is disjoint from those for the other representatives. The edge-sign group acts transitively on the representatives of a given class and preserves its integral. Each class contains $2^{3V-3}$ sign representatives. Indeed, over the field of two elements there are $4V$ edge coordinates, and the kernel of their curl has dimension $(V-1)+4$ from vertex differences and the four circle periods. Summing over representatives therefore multiplies both fixed-source integrals by the same factor. At mass $2/a$ their ratio is the ratio of the two class probabilities in this auxiliary law. For $0<x\le1$, multiply the appropriate class indicator by the field's determinant polynomial from this section, with the factor $1/\sqrt{x}$ in the two-flux class. Extend to $x=0$ by continuity. The expectation gives its $P(x)$ divided by $Z^{\rm site}_{N,\sigma_{12}}(2/a)+Z^{\rm site}_{N,\sigma_{12,34}}(2/a)$. Each such observable lies in $[0,1]$, since its fieldwise polynomial has nonnegative coefficients summing to one at $x=1$. All entries of the secant bounds can thus be measured in the same normalization. Along every continuous admissible trajectory each plaquette sign is fixed. Sampling the auxiliary class frequencies requires a move between components or a separate computation of their relative weights.
