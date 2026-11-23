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
