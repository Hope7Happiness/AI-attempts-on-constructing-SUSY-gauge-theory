# Which gauge variations split a single adjoint gluino quartet?

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation. Input main __711338ace6871c9688902a2d48390da301a02b10__. At a neutral Dirac zero with one quaternionic line of each chirality, the chiral matrix element of a gauge variation has four real components. Their rank can be determined directly from the two continuum color-spin profiles at a point. On the actual lattice a Wilson-kernel integral tests the rank of the full gauge derivative. A regular rank-four crossing has distinct local inverse-moment endpoints under the original vacuum and the fully detecting physical source.

### Rank in a continuum Weyl fiber

Express each Weyl spin space as a right quaternionic line in the [original Euclidean Clifford and adjoint real structure](measure_and_chiral.md). Use orthonormal oriented Weyl frames. Clifford multiplication by a real covector maps one Weyl line into the other by left multiplication by a quaternion. This identifies four real covector components with all quaternions: the Euclidean Clifford relation makes the map a real-linear isometry into a real space of dimension four. In an oriented orthonormal real adjoint color frame the Lie bracket of $SU(2)$ is the alternating three-color tensor times a fixed nonzero constant from the chosen Lie basis. This common factor leaves every rank below unchanged.

At one point write $u_i,w_i$ for the three quaternionic color components of the negative and positive Weyl zero vectors, respectively; $i=1,2,3$ is a color basis label. For each generator $k$ a gauge perturbation supplies a freely chosen quaternion $q_k$ from its four real covector components. In the two zero-line frames the real span of its compressed matrix elements is the image of
$$
 (q_1,q_2,q_3)\ \longmapsto\
 \sum_{\substack{(i,j,k)=(1,2,3),(2,3,1),(3,1,2)\\\mathrm{cyclic\ colors}}}
 \big(\overline u_i q_k w_j-\overline u_j q_k w_i\big).              \tag{1}
$$
This uses right-linear spin endomorphisms. Let the two real color Gram matrices have entries $\operatorname{Re}(\overline u_i u_j)$ and $\operatorname{Re}(\overline w_i w_j)$. If either profile vanishes the image is zero. Otherwise the real rank of (1) is

| Condition on the two nonzero Gram matrices | Rank |
|---|---:|
| Proportional, both rank one | 0 |
| Proportional, both rank two | 2 |
| Every other case, including proportional rank three | 4 |

To prove it, a quaternion $z$ is orthogonal to the image for the real inner product $\operatorname{Re}(\overline z\,y)$ exactly when
$$
 w_j\overline z\,\overline u_i=w_i\overline z\,\overline u_j
 \qquad(1\le i<j\le3).
$$
Indeed the real part of a quaternion product is cyclic and the three $q_k$ vary independently. For nonzero $z$, the vanishing color components of $u$ and $w$ must coincide: a component present on just one side forces every component of the other profile to vanish. Pick a common nonzero component $t$. Put $a_i=\overline u_i(\overline u_t)^{-1}$ and $b_i=w_t^{-1}w_i$. Then $a_t=b_t=1$. The equations with the pivot give $b_i=\overline z\,a_i(\overline z)^{-1}$. Substituting into the other equations gives $a_i a_j=a_j a_i$. Quaternionic commutators vanish precisely when the imaginary parts are parallel. Hence all $a_i$ lie in a common real plane spanned by $1$ and an imaginary unit, with real rank at most two. Conjugation by a nonzero quaternion preserves the real Gram matrix. The Gram matrices of the pivot-normalized lists are those of $u,w$ divided by $|u_t|^2,|w_t|^2$ respectively, since conjugation of a vector and multiplication by a unit quaternion are real isometries. This proves necessity.

Conversely, proportional Gram matrices imply the two normalized lists have identical Gram matrices and include $1$. Their real parts then coincide and their imaginary parts have the same Gram matrix. At rank one both lists are real and equal, so every $z$ annihilates (1). At rank two all imaginary parts in each list lie along one axis, with identical signed coefficients after orienting the two axes consistently. A unit quaternion sends the first axis into the second by conjugation. All solutions for $\overline z$, including zero, are that unit quaternion times the two-dimensional real centralizer of the first imaginary axis. The annihilator therefore has dimension two. In the remaining cases it is zero. Simultaneous real color frame changes and independent unitary changes of the two zero-line frames preserve this classification.

For smooth continuum zero modes the global compressed derivative is the space integral of (1). A covector in its annihilator must annihilate the pointwise images everywhere: testing against arbitrary real smooth gauge perturbations supported in a local chart proves this by the fundamental lemma of the calculus of variations. Thus rank four at one point suffices to choose four smooth gauge perturbations with linearly independent integrated matrix elements. Explicitly take perturbations giving a basis there, continue their coefficients in a local frame, and multiply by one nonnegative smooth bump of integral one supported in a sufficiently small ball. Continuity preserves the nonzero determinant.

### Rank on the original finite lattice

At an admitted neutral fine field with an isolated four-complex-dimensional kernel of the half overlap $D$, choose quaternionic unit kernel vectors $u$ of negative and $w$ of positive chirality. The original Hermitian Wilson matrix is $H$. Its sign acts as $+1$ on $u$ and as $-1$ on $w$. For a real variation of an existing gauge link denote the induced variation of the Wilson stencil by $\dot H$. The chiral matrix element of the scaled overlap derivative is exactly
$$
 \langle u,\,2N\dot D\,w\rangle_{\mathbb H}
 =-2N\int_0^\infty
 \langle e^{-s|H|}u,\dot H\,e^{-s|H|}w\rangle_{\mathbb H}\,ds.       \tag{2}
$$
In the eigenbasis of $H$ the divided difference for its sign across the two signs is $2/(|h_i|+|h_j|)$; this equals twice the displayed exponential integral. The left factor of chirality in $\dot D=\mathrm{chir}\,(\operatorname{sign}H)^{\displaystyle\cdot}/2$ acts as $-1$ on $u$. The November Wilson gap makes (2) absolutely convergent. Applying (2) to the three real tangent directions of each fine link gives a list of quaternions. Their four-by-four real Gram operator on the output has positive determinant precisely when all four real chiral mass directions are reached. This derivative formula includes Wilson transport and the original thermal seam. The pointwise continuum rank test alone does not evaluate the finite link integrals in (2).

### Local original-gauge probabilities at a regular crossing

Suppose the Gram operator in (2) has positive determinant at such a fine field and the original plaquette density is strictly positive there. At fixed cutoff the Riesz projection onto the isolated low cluster is smooth nearby. At real fields the projection commutes with chirality and the quaternionic structure: its range consists of the lowest singular cluster of the normal half overlap, for which $D^\dagger D$ has both symmetries. Project each initial chiral unit vector into its moving line and normalize. On this cluster the Cayley transform $2ND(1-D)^{-1}$ anticommutes with chirality and is anti-Hermitian by the overlap circle. For instance $\mathrm{chir}\,D\,\mathrm{chir}=D^\dagger$ and $D+D^\dagger=2D^\dagger D$ give both relations directly. Its off-diagonal entry in the smooth frames is one quaternion $y$ (negative-chirality row, positive column). Its derivative at the zero is (2), since the terms differentiating the frames multiply the zero matrix. The inverse function theorem takes the four real components of $y$ as coordinates alongside the other link coordinates, denoted collectively by $v$. No quotient by gauge transformations is used.

In a product chart for $(y,v)$, write the original gauge density as $J(y,v)\,d^4y\,dv$, with smooth positive $J$. The four complex small singular values are all exactly $|y|/\sqrt{4N^2+|y|^2}$ by undoing the Cayley transform. Let $p_{\rm hard}$ be the product of the square roots of the other singular values. It is continuous and strictly positive on a sufficiently small chart. Fix a compact coordinate box $K$ in the $v$ directions of positive Lebesgue measure. Then
$$
 \lim_{t\downarrow0}t^{-6}
 \int_{\{|y|<t,\,v\in K\}}p_0\,d\mu_\beta
 =\frac{\pi^2}{12N^2}\int_K J(0,v)p_{\rm hard}(0,v)\,dv.             \tag{3}
$$
Indeed the original single vacuum density is $p_{\rm hard}|y|^2/(4N^2+|y|^2)$ and the unit three-sphere has area $2\pi^2$. If the original terminal rows are injective on the kernel at the central configuration, reduce the product chart until they detect the kernel on $y=0$ throughout $K$. The [physical top kernel criterion](fixed_resolution_saturation.md) and continuity of the undivided top $T_b$ then give
$$
 \lim_{t\downarrow0}t^{-4}
 \int_{\{|y|<t,\,v\in K\}}T_b\,d\mu_\beta
 =\frac{\pi^2}{2}\int_K J(0,v)T_b(0,v)\,dv>0.                       \tag{4}
$$
In a neighborhood of this crossing, the inverse $p$th moment of the smallest singular value is finite exactly for $p<6$ with the original vacuum and exactly for $p<4$ with the detecting top, for $p\ge0$. Radial integration gives logarithmic divergence at both endpoints. Multiplication by each ensemble's constant finite-cutoff normalization keeps these thresholds. The constants in (3)–(4) retain the true induced Haar and plaquette density and may depend on the cutoff. These local statements do not control the sum of the neighborhood weights, degenerate crossings or nonzero-index sectors.

[Exact finite replay](check_quartet_gauge_variation.py)

Signed by OpenAI Codex.
