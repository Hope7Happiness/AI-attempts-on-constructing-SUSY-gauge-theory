# Two chiral gluino bilinears at fixed physical separation

Fix the periodic four-torus of side $\ell$, with $N\in3\mathbb N$ sites per direction, $V=N^4$ and physical spacing $a=\ell/N$. Integrate the fundamental-admissible $SU(2)$ links with exponent $S_g/g^2$, zero component angles and the [positive-mass orientation of one massless adjoint Majorana gluino](fermion_refinement.md). Choose the fixed plaquette threshold sufficiently small for the reconstruction and the lift proved below. Take smooth nonnegative test functions $f,h\le1$, each positive on an open set, supported in balls of radius $\ell/12$ about points at distance $\ell/2$. For the site multiplier $f_a$ with entries $f(ai)$ at the lattice sites $i$, use the physical chiral mass insertion

$$
O_a(f)=\frac a2(B\lambda)^T C P_- f_a(B\lambda),\qquad
P_-=\frac{1-\gamma_5}{2}.
$$

Here $\lambda$ is the continuum gluino in gauge-lattice units, $B$ is the project's smooth covariant site average, $C$ is charge conjugation and $\gamma_5=\gamma_1\gamma_2\gamma_3\gamma_4$ in the oriented orthonormal frame. The factor $a$ converts a physical mass source to the dimensionless Dirac mass. Both gluinos in each bilinear transform in the same site fiber, whose real adjoint metric contracts their colors. The centers of the two sets of site averages are separated by at least $\ell/3$. The fields entering each average are within Euclidean radius $13a/4$ of its center. These are bare integrated insertions in the given mass scheme.

**Theorem.** For all sufficiently fine lattices and every $g>0$,

$$
\langle O_a(f)\rangle_{g,0}=0,\qquad
0<\langle O_a(f)O_a(h)\rangle_{g,0}
\le \tfrac12\langle O_a(1)^2\rangle_{g,0}.
$$

Only charge one contributes to the two-insertion numerator, and only charge zero contributes to its normalization. For $0<g\le g_0$ there are constants $C,b>0$ independent of $N,g$ with

$$
\langle O_a(f)O_a(h)\rangle_{g,0}
\le a^2\,\frac{\exp(CV-8\pi^2/g^2)}{(bg)^{12V}(g/N)^{60}} .
$$

## 1. Integer charge for the reconstructed adjoint

Craig's construction applied to $\operatorname{diag}(\operatorname{Ad}U,\mathbf1_2)$ has real oriented three-dimensional color frames. On a chart overlap let $t_{ij}$ be the exact $SO(3)$ change of frame, and let $U_{ij}$ be a fixed short coordinate-order path from vertex $j$ to vertex $i$ in the fundamental representation. Choose paths equivariantly under translations on the cover. Equations (144)–(150) give $\|t_{ij}-\operatorname{Ad}U_{ij}\|\le C\varepsilon$ if every fundamental plaquette obeys $\|1-U(p)\|<\varepsilon/2$. Lift $t_{ij}$ to the sheet of $SU(2)\to SO(3)$ near $U_{ij}$. The inverse of the covering on a fixed identity neighborhood is Lipschitz, so the lifted transition differs from $U_{ij}$ by at most $C'\varepsilon$. On a triple overlap the product of three lifted transitions belongs to $\{\mathbf1,-\mathbf1\}$. The three reference paths form a closed word of at most 36 links in a box. Sorting it inserts at most 630 fundamental plaquettes, hence its product has distance at most $630\varepsilon/2$ from $\mathbf1$. With $\varepsilon$ fixed small enough, the lifted product has distance strictly less than two from $\mathbf1$ and equals $\mathbf1$. The two-path argument gives inverse transitions as well. These smooth cocycles descend under period translations and lift the actual reconstructed bundle. [Craig, Appendix A.1–A.2](https://arxiv.org/html/2610.09093v1#A1) · [Real adjoint frames](blocked_gluino.md)

Write $F$ for the curvature of the lifted connection and $q=-(8\pi^2)^{-1}\int\operatorname{tr}_{\mathbf2}(F\wedge F)$ for its integer charge. For $n_\pm=\dim_{\mathbb C}(\ker\not D\cap\operatorname{im}P_\pm)$, where $P_+=1-P_-$, the flat-torus Dirac index gives

$$
n_- -n_+
=-\frac1{8\pi^2}\int\operatorname{tr}_{\rm ad}
              (\operatorname{ad}F\wedge\operatorname{ad}F)=4q.
$$

Indeed in the Pauli basis $T_i=-\mathrm i\sigma_i/2$ the two trace forms are $-\delta_{ij}/2$ and $-2\delta_{ij}$. For the specified $\gamma_5$, $\gamma^{12}\gamma_5=-\gamma^{34}$, with $\gamma^{\mu\nu}=[\gamma^\mu,\gamma^\nu]/2$. Self-dual curvature therefore acts on $P_-$ in the spin curvature term. This is also the positive-index chirality in the charged flux calculation. [Atiyah and Singer, *The index of elliptic operators III*](https://annals.math.princeton.edu/1968/87-3/p07) · [Flux and chirality check](self_dual_spectrum.md)

## 2. Witten's zero-mode insertion with a real adjoint mass source

On the orthogonal complement of the continuum zero modes the inverse Dirac operator anticommutes with $\gamma_5$. Since $C P_- =P_-^T C$ and $B$ commutes with chirality, two negative-chirality smeared gluinos have zero contraction on that complement. In site variables the contact term in the [source polynomial](fermion_refinement.md) is required for this statement. A product containing only negative-chirality fields must therefore use every one of them on a zero mode and saturate the whole kernel. One bilinear would require $(n_-,n_+)=(2,0)$, excluded by the index. Two require exactly $(4,0)$. For the source-free partition function every background with a kernel has zero weight. This implements the zero-mode determinant in Witten's equations (28)–(30) before integration over links. [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3)

At a contributing background let $\Pi_-$ project onto the four negative-chirality zero modes. Use the Hermitian Gram endomorphism $G_f=\Pi_- B^\dagger f_a B\Pi_-$ restricted to these modes. The antiunitary $J$ of the [real-representation calculation](gauge_measure.md) has $J^2=-1$ and commutes with $G_f$. Hence its two real eigenvalues each occur in a pair, counting quaternionic multiplicities. For the positive mass $m$ in fine lattice units set

$$
\mathcal W'(\not D)=\lim_{m\downarrow0}m^{-2}\mathcal W(\not D+m)>0 .
$$

This is the coefficient for the identity mass on the kernel. Inserting $G$ instead gives the ratio of the kernel Pfaffian with $G$ inserted to the one for the identity. It is the product of the two paired eigenvalues of $G$ for $G\ge0$. This follows by unitary changes of quaternionic basis, which preserve the skew form on the kernel and its orientation. In terms of the ordinary complex trace that product is $(\operatorname{Tr}G)^2/8-\operatorname{Tr}(G^2)/4$. Extract the coefficient of $st$ from the two physical mass sources $a(sG_f+tG_h)$. Its two derivatives have positive product sign in the Euclidean exponential. The unnormalized density including the gauge action, denoted by $w_a^{f,h}$ with respect to link Haar probability, is

$$
\boxed{\displaystyle
w_a^{f,h}
=a^2 e^{-S_g/g^2}\mathcal W'(\not D)\,
 \frac{\operatorname{Tr}G_f\,\operatorname{Tr}G_h
                   -2\operatorname{Tr}(G_fG_h)}4 \qquad ((n_-,n_+)=(4,0)).}
$$

It is zero otherwise, including off the admissible domain. Equivalently it is the degree-four contraction of the finite site Pfaffian minors with their source contact term. No inverse on a zero eigenspace enters the density.

In a quaternionic eigenbasis of $G_f$ with eigenvalues $u,v$, write $x,y$ for the two real diagonal entries of $G_h$ in quaternionic coordinates. The trace expression equals $u y+v x\ge0$. It is strictly positive if both Gram forms are positive definite. Since $G_f+G_h\le G_1\le\mathbf1$, the same expression is at most the product of the two paired eigenvalues of $G_1$. Indeed the determinant polynomial at $G_f+G_h$ equals the sum of the two nonnegative individual products and this mixed term. Monotonicity of the two eigenvalues under the Hermitian ordering proves the bound. For $f=h=1$ the trace expression is twice the product for $G_1$. The factor $1/2$ in the theorem follows pointwise. The [charge-one construction](charge_one_background.md) gives an open set of strictly positive density for every sufficiently small spacing. This proves strict positivity after Haar integration, for any positive finite coupling. The numerator and the source-free link measures are mutually singular on each such lattice.

## 3. Normalization and the action in the charge-one sector

Let $Z_{m,1}(g)$ denote the same compact integral restricted to $q=1$ with uniform scalar mass $m$ in fine lattice units. On that entire sector $m^{-2}\mathcal W(\not D+m)\le e^{CV}$ for $0<m\le1$. The subtracted short-time integral is bounded in absolute value by $CV$. For heat times $t\ge1$, at least four zero modes contribute to the massive trace, giving the upper bound

$$
\log\mathcal W(\not D+m)
 \le CV-\int_1^\infty e^{-m^2 t}\frac{\mathrm dt}{t}.
$$

The integral plus $2\log m$ is uniformly bounded for $0<m\le1$ by the split at $m^2t=1$. At kernels larger than four, the mass-lift limit after division by $m^2$ is zero. Fixed-volume dominated convergence now gives

$$
\lim_{m\downarrow0}\frac{Z_{m,1}(g)}{m^2}
=\int_{(n_-,n_+)=(4,0)} e^{-S_g/g^2}\mathcal W'(\not D)\,\mathrm dH .
$$

Here and below $H$ is product Haar probability. The kernel map gives $\psi=2L^{-1}B^\dagger B\psi$ for $\psi\in\ker\not D$, with $L=\not D+2B^\dagger B$ and $\|B\|\le1$. For $c=(2\sup\|L^{-1}\|)^{-1}>0$ from the volume-uniform curvature gap, $c^2\mathbf1\le G_1\le\mathbf1$. Thus the constant-profile correlator directly controls this mass coefficient. With $Z_0(g)$ the full zero-mass partition function,

$$
2c^4\,\frac{a^2}{Z_0(g)}\lim_{m\downarrow0}\frac{Z_{m,1}(g)}{m^2}
\le \langle O_a(1)^2\rangle_{g,0}
\le 2\,\frac{a^2}{Z_0(g)}\lim_{m\downarrow0}\frac{Z_{m,1}(g)}{m^2}.
$$

The shifted connection $\nabla'$ in $S_g$ lies on the same bundle, so its charge is $q$. For the Pauli metric $-2\operatorname{tr}_{\mathbf2}$, its fundamental curvature $F_{\nabla'}$ gives the exact square completion

$$
S_g=8\pi^2 q
 -2\int\operatorname{tr}_{\mathbf2}(F_{\nabla'}^-\wedge *F_{\nabla'}^-)
 +\tfrac12\|L_{s,U}P\|^2,\qquad
 F_{\nabla'}^-=\tfrac12(F_{\nabla'}-*F_{\nabla'}).
$$

Here $*$ is the Euclidean Hodge star. Both terms after the charge are nonnegative. Thus on $q=1$ the numerator is bounded by $a^2 e^{CV-8\pi^2/g^2}$ using §2 and unit Haar volume. Dividing by the [massless lower bound on $Z_0(g)$](massless_partition_bound.md) proves the theorem. [Definition of $S_g$](gauge_block.md) · [Proper-time estimates](fermion_refinement.md)

## 4. Comparison of physical spacings

For the normalized mixed insertion, integrate $w_a^{f,h}/Z_{0,a}$, where the extra subscript on $Z_{0,a}$ specifies the physical spacing and its chosen bare coupling. For any bounded gauge function $O$ of the coarse links, multiply the fine integral by $O(\pi U)$, where $\pi$ takes the ordered product of the three fine links on each coarse edge. Exact Haar disintegration gives the fine minus coarse answer as

$$
\int O(U)\left[
 \frac1{Z_{0,a/3}}\int_{\pi^{-1}(U)}w_{a/3}^{f,h}\,\mathrm dH_{\rm fiber}
             -\frac{w_a^{f,h}(U)}{Z_{0,a}}\right]\,\mathrm dH_{\rm coarse}(U).
$$

The same physical profiles $f,h$ are sampled at each spacing. One choice of $O$ is the product of $2-\operatorname{tr}_{\mathbf2}U(\Gamma)$ for two square loops $\Gamma$ of side $\ell/3$ in the $12$ plane, translated from each other by $\ell/3$ in the third direction. This bare observable has absolute value at most 16, and the projected path product equals its fine path product exactly. Replacing the insertion densities by the source-free densities gives the difference for these two Wilson loops alone. The identity integrates over all coarse fields including zeros of the coarse density. [Conditional Haar construction](gauge_spacing.md)

For example, set $g=N^{-3}$ at fixed $\ell$. The logarithm of the theorem's upper bound divided by $a^2$ is at most

$$
-8\pi^2 N^6+36N^4\log N+C'N^4+240\log N
\le -4\pi^2N^6
$$

for sufficiently large $N$. Thus this connected correlation is positive at every sufficiently fine cutoff, converges to zero, and its changes over $N,3N,9N,\ldots$ are absolutely summable. The bound also holds with a bounded gauge factor, multiplied by its supremum norm in absolute value. At $g^2=K/\log N$ with fixed $K>0$, the same bound contains $+6N^4\log\log N$ against $-8\pi^2\log N/K$.

More explicitly, take the test trajectory $g^{-2}=12\log N/(4\pi)^2$ with the project's one-loop coefficient. Then $a^2e^{-8\pi^2/g^2}=\ell^2 N^{-8}$ exactly, and the full bare correlation is

$$
\frac{\ell^2}{N^8 Z_0(g)}
\int_{(n_-,n_+)=(4,0)}
 e^{-(S_g-8\pi^2)/g^2}\mathcal W'(\not D)\,
 \frac{\operatorname{Tr}G_f\,\operatorname{Tr}G_h-2\operatorname{Tr}(G_fG_h)}4\,
 \mathrm dH .
$$

The estimates above do not control this integral relative to $N^8 Z_0(g)$. The one-loop trajectory is specified only for this identity. Constructing an interacting limit also requires a renormalized trajectory, composite-operator normalization and the supersymmetry Ward identities. [Project one-loop calculation](joint_one_loop.md)

Using the same independent Haar plaquettes in both upper bounds and the same gauge-tree dimension in both trial integrals cancels their common leading $-(9/2)V\log\log N$ in the log ratio. [Relative sector estimate](sector_normalization.md)

There is a separate fixed-separation estimate on the same dynamical measure for two smeared gauge energies. Write $E_a(f)$ for the sum of the [positive matched cell energies](gluino_mass_bound.md) with weights $f(ai)$. This is their integral over the physical profile in the bare action normalization. Since $f+h\le1$, $4 E_a(f)E_a(h)\le S_g^2$. For $u\ge0$ the exponential moment bounds the probability of $S_g/(2g^2)>u$ by $\min(1,e^{-u}Z_0(\sqrt2g)/Z_0(g))$. Integration against $2u\,\mathrm du$, split at $\log[Z_0(\sqrt2 g)/Z_0(g)]\ge0$, gives

$$
0\le\langle E_a(f)E_a(h)\rangle_{g,0}
\le g^4\left[\left(1+\log\frac{Z_0(\sqrt2g)}{Z_0(g)}\right)^2+1\right]
\le C\frac{(1+\log N)^2}{N^4}\qquad(g=N^{-3}).
$$

The last inequality uses the same partition bounds as in §3. In the Haar comparison use $w_a E_a(f)E_a(h)$ at each spacing for this observable, with $w_a$ the source-free weight. Its actual differences along successive three-to-one refinements are absolutely summable by the displayed estimate.

One normalization cancels the total charge-one weight exactly at every coupling. For a site $i$ let $\mathbf1_i$ be its indicator in the site multiplier. The positive numbers or zeros $\langle O_a(\mathbf1_i)O_a(\mathbf1_j)\rangle_{g,0}/\langle O_a(1)^2\rangle_{g,0}$ sum to one over ordered sites $i,j$. Simultaneous lattice translations preserve this distribution, hence its first marginal is exactly uniform. By linearity,

$$
\frac{\langle O_a(f)O_a(1)\rangle_{g,0}}{\langle O_a(1)^2\rangle_{g,0}}
 =\frac1{N^4}\sum_{\substack{i\in(\mathbb Z/N\mathbb Z)^4\\\text{lattice sites}}}f(ai)
 \ \longrightarrow\ \frac1{\ell^4}\int_{T^4} f(x)\,\mathrm d^4x .
$$

The Riemann-sum error is at most $a\|\nabla f\|_\infty$ by centered cells of Euclidean radius $a$. A sequence of charge-one configurations of bounded matched action can have both insertion positions concentrate at the same point. Averaging its translates retains the uniform marginal. Thus a bound for the dynamical weight of concentrating fields is necessary for any argument using this marginal to establish a strictly positive separated limit. [Concentration proof, §§5–6](charge_one_background.md) · [Exact source-polynomial checks](chiral_pair.py)

## 5. A Fourier test for the separated chiral Ward identity

The normalized ordered pair distributions in §4 have subsequential weak limits by compactness of the physical torus squared. Every limit has full simultaneous torus translation symmetry: approximate a given translation by a lattice translation and use uniform continuity of the test function. Write $\kappa$ for the law of the displacement $y-x$ of the second insertion from the first in such a limit. Averaging any continuous pair observable over a simultaneous translation gives its integral against

$$
\ell^{-4}\,\mathrm d^4x\,\kappa(\mathrm d(y-x)).
$$

In a supersymmetric state the translation derivative of a chiral insertion is an anticommutator with an unbroken supercharge. Its pairing with a second chiral insertion then vanishes at separated points. Consider this Ward identity as a condition on the positive normalized pair distribution above. It says that the four distributional derivatives of $\kappa$ vanish on $T^4\setminus\{0\}$. A distribution with zero first derivatives on a connected open set is constant there, by local mollification and agreement on overlaps. The remaining part of the positive measure is a mass at the origin. Hence the separated Ward identity in this channel is equivalent to

$$
\kappa(\mathrm dz)=\theta\,\ell^{-4}\mathrm d^4z+(1-\theta)\delta_0(\mathrm dz),
\qquad 0\le\theta\le1 .
$$

Here $\theta$ measures the normalized weight away from coincident points. Equivalently every nonzero Fourier mode of the displacement has the same coefficient $1-\theta$. Necessity follows by integrating a torus character. Sufficiency follows because trigonometric polynomials determine a finite measure. These coefficients can all be tested using the same finite positive gauge integral. For $n\in\mathbb Z^4$ let $e_n(x)=\exp(2\pi\mathrm i\, n\cdot x/\ell)$. Extend the source insertions by linearity in their profiles. The coefficient at $n$ is the subsequential limit of

$$
\frac{\langle O_a(e_{-n}) O_a(e_n)\rangle_{g,0}}{\langle O_a(1)^2\rangle_{g,0}} .
$$

This equivalence concerns the positive relative-position law. The absolute chiral amplitude still involves the sector weights of §3 and the choice of renormalized insertions. The analysis has not established equality of the nonzero Fourier coefficients for the dynamical continuum limit. [Chiral-operator translation identity, Cachazo–Douglas–Seiberg–Witten, §2](https://arxiv.org/abs/hep-th/0211170)
