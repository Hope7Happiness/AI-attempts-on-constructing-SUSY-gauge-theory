# The weak-coupling coefficient of two site gluino masses

Let $O_{\epsilon,a}(f)=a(B\lambda)^TC P_\epsilon f_a(B\lambda)/2$ be the project's site mass of chirality $\epsilon$ on a torus of side $\ell$, with spacing $a=\ell/N$, $3\mid N$, and $V=N^4$. The site multiplier samples the fixed real physical profile $f$. Write $\bar f_a=V^{-1}\sum_{\substack{i\\\mathrm{lattice\ sites}}}f(ai)$ and $\bar f=\ell^{-4}\int f(x)\,\mathrm d^4x$; use the same averages for $h$. With the original massless Majorana orientation and gauge action, the connected correlation satisfies

$$
 \lim_{N\to\infty}\lim_{g\downarrow0}
   g^3\langle O_{-,a}(f)O_{+,a}(h)\rangle_{g,0}^{\rm conn}
 =4\sqrt2\,\pi^{3/2}\ell^2\,\bar f\bar h .
$$

At each fixed $N$ the inner limit is a single coefficient times $\ell^2\bar f_a\bar h_a$. The coefficient differs from $4\sqrt2\,\pi^{3/2}$ by at most $C e^{-\kappa N}$ with $C,\kappa>0$ independent of $N$. The $g\downarrow0$ limit is taken first. The proof uses Craig's reconstruction on flat links, Witten's zero-mode insertion, and the exact reduced $SU(2)$ integral in the source-free normalization. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Krauth–Nicolai–Staudacher](https://arxiv.org/abs/hep-th/9803117) · [Full source-free normalization](weak_coupling_measure.md)

## 1. The four-source integral on the regular flat locus

Each single mass has zero mean by the index and chirality. The two opposite chiralities saturate precisely the four parallel neutral spinors on every noncentral flat connection. The two complex zero modes in each chirality constitute one quaternionic line. On it the compression of $B^\dagger f_a B$ is exactly $\bar f_a$ times the identity: the parallel section of norm one has site values of norm $V^{-1/2}$, since the covariant cell average reproduces a parallel section. Thus the unnormalized insertion at a regular flat field $U$, before the gauge exponential, equals

$$
 a^2\bar f_a\bar h_a\,\mathcal W'(\not D_f[U]),\qquad
 \mathcal W'(\not D_f[U])
  =\lim_{m\downarrow0} m^{-2}\mathcal W(\not D_f[U]+m)>0 ,
$$

where $m$ and $\not D_f$ are in cell units. The product sign follows by independent positive masses on the two kernel lines. The gapped determinant and finite site Pfaffian minors give a continuous four-source coefficient through the singular field. For invertible fields it equals the squared chiral covariance with its Majorana factor. [Mixed mass coefficient and saturation](chiral_pair.md#6-a-cutoff-independent-lower-bound-for-opposite-chiralities) · [Finite source formula](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino)

Use the product Pauli metric on the $4V$ link groups. Away from the sixteen central orbits, the flat locus is a smooth manifold of codimension $d+6$, where $d=9(V-1)$. The normal Hessian of the unit-coupling action $S_g$ is strictly positive by plaquette coercivity and the flat covariant cochain complex. On a compact regular patch dilate its normal coordinates by $g$. The continuous source takes its flat value in the limit, and a normal Gaussian dominates the integral. Thus its leading integral has power $g^{d+6}$, with Gaussian normal factor $(2\pi)^{(d+6)/2}/\sqrt{\det_\perp\operatorname{Hess}S_g}$. Haar probability is Riemannian link volume divided by $(16\pi^2)^{4V}$. [Normal space and coercivity](weak_coupling_measure.md#3-regular-flat-holonomies-and-the-partition-coefficient)

For the missing neighborhoods use the central slice of the [massless partition proof](weak_coupling_measure.md#2-integration-along-the-nearly-commuting-directions). There $r$ is the longest constant Pauli row, $z$ the six perpendicular coordinates of the other rows and $Y$ the $d$ transverse nonconstant coordinates. The action bounds $c_N(r^2|z|^2+\|Y\|^2)$ from below. In a site Pfaffian minor with up to four positions deleted, at least eight of the twelve vacuum null directions remain at the central field. On this chart the site matrix differs from its central value by at most $C_N(r+\|Y\|)$ in norm. Its skew minors are therefore bounded by $C_N(r+\|Y\|)^4$ by singular-value min–max and the Pfaffian square identity. The other factors in the coefficient are bounded at this cutoff. This estimate includes points with exact kernels.

At $r\le\sqrt g$ the twelve constant coordinates cost at most $C g^6$ and the minor costs at most $C_Ng^2$ after the Gaussian rescaling of $Y$. The integral is at most $C_Ng^{d+8}$. At $\sqrt g\le r\le R$ the volume in the four parallel rows and their axis is bounded by $C r^5\,\mathrm dr$. Integrate $z$ at width $g/r$ and $Y$ at width $g$. The bound is $C_Ng^{d+6}\int_0^R r^3\,\mathrm dr$. The complement of the flat tubes is exponentially suppressed at fixed $N$. Dividing by $g^{d+6}$ and then taking $R\downarrow0$ justifies integration over the whole regular locus. The denominator has power $g^{d+9}$, which gives the stated factor $g^3$.

## 2. The orbit volume and the Fourier factors

Every regular orbit has constant representatives $U_\mu=\exp(\alpha_\mu T_3/N)$ in the four frame directions, where $T_3=-\mathrm i\sigma_3/2$ and the four fundamental angles have period $4\pi$. Opposite angle vectors are identified by the Weyl reflection. Their exceptional common central values form a finite set. The stabilizer in the $V$ site groups is the constant Cartan circle, of length $4\pi\sqrt V$ in the product metric. Denote the covariant vertex Laplacian of the flat links by $\Delta_\alpha$; the prime on its determinant omits its kernel. The differential of the gauge orbit map on the orthogonal complement of the stabilizer is the covariant lattice gradient, with Gram determinant $\det'\Delta_\alpha$. The four angle columns are constant Cartan links, mutually orthogonal, orthogonal to gradients and of length $\sqrt V/N$. Their joint volume factor is $(\sqrt V/N)^4=V$. Thus after integrating the gauge orbit and dividing by the link-group volumes the density on the angle box is

$$
  (16\pi^2)^{-3V}\frac{\sqrt V}{8\pi}
                  \sqrt{\det'\Delta_\alpha}\,\mathrm d^4\alpha .
$$

Here $(16\pi^2)^V$ came from the site groups, and the Weyl identification supplied the factor $1/2$. In the parallel adjoint frame on the cover the neutral and two complex charged colors use momenta $k=(2\pi j+\theta)/N$ with $j$ in the $N^4$ reciprocal representatives and $\theta=0,\alpha,-\alpha$, respectively. Complexification preserves the real determinants. All derivatives of a parallel transporter multiplying the background curvature or plaquette in the action drop out at a flat field. The reconstruction and both convolutions therefore give exactly the vacuum Hessian symbol $H_g(k)$ on these shifted momenta, including the torus images. The scalar gradient symbol has squared length $s(k)$. Each nonzero mode contributes $\sqrt{s(k)/\det_\perp H_g(k)}$ to the ratio of the orbit Gram and the Gaussian determinant. Here the three transverse eigenvalues enter $\det_\perp$ for one color. [Covariant convolutions and Hessian](gauge_block.md#3-gauge-invariant-action)

For one color, denote its flat Majorana factor per momentum cell by $w_{\rm f}(k)$. For real $k\ne0$ modulo $2\pi$ the four spin components cancel the factor $1/4$ in the subtracted logarithm. With $p_t(k)=\sum_{\substack{l\in\mathbb Z^4\\\mathrm{reciprocal\ images}}} e^{-t(k+2\pi l)\cdot(k+2\pi l)}$, the cell-unit prescription is

$$
 \log w_{\rm f}(k)
 =-\int_0^1[p_t(k)-(4\pi t)^{-2}]\frac{\mathrm dt}{t}
  -\int_1^\infty p_t(k)\frac{\mathrm dt}{t}.
$$

The sum of these subtractions over $3V$ colors and momentum cells is exactly the original flat heat subtraction. Put $z=k\cdot k$. Near zero $w_{\rm f}(k)=z e^{u(k)}$ with $u$ holomorphic and real on the real slice. For the short-time part Poisson summation gives $(4\pi t)^{-2}\sum_{\substack{n\in\mathbb Z^4\\\mathrm{period\ vectors}}}e^{-|n|^2/(4t)} e^{\mathrm i n\cdot k}$, whose zero term is subtracted. At long times all images except $l=0$ decay uniformly on a small complex neighborhood. The remaining integral $-\int_1^\infty e^{-tz}\,\mathrm dt/t-\log z$ extends analytically through zero: its derivative $(e^{-z}-1)/z$ has a removable singularity and the real limit is finite. At $k=0$ the positive scalar mass endpoint with its factor $m^2$ removed gives $e^{u(0)}$ by this same split with $z=m^2$, including the massive short-time subtractions. They converge after subtraction by the heat remainder; the terms linear and quadratic in $m^2$ in the local polynomial are precisely those of $e^{-tm^2}(4\pi t)^{-2}$. At the central vacuum the three such factors give exactly its twelve-spinor primed weight together with the nonzero momentum factors. In the site formula the scalar mass has derivative the identity on the orthonormal constant modes, since $B$ preserves these modes and its adjoint returns constants there. Equivalently $D_m^{-1}=1/2+B(\not D_f+m)^{-1}B^\dagger$ has pole $1/m$ on them, with complementary site momentum fixed. [Heat prescription](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino) · [Vacuum normalization](vacuum_gauge_integral.md#3-the-first-nonzero-term-of-the-conditional-integral)

## 3. Cancellation at zero momentum

For real $k\ne0$ write $r(k)=\log[w_{\rm f}(k)\sqrt{s(k)/\det_\perp H_g(k)}]$. This logarithm extends to a periodic real analytic function, with $r(0)=u(0)$. To prove the cancellation use the project's analytic factorization of the matched gauge Hessian at zero. The reconstruction matrix $J(k)$ has $J(0)=1$ and sends the lattice gradient $q(k)$ to $\mathrm ikG_0(k)$ with $G_0(0)=1$. In these coordinates the Hessian is

$$
 H_g(k)=J(-k)^T(1+zE(k))(z\mathbf1-kk^T)J(k),\qquad E(k)k=0.
$$

For real $k$ the transformed Hessian is Hermitian, hence $k^TE(k)=0$ too, and the holomorphic identity extends this equality. The adjugate of the Maxwell factor in four dimensions is $z^2kk^T$. The adjugate of the rank-three lattice Hessian at real nonzero $k$ is $\det_\perp H_g(k)\,q(k)q(-k)^T/s(k)$. Taking adjugates in the displayed factorization yields

$$
 \frac{\det_\perp H_g(k)}{s(k)}
 =z^2\frac{\det J(-k)\det J(k)\det(1+zE(k))}
             {G_0(k)G_0(-k)} .
$$

The holomorphic quotient on the right after $z^2$ has value one at zero. This proves the required analytic extension and value. Away from zero $s$ and $\det_\perp H_g$ are positive analytic functions on the real torus; the latter is the third elementary symmetric polynomial of the four eigenvalues. The positive real logarithms therefore continue and agree on overlaps in a fixed complex strip around the compact real torus. Consequently the Fourier coefficients satisfy $|\widehat r(n)|\le C e^{-c|n|_1}$ for some $c>0$. [Matched Maxwell factorization](gauge_block.md#3-gauge-invariant-action)

Denote by $P_N(\alpha)$ the product of $\exp r(k)$ over the three colors and all $N^4$ momenta of §2, including the value at zero. At every regular angle it equals $\mathcal W'(\not D_f)\sqrt{\det'\Delta_\alpha/\det_\perp\operatorname{Hess}S_g}$. At zero angle it is the corresponding vacuum product with all three constant colors omitted in the Gaussian and their mass powers removed in the fermion weight. Sampling the absolutely convergent Fourier series on the grid gives the exact identity

$$
 \log\frac{P_N(\alpha)}{P_N(0)}
 =N^4\sum_{\substack{n\in\mathbb Z^4\setminus\{0\}\\\mathrm{Fourier\ modes}}}
   \widehat r(Nn)\big(e^{\mathrm i n\cdot\alpha}+e^{-\mathrm i n\cdot\alpha}-2\big).
$$

The exponential Fourier bound absorbs the factor $N^4$ at a smaller exponent. Thus $|P_N(\alpha)/P_N(0)-1|\le C e^{-\kappa N}$ uniformly through the approach to each central angle. The leading mass-inserted holonomy measure has density proportional to $P_N(\alpha)$ on the angle torus modulo its simultaneous Weyl reflection.

## 4. The coefficient

The regular-flat numerator coefficient from §§1–2 is

$$
 a^2\bar f_a\bar h_a(2\pi)^{(d+6)/2}(16\pi^2)^{-3V}
      \frac{\sqrt V}{8\pi}\int_{[0,4\pi)^4}P_N(\alpha)\,\mathrm d^4\alpha .
$$

The coefficient of the source-free denominator is $512\sqrt2\,\pi^{13/2}(2\pi)^{d/2}(16\pi^2)^{-(3V+1)}P_N(0)$. Indeed the sixteen central flat orbits each contribute the reduced matrix integral $32\sqrt2\,\pi^{13/2}V^{-9/2}$ with the rooted-orbit and constant-coordinate Jacobian of the partition calculation. Since $a^2\sqrt V=\ell^2$, division gives

$$
 \lim_{g\downarrow0}g^3\langle O_{-,a}(f)O_{+,a}(h)\rangle_{g,0}^{\rm conn}
  =\frac{\ell^2\bar f_a\bar h_a}{32\sqrt2\,\pi^{5/2}}
       \int_{[0,4\pi)^4}\frac{P_N(\alpha)}{P_N(0)}\,\mathrm d^4\alpha .
$$

The angle volume is $(4\pi)^4$. The exponential estimate and the Riemann sums for the two profiles prove the theorem. In particular, at fixed $N$, dividing the two-site insertion by its value for both profiles equal to one gives the uniform product distribution $V^{-2}$ on ordered pairs of sites in the $g\downarrow0$ limit. The nonlinear remainder in the normal-coordinate integration depends on $N$. The simultaneous interacting refinement requires an estimate on that remainder on its own trajectory. [Reduced integral and its direct derivation](zero_mode_quantum.md#1-the-pfaffian-and-the-partition-function) · [Exact orbit, symbol and coefficient checks](weak_coupling_measure.py)

For a mixed gauge and gluino test, let $W=\operatorname{tr}_{\mathbf2}U(\Gamma)$ be the fundamental trace around one coordinate circle. The same normal-coordinate integration carries the bounded insertion $W^2$. On the regular flat representative it gives $4\cos^2(\alpha_\mu/2)$ in the chosen direction $\mu$, of uniform angle mean two. In the source-free weak-coupling limit at fixed $N$ the sixteen central orbits instead give $W^2=4$. The one-mass expectations, also with $W^2$, vanish by chirality. Hence the connected correlation of these three insertions satisfies

$$
 \lim_{N\to\infty}\lim_{g\downarrow0}g^3
 \langle O_{-,a}(f)O_{+,a}(h) W^2\rangle_{g,0}^{\rm conn}
 =-8\sqrt2\,\pi^{3/2}\ell^2\bar f\bar h .
$$

## 5. The same site masses on the logarithmic trajectory

Take smooth $0\le f,h\le1$ with positive means and disjoint physical supports. Give a gauge event its fraction of the connected $O_{-,a}(f)O_{+,a}(h)$ correlation by dividing the integral with its indicator by the full correlation. This defines a probability because the one-mass expectations vanish and the four-source density is nonnegative, including at kernels. Fix $g^2=K/\log N$ with $K>0$. Let $\mathcal U_N(\rho)$ consist of fields within fundamental operator distance $\rho$ on every link of a flat field in some vertex gauge. For **either** $\mathcal E_N=\mathcal U_N(\rho)$ or $\mathcal E_N=\{S_g\le V\rho^2\}$, every $0<\rho\le g$ and all sufficiently large $N$,

$$
 e^{-C_K V}(\rho/g)^{9V+3}
 \le \frac{\langle\mathbf1_{\mathcal E_N}O_{-,a}(f)O_{+,a}(h)\rangle_{g,0}}
                {\langle O_{-,a}(f)O_{+,a}(h)\rangle_{g,0}}
 \le e^{C_K V}(\rho/g)^{9V-9}.
$$

The same inequalities hold with the denominator of this ratio replaced by $\ell^2$. Constants may depend on $K,\ell,f,h$ and the regulator. The estimates also hold for positive site means bounded below independently of $N$ with uniformly bounded nonnegative profiles. The disjoint supports specify the separated observable.

**Four-source weight at one flat field.** Use the constant fundamental links with angles $(\pi,0,0,0)$ in §2. The four neutral spinors are the entire periodic kernel. The two masses saturate it with factor $a^2\bar f_a\bar h_a$. The remaining heat weight is at least $e^{-CV}$ uniformly in $N$. Indeed the neutral momenta are $2\pi j/N$ and the charged momenta are $(2\pi j\pm(\pi,0,0,0))/N$, $j\in\mathbb Z^4$. In cell units, after omitting the four zero modes, the full heat trace for $1\le t\le N^2$ is bounded by $C Vt^{-2}$ by the product Gaussian sums. For $t\ge N^2$ it is bounded by $C\exp[-\pi^2(t/N^2-1)]$ using the gap and the bound at $N^2$. Integration against $\mathrm dt/t$ and the uniform subtracted short-time estimate give the claim. The scalar-mass removal on the four zeros contributes a fixed finite constant to the logarithm. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Heat subtraction and kernel factor](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino)

On real links strip the gauge exponential, $a^2$ and the gapped factor $\mathcal W(L)$ from the unnormalized four-source coefficient. The resulting sum of finite site Pfaffian minors is nonnegative. At invertible fields this follows from the squared chiral covariance. A nonzero contribution at a kernel requires precisely one quaternionic line of each chirality, with the product of their two nonnegative Gram factors. At the displayed flat field the stripped coefficient is at least $e^{-CV}$ since $\mathcal W(L)\le e^{CV}$ and the two site means are bounded below. It is bounded above by $e^{CV}$ on the entire real admissible domain by the bounded site matrix, its Pfaffian minors and the polynomial number of site pairs. [Chiral contraction and kernel orientation](chiral_pair.md#6-a-cutoff-independent-lower-bound-for-opposite-chiralities)

**Uniform trial integral.** Fix the tree links to the values at this flat field by rooted site gauge transformations. For a gauge-invariant integral the remaining $3V+1$ links have independent Haar integration before insertion of the density. This follows from the rooted tree change of variables, followed by fixed left and right translations. Vary each of them about its flat value by the exponential of a Pauli vector in a cube of half-width $c\rho$, with a common fixed $c>0$. The representative is within $\rho$ of the original flat links. A plaquette accumulates at most four link errors, so the entire cube is admissible and $S_g\le V\rho^2$ upon decreasing $c$, by the upper plaquette comparison. The cube therefore lies in both events simultaneously. [Tree coordinates](sector_normalization.md#1-independent-plaquette-variables-for-the-haar-integral) · [Two-sided action comparison](plaquette_coercivity.md)

Along any radius from the center to a face let $z$ multiply all the log displacements. The stripped coefficient extends holomorphically to $|z|\le3$ and has modulus at most $e^{CV}$, uniformly in the direction and $N$. In the flat reference bundle the local polar and averaging maps change in norm by $C|z|\rho$ in cell units. The gapped inverse extends by a Neumann series. Its site matrix and the continued source-contact coefficients are bounded, so the same finite-minor estimate applies on this disk. The real radial integral on $1/2\le z\le1$ is at least $e^{-CV}$ by the interpolation inequality applied to its center value. The real radial density in the $9V+3$ free log coordinates is $(9V+3)z^{9V+2}$. The Haar chart Jacobians, $\mathcal W(L)$ and $e^{-S_g/g^2}$ are each bounded below by $e^{-CV}$ on the cube since $\rho\le g$. Consequently the original **unnormalized** four-source integral over the intersection of the two events is at least $a^2 e^{-CV}\rho^{9V+3}$. Setting $\rho=g$ bounds the full four-source normalization below. [Uniform holomorphic continuation of the source minors](sector_normalization.md#4-a-lower-trial-integral-for-the-saturated-charge-one-numerator) · [Radial interpolation](massless_partition_bound.md#1-a-dimension-independent-one-variable-inequality)

**Upper bound.** On all admissible links the unnormalized coefficient divided by $a^2 e^{-S_g/g^2}$ is bounded by $e^{CV}$. For $0<u\le g_0$ the pure gauge integral with exponent $-S_g/u^2$ is at most $(C u)^{9(V-1)}$ by the lower action comparison and $3(V-1)$ independent fundamental Haar plaquettes. This bounds the full unnormalized four-source integral by $a^2 e^{CV}g^{9V-9}$. On $S_g\le V\rho^2$ insert the upper bound for its indicator $e^V e^{-S_g/\rho^2}$ and discard the original gauge exponential. Every field in $\mathcal U_N(\rho)$ has $\|1-U(p)\|\le4\rho$ on every plaquette and hence $S_g\le C V\rho^2$ by the same upper action comparison. In either event the unnormalized upper integral is at most $a^2 e^{CV}\rho^{9V-9}$. Divide by the full four-source integral bounded above and below, or by $\ell^2 Z_0(g)$ using the source-free bounds of the same tree calculation. The residual factors $g^{\pm12}$, $(N/g)^{60}$ and $a^2/\ell^2=N^{-2}$ are absorbed in $e^{\pm C_KV}$ along the specified trajectory. This proves the inequalities. [Haar integral and source-free normalization](sector_normalization.md)

For any sequence with $\rho/g\to0$, the logarithm of either event's fraction divided by $V\log(g/\rho)$ tends to $-9$. The same limit holds for the logarithm of its contribution divided by $\ell^2$, with the same scaling of the logarithm. In particular the flat tube of width $\varepsilon/N$ has log fraction divided by $V\log N$ tending to $-9$. For each fixed $E>0$, the **entire** set $S_g\le E$ has log fraction divided by $V\log N$ tending to $-18$, by $\rho=\sqrt{E/V}$. Both conclusions also hold for the absolute dimensionless contributions after multiplication by $g^3$. The unconditioned value of the correlation at logarithmic coupling still requires its integral on the complement.
