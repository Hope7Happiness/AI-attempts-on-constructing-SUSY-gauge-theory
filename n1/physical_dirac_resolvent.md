# Physical Dirac eigenvalues and their site weights

On the periodic four-torus use the project's reconstructed adjoint Dirac operator $\not D_f$ in fine cell units, its covariant site average $B$, and $L=\not D_f+2B^\dagger B$. On every fundamental-admissible field $B$ is a contraction and $\|L^{-1}\|\le M$ for a single regulator constant $M\ge1$, independent of the links, charge and period $N$. Craig supplies the link reconstruction. Witten's continuum fermion prescription keeps the kernel when computing insertions. The results below use the same reconstructed connection at every value of the spectral parameter. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Block gap](flat_background_block.md#3-a-gap-for-weak-curvature) · [Majorana factorization](fermion_refinement.md)

## 1. A finite unitary matrix counts the physical modes

For complex $z$ with $|z|<1/M$ put $G_z=(L+z)^{-1}$ and $D_z=2-4BG_zB^\dagger$. Thus $D_0=D_{\rm in}$, the matrix in the site Pfaffian. For real $|\lambda|\le1/(2M)$ define the unitary matrix $Y(\lambda)=1-D_{\mathrm i\lambda}$ on the $12N^4$ complex site components. The eigenvalues of the self-adjoint continuum operator $\mathrm i\not D_f$ in this interval are **exactly the crossings of $Y(\lambda)$ through $1$**. Every eigenphase moves in the decreasing direction at a crossing. Complex multiplicities are preserved.

**Proof.** At $z=\mathrm i\lambda$ one has $G_z+G_z^\dagger=4G_z^\dagger B^\dagger BG_z=4G_zB^\dagger BG_z^\dagger$. Multiplication gives $Y^\dagger Y=1$ and $Y^\dagger BG_z=BG_z^\dagger$. Differentiating the inverse gives the exact velocity

$$
\mathrm iY^\dagger\partial_\lambda Y=4BG_z^\dagger G_zB^\dagger,
\qquad 0\le\mathrm iY^\dagger\partial_\lambda Y\le16M^2\mathbf1 .
$$

For $R_z=2G_zB^\dagger$ direct multiplication gives

$$
BR_z=1-D_z/2,\qquad (\not D_f+z)R_z=B^\dagger D_z,
\qquad D_z B=2BG_z(\not D_f+z).
$$

Thus $R_z$ and $B$ are inverse maps on the two kernels. In particular $\|R_z v\|\ge\|v\|$ on $\ker(1-Y)$. For a unit eigenvector $Yv=e^{\mathrm i\phi}v$ one has more generally $\|R_zv\|\ge |\cos(\phi/2)|$. Along a differentiable eigenbranch the phase velocity is $-\|R_z v\|^2$. At a multiple crossing the phase derivatives are the eigenvalues of minus the displayed velocity form restricted to that eigenspace, by first-order degenerate perturbation of a finite analytic unitary matrix. They all lie in $[-16M^2,-1]$. Endpoints can be tested for equality separately when counting in an open interval.

For a crossing $z=\mathrm i\lambda$ take any matrix $V_\lambda$ of independent columns spanning $\ker D_z$. Let $P_\lambda$ be the orthogonal spectral projection of $\mathrm i\not D_f$ at $\lambda$. The columns $R_zV_\lambda$ span its range. Their Gram matrix is $V_\lambda^\dagger(\mathrm iY^\dagger\partial_\lambda Y)V_\lambda$. Consequently

$$
 BP_\lambda B^\dagger
 =V_\lambda\big[V_\lambda^\dagger(\mathrm iY^\dagger\partial_\lambda Y)V_\lambda\big]^{-1}V_\lambda^\dagger .
$$

For arbitrary continuum test columns $u$ the weight $u^\dagger P_\lambda u$ uses the same middle inverse and outer factors $u^\dagger R_zV_\lambda$ and its adjoint. This includes the curvature tests in the separated supercurrent. The formula also holds at an exact kernel. At an isolated crossing $D_z^{-1}=1/2+B(\not D_f+z)^{-1}B^\dagger$ off the pole, so its residue equals the positive matrix on the left. Computing $G_z$ still involves the gapped reconstructed operator. The matrix size refers to the crossing and its Gram calculation. [Separated supercurrent tests](separated_gluino_spectrum.md#2-integration-on-the-original-measure)

## 2. Two-sided comparison on the whole gauge measure

Let $b$ be the ratio of final to fine spacing and $Q$ the normalized composed block on site spinors, $QQ^\dagger=1$. A restriction to any subset of orthonormal final rows works as well. For $0<m\le b$ in final cell units the following inequalities hold as quadratic forms on the final tests, at every admissible field:

$$
\begin{aligned}
 c\, Q(b^2 D_0^\dagger D_0+m^2)^{-1}Q^\dagger-\frac{\mathbf1}{4b^2}
 &\le QB(b^2\not D_f^\dagger\not D_f+m^2)^{-1}B^\dagger Q^\dagger\\
 &\le C\,Q(b^2D_0^\dagger D_0+m^2)^{-1}Q^\dagger .
\end{aligned}
$$

One may take $c=1/(64M^4)$ and $C=4M^2[(1+6M^2)^2+9/4]$. The mass varies only in the measured inverse. The expectation below uses the original zero-mass gauge probability $\mu_N$.

**Proof.** In fine units put $u=m/b$. For $0<u\le1$, accretivity and $(L+u)^\dagger(L+u)=L^\dagger L+4uB^\dagger B+u^2$ give $\|G_u\|\le M$ (the adjoint has the same gap). The identities

$$
 D_u^{-1}=1/2+B(\not D_f+u)^{-1}B^\dagger,
 \qquad (\not D_f+u)^{-1}B^\dagger=2G_uB^\dagger D_u^{-1}
$$

follow by multiplication. Hence $\|D_u^{-1}\|\le1/2+1/u$ and $\|D_u-D_0\|\le4M^2u$. The matrix $D_0$ is normal by §1. For every site spinor $v$,

$$
\begin{aligned}
 \|D_u^\dagger v\|^2&\le32M^4(\|D_0^\dagger v\|^2+u^2\|v\|^2),\\
 u\|v\|&\le\tfrac32\|D_u^\dagger v\|,\qquad
 \|D_0^\dagger v\|\le(1+6M^2)\|D_u^\dagger v\|.
\end{aligned}
$$

Invert the inequalities for $D_uD_u^\dagger$ and $D_0^\dagger D_0+u^2$. The two inverse identities give

$$
 \tfrac12\|D_u^{-1}v\|^2-\tfrac14\|v\|^2
 \le \|(\not D_f+u)^{-1}B^\dagger v\|^2
 \le4M^2\|D_u^{-1}v\|^2 .
$$

Skew-adjointness identifies the middle square with the positive resolvent of $\not D_f^\dagger\not D_f$. Multiply by $b^{-2}$ and compress with $Q$ to obtain the claim. No step divides by a massless eigenvalue.

Write $\nu_N$ for the expected spectral measure of $b|\not D_f|$ traced against the rows $QB$, and $\nu_N^{\rm site}$ for that of $b|D_0|$ traced against $Q$. Here $|D|=(D^\dagger D)^{1/2}$. Explicitly the two masses assigned to a Borel set $I$ are $\mathbb E_{\mu_N}\operatorname{Tr}[QB\,\mathbf1_I(b|\not D_f|)B^\dagger Q^\dagger]$ and $\mathbb E_{\mu_N}\operatorname{Tr}[Q\,\mathbf1_I(b|D_0|)Q^\dagger]$. At fixed final lattice their total masses are at most the fixed number of rows. Both have zero mass at the origin because the source-free measure gives its full weight to invertible fields. Then

$$
\lim_{t\downarrow0}\sup_N\int_{(0,t)}\frac{\mathrm d\nu_N(r)}{r}=0
\quad\Longleftrightarrow\quad
\lim_{t\downarrow0}\sup_N\int_{(0,t)}\frac{\mathrm d\nu_N^{\rm site}(r)}{r}=0 .
$$

Indeed integrate the two-sided comparison from mass zero to $m\le1$ after taking the trace and expectation. The multiplier at energy $r>0$ is $\arctan(m/r)/r$. For $r<m$ it is at least $\pi/(4r)$. Below a fixed $t$ it is at most $\pi/(2r)$, and for $r\ge t$ it is at most $m/t^2$. The integrated contact costs at most $m\operatorname{rank}(Q)/(4b^2)$. These estimates in both directions prove the equivalence, including for link-dependent rooted tests. [Original positive-mass criterion](infrared_gluino_sources.md#3-a-positive-resolvent-test-in-final-physical-units)

## 3. A deterministic bound on the lowest periodic quartet

Let $r_j$ be $N$ times the $j$th continuum singular value in cell units on an invertible field, counting once per adjoint Dirac quartet, and let $s_j$ be the ordered site singular values with the same counting below $2$. Then

$$
 s_j\le 8M^2 r_j/N\quad(r_j/N\le1/(2M)),\qquad
 r_j/N\le\frac{s_j}{\sqrt{1-s_j^2/4}}\quad(s_j<2).
$$

On the continuum subspace through $r_j/N$, $M^{-1}\|v\|\le\|Lv\|\le(r_j/N)\|v\|+2\|Bv\|$ gives $\|Bv\|\ge\|v\|/(4M)$. The third intertwining identity of §1 and singular-value min–max give the first bound, counting complex modes before grouping into quartets (equivalently use complex counting if the site endpoint is $2$). Conversely $\|BR_0 v\|^2=\|v\|^2-\|D_0v\|^2/4$ by unitarity of $1-D_0$. Apply the second intertwining identity on the entire lower site subspace to obtain the second bound.

In fact $r_1\le2\pi$ at every invertible background. Here the physical torus has equal periods $\ell$ and $r_1$ is $\ell$ times its least physical singular energy. To see this, give the valence spinor temporarily the four flat boundary phases $e^{\mathrm i\theta_\mu}$, $-\pi\le\theta_\mu\le\pi$, in the four coordinate directions. The gauge weight and the original spin structure are held fixed. The index bundle of the chiral Dirac family on this dual torus has nonzero degree-four Chern character. In orientation with the four normalized base coordinates $x^\mu/\ell$ followed by the four dual coordinates $\theta_\mu/(2\pi)$, the families index theorem gives its degree-four integral, up to the choice of domain chirality, as

$$
 \left|\int_{T^4\times\widehat T^4}\!\operatorname{ch}(\operatorname{ad}_{\mathbb C}E)\,\exp(c_1(\mathcal P))\right|
 =3\left|\int_{T^4\times\widehat T^4}c_1(\mathcal P)^4/4!\right|=3 .
$$

Here $E$ is the reconstructed $SU(2)$ bundle, and $\mathcal P$ is the Poincaré line bundle whose fiber over a boundary phase is the corresponding flat line. Its first Chern class is represented, up to overall sign, by the sum over the four coordinate circles of $\mathrm d(x^\mu/\ell)\wedge\mathrm d(\theta_\mu/(2\pi))$. Only its fourth power supplies four dual differentials. Moving the base differentials together takes six transpositions, and the complex adjoint rank is three. The tangent bundle is flat so the gravitational index factor is one. An everywhere invertible family has zero index bundle. Thus at some phase the Dirac operator has a zero mode. In a periodic trivialization of that single flat line its difference from the untwisted operator is Clifford multiplication of norm $|\theta|/\ell\le2\pi/\ell$. Apply the untwisted operator to the normalized twisted zero mode in this frame. Min–max gives the stated periodic bound and $N s_1\le16\pi M^2$ for sufficiently large $N$. This uses only index theory and the block gap. The Vafa–Witten eigenvalue theorem gives the more general geometric growth bound on ordered Dirac eigenvalues. [Vafa–Witten, *Eigenvalue Inequalities for Fermions in Gauge Theories*](https://www.ias.edu/sites/default/files/sns/%5B60%5DCMP_95_1984.pdf) · [Torus family index, Hamanaka–Kajiura, §2](https://arxiv.org/abs/hep-th/0208059)

For example denote the restriction to the full spin-color fiber at a fine vertex $x$ by a subscript $xx$ and trace over that fiber. Integrating the previous bound on $B$ over translations gives for the actual massless gauge law, for all sufficiently large $N$,

$$
 \mathbb E_{\mu_N}\operatorname{tr}\big[B\,\mathbf1_{(0,2\pi]}(N|\not D_f|)(N|\not D_f|)^{-1}B^\dagger\big]_{xx}
 \ge \frac{1}{8\pi M^2N^4} .
$$

The lowest quartet has four complex orthonormal modes of cell energy at most $2\pi/N$. Each has squared $B$-norm at least $1/(16M^2)$. The trace over the whole site space then costs at most a factor $2\pi$ in passing to the inverse-weighted lower bound. Translation invariance makes the expected trace at the specified vertex exactly $N^{-4}$ of the total. This tests one fine vertex. The fixed physical rows in §2 contain the additional transport and average $Q$.

## 4. The chiral site bundle over the four boundary phases

There is a finite-site calculation of the entire family index in §3. Keep the admissible gauge field fixed, tensor the complex adjoint spinor with the flat line of phase $\theta$, and include its parallel transport in $B$. Write $D$ for the resulting massless site matrix at this phase, $\gamma_5$ for the original chirality, and $\widehat P_-=[1-\gamma_5(1-D)]/2$. The ordinary positive site chirality is $P_+=(1+\gamma_5)/2$. These projectors define bundles over the dual torus of phases. Then in complex $K^0(\widehat T^4)$, the group of stable differences of complex vector bundles,

$$
 [\operatorname{im}\widehat P_-]-[\operatorname{im}P_+]
 =\operatorname{Ind}_{\widehat T^4}(\not D_{f,-}),
 \qquad
 \operatorname{rank}(\operatorname{im}\widehat P_-)=6N^4+4q,
$$

where $\not D_{f,-}$ maps negative to positive continuum chirality and $q$ is the reconstructed fundamental instanton charge. With the dual orientation used in §3, the first Chern class of $\operatorname{im}\widehat P_-$ vanishes and its degree-four Chern character has integral **$+3$**. These statements allow every kernel multiplicity to vary with the boundary phases. The top-degree number is the same on every gauge field and at every spacing, hence its expectation in the original massless gauge measure is exactly three. Only the complex valence operator is varied through the phases. [Craig's chiral-projector convention](https://arxiv.org/html/2610.09093v1#S1.SS1) · [Adjoint sign and charge normalization](chiral_pair.md#1-integer-charge-for-the-reconstructed-adjoint)

**Proof.** On a contractible cell the extra line has a parallel frame. The curvature estimates and covariant weighted-mean bound giving the gap for $L$ therefore apply at every phase. Its inverse and the site projectors are smooth in local phase frames by the inverse identity and agree on overlaps by unitary conjugation. The family of chiral continuum operators is smooth between the first Sobolev and $L^2$ spaces in these frames. The finite site bundles use the line at each vertex; its transitions under shifting a phase by $2\pi$ are constant vertex phases. In particular the ordinary site chiral bundles are flat over $\widehat T^4$. The cell dimensions are unchanged by the extra line.

For this proof put $G=L^{-1}$ at the current phase. Since $\gamma_5$ anticommutes with $\not D_f$ and commutes with the spin-independent average, $D^\dagger=\gamma_5D\gamma_5$. Unitarity of $1-D$ gives $D+D^\dagger=D^\dagger D=DD^\dagger$. These identities give $D\widehat P_-=P_+D$ and make $\widehat P_-$ an orthogonal projection. The two maps of complexes are $\widehat P_- B$ on the negative-chirality domain and $2P_+ B G$ on the positive-chirality target. They satisfy

$$
 D\widehat P_- B=2P_+ B G\not D_{f,-}
$$

on the negative domain. On its kernel the first map is $B$, with inverse $2GB^\dagger$ by §1. Both identifications respect ordinary chirality on the kernels: $B$ commutes with $\gamma_5$, is injective there and intertwines the chiral splittings. On the cokernels the adjoint of the target map is also an isomorphism. In fact a site cokernel vector $v$ is in $\ker D^\dagger\cap\operatorname{im}P_+=\ker D\cap\operatorname{im}P_+$. The continuum lift $f=2GB^\dagger v$ has positive chirality, $Bf=v$ and $\not D_f f=0$. Hence $L^\dagger f=2B^\dagger v$, which proves $2G^\dagger B^\dagger v=f$. This gives precisely the adjoint identification with the continuum cokernel.

To pass through kernel jumps, add finitely many smooth target columns $S_\theta:\mathbb C^k\to L^2_+$ so that $(\not D_{f,-},S_\theta)$ is surjective on the entire parameter torus. At a point take a basis of the finite cokernel, extend it in a local frame, and use openness of surjectivity for bounded maps with a right inverse. Bump functions equal to one on a finite subcover give the required global columns. The stabilized site map uses the columns $2P_+BG S_\theta$. It is also surjective by the proved cokernel isomorphism. Each stabilized kernel is a vector bundle: a local right inverse persists under a small norm perturbation, giving continuous kernel projections of locally constant finite rank.

On these bundles the map $(u,w)\mapsto(\widehat P_-Bu,w)$ is an isomorphism. Injectivity follows from the original kernel map when $w=0$. For a site solution $(v,w)$ the class of $2P_+BG S_\theta w$ is zero in the site cokernel, so $S_\theta w$ belongs to the continuum range. Solve $\not D_{f,-}u=-S_\theta w$. The remaining difference $v-\widehat P_-Bu$ belongs to the site kernel and has a continuum kernel lift. This proves surjectivity and the index identity after subtracting the same trivial $k$ columns. For the finite site map its index is its domain bundle minus its target bundle by the exact sequence of the stabilized surjection.

The rank of the continuum index is $4q$ in the project's negative-domain convention. In this convention the families index theorem integrates $\operatorname{ch}(\operatorname{ad}_{\mathbb C}E)\exp(c_1(\mathcal P))$ with positive base orientation. The degree-two term on the dual torus requires the degree-two character of the adjoint on the physical torus, which is zero. The degree-four term is the signed integral in §3, with sign $(-1)^6=+1$. The ordinary positive site bundle contributes rank $6N^4$ and vanishing higher rational characters by flatness. The integral cohomology of the torus is torsion-free, hence vanishing of the rational degree-two class also gives vanishing of the integral first Chern class. This proves all three component statements. [Atiyah–Singer, *The index of elliptic operators IV*](https://annals.math.princeton.edu/1971/93-1/p06) · [Torus family formula](https://arxiv.org/html/hep-th/0208059#S2)

The stabilized maps also preserve the real structure of the physical adjoint gluino. More precisely, take a compact smooth parameter space of admissible gauge fields, allowing local representatives to be glued by site gauge transformations. The reconstruction, $B$, and both maps in the commuting square transform by the corresponding changes of frame, so the same proof identifies the two index classes over this parameter space. With the auxiliary phases present let $\iota$ fix the gauge parameter and send $\theta$ to $-\theta$. The charge antiunitary $\mathcal J$ has square $-1$, preserves chirality and maps the chiral complex at a parameter $s$ to the complex at $\iota s$. This follows by conjugating the flat line transport and using real adjoint transports. The site maps and the cokernel identification intertwine these antiunitaries.

In the stabilization, accompany each global target section $v(s)$ by $\mathcal J_{\iota s}v(\iota s)$. On the two coefficient columns the antiunitary is $(z_1,z_2)\mapsto(-\bar z_2,\bar z_1)$. The isomorphism between the stabilized kernels now preserves this extra structure, even over fixed points of $\iota$. Thus the equality holds for stable differences of bundles with such an antiunitary, often called Quaternionic bundles. On the source-free support, each reconstructed $SU(2)$ bundle over the spatial torus has $q=0$ and is trivial: the obstruction to a trivialization through the three-skeleton vanishes since $SU(2)=S^3$, and the four-dimensional obstruction is its second Chern class. For each such background the continuum family is homotopic to the vacuum family by scaling the connection form in a fixed global frame. The entire path consists of elliptic chiral families with the same antiunitary identification at opposite phases. The stabilized kernel construction over this path gives the vacuum stable class also with this structure retained. [Adjoint antiunitary and return maps](gauge_measure.md#2-every-adjoint-return-phase)

## 5. Direct sign check on Craig's free overlap projector

At identity links in Craig's Wilson mass-one convention, the Hermitian Wilson symbol is a real Clifford vector with five components. In the four oriented lattice axes $p_\mu$ of the Brillouin torus its components are $\sin p_\mu$ and $\sum_{\substack{1\le\mu\le4\\\mathrm{lattice\ axes}}}(1-\cos p_\mu)-1$. Normalize this nonzero five-vector to unit length and denote it by $n(p)\in S^4$. The first four Clifford matrices are $\mathrm i\gamma_5\gamma^\mu$ in the project's Euclidean orthonormal frame, and the fifth is $\gamma_5$. Their product in this order is $+\mathbf1_4$ since $\gamma_5=\gamma^1\gamma^2\gamma^3\gamma^4$. Craig's negative site projector is $P=(1+\operatorname{sign}H)/2$, with $\operatorname{sign}H$ equal to Clifford multiplication by $n$. [Craig, Eqs. (1)–(8)](https://arxiv.org/html/2610.09093v1#S1.SS1)

The five-matrix trace in $\operatorname{Tr}[P(\mathrm dP)^4]$ has coefficient $4/32$ and antisymmetrization of the four differentials contributes $4!$. Terms with only four matrices have zero alternating trace. For the boundary orientation on the unit four-sphere,

$$
 \operatorname{Tr}[P(\mathrm dP)^4]=3\,n^*\mathrm{vol}_{S^4},\qquad
 \int_{T^4_p}\operatorname{ch}_2(\operatorname{im}P)
 =-\frac{3}{8\pi^2}\int_{T^4_p}n^*\mathrm{vol}_{S^4}=-\deg n .
$$

Indeed $P\mathrm d$ is the projected flat connection, with curvature $P(\mathrm dP)^2P$, and the unit four-sphere has volume $8\pi^2/3$. The south pole is a regular value with a single preimage: all four sines vanish and the unnormalized fifth coordinate is $2k-1$, where $k$ counts coordinates equal to $\pi$. Only $k=0$ works. The derivative of the first four normalized coordinates at the origin is the identity, while the sphere volume at its south pole has the opposite orientation to these four coordinates. Hence $\deg n=-1$ and the character integral is $+1$ per color.

On an $N^4$ periodic lattice in the flat auxiliary line the allowed momenta are $p=(2\pi j+\theta)/N$, with $j$ running over the $N^4$ reciprocal-lattice representatives. In the frame distributing the phases uniformly over the links the discrete Fourier basis is independent of $\theta$ on a parameter cube. Its opposite faces identify the basis by constant permutations and site phases. The momentum cubes tile the Brillouin torus once. Tracing over all momenta and the three adjoint colors thus gives $+3$ for the free overlap projector at every $N$. Section 4 gives the same signed invariant for the project's curved cell block. [Clifford trace, kernel stabilization and residue replay](physical_dirac_resolvent.py)

## 6. Exponential bound at the original periodic boundary condition

For each admissible $U$ use the flat frame connection on the site bundle in which the phases are distributed uniformly in the four coordinate directions. In its local parameter frames let $\mathrm d_\theta$ denote differentiation in the phases. Define $h_N(U,\theta)$ by the Chern character form

$$
 h_N(U,\theta)\,\mathrm d\theta_1\wedge\mathrm d\theta_2\wedge\mathrm d\theta_3\wedge\mathrm d\theta_4
 =-\frac1{8\pi^2}\operatorname{Tr}\big[\widehat P_-(\mathrm d_\theta\widehat P_-)^4\big].
$$

The trace is over all complex site spinors. A lattice gauge transformation acts there by conjugation independent of $\theta$, so this scalar is a gauge-invariant function of the original links. With constants $C,\kappa>0$ independent of the links, their charge and the cutoff,

$$
 \sup_{U,\theta}\left|h_N(U,\theta)-\frac{3}{(2\pi)^4}\right|\le C e^{-\kappa N}.
$$

In particular for any bounded gauge insertion $O$ in the original massless measure one has

$$
 \left|\mathbb E_{\mu_N}[O\,h_N(U,0)]-\frac{3}{(2\pi)^4}\mathbb E_{\mu_N}O\right|
 \le C e^{-\kappa N}\mathbb E_{\mu_N}|O| .
$$

**Proof.** In the fixed periodic spatial frame a change of phase by a complex covector adds a constant Clifford multiplication to $\not D_f$ with norm bounded by $C|\Delta\theta|/N$. In the averaging row it multiplies each radial transport by a scalar exponential with exponent $\pm\mathrm i\,\Delta\theta\cdot(y-i)/N$, with $i$ the site and $y$ the point on the covering cell. The displacement is bounded by the fixed support radius even at a torus seam. Extend the return column holomorphically by using $B_{\bar\theta}^\dagger$. Starting at any real phase, the row and column each change in operator norm by at most $\exp(C|\Delta\theta|/N)-1$. This follows by bounding the kernel by the original nonnegative cell weights, whose row and column integrals are one. Consequently $\not D_{f,\theta}+2B_{\bar\theta}^\dagger B_\theta$ differs from its real-phase value by less than $1/(2M)$ for $|\operatorname{Im}\theta_\mu|<cN$ for all four components and one sufficiently small $c>0$. Its inverse has norm at most $2M$ there by a Neumann series. Section 4's formula for $\widehat P_-$ therefore has a bounded holomorphic extension on this entire strip. The positive metric and projection identities are needed only at real phases.

Cauchy's formula on each complex phase circle of radius $cN/4$ gives $\|\partial_{\theta_\mu}\widehat P_-\|\le C/N$ throughout the half-width strip. The trace in $h_N$ has at most $4!$ terms, four derivatives per term and $12N^4$ site components. Thus $|h_N|\le C$ on this smaller strip, still independently of $U$. Changing any real phase by $2\pi$ is conjugation by a constant-in-parameter site transformation, so $h_N$ is $2\pi$-periodic. Continuation preserves this property. For its Fourier coefficient at $k\in\mathbb Z^4$ shift each integration contour by $-\mathrm i cN\,\operatorname{sign}(k_\mu)/4$ in the convention $e^{-\mathrm i k\cdot\theta}$. The result is bounded by $C\exp[-cN|k|_1/4]$. The zero coefficient is exactly $3/(2\pi)^4$ by §4 and the projected-connection curvature formula of §5. The sum of the bounds over nonzero reciprocal vectors is at most a constant times $e^{-cN/4}$ by four geometric series. This proves the pointwise estimate, then integration proves the pairing estimate.

For any two admissible fields at periods $N$ and $3N$, the absolute difference of their periodic densities is at most $C(e^{-\kappa N}+e^{-3\kappa N})$. This is summable along successive three-to-one refinements for the original fluctuating measures with any joint distribution of the two fields. This phase response probes the complexified chiral projector. The four supersymmetry Ward identities involve variations of the gluino and gauge fields in the original gauge ensemble. [Physical supercurrent insertion](supercurrent_channels.md#4-a-separated-current-identity-on-the-original-gauge-integral)

For a check of the distinction between the mean over phases and the value at one phase, evaluate this same differential form for Craig's free overlap projector of §5. On three cells per direction, $8\pi^2/9$ times its scalar value lies in $(1/10,11/100)$ at phase zero and in $(1/1000,1/500)$ at phase $(\pi,\pi,\pi,\pi)$. On six cells its value times $8\pi^2/9$ at zero lies in $(1/50,1/40)$. The replay encloses each square root of the squared five-vector norm between consecutive multiples of $2^{-28}$. The sixteen three-cell momentum grids with phases in $\{0,\pi\}^4$ tile the six-cell grid exactly. [Exact free calculation](physical_dirac_resolvent.py)

## 7. Four smooth one-form insertions at the periodic field

On the physical torus of side $\ell$ let $v_1,\ldots,v_4$ be arbitrary smooth real one-forms. For real $t$ near zero couple the complex adjoint valence spinor to the auxiliary connection $\mathrm d+\mathrm itv$, including its radial parallel transport in $B$. Let $\dot P[v]$ be the derivative at $t=0$ of the resulting site projector $P=\widehat P_-$. Thus all insertions are evaluated on the original periodic operator. Denote by $h_N(U;v_1,\ldots,v_4)$ the alternating trace

$$
 -\frac1{8\pi^2}
 \sum_{\substack{\tau\in S_4\\\mathrm{permutations}}}
 \operatorname{sgn}(\tau)\operatorname{Tr}\big[P\dot P[v_{\tau(1)}]\dot P[v_{\tau(2)}]\dot P[v_{\tau(3)}]\dot P[v_{\tau(4)}]\big].
$$

This is the same four-form evaluated on four specified source directions. Then

$$
 \sup_U\left|h_N(U;v_1,\ldots,v_4)
       -\frac3{(2\pi)^4}\int_{T^4}v_1\wedge v_2\wedge v_3\wedge v_4\right|
 \le \frac{C_{v_1,v_2,v_3,v_4,\ell}}{N} .
$$

The estimate holds on all admissible links, hence also after pairing the difference with any bounded observable in the original massless gauge law. All four test forms can be supported inside the same proper physical ball. The constant depends on their physical profiles.

**Proof.** In coordinates $y^\mu=x^\mu/\ell$ of period one, each insertion in the Dirac operator in fine units is multiplication by $\mathrm i\gamma(v)/N$ evaluated at the fine coordinate divided by $N$. Each inserted radial transport has a scalar line integral bounded by $C\|v\|_\infty/N$, since its fine length is bounded. Use the periodic fine lattice distance $d$. With the operator norm on the spin-color blocks and with constants independent of the links,

$$
 \|P_{jk}\|\le C e^{-c d(j,k)},\qquad
 \|\dot P[v]_{jk}\|\le C N^{-1}\|v\|_\infty e^{-c d(j,k)} .
$$

Indeed the inverse $G=L^{-1}$ between two unit cells is bounded by an exponential in their distance by conjugation with an exponential distance weight. The derivative of the block has the two differentiated outer averages and the middle term with $G\dot L G$, where $\dot L$ consists of the multiplication and the differentiated finite-range averages. Insert a partition into unit cells on both sides of $\dot L$. Each cell interacts with a bounded number of neighbors there. Convolutions of the two exponential bounds are again bounded by an exponential with a smaller decay rate, by the triangle inequality and the summability of the unused half of each exponent. This proves both kernel estimates. [Gapped cell estimate on admissible links](local_sector_comparison.md#1-the-massive-site-determinant-under-a-local-change-of-links)

At a chosen site $i$, replace $v$ by the constant form with the four components of $v(i/N)$ in the $y$ frame. In a unit cell near $l$ this changes the inserted coefficient by at most $C N^{-2}\|\partial v\|_\infty(1+d(i,l))$, including every short radial integral. Use $d(i,l)\le d(i,j)+d(j,l)$ and absorb $d(j,l)$ by decreasing the exponential decay rate in the same convolution. Thus the difference of the two derivative kernels at $j,k$ is bounded by

$$
 C N^{-2}\|\partial v\|_\infty(1+d(i,j))e^{-c' d(j,k)}.
$$

Take the site diagonal $i,i$ of the alternating product. The distances from $i$ to all intermediate sites are bounded by the sum of its five step lengths. Telescoping the four replacements in their original order and summing the exponentials gives absolute error at most $C_v N^{-5}$ on this diagonal, where $C_v$ depends on the four supremum norms and their first derivatives. The same proof permits the bound $C N^{-5}$ times the sum of the four products with one derivative norm and three undifferentiated norms. Alternation and multilinearity make the frozen value exactly $k_N(U,i)f(i/N)$, where $k_N(U,i)$ is that site diagonal trace evaluated on $\mathrm dy^1,\ldots,\mathrm dy^4$, with the coefficient above included, and $f$ is determined by $v_1\wedge\cdots\wedge v_4=f(y)\,\mathrm d^4y$. The sum of the diagonal errors is at most $C_v/N$.

To identify this varying site density against $f$ uniformly in $U$, first take $v_\mu=g_\mu(y^\mu)\,\mathrm dy^\mu$, one form for each coordinate circle, with each $g_\mu$ either one or a sine or cosine at a nonzero integer frequency. Their periods are integers, respectively one or zero. All four forms are closed. Adding their real phase multiples to the connection produces a flat auxiliary line at each spatial slice. A shift of a phase by $2\pi$ is a unitary gauge transformation with multiplier the exponential of $2\pi\mathrm i$ times a path integral of the corresponding form, single valued by the period condition and independent of all phases. Use the resulting parameter torus and its site frames. The auxiliary line over space times parameters has mixed first Chern class represented, up to overall sign, by the sum over the four circle sources of $v_\mu\wedge\mathrm d\theta_\mu/(2\pi)$. The stabilized family argument of §4 gives four-form integral $3\int v_1\wedge\cdots\wedge v_4$. The analytic strip proof in §6 applies with the same width $cN$ and a common bound for every choice of frequencies: the lines at real phases are flat and the complex variations use only $\max_\mu\|v_\mu\|_\infty\le1$. Their phase density at zero thus differs from $3(2\pi)^{-4}\int v_1\wedge\cdots\wedge v_4$ by at most $C e^{-cN}$.

By complex multilinearity combine the real sine and cosine tests, component by component, for the Fourier character $e^{2\pi\mathrm i k\cdot y}$, $k\in\mathbb Z^4$. This costs at most sixteen terms. Their total first-derivative cost is bounded by $C|k|_1$. The preceding diagonal estimate yields

$$
 \left|\sum_{\substack{i\\\mathrm{fine\ sites}}} k_N(U,i)e^{2\pi\mathrm i k\cdot i/N}
       -\frac3{(2\pi)^4}\mathbf1_{k=0}\right|
 \le C\big[|k|_1/N+e^{-cN}\big].
$$

For smooth $f$ the sum of $(1+|k|_1)|\widehat f(k)|$ over its Fourier modes is finite by repeated integration by parts. Multiply the last bound by $|\widehat f(k)|$ and sum. The zero mode is $\int f(y)\,\mathrm d^4y$. Applying the diagonal estimate once more to the original four forms gives the asserted uniform bound without any period or closedness condition on them. Along spacings $N,3N,9N,\ldots$ its errors are summable. The observable is a chiral response to external one-forms; the physical supercurrent involves the dynamical gluino and remains subject to the infrared estimate in the Ward calculation. [Ward estimate for a fluctuating gluino](infrared_gluino_sources.md#7-removal-of-a-polynomial-infrared-window-in-the-separated-ward-insertion)

A free-overlap check uses $v_1=\mathrm dy^1$, $v_4=\mathrm dy^4$, $v_2=\cos(2\pi y^1)\mathrm dy^2$ and $v_3=\cos(2\pi y^1)\mathrm dy^3$. The last two transverse forms with a cosine have nonzero exterior derivative and $\int v_1\wedge v_2\wedge v_3\wedge v_4=1/2$. On two sites per direction the free Wilson matrix on each momentum label $j\in\{0,1\}^4$ is $w_j\gamma_5$ with $w_j=2|j|_1-1$. Each cosine flips the first momentum bit. For an insertion along axis $\mu$ from $j$ to $j'$ its projector derivative is zero if $w_jw_{j'}<0$, and otherwise equals $\mathrm i\gamma_5\gamma^\mu(-1)^{j_\mu}/[2(|w_j|+|w_{j'}|)]$. This follows by differentiating the positive spectral projector between the two opposite spin chiralities. Contracting the 24 ordered products gives $267/9800$ in units of $9/(8\pi^2)$, while a single transverse cosine gives zero. These finite values test the nonconstant insertions in the free overlap benchmark. [Exact transverse-link calculation](physical_dirac_resolvent.py)
