# Which holonomies work, and a common family of anchors

All local line references use the [input tree](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250/n1/research/overlap_adjoint_20261205). See [the pressure proof](pressure.md) for the integral and the range of parameters. Here $N$ is the even fine side. The unit torus used to build a reference field is only a coordinate system for the anchor.

**Anchor lemma.** For each of the 64 period arrays $b$ let $e\in\{0,1\}$ be the parity of $b_{12}b_{34}-b_{13}b_{24}+b_{14}b_{23}$. There are periodic SU(2) links $R$ in the sheet representative $B$ such that for all sufficiently large $N$

* every corrected face is within $C/N^2$ of one and every bond off the four cuts is within $C/N$ of one,
* $\dim_{\mathbb C}\ker D(R)=2e$, and with full multiplicities the nonzero singular values obey
  $$
  \sigma_{2e+1}(D(R))\ge c/N,\qquad
  \#\{j:0<\sigma_j(D(R))\le h\}\le C V h^4,\qquad V=N^4.
  $$

There are only finitely many choices below, so constants and a delay can be chosen together. This lemma concerns these fields only. It enters a lower integral over independent Haar variables.

## 1. Projective seams and a failed shortcut

Use a positive link from $x$ to $x+\hat\mu$ as a transporter back to $x$ and put $s_\mu(x)=1_{x_\mu=N-1}$. Represent $b$ by $B_{ij}(x)=b_{ij}s_i(x)s_j(x)$ for $i<j$. This closed cochain has the stated periods. Equal periods imply a difference by a coboundary by the cellular product decomposition of a torus. Concretely on a circle every edge list of zero sum has a periodic primitive by partial sums. Splitting its cochain complex into constants, the single last-edge class and contractible pairs, then tensoring four copies over $\mathbb F_2$, leaves these six degree-two classes. Moving a sheet from one $i$ coordinate to another uses a primitive on the $j$ links equal to the intervening strip indicator times the $j$ seam indicator. Central multiplication preserves the full Haar and Majorana integrands up to the prescribed spectator pullback [nonabelian_center_index.md, lines 62–72](../../overlap_adjoint_20261205/nonabelian_center_index.md). It does not remove a nonzero period.

For $e=0,b\ne0$, a first attempt uses constant quaternions $Q_\mu=I^{p_\mu}J^{q_\mu}$ only on crossing bonds, $I^2=J^2=-1$, $IJ=-JI$. The commutator signs give $b=p\wedge q$ over $\mathbb F_2$. Every such array occurs. Move a nonzero entry to 12 and take $(p_\mu,q_\mu)=(1,0),(0,1),(b_{23},b_{13}),(b_{24},b_{14})$. The final entry follows by parity. The corrected faces equal one. The three color characters in the adjoint are $q,p,p+q$. Writing $\tau=(1,1,1,1)$ for AP, the effective spin meshes are the characters $\tau+q,\tau+p,\tau+p+q$. This computation uses the original signs in all four directions.

On each mesh the free singular square is
$$
 v(k)=\frac12\left(1+\frac{w(k)}{\sqrt{w(k)^2+\sum_\mu\sin^2 k_\mu}}\right),
 \qquad w(k)=-1+\sum_\mu(1-\cos k_\mu).
$$
See [free_anchor.md, lines 23–94](../../overlap_adjoint_20261205/free_anchor.md). A zero requires $k=0$. A nontrivial character gives at least one AP momentum, hence $\sigma\ge\sin(\pi/N)/2$. For just $b_{12}=1$ this proves strict massless positivity at the reference field for every even $N\ge2$, hence positivity of the integrated sector by continuity. Strict positivity at the trivial field follows as well. For this single magnetic period the three AP counts are $3,3,2$ instead of $4,4,4$ at the trivial field. In particular the physical smallest $2N\sigma$ tends to $\sqrt2\,\pi$ at this anchor versus $2\pi$ at identity, using $v(k)=|k|^2/4+O(|k|^4)$ and the isolated zero on the momentum torus.

If $\tau$ belongs to the two-plane spanned by $p,q$, one mesh is fully periodic. Exactly four complex zero modes result and $p_0=0$ even though $e=0$. These arrays are precisely the seven nontrivial cuts $b_{ij}=u_i+u_j$ with $u_1=0$. Indeed change the basis of the plane to $\tau,u$ and use the fact that every invertible binary basis change has determinant one. Conversely the displayed cut has that basis. This exhausts the obstruction for the projectively flat ansatz, including other flat representatives. Two anticommuting unit quaternions have zero real part and perpendicular imaginary axes by conjugation and their anticommutator. Their common centralizer is $\{\pm1\}$, so all other holonomies with prescribed commutator signs are their products up to sign. Adjoint flat transports are gauge equivalent to their seam presentation by developing on the universal cover. In particular the sign-kernel gap alone cannot justify an unclipped determinant comparison.

## 2. An explicit constant-curvature anchor in every class

Take integer entries $M_{ij}=b_{ij}$ for $i<j$, extended by antisymmetry. If the integer Pfaffian is 2, reverse $M_{12}$, which in that case equals 1. Now $\operatorname{Pf}(M)^2=e$ and $M\bmod2=b$. This correction is needed even though the parity would be unaffected. Choose real constants $t_\mu$ as specified below. In the usual fundamental basis set
$$
 R_\mu(x)=\operatorname{diag}(e^{i\theta_\mu(x)}, e^{-i\theta_\mu(x)}),\quad
 \theta_\mu(x)=\frac{\pi t_\mu}{N}
   +\frac{\pi}{N^2}\sum_{i<\mu} M_{i\mu} x_i
   -\frac{\pi}{N}s_\mu(x)\sum_{j>\mu}M_{\mu j}x_j .
$$
The plaquette angle is exactly $\pi M_{ij}(N^{-2}-s_i s_j)$. Indeed the forward difference of $x_i$ is $1-Ns_i$ and the transverse difference of the seam term cancels $-Ns_i$ leaving $-N^2s_i s_j$ in numerator units. Thus the two geometric bounds follow and the actual convolution is strictly positive eventually. The charged colors see twice these angles with opposite signs. On the unit torus they are true edge transports on conjugate lines for the connection
$$
  \nabla=d+2\pi i\big(\sum_j t_j\,dy_j+\sum_{i<j} M_{ij} y_i\,dy_j\big)
$$
and its conjugate, with the seam transition $\exp(-2\pi i\sum_{j>\mu}M_{\mu j}y_j)$ on the first line. Tensor the three colors with the AP line. The neutral color is free and has no continuum zero.

For even parity with nonzero $M$ take a nonzero integer vector $v\in\ker M$. Choose $t$ so the holonomy around $v$ is nontrivial on each charged spin line. This is possible since $\exp(\pm2\pi i t\cdot v)$ can avoid both forbidden phases. The holonomy is constant in the base point by the zero contraction of curvature with $v$. To see invertibility, orthogonally split the constant-coefficient Dirac expression into the unit direction $v/|v|$ and its orthogonal complement. Their cross term in the square vanishes by zero curvature commutators, so a zero spinor must be parallel along $v$, which contradicts the holonomy. Use $t=0$ for $M=0$.

For odd parity take $t=0$. Here is a direct upper bound of one continuum zero spinor per charged line, to avoid assuming that a nonzero index excludes extra zero pairs.

* In a real orthonormal frame put the nonsingular curvature into two planes with positive strengths $f_1,f_2$, so $[\nabla_{2j-1},\nabla_{2j}]=i f_j$. These are constant vector fields on the torus and need not have closed orbits. With $A_j=\nabla_{2j-1}-i\nabla_{2j}$,
  $$
   (\gamma\cdot\nabla)^*(\gamma\cdot\nabla)
   =\sum_{j=1}^2\{ A_j^* A_j+f_j(1-i\gamma_{2j-1}\gamma_{2j})\}.
  $$
  The two commuting Hermitian involutions $i\gamma_{2j-1}\gamma_{2j}$ have a one-dimensional joint $+1,+1$ spin space. Each sign flip is an isomorphism using the corresponding gamma. Thus it suffices to bound the scalar simultaneous kernel of $A_1,A_2$.
* The integer form is unimodular since $|\operatorname{Pf} M|=1$. Change the integral cycle basis to $(x_1,x_2,y_1,y_2)$ in which the form is $\sum_j dx_j\wedge dy_j$. To construct it choose a pair of coordinate vectors with pairing one up to sign, subtract their two integral symplectic components from the others and orient the complementary pair, whose pairing is again a unit. The metric is carried along, without assuming that the new axes are orthogonal. The connection is gauge equivalent to $d+2\pi i x\cdot dy$ plus constants, with transitions $\psi(x+n,y)=e^{-2\pi i n\cdot y}\psi(x,y)$ and periodic $y$. Indeed the quotient of two lines with this curvature is flat, and its four phases, including spin, can be represented by constants. Expand in $y$ as $\sum_{k\in\mathbb Z^2}e^{2\pi i k\cdot y}h(x+k)$. This is precisely the transition rule and identifies the scalar Hilbert space with $L^2(\mathbb R^2)$ by Parseval. The four derivatives become the two ordinary derivatives and the two multiplications by $2\pi i X_j$, up to imaginary constants, with $X=x+k$.
* In the two transformed annihilators the matrix of ordinary derivative coefficients is invertible. Otherwise a nonzero complex linear combination would be multiplication and would commute with its adjoint, whereas $[A_j,A_k^*]=2f_j\delta_{jk}$. Hence the equations determine both first derivatives of $h$ as affine multiples of $h$. Solutions are smooth by the equations locally (or use smooth zero spinors and their Fourier coefficients), and their values along lines are determined by $h(0)$. This gives the required upper bound and also applies with opposite charge.

## 3. Transfer to the literal finite operator

The compactness argument in [smooth_thermal_singular_values.md, lines 9–32](../../overlap_adjoint_20261205/smooth_thermal_singular_values.md) applies here with two explicit changes. The edge operators are those of a smooth oriented real three-plane bundle complexified, with four flat AP signs. Local frames on that bundle suffice, since all calculations use the adjoint shifts. Also the face error in [plaquette_low_mode_count.md, lines 3–51](../../overlap_adjoint_20261205/plaquette_low_mode_count.md) is the represented chord, bounded by $C/N^2$ here even where a fundamental face is close to minus one. In that proof the local commutator constants, positivity and path heat bound use unitarity and flat spin signs only. Consequently
$$
 \frac12\sum_\mu\|(T_\mu-1)w\|^2\le 14\|Dw\|^2+C N^{-2}\|w\|^2,
 \qquad \#\{\sigma_j\le h\}\le C(1+Nh)^4 .
$$
For clarity, if $2e+1$ orthonormal vectors had $N\|Dw\|\to0$ along a subsequence, the first estimate after localization bounds the ordinary first difference quotients of their $N^2$-scaled piecewise constant extensions in finitely many charts. Cutoffs and smooth local edge transports cost bounded terms. Multilinear interpolation has bounded $H^1$ norm and differs by $O(1/N)$ in $L^2$, so the vectors have orthonormal strong limits by compactness. Smooth frame changes on a cell differ from their sampled values by $O(1/N)$. For any smooth section with samples $J_N f=N^{-2} f|_{\rm grid}$, the forward/backward Taylor expansions give $H_0J_N f=-J_N f+N^{-1}J_N(\gamma\cdot\nabla f)+O_f(N^{-2})$, with the opposite linear term for the adjoint. Hence $(H_0^*H_0-1)J_N f=O_f(N^{-2})$, and the gap and half normalization give $2ND^*J_N f=-J_N(\gamma\cdot\nabla f)+O_f(1/N)$. Testing shows all limits are continuum zeros, contradicting section 2. This proves the gap above $2e$ slots. The imported A09 parity and quaternionic multiplicity [overlap_spin_regulator_dec25.md, lines 93–113](../../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md) force at least $2e$ exact zeros. Thus the count above the kernel follows from the gap and the displayed count. No index comparison beyond A09 is required.

In particular $e=1$ has the minimal pair on a positive Haar-open set by the third singular gap, continuity, strict collar and A09. The first coefficient in the **bare dimensionless** mass is then strictly positive after integration. This argument never requires an open set of gauge fields to have positive probability under a zero mass vacuum in that sector.
