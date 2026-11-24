# One loop for the untwisted joint block

Use the smooth average $B$, unit cells and precisions of the [classical master action](joint_bv.md). Keep the gauge, ghost and Majorana fluctuations. All fermions have periodic spin structure. Two calculations determine a relative determinant on flat backgrounds and the local logarithmic divergence on curved gauge backgrounds.

## 1. The charged determinant on a flat torus

Choose a constant commuting $SU(2)$ background in the trivial bundle and use background Feynman gauge. This is a choice of gauge fermion about each fixed background. Set the coarse gauge potential to the average of the background. The classical fine Euler derivative and the Gaussian displacement both vanish. In a charged adjoint color sector the covariant momentum $k$ is the periodic Fourier momentum shifted by the corresponding Cartan connection. Take regular holonomies, meaning there is no charged $k=0$. The neutral sector, including its zero modes, is identical at the two backgrounds compared here.

Stripping constant couplings and spin pairings, the continuum Hessians at each $k$ are $k^2$ on each of four gauge components, $k^2$ on the complex ghost pair, and $\mathrm i\gamma\cdot k$ on the four-component Majorana spinor. The spin determinant is $(k^2)^2$. Their contributions to the real one-loop effective action per color-momentum mode sum to

$$
\tfrac42\log k^2-\log k^2-\tfrac12\log (k^2)^2=0 .
$$

This cancellation holds for every common finite Fourier cutoff. Pair opposite momenta and charges to maintain the real adjoint structure and compare the same Majorana orientation at both backgrounds.

Write $K$ for one of these fine kinetic matrices on the retained charged modes, $\alpha$ for its coarse precision (after stripping the same pairings), and use $B$ restricted to those modes. Gaussian elimination gives the fine fluctuation matrix $H$ and the Hessian $K_{\rm lat}$ of the stationary coarse action,

$$
H=K+B^\dagger\alpha B,\qquad
K_{\rm lat}=\alpha-\alpha B H^{-1}B^\dagger\alpha,\qquad
K_{\rm lat}^{-1}=\alpha^{-1}+BK^{-1}B^\dagger .
$$

The scalar $H$ is positive. For the Dirac block, $Hu=0$ implies $Bu=0$ by the real part of the scalar product, then $Ku=0$, hence $u=0$. Taking the determinant of the quadratic form in the fine and coarse variables in its two triangular factorizations gives

$$
\det H\,\det K_{\rm lat}=\det K\,\det\alpha .
$$

Weight the logarithms by $1/2,-1,-1/2$ for gauge, ghost and Majorana fields respectively, counting all spin and vector components. Subtract the same expression at a second regular background. The precision cancels. The continuum sum above vanishes mode by mode. Hence the relative one-loop contribution of the fine fluctuations is the negative of the relative coarse Gaussian contribution at every cutoff. In the cutoff limit the finite coarse matrix $BK^{-1}B^\dagger$ converges in norm. Indeed $K^{-1}$ is bounded on the charged space at fixed regular holonomy, the Fourier projections converge strongly, and $B^\dagger$ has finite-dimensional domain. The limiting coarse scalar covariance is positive, and the limiting fermion covariance has real part $\mathbf1/2$. This proves existence and cancellation of the two relative contributions without taking a separate infinite determinant for each species.

For an explicit four-dimensional torus take one unit cell in each direction and $A_4=hT_3$, with $T_3=-\mathrm i\sigma_3/2$ in the fundamental representation and the other three components zero. The charged momenta of the constant Fourier mode are $\pm h$ along the fourth axis. The periodized Craig weight on this torus is identically one. Thus only the constant Fourier mode contributes to $B$, while every other Fourier mode still occurs in the fine determinant. The constant coarse scalar kernel is $6h^2/(6+h^2)$. The squared modulus of either coarse Dirac eigenvalue is $4h^2/(4+h^2)$. Per charged color the exponential of the coarse one-loop action, up to a holonomy-independent factor, is

$$
\frac{6h^2}{6+h^2}\frac{4+h^2}{4h^2}
 =\frac{3(h^2+4)}{2(h^2+6)} .
$$

There are two charged colors. For $h=1$ relative to $h=2$, write $\delta\Gamma^{(1)}$ for the corresponding difference of one-loop effective actions. Then

$$
\exp(\delta\Gamma^{(1)}_{\rm coarse})=(25/28)^2,\qquad
\exp(\delta\Gamma^{(1)}_{\rm fine\ fluctuations})=(28/25)^2,\qquad
\exp(\delta\Gamma^{(1)}_{\rm total})=1 .
$$

The fine fluctuation factor is essential even at flat connections. The neutral zero modes require a separate integration. [Exact matrix and holonomy calculation](joint_one_loop.py)

## 2. The logarithmic coefficient on a curved background

Fix a smooth background connection on the trivial bundle, with vanishing background gluino, ghosts and antifields. In background Feynman gauge write $\nabla_\mu$ for its adjoint covariant derivative and $\Omega_{\mu\nu}=[\nabla_\mu,\nabla_\nu]$ for curvature on adjoint fields. Use the Euclidean metric on the orthonormal four axes and $\gamma^{\mu\nu}=[\gamma^\mu,\gamma^\nu]/2$. The gauge, ghost and squared Dirac operators are

$$
(K_1)_\mu{}^\nu=-\nabla^2\delta_\mu{}^\nu-2\Omega_\mu{}^\nu,\qquad
K_0=-\nabla^2,\qquad
K_{1/2}=\not D^\dagger\not D=-\nabla^2-\tfrac12\gamma^{\mu\nu}\Omega_{\mu\nu}.
$$

The block adds $6P$ to the first two operators, where $P=B^\dagger B$. In the squared Dirac block it adds $2\not D^\dagger P+2P\not D+4P^2$. Each addition extends to a bounded finite-rank operator with smooth kernel on every finite torus. For $P\not D$ move the derivative onto the smooth kernel by integration by parts. If $R$ is one such perturbation and both $K,K+R$ have lower bound $-M$, Duhamel's identity gives the trace norm estimate

$$
\left|\operatorname{Tr}(e^{-t(K+R)}-e^{-tK})\right|
 \le t e^{tM}\|R\|_1\qquad(t>0).
$$

In particular the constant heat coefficient is identical before and after blocking. For $K=-(\nabla^2+E)$ on a closed flat four-torus it is

$$
a_4(K)=\frac1{(4\pi)^2}\int
\operatorname{tr}\left(\tfrac1{12}\Omega_{\mu\nu}\Omega^{\mu\nu}
                              +\tfrac12 E^2\right)\,\mathrm d^4x .
$$

The integrated covariant Laplacian of $E$ drops out by cyclic trace and periodicity. In a vector trace $\operatorname{tr}_{\rm vec}E^2=-4\Omega_{\mu\nu}\Omega^{\mu\nu}$. In a spin trace $\operatorname{tr}_{\rm spin}E^2=-2\Omega_{\mu\nu}\Omega^{\mu\nu}$, from $\operatorname{tr}_{\rm spin}(\gamma^{\mu\nu}\gamma^{\rho\sigma})=4(\delta^{\mu\sigma}\delta^{\nu\rho}-\delta^{\mu\rho}\delta^{\nu\sigma})$ in the orthonormal frame. [Vassilevich, Eq. (4.28)](https://arxiv.org/abs/hep-th/0306138)

| Operator | Multiplier of $(4\pi)^{-2}\int\operatorname{tr}_{\rm ad}\Omega_{\mu\nu}\Omega^{\mu\nu}$ in $a_4$ | Weight in the one-loop action |
|---|---:|---:|
| $K_1$ | $4/12-2=-5/3$ | $1/2$ |
| $K_0$ | $1/12$ | $-1$ |
| $K_{1/2}$ | $4/12-1=-2/3$ | $-1/4$ |

The squared operator gives the modulus of the Majorana Pfaffian to the power specified in the table. The combined coefficient is $-5/6-1/12+1/6=-3/4$. For $T_i=-\mathrm i\sigma_i/2$, where $i=1,2,3$ labels the Pauli color basis, $\operatorname{tr}_{\rm ad}(\operatorname{ad}T_i\,\operatorname{ad}T_j)=-2\delta_{ij}$. Let $F^i_{\mu\nu}$ be the curvature components in that basis, with color lowered by $\delta_{ij}$. Proper-time regularization of $\log\det K$ uses $-\int\operatorname{Tr}(e^{-tK})\,\mathrm dt/t$. Integrating the constant heat coefficient between $\Lambda_{\rm UV}^{-2}$ and $\mu_{\rm R}^{-2}$ gives the following term in the one-loop effective action,

$$
-\frac{3}{2(4\pi)^2}\log\frac{\Lambda_{\rm UV}^2}{\mu_{\rm R}^2}
\int F^i_{\mu\nu}F_i^{\mu\nu}\,\mathrm d^4x .
$$

Here $\Lambda_{\rm UV}$ is the ultraviolet cutoff and $\mu_{\rm R}$ the subtraction scale. Relative to the classical coefficient $1/(4g^2)$ the required counterterm in $1/g^2$ is $6(4\pi)^{-2}\log(\Lambda_{\rm UV}^2/\mu_{\rm R}^2)$. At fixed bare coupling this gives the usual pure $SU(2)$ one-loop beta function, with $\hbar$ counting loops,

$$
[\hbar]\,\mu_{\rm R}\frac{\mathrm dg}{\mathrm d\mu_{\rm R}}
=-\frac{6g^3}{(4\pi)^2}.
$$

This is a background gauge-kinetic counterterm. Gluino, ghost and antifield vertices enter the quantum master equation on general fields. The finite-rank block supplies an infrared gap for its fine stationary Hessian near the vacuum. The logarithm above is an ultraviolet contribution that survives this gap. [Exact Clifford traces](joint_one_loop.py) · [Perturbative Slavnov identity and erratum](https://arxiv.org/abs/hep-th/9507045)

## 3. Removing a fine Fourier cutoff in the master equation

On a fixed torus let $\Pi_N$ project every fine component onto the Fourier box $|n_\mu|\le N$, and let $S_N$ be the restriction of the continuum BV functional to this finite-dimensional space and its dual. Write $B_N=B\Pi_N$. The flat BV Laplacians on the fine and coarse canonical pairs are $\Delta_N,\Delta_v$ respectively and $d_{\rm rigid}=(s\xi^\mu)\partial_{\xi^\mu}$. Let $\rho_{v,N}$ be the unnormalized Gaussian block of the fine density with coarse antifield $v^*$. At finite $N$, integration over the fine fields $\phi$ gives

$$
(\hbar\Delta_v-d_{\rm rigid})\rho_{v,N}
=\int\mathrm d\phi\ e^{-G(v-B_N\phi)/\hbar}
  \left[(\hbar\Delta_N-d_{\rm rigid})e^{-S_N/\hbar}\right]_{\phi^*=B_N^T v^*}.
$$

To prove it, apply the unit-Berezinian shear $v=w+B_N\phi$ to the product of the fine density with the independent Gaussian density in $w$. The latter has zero BV Laplacian. In the transformed coordinates integrate over the Lagrangian where the new fine antifields vanish. The fine Laplacian integrates to zero by parts. The equality is valid for the stationary perturbation expansion, where integration by parts is Gaussian at each order, and for an ordinary integral whenever its boundary term vanishes. [Gaussian BV blocking](https://arxiv.org/abs/hep-th/9912262)

The input has an explicit gauge-ghost defect. For one coordinate write $e_n(y)=\exp(2\pi\mathrm i n y^1/L_1)$. The projected color bracket is $\Pi_N[Xe_p,Ye_q]$. Choose the three arguments $T_1e_N,T_2e_N,T_1e_{-N}$ for $N\ge1$. In the three cyclic nested brackets, starting with the first two arguments, the outputs are $0,-T_2e_N,0$. The missing continuum output is $[[T_1,T_2],T_1]e_N=T_2e_N$. Thus even the coefficient with a gauge-ghost antifield and three gauge ghosts violates the fine classical master equation at finite Fourier cutoff. These external modes depend on $N$.

For the stationary coarse action the vacuum **tree** defect nevertheless tends to zero faster than every inverse power of $N$ at each fixed field order and volume. To see this, let $H$ be a fine free Hessian of order $m=1,2$ after stripping the fixed pairings. On the Fourier box the cube inequality still holds, $\|\Pi_N B^\dagger B u\|\le\|Bu\|$, and $\Pi_N$ commutes with the free differential part. Thus the compressed Hessians have the same vacuum gap bounds. This gives uniform Sobolev inverse bounds at every fixed order of differentiability. If $Hu=f$ with smooth $f$ and $(\Pi_N H\Pi_N)u_N=\Pi_N f$ on the box, then

$$
u_N-\Pi_Nu=(\Pi_N H\Pi_N)^{-1}\Pi_N H(1-\Pi_N)u .
$$

Only the smooth block contributes on the right. The omitted tail of smooth $u$ in any fixed Sobolev norm is bounded by $C_M(1+N)^{-M}$ for each positive integer $M$, by the Fourier norm with $M$ extra derivatives. At the first tree vertex the sources are smooth Craig weights. At every subsequent vertex the sources are products and derivatives of lower-order lifts. Induction in all fixed Sobolev norms, using the uniform compressed inverse also on the source error, gives the same rate for every tree coefficient and its coarse derivatives. The finite contractions in the coarse bracket inherit the rate because the limiting stationary action satisfies the master equation exactly. The constants here can depend on the field order, derivative order and torus.

At loop order the coincident contractions are present. Section 2 gives an explicit logarithm from them. In the continuum local anomaly classification of Maggiore–Piguet–Wolf, with its auxiliary Ward identities and quantum action principle, the supersymmetric gauge-anomaly candidate carries the tensor $\operatorname{tr}_{\rm ad}(\operatorname{ad}T_i\{\operatorname{ad}T_j,\operatorname{ad}T_k\})$. It vanishes since an adjoint generator is skew and the anticommutator is symmetric. The nonperturbative cutoff limit of the integrated fine defect on the right-hand side above remains undetermined for general sources. [Local cohomology, §3.2](https://arxiv.org/abs/hep-th/9507045) · [Projected Jacobi and adjoint color calculation](joint_one_loop.py)

## 4. Fixed physical scale and the compact massless gauge probabilities

**Perturbative matching condition.** The published canonical continuum beta function in pure supersymmetric Yang–Mills has $-3C(G)g^3$ and $-6C(G)^2g^5$ as its one- and two-loop numerators. In the source notation $C(G)$ is the adjoint quadratic Casimir. There are no chiral matter multiplets or Yukawa couplings. With the Pauli metric of §2, $C(SU(2))=2$. Write $g_{\rm R}$ for the canonical renormalized coupling at energy $\mu_{\rm R}$. With the loop-counting parameter set to one, the two coefficients are

$$
\frac{\mathrm d g_{\rm R}}{\mathrm d\log\mu_{\rm R}}
=-\frac{6}{16\pi^2}g_{\rm R}^3
 -\frac{24}{(16\pi^2)^2}g_{\rm R}^5+O(g_{\rm R}^7).
$$

The one-loop value agrees with the background computation in §2. The two-loop input here is the published continuum result. [Martin and Vaughn, §II](https://arxiv.org/abs/hep-ph/9311340)

Suppose the weak-coupling running has the displayed remainder bounded in magnitude by $C g_{\rm R}^7$, and the bare lattice parameter at spacing $a=\ell/N$ matches $g_{\rm R}(1/a)$ by a scale-independent analytic change $g=g_{\rm R}+c_1 g_{\rm R}^3+O(g_{\rm R}^5)$. For a fixed finite nonzero physical scale a necessary tuning is

$$
\frac{1}{g^2}
=\frac{3}{4\pi^2}\log N+\frac{1}{4\pi^2}\log\log N
+C+O\!\left(\frac{\log\log N}{\log N}\right).
$$

Indeed for $u=1/g_{\rm R}^2$ the preceding equation gives

$$
\frac{\mathrm du}{\mathrm d\log\mu_{\rm R}}
=\frac{3}{4\pi^2}\left(1+\frac{1}{4\pi^2u}\right)+O(u^{-2}).
$$

Along the asymptotically free branch $u$ eventually grows at least linearly in $\log(\ell\mu_{\rm R})$. Multiplying by $u/(u+1/(4\pi^2))$ integrates the two-loop terms exactly. The integrated remainder from $\mu_{\rm R}$ to infinity is bounded by $C/\log(\ell\mu_{\rm R})$. Thus at $\mu_{\rm R}=1/a$,

$$
u-\frac{1}{4\pi^2}\log\!\left(u+\frac{1}{4\pi^2}\right)
=\frac{3}{4\pi^2}\log N+C+O(1/\log N).
$$

First this gives $u=(3/(4\pi^2))\log N+O(\log\log N)$. Inserting it into the logarithm gives the claimed second term. The analytic redefinition shifts the reciprocal coupling by $-2c_1+O(1/u)$. Each occurrence of $C$ denotes the finite integration or scheme constant appropriate to its equation.

Equivalently, let $\Lambda_N$ be the continuum invariant energy inferred from the bare coupling at $N/\ell$ under this matching hypothesis, in one fixed scheme. For the exact sequence $g^2=K/\log N$ with fixed $K>0$, the same primitive gives

$$
\log(\ell\Lambda_N)
=\left(1-\frac{4\pi^2}{3K}\right)\log N
+\frac13\log\log N+C_K+O(1/\log N).
$$

At $K=4\pi^2/3$ the first logarithm cancels and the second diverges to $+\infty$. Obtaining the analytic matching of this compact regulator from one of its renormalized gauge-invariant observables remains a separate dynamical problem.

**Comparison proved for the original lattice integral.** Write $\mu_t$ for the massless probability at inverse bare coupling $t=1/g^2$. In this notation $S_g$ is the project's *unit-coupling* gauge action and the exponent is $-tS_g$. The gluino determinant is independent of $t$. For any sequence with $0<c_-\le t/\log N\le c_+<\infty$, the local plaquette rate and both curvature-row spectral estimates hold at that bare coupling, including the displayed two-loop tuning for every fixed $C$. Indeed the partition comparison in the proof costs at most $e^{C'V}$ uniformly in this interval, where $V=N^4$. The only additional factors from its lower bound are powers of $g$ and $N$. The local rate uses $\log(Vg^2)/\log N\to4$, the band uses $\mathbb E_{\mu_t}S_g\le C'V/t$, and the fixed core and pulse estimates use $g\to0$. Each of these bounds is uniform in the stated interval. [Independent plaquettes and massless partition](sector_normalization.md) · [Local rate, both curvature rows and their projections](supercurrent_local_spectrum.md)

There is also a comparison across bare sequences for **all fixed exponential rates on the volume scale**. Let $t'=t+d$ with $|d|/t\to0$. Let $Y_N\ge0$ be any common field observable for which $\mathcal W(\not D_f)Y_N\le e^{C_0V}$, extended by zero off the massless support. It may include an arbitrary gauge event and the absolute value or squared modulus of a spectrally or spatially restricted Ward pairing of polynomially bounded rows. Whenever $V^{-1}\log\mathbb E_{\mu_t}Y_N$ has a limit in $[-\infty,\infty)$, the same limit holds at $t'$. Both expectations test the same $Y_N$ at each $N$.

For $d\ge0$ the exact density ratio is

$$
\frac{\mathrm d\mu_{t'}}{\mathrm d\mu_t}
=\frac{e^{-d S_g}}{\mathbb E_{\mu_t} e^{-d S_g}},
\qquad
e^{-d\mathbb E_{\mu_t} S_g}\le\mathbb E_{\mu_t}e^{-dS_g}\le1 .
$$

On $S_g\le BV/t$ its logarithm therefore has absolute value at most $C_B Vd/t=o(V)$ for every fixed $B$. For $d<0$ exchange the two couplings and use $t'/t\to1$. At either coupling the integral of $Y_N$ on $S_g>BV/t$ is at most $e^{-D_*V}$ for any prescribed $D_*>0$ after choosing $B$. To see this, keep half of the gauge exponential on the event and compare the rest to the independent-plaquette Gaussian integral at half the inverse coupling, using the pointwise bound on $\mathcal W Y_N$ and the original partition lower bound. A finite log rate follows by choosing $D_*$ larger than its absolute value, comparing on the common action interval and adding the tails. For rate $-\infty$ take $D_*$ arbitrarily large. The proof also yields, for relative entropy $D(\nu\Vert\mu)=\int\log(\mathrm d\nu/\mathrm d\mu)\,\mathrm d\nu$,

$$
\frac{D(\mu_t\Vert\mu_{t'})+D(\mu_{t'}\Vert\mu_t)}{V}
=\frac{d}{V}\big(\mathbb E_{\mu_t}S_g-\mathbb E_{\mu_{t'}}S_g\big)
\le C'\frac{|d|}{t}.
$$

In particular the correction $d=(4\pi^2)^{-1}\log\log N+O(1)$ changes the relative entropy per site by at most $C'(\log\log N)/\log N$. Convergence of a signed current at its physical normalization requires finer control than this per-site bound.
