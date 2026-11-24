# The signed supercurrent as a difference of positive gauge integrals

Use the periodic pure $\mathcal N=1$, $SU(2)$ regulator, the original admissibility condition and zero theta angles. Let $Z_0(g)$ denote its massless partition function at bare coupling $g$ and $\mathcal W(\not D)$ its positive adjoint Majorana weight. The physical Dirac operator $\not D$ uses Craig's unshifted connection. For a finite-rank source added in physical units multiply the **whole** operator by the fine spacing before applying the original cell heat prescription. All determinants compared below have identical local subtractions. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS2) · [Regulator and heat normalization](fermion_refinement.md)

## 1. A quadratic identity at every link field

Choose smooth gauge-covariant spinor tests $u,v$ of opposite chirality, depending smoothly on the links with bounded smooth norms at each fixed cutoff. Take $u$ in the domain of the chiral block $T$ of $\not D$ and $v$ in its target. The same formulas hold for either choice of domain chirality. In the ordered chiral splitting the lower-left block is $T$ and the upper-right block is $-T^\dagger$. Here the adjoint uses the physical spin-color $L^2$ metric. Let $\mathcal J$ be the charge antiunitary with $\mathcal J^2=-1$ commuting with $\not D$ and chirality. For real $t$ replace the lower-left block by

$$
T_t=T+t\big[v u^\dagger+(\mathcal Jv)(\mathcal Ju)^\dagger\big]
$$

and the upper-right block by $-T_t^\dagger$. Write $\not D_t$ for the resulting operator and $Z(t)$ for its positive-modulus gauge integral with the original gauge action. Here $t$ has the units making the perturbation a Dirac operator. Each test and its charge partner either vanish together or span one quaternionic line. At every invertible field put $A=u^\dagger T^{-1}v$ and $B=u^\dagger T^{-1}\mathcal Jv$. Then for all real $t$,

$$
\mathcal W(\not D_t)=\mathcal W(\not D)\left[1+2t\operatorname{Re}A+t^2(|A|^2+|B|^2)\right].
$$

To see this, put the two ordered columns $(u,\mathcal Ju)$ and $(v,\mathcal Jv)$ in the maps $U,V$ respectively. These letters denote the two source maps in this calculation. The matrix $U^\dagger T^{-1}V$ has rows $(A,B)$ and $(-\bar B,\bar A)$ by antiunitarity. For invertible endpoints the ratio of Majorana weights is $|\det_{\rm F}(1+tT^{-1}VU^\dagger)|$, where $\det_{\rm F}$ is the determinant of an identity plus a finite-rank operator. Indeed differentiating the subtracted heat integral along an invertible smoothing perturbation gives $\tfrac12\operatorname{Re}\operatorname{Tr}(\not D_t^{-1}\partial_t\not D_t)$. Its two chiral traces have the same real part, giving $\operatorname{Re}\operatorname{Tr}(T_t^{-1}\partial_t T_t)$. This is the logarithmic derivative of the determinant modulus. To join endpoints across real zeros one can vary the coefficient along a complex path avoiding the finite set of determinant zeros and always use the negative adjoint for the other block. The two positive heat moduli on this path obey the same derivative formula with a real path parameter. At a singular endpoint both sides vanish. The finite-rank determinant identity reduces the answer to $\det_{\mathbb C}(1+tU^\dagger T^{-1}V)=|1+tA|^2+t^2|B|^2$. [Finite-rank heat variation, §3](fermion_refinement.md) · [Charge symmetry](gauge_measure.md)

When the chiral index is nonzero, the perturbation preserves that index and the full weight vanishes identically in $t$. At index zero let $K=\ker T$ and $K'=\ker T^\dagger$. If they have the same positive quaternionic dimension, choose a quaternionic unitary $J_0:K\to K'$ and set $T_*=T+\kappa J_0 P_K$ for fixed $\kappa>0$, where $P_K$ is orthogonal projection. The added finite-rank kernel is smooth by elliptic regularity, and $T_*$ is invertible. Let $\not D_*$ use this block and its negative adjoint. Comparison with $T_*$ as above gives the modulus of the finite-rank determinant of $T_tT_*^{-1}$. Before taking the modulus this is a polynomial of degree at most two because the varying map has complex rank at most two. If $\dim_{\mathbb H}K>1$ the perturbed block always has a kernel. If $\dim_{\mathbb H}K=1$, in the splitting $K'\oplus(K')^\perp$ the constant term of the relative operator is $0\oplus1$. Both null columns must receive the perturbation in the determinant, leaving its other columns at their constant values. Hence on this stratum

$$
\mathcal W(\not D_t)=t^2\mathcal W(\not D_*)\,
\left|\det_{K'}\!\left[(P_{K'}V)(P_KU)^\dagger(\kappa J_0)^{-1}\right]\right| .
$$

The proof uses only the determinant on the two-dimensional complex space $K'$ and the finite-rank modification of the complementary identity. This allows an accidental quartet to be saturated even where the original probability density is zero. At a regular transverse quartet its zero set has Haar measure zero in its chart.

All coefficients can be integrated at fixed cutoff. The admissibility threshold leaves a compact closure inside the reconstruction domain. The source kernels and their fixed-order derivatives are bounded there. The finite-rank change of the squared operator changes the heat trace by at most $C_{N,t}\tau$ at short heat time $\tau$, by Duhamel and trace norm. At long time the unsubtracted integral has nonpositive sign in the log weight. This bounds $\mathcal W(\not D_t)$ from above on the entire domain at each of $t=0,1,-1$, hence bounds the coefficients by polynomial interpolation. For $t\ne0$ one obtains the exact signed identity

$$
\boxed{\displaystyle
\left\langle\operatorname{Re}(u^\dagger\not D^{-1}v)\right\rangle_{g,0}
=\frac{Z(t)-Z(-t)}{4t Z_0(g)} .}
$$

More generally the same equality holds with any bounded real gauge observable inserted on both sides. The normalized quadratic coefficient is the expectation of $|A|^2+|B|^2$ on invertible links plus the displayed nonnegative quartet coefficient integrated against gauge-weighted Haar measure and divided by $Z_0(g)$. In particular $[Z(t)+Z(-t)-2Z_0(g)]/(2t^2Z_0(g))$ bounds the second moment of $\operatorname{Re}A$. A concentration estimate for the difference of the two positive integrals would act directly on the signed Ward test.

For the separated force let $W\eta=\gamma(F)\eta$ for the adjoint curvature $F$ and a constant external spinor $\eta$. Take a chiral orthonormal basis of the four external spinors. For each basis vector use the opposite-chirality tests $u=-\gamma(\mathrm df)W\eta$ and $v=hW\eta$, where $f,h$ are the two real separated profiles. Summing the four differences and dividing by four gives the physical normalized real spin trace $\langle\mathcal I\rangle_{g,0}$, with the original fundamental trace factors. It also gives its pairing with any bounded gauge observable by the preceding identity. [Bianchi formula and normalization](temporal_supercurrent.md)

## 2. The absolute insertion on fluctuating links

Fix the physical period $\ell$, $N\in3\mathbb N$ sites per axis, $a=\ell/N$, $V=N^4$ and $g^2=K/\log N$ with fixed $K>0$. Take the nonnegative separated time profiles of the [transverse-kernel calculation](gluino_kernel_tails.md). In the following one can take either $\mathcal I$ itself or its discrete simultaneous time-origin average. For $0\le p\le2$ let $Z^{(p)}(g)$ be the integral of $|\mathcal I|^p$ against the unnormalized original gauge measure, using one at $p=0$. Then, uniformly over these $p$ for sufficiently large $N$,

$$
 e^{-C_K V}\le \frac{Z^{(p)}(g)}{Z_0(g)}\le e^{C_K V},
\qquad
\lim_{N\to\infty}\frac{\log Z^{(p)}(g)}{V\log\log N}=-\frac92 .
$$

Constants may depend on the fixed tests, regulator and period. At each invertible field let $s$ be the least singular value of the Dirac operator in cell units. The separated Bianchi formula gives $|\mathcal I|\le C a^{-3}/s$ since the physical inverse has norm $a/s$ and the two curvature tests have product of norms at most $Ca^{-4}$. The massless weight obeys $\mathcal W(\not D)\le e^{CV}\min(1,s^2)$ from the fourfold multiplicity. Thus $\mathcal W(\not D)|\mathcal I|^p\le e^{C' V}$ for the whole interval $0\le p\le2$. At singular fields set these original-measure densities to zero. Integrating the pure-gauge upper bound in the $3(V-1)$ independent Haar plaquettes gives $Z^{(p)}(g)\le e^{CV}(Cg)^{9V-9}$. This bound holds as well with $\sqrt2 g$ in place of $g$. [Negative second moment, §3](separated_gluino_spectrum.md) · [Haar normalization, §§1–3](sector_normalization.md)

For the lower bound at $p=1$ take the static sample $A_j=\tau T_j$, $A_4=0$, $0<|\tau|<\pi/\ell$, with anti-Hermitian Pauli generators $T_j$. Its physical Dirac gap is bounded below, $|\mathcal I|\ge c_{\ell,f,h,\tau}>0$, and $\mathcal W(\not D)\ge e^{-CV}$ in cell subtraction for large $N$. These follow from its exact temporal kernel, smooth sampling and the gapped heat lower bound. In a fixed rooted tree gauge vary every free sample link by left multiplication with the exponential of three real Pauli coordinates in $[-g,g]$. This cube of dimension $9V+3$ is admissible and has $S_g\le C+CVg^2$ by plaquette comparison. [Static integral and heat bound, §§1–4](temporal_supercurrent.md) · [Trial cube in a general color frame, §4](sector_normalization.md)

At real invertible links remove the uniformly gapped factor $\mathcal W(\not D+2B^\dagger B)$ from $\mathcal W(\not D)\mathcal I$, using cell units and the covariant site average $B$ here. The result is the real normalized spin trace of the bordered site Pfaffians for the two tests above. The physical inverse contributes its factor $a$. This numerator vanishes at a massless singularity because a two-gluino coefficient cannot saturate four complex zero modes. On each radius from the cube center to a face it extends to a holomorphic function of the radial parameter $z$ on $|z|\le3$, bounded in modulus by $e^{CV}$. Specifically, the reconstruction in the polar frame at the center and the gapped inverse extend by the local resolvent and Neumann series with uniform bounds in cell units for $g$ small. The curvature tests extend by differentiating the same local projector in cell coordinates, with a factor $a^{-2}$ for physical curvature. Continue an adjoint of a real family by taking the Hermitian adjoint at the conjugate parameter. For the real part of a scalar holomorphic coefficient $b(z)$ take $(b(z)+\overline{b(\bar z)})/2$. Expanding the two added rows of the Pfaffian uses at most a polynomial in $V$ site minors, each bounded by $e^{CV}$ from the bounded site matrix. The two test norms and all physical conversion factors grow at most polynomially in $N$. The same bound holds after the normalized time-origin average. At the center the absolute numerator is at least $e^{-CV}$ since the gapped factor is at most $e^{CV}$. [Exact bordered Pfaffian, §1](supercurrent_link_variation.md) · [Uniform holomorphic site matrices, §4](sector_normalization.md)

For each radial function the integral of its absolute value on $1/2\le z\le1$ is therefore at least $e^{-C'V}$ by the one-variable interpolation inequality. The normalized radial density on the cube is $(9V+3)z^{9V+2}$ and the real Haar Jacobians and gapped factor cost at most an exponential in $V$ in this lower bound. Restoring the action gives

$$
 Z^{(1)}(g)\ge (cg)^{9V+3}\exp(-CV-C/g^2) .
$$

Divide by $Z_0(g)\le (Cg)^{9V-9}$ and use the logarithmic trajectory. The reverse normalized bound at $p=2$ follows from the upper estimate and $Z_0(g)\ge(cg)^{9V+3}(g/N)^{60}$. For $1\le p\le2$ Jensen gives $\langle|\mathcal I|^p\rangle\ge\langle|\mathcal I|\rangle^p$. For $0\le p<1$ Hölder gives

$$
\langle|\mathcal I|^p\rangle\ge
\frac{\langle|\mathcal I|\rangle^{2-p}}{\langle|\mathcal I|^2\rangle^{1-p}} .
$$

All upper moment bounds follow from the second by Hölder. This proves both statements using the known logarithm of $Z_0(g)$. [Radial inequality, §1](massless_partition_bound.md) · [Source-free leading logarithm](sector_normalization.md)

## 3. Which gauge fields carry the absolute integral

Let $\mu_p$ be the original probability reweighted by $|\mathcal I|^p/\langle|\mathcal I|^p\rangle$. In particular $\mu_1$ is the normalized total variation of the signed insertion. For every $D>0$ there are constants $b,B>0$ independent of $p\in[0,2]$ and $N$ such that, for sufficiently large $N$, simultaneously with $\mu_p$ probability at least $1-e^{-DV}$,

$$
 bVg^2\le\|F_{41}\|_2^2,\qquad
 bVg^2\le a^2\|\mathrm d_A^*F\|_2^2,\qquad S_g\le BVg^2 .
$$

Here $4,1$ are physical Euclidean lattice axes, $F$ is the unshifted curvature and $\mathrm d_A^*$ is the metric adjoint of its covariant exterior derivative. The tilted normalization in §2 and the pure-gauge upper bound there give

$$
\frac{Z^{(p)}(\sqrt2g)}{Z^{(p)}(g)}\le e^{C_K V},\qquad
\left\|\frac{\mathrm d\mu_p}{\mathrm d\nu}\right\|_\infty\le e^{C_K V} .
$$

For the second inequality $\nu$ is the independent probability on $3(V-1)$ selected Haar plaquette coordinates with each density proportional to $\exp[-c\|1-U(p)\|^2/g^2]$, and Haar on the cycles. It also applies to the modified independent coordinates in which disjoint pairs $X,Y$ of vertical plaquettes are replaced by $X,XY$. Indeed $\|1-XY\|^2\le2(\|1-X\|^2+\|1-Y\|^2)$, all coordinate changes preserve Haar, and $c>0$ can be chosen sufficiently small for the lower action bound to dominate the comparison exponent. Each single-coordinate normalization is at most $Cg^3$. Multiplication of these factors by $e^{CV}/Z^{(p)}(g)$ proves the displayed bound. The first ratio is the tilted expectation of $e^{S_g/(2g^2)}$.

In the modified independent coordinates the [two electric measurements, §1](electric_curvature.md) give $n\ge c_*V$ disjoint boxes. On $S_g\le B Vg^2$ at most $n/4$ boxes violate the local plaquette threshold, for large $N$. If the total squared measurement in cell units is at most $n(rg)^2/4$, at least $n/2$ boxes obey this threshold and have measured norm at most $rg$. Each specified such box costs at most $Cr^3$ conditionally under $\nu$, independently of the distinguished links in the other boxes. The event under $\mu_p$ costs at most $e^{C_KV}2^n(Cr^3)^{n/2}$. First choose $B$ using the action moment, then choose $r$ small enough, for both measurements. This proves the probability estimate with an arbitrarily prescribed rate.

For fixed $M\ge0$ and $R>0$, let $E_N$ consist of connections within physical $L^2$ distance $R$, in some smooth isometric bundle identification, of a connection whose $41$ curvature has $L^2$ norm at most $M$. For every $p\in[0,2]$,

$$
-9\le\liminf_{N\to\infty}\frac{\log\mu_p(E_N)}{V\log N}
\le\limsup_{N\to\infty}\frac{\log\mu_p(E_N)}{V\log N}\le-c_K<0 .
$$

For the upper bound the deterministic comparison of the two curvatures gives $\|F_{41}\|_2^2\le C_{M,R,\ell}N^3$ on $E_N$, using $S_g\le CV$ on the admissible set. If at least $n/4$ boxes exceed the local plaquette threshold then $S_g\ge c'V$, costing at most $e^{C_KV-c'V/(2g^2)}$. Otherwise use the same box count with $rg=C_{M,R,\ell}'N^{-1/2}$. As $\log r/\log N\to-1/2$, it gives the upper exponent. For the lower bound restrict to one rooted link ball of width $c_Ra$ about the gapped static sample in §2. Throughout the ball $|\mathcal I|\ge c>0$, $\mathcal W(\not D)\ge e^{-CV}$, $S_g\le C V a^2$, and the physical connection is within $R$ of the static field with $F_{41}=0$. Its Haar volume is at least $(c'_R a)^{9V+3}$, while $Z^{(p)}(g)\le e^{CV}$. [Deterministic distance inequality, §2](electric_curvature.md) · [Static ball with strict sign, §§3–4](temporal_supercurrent.md)

Both signs can also be quantified on the larger plaquette event of the [transverse lower tail, §6](gluino_kernel_tails.md). Use its $C_0,T_0$ and $T_N\ge T_0$ with $\log T_N/(V\log N)\to0$. Multiplication by $|\mathcal I|^p$ gives a factor at least $T_N^p$ there. Divide by the upper bound on the moment in §2. In the opposite direction use the tilted density bound and the independent-plaquette upper estimate for $\max_p\|1-U(p)\|\le C_0a$ (here the maximum is over plaquettes). Consequently, for both signs and $0\le p\le2$,

$$
\lim_{N\to\infty}
\frac{\log\mu_p\{\max_{q\ \mathrm{plaquette}}\|1-U(q)\|\le C_0a,\ \pm\mathcal I>T_N\}}
     {V\log N}=-9 .
$$

For $p=1$ the bounded-electric class thus contributes an exponentially small fraction of the *full* absolute first moment. The two parts of opposite sign on the displayed plaquette events have the same logarithmic rate relative to that total variation. These estimates leave the signed difference on the complement uncontrolled across cutoffs. [Fixed-field Clifford and source checks](gluino_kernel_tails.py)

## 4. Both signed sources under one positive-mass gauge probability

Use one of the opposite-chirality test pairs of §1. Fix $t>0$ in physical source units. For scalar gluino mass $m>0$ in cell units restrict the undeformed positive-mass gauge probability to charge zero and denote its expectation by $\langle\cdot\rangle_{m,0}$. Its partition function is $Z_{0,m}$. The physical massive inverse on the same links is $G_m=(\not D+m/a)^{-1}$. Define the entries of its two-source compression at their first occurrence by

$$
 A_m=u^\dagger G_m v,\qquad B_m=u^\dagger G_m\mathcal Jv,\qquad
 \alpha_m=u^\dagger G_m u,\qquad \beta_m=v^\dagger G_m v .
$$

The last two numbers are real and nonnegative. For $\tau=0,t,-t$ the ratio of the corresponding massive gluino weight to the undeformed massive weight is exactly

$$
 F_{\tau,m}=|1+\tau A_m|^2+\tau^2(|B_m|^2+\alpha_m\beta_m).
$$

Indeed the diagonal chiral blocks of $G_m$ are positive multiples of inverses of positive operators, by $G_m=(m/a-\not D)[(m/a)^2+\not D^\dagger\not D]^{-1}$. Its off-diagonal blocks are negative adjoints of each other. On one quaternionic line a Hermitian quaternionic-linear endomorphism is real scalar multiplication. In the source columns $U,V$ of §1, put $H=U^\dagger G_m V$. Thus $U^\dagger G_m U=\alpha_m\mathbf1$, $V^\dagger G_m V=\beta_m\mathbf1$ and $V^\dagger G_m U=-H^\dagger$. The full perturbation is $\tau(VU^\dagger-UV^\dagger)$. The four-by-four relative determinant in the Majorana square root is

$$
\det_{\mathbb C}\!\begin{pmatrix}
1+\tau H&-\tau\alpha_m\mathbf1\\
\tau\beta_m\mathbf1&1+\tau H^\dagger
\end{pmatrix}=F_{\tau,m}^{\,2} .
$$

The diagonal factors multiply to $(|1+\tau A_m|^2+\tau^2|B_m|^2)\mathbf1$ by the two-by-two quaternionic matrix in §1. This proves the identity also if a source column vanishes. [Finite-rank massive determinant](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino)

For $0<b\le1$ let $s$ range over singular values of the positive-chirality restriction of the *massless* source operator $a\not D_\tau$ in cell units, including zero and counted with complex multiplicity. For source $\tau$ retain the product

$$
 P_\tau=\prod_{\substack{s<b\\\text{positive-chirality singular values of }a\not D_\tau}}
 \left(\frac{s^2}{s^2+m^2}\right)^{1/2},\qquad
 \widehat Z_\tau=Z_{0,m}\langle F_{\tau,m}P_\tau\rangle_{m,0} .
$$

An empty product is one. For every charge-zero admissible field the massless weight equals the massive source weight times $P_\tau e^{R_\tau}$, with a real remainder satisfying

$$
 |R_\tau|\le C V m^2(1+b^{-2}),\qquad 0<m\le1 .
$$

The constant is independent of the background and of the strength and norms of the rank-two chiral source. To prove this, min–max gives a change of at most two in the chiral singular-value count at *every* threshold under the source perturbation. Intersect any trial subspace with the kernel of the perturbation to lose at most two dimensions, and interchange the two operators for the reverse bound. This holds for either chiral block. Integrating the counting function against the Gaussian derivative bounds the change of the chiral heat trace by two at every positive time. At index zero the full heat trace is twice the positive-chirality trace, including zero eigenvalues.

Differentiate the log heat modulus at positive squared cell mass $w$. The subtracted short-time term is the integral on $0<r\le1$ of $[e^{-wr}\operatorname{Tr}e^{-r(a\not D_\tau)^\dagger(a\not D_\tau)}-a_0 r^{-2}+w a_0 r^{-1}]/4$. The unchanged $a_0$ is now in cell units. Smoothing leaves the three massive heat subtractions unchanged. The unsubtracted difference from the zero-source heat trace is bounded by four, while the undeformed short-time integrand is bounded by $CV$. On long times the mass derivative is one half the sum over positive-chirality singular values of $e^{-w-s^2}/(w+s^2)$. Below $b$, replacing the exponential by one costs at most one per term. The number of such terms is bounded by $e\operatorname{Tr}_{+}e^{-(a\not D_\tau)^\dagger(a\not D_\tau)}\le CV$ by interlacing. Above $b$ the whole long-time sum is bounded by $b^{-2}$ times this heat trace. Integration from $w=0$ to $m^2$ gives the product and the stated bound. At a zero, perform the same calculation starting at positive $w$ and take its endpoint. The extracted product vanishes and all the discarded integrands still obey the same bounds. [Mass derivative of the original subtraction, §§1, 3](sector_mass_matching.md)

Integration now gives $e^{-\varepsilon}\widehat Z_\tau\le Z(\tau)\le e^\varepsilon\widehat Z_\tau$ with $\varepsilon=C V m^2(1+b^{-2})$. In particular, choose

$$
 m=N^{-4},\qquad b=N^{-3/2},\qquad m/a=1/(\ell N^3),\qquad b/a=1/(\ell\sqrt N).
$$

Then $\varepsilon\le C'/N$. Both $Z(t)$ and $Z(-t)$ are strictly positive for the curvature tests. In the constant static field $A_j=\tau' T_j$ of §2 its physical inverse costs at most $C/|\tau'|$ for $\tau'\ne0$ small, while the two test norms cost at most $C|\tau'|^2$ each. Choose $\tau'$ so that $|t|\|u\|\|\not D^{-1}\|\|v\|<1/2$ and then sample at sufficiently small spacing. Both determinant ratios remain positive on an open set of positive Haar measure. Since $Z(0)=Z_0(g)>0$, the following interval bounds the original signed matrix element with its physical normalization.

$$
\frac{e^{-2\varepsilon}\widehat Z_t-e^{2\varepsilon}\widehat Z_{-t}}
     {4t\widehat Z_0}
\le \left\langle\operatorname{Re}(u^\dagger\not D^{-1}v)\right\rangle_{g,0}
\le
\frac{e^{2\varepsilon}\widehat Z_t-e^{-2\varepsilon}\widehat Z_{-t}}
     {4t\widehat Z_0} .
$$

In particular the difference divided by the sum of the two positive source integrals has absolute error at most $\varepsilon$ when both are replaced by their hats. This follows by writing the quotient as the hyperbolic tangent of half their log ratio, whose derivative has modulus at most one. The interval for the physically normalized current also involves $(\widehat Z_t+\widehat Z_{-t})/\widehat Z_0$. Its expectation values still require an infrared estimate. All three hats use the **same** undeformed massive gauge probability. Above the shrinking physical threshold $1/(\ell\sqrt N)$ the only gluino inverse required for the hats is the positive-mass inverse in $F_{\tau,m}$.

There is also a volume-independent *relative* error for the deformed and undeformed corrections at a fixed background. Keep the same hard cutoff in $P_\tau$. On charge-zero fields with both massless blocks invertible,

$$
 |R_\tau-R_0|\le 2\log(1+m^2/b^2).
$$

For this bound subtract the two positive-mass derivative identities before integrating the heat time. All heat subtractions cancel. At fixed $w>0$ the chiral heat difference is bounded by two even at short times. Let $n_\tau(s)-n_0(s)$ be the chiral counting-function difference, of absolute value at most two. Integrating against the derivative of the Gaussian and then over heat time gives the difference of the chiral resolvent traces in the counting-function sense. On integrating $0<w<m^2$ the scalar function of the singular value is $\tfrac12\log(1+m^2/s^2)$. At invertible endpoints there is a positive gap at this particular field, justifying the integrals at zero. At large $s$ the derivative is integrable and the counting difference bounded, justifying the other endpoint. Removing both low products leaves this function on $s\ge b$ and zero below $b$. Its jump at $b$ and its monotone decrease to zero have total variation $\log(1+m^2/b^2)$. Multiplication by the counting bound proves the display, also if a value occurs at the threshold by taking its indicated one-sided convention. This estimate concerns the difference of remainders and does not require a small gauge action. [Exact finite source and mass-product replay](gluino_kernel_tails.py)

## 5. An absolute mass-removal bound for the original signed measure

For $g^2=K/\log N$ the massless signed two-gluino measure can be compared directly in total variation to the full positive-mass gauge integral, now **including every charge sector**. Let $\langle\cdot\rangle_{g,m}$ denote the normalized gauge measure with scalar gluino mass $m$ in cell units. Keep the opposite-chirality physical tests $u,v$ fixed as functions of the links while changing the mass. For all $0<m\le1$ and all sufficiently large $N$,

$$
\sup_{|O|\le1}\left|
\left\langle O\,\operatorname{Re}(u^\dagger G_m v)\right\rangle_{g,m}
-\left\langle O\,\operatorname{Re}(u^\dagger\not D^{-1}v)\right\rangle_{g,0}
\right|\le m^2 e^{C_K V} .
$$

The supremum is over bounded real measurable gauge observables of the links. The constant can depend on the tests and $\ell$. The bound also applies to the four-component spin trace of the **literal** force and spectator at both masses by taking $u=f\not D W\eta$, $v=hW\eta$ with chiral external spinor $\eta$. This choice preserves the massive force before the separated Bianchi integration by parts. It also permits overlapping smooth profiles at fixed cutoff. These test norms grow at most as $Ca^{-3}$ and $Ca^{-2}$ by the cell curvature and curvature-derivative bounds. In particular the choice $m=N^{-V}$ bounds the absolute error by $N^{-V}$ for all sufficiently large $N$. Its physical mass is $N^{1-V}/\ell$.

**Mass derivative at a small singular value.** Use the *full* singular heat trace of the source operator $a\not D_\tau$ with $\tau$ equal to zero or either of two fixed opposite nonzero real values. Write $s$ for its least cell singular value, possibly zero. Its multiplicity is at least four. Positive singular values occur twice by chirality and twice by quaternionic pairing. At zero in charge zero there is at least one quaternionic line of each chirality. In charge $q\ne0$ the chiral index has magnitude $4|q|$ and is preserved by the source. The change of the full singular counting function under the rank-four perturbation is at most four in every sector. The short part of the squared-mass log derivative from §4 is therefore bounded in absolute value by $CV$ in every sector, and the full heat trace at cell time one is at most $CV$. [Adjoint index and mandatory modes, §1](chiral_pair.md) · [Uniform short-time heat estimate](fermion_refinement.md)

Write $W_\tau(w)=\mathcal W(a\not D_\tau+\sqrt w)$ with its massive cell subtraction for $w>0$, and use the massless endpoint at $w=0$. At long times the log derivative is one quarter of the full singular sum of $e^{-w-s_j^2}/(w+s_j^2)$, where $s_j$ are all cell singular values with multiplicity. Keeping the four least modes in a lower bound and using the time-one trace in an upper bound gives

$$
 \frac1{w+s^2}-1-CV
 \le \frac{\mathrm d}{\mathrm dw}\log W_\tau(w)
 \le CV+\frac{CV}{w+s^2},\qquad 0<w\le1 .
$$

The left inequality uses $e^{-x}/x\ge 1/x-1$ for $x>0$. Integrating that inequality from $w$ to one yields

$$
 W_\tau(w)\le e^{CV}W_\tau(1)\frac{w+s^2}{1+s^2} .
$$

At cell mass one the physical inverse has norm at most $a$. Thus the two-by-two source formula in §4 gives $W_\tau(1)\le C[1+|\tau|a\|u\|\|v\|]^2W_0(1)\le e^{CV}$, also on a nonzero-index component. The last inequality follows from the unperturbed short-time bound and the polynomial test norms. Multiplying the two-sided log derivative bound by $W_\tau(w)$ now gives $|\partial_w W_\tau(w)|\le e^{C'V}$ with no dependence on $s$ or $w$. At zero the massive heat endpoint is the massless weight, including zero when there is a kernel, by isolation of its finite-dimensional contribution at large heat time as in Witten's prescription. Therefore, on **every** admissible link field,

$$
 |W_\tau(m^2)-W_\tau(0)|\le e^{C'V}m^2 .
$$

**Normalization.** On taking the difference of the two opposite sources and dividing by $4t$, the quadratic identities in §§1 and 4 give the signed unnormalized coefficient at each mass. The last display bounds their pointwise difference by $C_t e^{C'V}m^2$, including at an accidental or topological kernel. For $\tau=0$ it bounds the difference of the source-free densities as well. The pure-gauge integral on all admissible links is at most $(Cg)^{9V-9}$, and $Z_0(g)\ge(cg)^{9V+3}(g/N)^{60}$. Their ratio is at most $e^{C_KV}$ along this trajectory. The positive-mass partition function is at least $e^{-CVm^2}Z_0(g)$ by the lower log derivative estimate at $\tau=0$ on the massless support. Finally $W_{\pm t}(m^2)\le e^{CV}$ by the preceding bound from mass one, so the normalized absolute integral of the positive-mass signed coefficient is itself at most $e^{C_K V}$, uniformly down to $m=0$. Differencing the two normalized integrals and using $|O|\le1$ proves the assertion. [Full Haar integral and massless normalization](sector_normalization.md)

For masses that decrease as a fixed power of $N$, the interval in §4 retains the low-mode products. For the explicit smaller mass here the signed difference has a vanishing absolute error even with an additional bounded gauge observable. The comparison is between two masses at the same gauge cutoff. Convergence of the massive current itself across different cutoffs is still required.
