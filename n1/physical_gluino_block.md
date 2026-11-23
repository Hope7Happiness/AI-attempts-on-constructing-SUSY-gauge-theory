# The gluino measure after a physical change of gauge spacing

Fix the periodic four-torus, the fundamental-admissible fine $SU(2)$ links of spacing $a$, and the project's massless adjoint Majorana measure. Let $U$ be the ordered products of three fine links on each edge of the lattice of spacing $3a$. Use periodic spin structure, zero topological angles, the unit-coupling gauge action $S_g$, and bare coupling $g>0$. The coarse links range over the entire image of the fine measure. The heat subtraction and the gauge action are both evaluated on the original fine connection. [Fine determinant and orientation](fermion_refinement.md) · [Conditional Haar measure](gauge_spacing.md#2-exact-integrations-and-a-local-plaquette-bound)

## 1. The exact density with coarse spinors retained

On a fine configuration, $\not D_f$ is the anti-Hermitian Dirac operator of Craig's reconstructed adjoint connection in fine units. Identify the continuum $L^2$ spaces in fine and coarse units by the unitary dilation $u(y)\mapsto9u(3y)$ in four dimensions. The operator in coarse units is then $3\not D_f$, with the identification understood. At each coarse vertex use the original Craig site frame at that vertex. Let $B$ be the smooth radial parallel-transport average on the **coarse** cells of this fine connection, using the partition weights of the radial construction. Its $L^2$ operator norm is at most one by Jensen's inequality, unitary transport and the partition of unity. Its transpose in real color frames is its Hilbert adjoint $B^\dagger$. Define the lifted operator in fine units and the site Dirac operator in coarse units by

$$
L_f=\not D_f+\tfrac23 B^\dagger B,\qquad
D=2-4B(3\not D_f+2B^\dagger B)^{-1}B^\dagger
 =2-\tfrac43 B L_f^{-1}B^\dagger .
$$

The largest adjoint curvature norm $F_0$ in coarse units is at most $9\cdot10^{-6}$ by the original fine admissibility bound. For a unit spinor $u$, put $r=\|(3\not D_f+2B^\dagger B)u\|$. In coarse coordinates the radial-gauge mean estimate gives, for $r\le1$,

$$
1-\frac{52}{\pi}\left(\frac{39}{8}F_0+\sqrt{6F_0}\right)
 \le \left[\frac1{\sqrt2}+\frac{52}{\pi}(1+\sqrt2)\right]\sqrt r .
$$

Indeed $\|Bu\|^2\le r/2$ by accretivity and $\|3\not D_f u\|\le r+2\|Bu\|$. The remaining term is the six curvature terms in the Dirac square. Since $\sqrt{6F_0}<3/400$ and $\pi>3$, the left side exceeds $4/5$ and the bracket is below $45$. Thus $r>1/3200$. The same lower bound holds for $r>1$ and for the adjoint. Closed range and trivial adjoint kernel give $\|(3L_f)^{-1}\|\le3200$, uniformly in the periods. In fine units the smooth finite-rank perturbation in $L_f$ has range of order three cells, with bounded local derivatives at that fixed scale. The trace-norm bound for its squared-operator perturbation is at most a constant times the number of fine sites, by writing it as sums of the smooth site rows and their Dirac derivatives. The original short-time heat remainder and this gap give $|\log\mathcal W(L_f)|\le C_0(81V_c)$, where $V_c$ counts coarse sites and $\mathcal W$ is the fine proper-time Majorana weight. [Radial mean and adjoint estimates, §3](flat_background_block.md#3-a-gap-for-weak-curvature) · [Trace-class heat comparison, §§2–3](fermion_refinement.md) · [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1)

Let $\chi$ be the $12V_c$ coarse Grassmann spinor coordinates and $C$ the project's charge-conjugation matrix, acting on the spin fibers. For integer fine charge $q$, the following is an exact polynomial density relative to coarse Haar and Berezin integration:

$$
Z_q(U,\chi)=\frac{1}{\operatorname{Pf}(2C)}
\int_{\pi^{-1}(U),\,q}
 e^{-S_g/g^2}\,\mathcal W(L_f)
 \exp\!\left(-\tfrac12\chi^T CD\chi\right)\,\mathrm dH .
$$

Here $\pi$ is the edge product and $\mathrm dH$ is its conditional fine Haar probability restricted to admissibility and the specified fine charge. The restriction is by an indicator, without rescaling its mass. The Berezin orientation is the one in the fine factorization. Integrating $\chi$ gives exactly the unnormalized pushforward of $e^{-S_g/g^2}\mathcal W(\not D_f)\,\mathrm dH$ in this sector.

**Proof.** Add scalar mass $m>0$ in fine units and write $G_m=(L_f+m)^{-1}$ and $D_m=2-\tfrac43 B G_m B^\dagger$. The finite-rank determinant identity and the resolvent identity give

$$
D_m^{-1}=\tfrac12+\tfrac13 B(\not D_f+m)^{-1}B^\dagger,\qquad
\mathcal W(\not D_f+m)=\mathcal W(L_f+m)
       \frac{\operatorname{Pf}(CD_m)}{\operatorname{Pf}(2C)} .
$$

For the second equality vary the coefficient of $B^\dagger B$ in fine units from zero to $2/3$. The derivative of the heat logarithm is half the real trace of the resolvent times the perturbation. Integrating gives half the log modulus of the site determinant of $2D_m^{-1}$. The positive-mass orientation fixes its square root. Both endpoints use the same fine heat subtractions throughout. At $m=0$ the lifted inverse stays bounded. The kernel of $\not D_f$ maps to $\ker D$ by $B$ with inverse $\tfrac23 L_f^{-1}B^\dagger$. This follows by substitution, including on both chiralities since $B$ commutes with chirality. Taking $m$ down to zero proves the identity on each fine configuration. Haar disintegration and finite Berezin integration then prove the pushforward claim. [Majorana factorization, §3](fermion_refinement.md) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS3)

The same pushforward retains arbitrary ordered fine insertions. For $2k$ fine gluino test rows $F$ in fine $L^2$ units, replace $\exp(-\chi^TCD_m\chi/2)$ and its Berezin integration in the formula by the Pfaffian of

$$
\begin{pmatrix}
CD_m & (2/\sqrt3)\,CBG_m C^{-1}F^T\\
-(2/\sqrt3)\,FG_m B^\dagger & FG_m C^{-1}F^T
\end{pmatrix}.
$$

Here $C$ on each space acts on its spin index. The matrix is skew since $G_m^T=CG_m C^{-1}$. Eliminating its site block at positive mass gives the physical contraction with

$$
G_m+\tfrac43 G_m B^\dagger D_m^{-1}B G_m=(\not D_f+m)^{-1}.
$$

The border uses only $G_m$ and has a limit at every field. Thus it transports the zero-mode-saturated coefficients even on a sector whose source-free integral is zero. Smooth link-dependent tests can be inserted **inside** the same fine fiber integral. In particular this applies to the curvature and force rows of the physical supercurrent in each of its four external spin components. A gauge-spacing estimate for their renormalized values is still needed after this exact transport. [Fine source conventions](gluino_source_mass_endpoint.md#1-a-bordered-site-integral-for-arbitrary-continuum-tests) · [Supercurrent test](supercurrent_channels.md#4-a-separated-current-identity-on-the-original-gauge-integral)

## 2. The axial Ward identity under the gauge integral

Let $\gamma_5$ be the four-dimensional chirality matrix. Use a coarse spin-color site basis with coordinate labels $i,j=1,\dots,12V_c$ and left derivatives $\partial_i$ with respect to $\chi^i$. In these coordinates $\gamma_5^T C=C\gamma_5$. Then on every coarse fiber,

$$
\boxed{\displaystyle
\partial_i\left[(\gamma_5\chi)^i Z_q+
       \tfrac12(\gamma_5 C^{-1})^{ij}\partial_j Z_q\right]=-4qZ_q .}
$$

**Proof.** At fixed fine links $\{\gamma_5,3\not D_f\}=0$. The inverse of $3L_f$ consequently obeys
$$
\{(3L_f)^{-1},\gamma_5\}
 =4(3L_f)^{-1} B^\dagger B\gamma_5(3L_f)^{-1}.
$$
Inserting this identity into $D$ gives $\{\gamma_5,D\}=D\gamma_5D$ and $D^\dagger=\gamma_5D\gamma_5$. Also $D^T C=CD$. Therefore $A=\gamma_5(1-D/2)$ obeys $A^T CD+CDA=0$. For the quadratic density, the vector inside the divergence is $(A\chi)^i\exp(-\chi^TCD\chi/2)$. Its divergence is $\operatorname{Tr}A$ times that density by the left product rule and the preceding skew-form identity.

The normal matrix $D$ has spectrum on $|1-z|=1$. Chirality carries each nonreal eigenspace to its complex-conjugate eigenspace, so it gives no trace there. The eigenvalue $2$ contributes zero to $\operatorname{Tr}A$. At zero the chiral kernel is identified with the continuum kernel by the map in §1. With the project's charge orientation its negative and positive multiplicities satisfy $n_- - n_+=4q$. Hence $\operatorname{Tr}A=-4q$. Integrating the polynomial coefficientwise gives the stated equation, including on coarse links outside naive coarse admissibility. [Index normalization](chiral_pair.md) · [Craig, Ginsparg–Wilson convention](https://arxiv.org/html/2610.09093v1#S1.SS1)

## 3. The four-gluino coefficient forced by gauge fluctuations

On a fiber where the positive weight $e^{-S_g/g^2}\mathcal W(L_f)$ in charge $q$ has nonzero integral, denote expectation with that normalized weight by $\mathbb E$, and set $\bar D=\mathbb E D$. This is the measure entering $Z_q(U,0)$. The physical source-free pushforward is obtained by the subsequent Berezin integral in §1. Expanding $-\log[Z_q(U,\chi)/Z_q(U,0)]$ in Grassmann degree, its quadratic and quartic parts are

$$
S_2=\tfrac12\chi^T C\bar D\chi,\qquad
S_4=-\tfrac18\mathbb E\!\left[\big(\chi^T C(D-\bar D)\chi\big)^2\right].
$$

At degree two in the divergence equation divided by the density,

$$
\begin{aligned}
(\gamma_5 C^{-1})^{ij}\partial_i\partial_j S_4
 &=\chi^T C\,[\{\gamma_5,\bar D\}-\bar D\gamma_5\bar D]\chi\\
 &=\chi^T C\gamma_5
   \mathbb E[(D-\bar D)^\dagger(D-\bar D)]\chi .
\end{aligned}
$$

Indeed the degree-one vector after division by the density is $\gamma_5(1-\bar D/2)\chi$ and its action on $S_2$ contributes one half of the first right side. The degree-three vector is $-\tfrac12(\gamma_5 C^{-1})^{ij}\partial_j S_4$. The trace at degree zero has already supplied $-4q$. For the last equality apply $D+D^\dagger=D^\dagger D$ at fixed fine field. This gives the operator identity

$$
\boxed{\displaystyle
\bar D+\bar D^\dagger-\bar D^\dagger\bar D
   =\mathbb E[(D-\bar D)^\dagger(D-\bar D)] .}
$$

Applying the same contraction to the remaining quadratic polynomial gives the scalar identity
$$
\frac12\left[(\gamma_5 C^{-1})^{ij}\partial_i\partial_j\right]^2 S_4
=\operatorname{Tr}\mathbb E[(D-\bar D)^\dagger(D-\bar D)] .
$$
In fact $\partial_i\partial_j(\chi^T M\chi)=2M_{ji}$ for a skew matrix $M$, and $(\gamma_5 C^{-1})(C\gamma_5)=1$.

The quadratic form of the variance operator on a constant input involves **all output momenta**. At prescribed identity coarse links its quadratic form is bounded above and below by positive multiples of $g^2$ on the twelve-dimensional constant-spin space, uniformly in the number of cells for small $g$. The contracted four-gluino term therefore has a nonzero contribution there. [Fluctuation proof](physical_block_fluctuations.md) · [Exact source, divergence and quartic calculations](physical_gluino_block.py)

At logarithmic coupling the integrated charge-zero result bounds the conditional trace per site between positive multiples of $g^2$ with exponentially high probability over the coarse links. The same variance bound holds when the gauge weight includes the physical site Pfaffian and the conditional mean is recomputed for that law. [Proof for both normalized measures](projected_gluino_fluctuations.md)

## 4. The conditional two-point function after the coarse Berezin integral

For coarse links with strictly positive source-free fiber integral, let $G(U)$ be the normalized two-point matrix from $\chi$ to $\chi^TC$ obtained from the polynomial density in §1. Let $\mu$ denote the **original source-free** massless fine gauge probability. Then
$$
G(U)=\mathbb E_\mu[D^{-1}\mid U],\qquad
G(U)+G(U)^\dagger=\mathbf1,\qquad
\gamma_5G(U)\gamma_5=G(U)^\dagger .
$$
These formulas use the Haar-fiber representatives of the conditional integrals, including at a specified coarse value of positive density. The matrix $G(U)^{-1}$ always exists there, has operator norm at most two, and satisfies
$$
\{G(U)^{-1},\gamma_5\}=G(U)^{-1}\gamma_5G(U)^{-1}.
$$

Indeed a singular fine field has at least four complex zero modes by quaternionic pairing and the integral adjoint index. It contributes zero to the two-source coefficient. At an invertible field that coefficient is the positive physical weight times $D^{-1}$, with the charge matrix absorbed into the external row. Multiplication by the site Pfaffian replaces its entries by bounded complementary Pfaffians of order $12V_c-2$. All the required absolute integrals are finite at fixed cutoff. By §1,
$$
D^{-1}-\tfrac12\mathbf1=\tfrac13 B\not D_f^{-1}B^\dagger .
$$
The right side is anti-Hermitian and anticommutes with $\gamma_5$ at each contributing field. Both properties pass to its conditional mean. The Hermitian part of $G(U)$ is therefore $\mathbf1/2$, so its least singular value is at least $1/2$. Multiplication of $\{G(U),\gamma_5\}=\gamma_5$ by its inverse on both sides proves the last identity. The covariance $G(U)-\mathbf1/2$ is the physical smeared fine propagator in coarse Dirac units.

At the coarse identity on a cubic torus the physical fiber integral is positive. Coarse translations preserve constant spinors and global color rotations give color identity on that block. The axis-permutation and Majorana-transpose argument for $\bar D$ applies to $G(\mathbf1)$ as well, since $(D^{-1})^T C=C D^{-1}$. It forces a scalar on constants, and its anticommutator with $\gamma_5$ fixes that scalar. Thus for every $g>0$ at this cutoff,
$$
G(\mathbf1)|_{p=0}=\tfrac12\mathbf1,\qquad
\mathbb E_\mu[B\not D_f^{-1}B^\dagger\mid U=\mathbf1]\big|_{p=0}=0 .
$$
Here $p=0$ denotes the twelve site-constant spin-color modes. The Hermitian part of $\bar D$ has quadratic form $\mathbb E\|Dw\|^2/2$ on a site vector $w$. Positive lifted probability of invertible fine fields therefore makes $\bar D$ invertible on this fiber. Retaining only the quadratic term of the coarse action therefore gives $1/s$ on this block, where $s$ is its scalar Dirac coefficient. The proven weak-coupling bounds give $c'/g^2\le 1/s-1/2\le C'/g^2$ uniformly in the cubic volume. This is an explicit effect of integrating the higher Grassmann terms in the same physical two-point function. [Symmetry and bounds for $s$](physical_block_fluctuations.md#4-the-zero-momentum-quadratic-coefficient) · [Positive vacuum-fiber weight](gauge_spacing.md#3-the-projected-density-at-the-exact-coarse-vacuum)
