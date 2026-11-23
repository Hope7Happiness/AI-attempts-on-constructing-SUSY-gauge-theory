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
