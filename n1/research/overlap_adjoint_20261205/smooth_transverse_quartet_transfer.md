# A transverse neutral quartet on true thermal overlap links

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao, operator. OpenAI Codex, derivation. Input main __711338ace6871c9688902a2d48390da301a02b10__. Use the November half-overlap $D_N$ on the unit thermal four-torus with $N$ sites per direction. The four real parameters below perturb actual smooth $SU(2)$ connections; the lattice links are their true edge transports.

### Transfer from four continuum gauge directions

Suppose the continuum Dirac operator $\mathcal D(0)=\gamma^\mu\nabla_\mu$ has one quaternionic zero line in each chirality and fifth complex singular value $g>0$. Here a quaternionic line is two complex coordinates paired by the adjoint antiunitary of square $-1$. Add four smooth adjoint-valued connection one-forms with real coefficients $t=(t_1,t_2,t_3,t_4)$ in fixed bundle frames. Between paired orthonormal bases of the opposite chiral kernel lines, the negative-from-positive block of $\partial_t\mathcal D(0)$ is a quaternion. Assume its four real coordinates define an invertible real linear map $M$ from the four parameter directions. Changing the paired bases only changes these coordinates by isometries.

For every sufficiently large $N$ there is a unique shifted zero $t_N$ in a fixed ball about the origin, with $|t_N|\le C/N$. The original overlap at these links has exactly four complex zero modes, two in each chirality. Throughout that ball $2N$ times its fifth singular value is at least $g/2$. In smooth paired frames the four small singular values, with full complex multiplicity, all equal
$$
 \frac{|q_N(t)|}{2N\sqrt{1+|q_N(t)|^2/(4N^2)}},
 \qquad q_N(t_N)=0,\quad \|dq_N(t_N)-M\|\le C/N,                    \tag{1}
$$
where $q_N$ is the quaternionic matrix entry constructed below. It and its inverse onto its image are Lipschitz with constants independent of $N$ on this ball.

**Wilson estimates.** Put $G_N(t)=2N\,\mathrm{chir}\,D_N(t)$. This is Hermitian, commutes with the quaternionic structure and satisfies $G_N^2=4N^2D_N^\dagger D_N$. Along the affine family of smooth connections, a first derivative of a real edge transport inserts one smooth one-form in the parallel transport integral along length $1/N$. A second derivative inserts two in both possible orders along that edge. Forward and inverse transports therefore have first and second derivative norms bounded by $C/N$ and $C/N^2$ respectively, uniformly on a fixed parameter ball, including the thermal transition. The finite Wilson stencil inherits these two estimates in full operator norm. Smooth plaquettes have chord at most $C/N^2$ there. The [November Wilson gap and upper bound](plaquette_low_mode_count.md) allow a fixed complex contour around the positive Wilson spectrum at positive distance from both spectral clusters. Differentiating the Riesz resolvents of the sign inserts one derivative between two resolvents, or a second derivative and two products of first derivatives between bounded resolvents. Hence
$$
 \|\partial_i (2ND_N)\|\le C,\qquad
 \|\partial_i\partial_j(2ND_N)\|\le C/N .                             \tag{2}
$$
For the sampling map $J_N f=N^{-2}f$ at each site in a unitary frame, [smooth consistency, equation (2)](smooth_thermal_singular_values.md) gives $2ND_N(t)J_N f=J_N\mathcal D(t)f+O_f(1/N)$ at each fixed $t$. Apply it at zero and at a fixed small nonzero displacement in the $i$th direction. Divide their difference by that fixed displacement. Taylor's theorem and (2) give
$$
 2N(\partial_iD_N)(0)J_N f=J_N(\partial_i\mathcal D)(0)f+O_f(1/N).    \tag{3}
$$
The continuum operator depends affinely on $t$. All estimates here concern finitely many fixed smooth sections and directions.

**Isolated quaternionic lines.** At zero, the four sampled kernel vectors have scaled residual norms at most $C/N$. Their Gram matrix differs from the identity by $O(1/N)$ by ordinary cell quadrature. The min–max principle and [smooth convergence of the fifth singular value](smooth_thermal_singular_values.md) give four singular values of $G_N(0)$ at most $C/N$ and fifth at least $3g/4$ for large $N$. By (2) these two clusters stay respectively below $g/4$ and above $g/2$ on a fixed small real ball; the ball may be shrunk so the fifth stays at least $5g/8$. Let $P_N(t)$ be the Riesz projection of $G_N(t)$ inside $|\zeta|=g/2$. Normality of $D_N$ and the chirality identity imply that the spectral projection of $G_N^2$ onto this interval of squared magnitudes commutes with $D_N$, chirality and the antiunitary. This is $P_N(t)$. On the fixed contour the resolvent norm and its first two derivatives are bounded independently of $N$ by (2) and the distance to the two clusters. The same holds for $G_NP_N$, by inserting $\zeta$ in its contour formula.

Let $U$ embed the two continuum chiral zero lines with their paired bases isometrically into smooth sections. At zero,
$$
 \|(1-P_N(0))J_NU\|\le(3g/4)^{-1}\|G_N(0)J_N U\|\le C/N .
$$
Consequently $P_N(t)J_N U$ has a Gram matrix with eigenvalues in $[1/2,2]$ on a fixed small ball. Multiply these columns on the right by the inverse square root of the Gram matrix, denoting the isometry obtained by $W_N(t)$. It respects chirality and quaternionic reality. In particular its projected positive and negative columns give precisely one quaternionic line each. Its first two derivatives are uniformly bounded by the resolvent estimates and smooth matrix functional calculus on $[1/2,2]$. At the origin $W_N(0)=J_NU+O(1/N)$ in operator norm.

Define $B_N=W_N^\dagger (2N D_N) W_N$. The identity $2ND_NP_N=\mathrm{chir}\,G_NP_N$ bounds $B_N$ and its first two derivatives uniformly. Moreover $B_N(0)$ is $O(1/N)$. For its derivative at zero the terms differentiating either frame are $O(1/N)$: the norms of $2ND_N$ and $2ND_N^\dagger$ restricted to the low singular space at zero are at most $C/N$. The middle term converges with order $1/N$ to $U^\dagger\partial_i\mathcal D(0)U$ by (2), (3), the sample-frame bound and cell quadrature. Now form the Cayley transform **only on this four-dimensional space**,
$$
 B_N(1-B_N/(2N))^{-1}.
$$
The difference from $B_N$ and its first derivative are bounded by $C/N$ throughout the ball. Its first two derivatives are uniformly bounded. The overlap circle and normality make this transform skew-Hermitian: for a circle eigenvalue $z$ with $\operatorname{Re}z=|z|^2$, $z/(1-z)$ is purely imaginary. It anticommutes with chirality because chirality conjugates it to its adjoint. Its negative-from-positive block in the paired frames is therefore one quaternion $q_N(t)$, and the opposite block is minus its adjoint. Squaring the resulting skew matrix gives $-|q_N|^2$ times the identity. Inversion of the Cayley transform gives exactly the singular value in (1), including zero. In these fixed coordinates,
$$
 |q_N(0)|\le C/N,\qquad \|dq_N(0)-M\|\le C/N,\qquad
 \sup\|d^2q_N\|\le C .
$$
Shrink the fixed parameter ball until $\|1-M^{-1}dq_N(t)\|\le1/2$ there. Then $t\mapsto t-M^{-1}q_N(t)$ is a contraction mapping its closed ball to itself for large $N$. Its unique fixed point has $|t_N|\le2\|M^{-1}q_N(0)\|\le C/N$. Integration of that derivative bound along each segment gives both Lipschitz bounds in (1), and the second derivative bound gives its derivative estimate at $t_N$. The kernel has the claimed chiralities, hence zero index.

### Perturbing arbitrary fine links and reading physical terminal rows

Left-multiply each fundamental transport by $\exp X_e$, where the independent real Lie-algebra elements satisfy $\max_e\|X_e\|<\epsilon/N$ and backward hops use the inverses. The Wilson matrix changes by at most $C\epsilon/N$. Its parameter derivatives through order two change by at most $C\epsilon/N$ as well, by the transport bounds above and the fixed stencil. The plaquette collar and Wilson gap persist for all large $N$ at fixed small $\epsilon$. The same resolvent argument therefore changes $G_N$ and its first two parameter derivatives by at most $C\epsilon$. In the low contour formulas for $P_N,G_NP_N$, and then in the Gram frame and the Cayley transform, this changes $q_N,dq_N$ by at most $C\epsilon$ uniformly. For all such arrays there is consequently a shifted root within $C(N^{-1}+\epsilon)$ of zero with the same rank and derivative lower bound. For the latter root, derivative convergence to $M$ is within $C(N^{-1}+\epsilon)$.

At the unperturbed shifted point, the same finite-dimensional Weyl entry is a smooth function of all real link coordinates in a full neighborhood by the gap and Gram bounds. The smooth-connection slice has derivative of real rank four there. The implicit function theorem consequently makes the exact zero set a smooth submanifold of codimension four in the full fine link product. The four components of the Weyl entry can serve as four local coordinates with all complementary link directions retained. These open charts have positive product Haar measure at each cutoff; the exact zero submanifold has Haar measure zero. The gauge density is positive near the smooth links. No uniform gauge probability follows from the chart.

The true block map $Q_b$ on $N=32b$ is a coisometric average of orthogonal transports to each cell root. Each tree path uses at most $4(b-1)$ fine edges. Hence $\|Q_b(t)-Q_b(0)\|\le C|t|$ on the smooth family by telescoping its path products and applying Cauchy–Schwarz to each disjoint cell. Multiplication by the above link perturbations costs at most $C\epsilon$. If the least singular value of $Q_b(0)J_NU$ is bounded below by $d>0$ on all large cutoffs, then that of $Q_b(t_N)W_N(t_N)$ is at least $d-C/N$. On the perturbed quartet it is at least $d-C(N^{-1}+\epsilon)$. This is detection by the original transported physical rows.

### A constant non-Abelian connection with a detected transverse zero

Take the continuum Weyl block $\nabla_4-i\sigma_j\nabla_j$ in a unitary chiral frame, with the three spatial components contracted in the Euclidean orthonormal frame and $\sigma_j$ the Pauli matrices. In the adjoint spherical color basis let $L_1,L_2,L_3$ be the Hermitian spin-one angular momentum matrices, with $L_3$ eigenlabels $1,0,-1$; the anti-Hermitian $iL_j$ are actual adjoint Lie-algebra generators. Set
$$
 \nabla_1=\partial_1+i a L_1,\quad
 \nabla_2=\partial_2+i a L_2,\quad
 \nabla_3=\partial_3,\quad
 \nabla_4=\partial_4+i u L_3,\qquad
 a=\frac{\pi}{4\sqrt2},\quad u=\frac{17\pi}{16}=\pi+\frac{2a^2}{\pi}.
$$
All spatial momenta are integer multiples of $2\pi$, and the thermal frequencies are odd multiples of $\pi$. All free singular values outside the two zero-spatial-momentum frequencies $\pm\pi$ are at least $\sqrt5\pi>2a+u$, which bounds the operator norm of the gauge perturbation. At frequency $+\pi$, $\sigma_1 L_1+\sigma_2 L_2$ couples paired states of equal total third spin component. In the basis $|\uparrow,-1\rangle,|\downarrow,0\rangle$ its Weyl block is
$$
 \begin{pmatrix}i(\pi-u)&\sqrt2 a\\ \sqrt2 a&i\pi\end{pmatrix}.
$$
It has right and adjoint zero columns $v=(1,i/4)^T$ and $w=(1,-i/4)^T$. The other coupled block has diagonal entries $i\pi,i(\pi+u)$ and the same off-diagonal entries; its determinant is $-\pi(\pi+u)-2a^2$. The two uncoupled states have nonzero diagonal entries $i(\pi\pm u)$. At $-\pi$ take the antiunitary partners. There is exactly one line of each chirality, and the remaining modes have a positive gap by these finite matrices and the uniform higher-momentum bound.

To exhibit the real Jacobian, use first the two constant variations adding $iL_3$ to $\nabla_4$ and to $\nabla_3$, respectively. Before division by the common squared frame norm $17/16$, their diagonal matrix entries between $w$ and $v$ are $-i$ and $-1$, and the partner entries vanish by frequency. As the remaining two variations add $iL_1\cos(2\pi x_4)$ and $iL_1\sin(2\pi x_4)$ to $\nabla_3$. Their diagonal entries vanish. In the spherical basis the antiunitary on fixed spin-color columns is $(i\sigma_2\otimes e^{-i\pi L_2})$ followed by complex conjugation. Directly,
$$
 w^\dagger(\sigma_3\otimes L_1)
        (i\sigma_2\otimes e^{-i\pi L_2})\overline v
 =\frac{i\sqrt2}{4}.
$$
Indeed the partner column is $-|\downarrow,+1\rangle+(i/4)|\uparrow,0\rangle$, and both terms contribute $i/(4\sqrt2)$. The $+2\pi$ Fourier coefficients of cosine and sine are respectively $1/2$ and $1/(2i)$. The two partner entries are independent over the reals. Thus these four variations provide the stipulated invertible quaternionic derivative.

Every unit continuum kernel section is a combination of the two plane waves of frequencies $\pm\pi$ in each chirality. The respective constant spin-color columns are orthogonal pointwise since they are antiunitary partners; the two chiralities are orthogonal as well. Hence each unit kernel section has pointwise norm one and temporal derivative of pointwise norm $\pi$. For its root-constant samples the output block vector has value $32^{-2}$ times the section value at each root and norm one. The phase variation across a cell costs at most $\pi/32$. The tree path in the global constant frame has transport chord at most $(2a+u)/32$ by summing its directed coordinate lengths. The thermal transition is placed at the outer periodic face with cells based at their lower corners. Applying the normalized disjoint-cell bound gives
$$
 \sigma_{\min}(Q_b(0)J_NU)\ \ge\ 1-\frac{\pi+2a+u}{32}>0 .
$$
Thus the shifted zero on each sufficiently fine thermal lattice is detected by the physical rows. Neither this detection margin nor the codimension-four chart bounds its integrated weight in the unrestricted massless measure.

Signed by OpenAI Codex, investigator __phase_review__.
