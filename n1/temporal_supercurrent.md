# The separated supercurrent on a noncommuting periodic connection

On a four-torus of physical side $\ell$, take the connection with constant components $A_j=\tau T_j$ along the first three orthonormal axes and $A_4=0$, where $T_j=-\mathrm i\sigma_j/2$ in the Pauli basis and $0<|\tau|<\pi/\ell$. Let the two real smooth profiles $f,h$ depend only on the fourth coordinate, with separated supports. Use the [bare supercurrent and the Clifford-contracted spectator, §§4, 8](supercurrent_channels.md), with the gluino integrated at this fixed connection. The spin trace divided by four of the gauge-equation side is exactly
$$
-12\ell^3\tau^6\int_0^\ell\!\int_0^\ell f(x)h(y)
 \frac{\cosh\!\big(2|\tau|(\ell/2-\operatorname{dist}(x-y,\ell\mathbb Z))\big)}
      {4|\tau|\sinh(|\tau|\ell)}\,\mathrm dx\,\mathrm dy .
$$
It is strictly negative whenever $f,h$ are nonnegative and each has positive integral. Sampling this connection with the original compact regulator reproduces the formula with absolute error at most $C_{\ell,\tau,f,h}(\ell/N)^2$ for all sufficiently large $N$. Consequently the bare separated pairing has strictly negative real spin trace on an open set of positive massless gauge probability at each such cutoff. This concerns the conditional gluino integral on that set. The signed integral over all links is the quantity in the supersymmetry Ward equation.

## 1. The spin and color contraction

In the project's Euclidean Clifford convention $\gamma_5=\gamma^1\gamma^2\gamma^3\gamma^4$. Write $d(A/\tau)$ for the [constant-spin Dirac matrix](constant_quartic.md) whose action on a color-spin column is $\gamma^j\operatorname{ad}(T_j)$. Color is contracted with the Pauli metric. Put the three curvature matrices divided by $\tau^2$ in the color column
$$
 W=
 \begin{pmatrix}\gamma^2\gamma^3\\ \gamma^3\gamma^1\\ \gamma^1\gamma^2\end{pmatrix}.
$$
Indeed $F_{jk}=[A_j,A_k]$ and $\gamma(F)=[\gamma^\mu,\gamma^\nu]F_{\mu\nu}/4=\tau^2 W$ as a map from a constant spinor into the adjoint spinor space. The full ordered spectator contraction $F_{\alpha\beta}\sigma^{\alpha\beta}$ is $2\tau^2 W$. Here $\sigma^{\alpha\beta}=[\gamma^\alpha,\gamma^\beta]/2$. Denote $\gamma^1\gamma^2\gamma^3$ by $\Gamma$ in this calculation. Direct Clifford multiplication and $[T_1,T_2]=T_3$ with its cyclic permutations give
$$
 W^\dagger W=3\mathbf1,\qquad
 d(A/\tau)W=
 -2\begin{pmatrix}\gamma^1\\\gamma^2\\\gamma^3\end{pmatrix}
 =2W\Gamma,\qquad \gamma^4 W=W\gamma^4 .
$$
In the last equality the left action is on every color component. Equivalently $\nabla^\mu F_{\mu j}=-2\tau^3 T_j$ for $j=1,2,3$, and the temporal component vanishes.

Only zero spatial momentum occurs in these tests. At temporal momentum $p=2\pi n/\ell$ for integer Fourier label $n$, the Dirac matrix is $\mathrm ip\gamma^4+\tau d(A/\tau)$. It acts on $W$ by right multiplication with $\mathrm i p\gamma^4+2\tau\Gamma$. Since $\Gamma^2=-\mathbf1$ and $\Gamma$ anticommutes with $\gamma^4$, this last square is $-(p^2+4\tau^2)\mathbf1$. Invertibility on the full spinor space follows because on constant modes $d(A/\tau)$ has singular values one and two, and on their orthogonal complement the flat Dirac gap $2\pi/\ell$ exceeds $2|\tau|$. All Fourier subspaces are invariant. [Constant-spin spectrum](constant_quartic.md)

The force expression has a prefactor $2(-1/2)^2=1/2$ from the two fundamental traces. The input factor two in the ordered spectator removes it. The resulting Fourier multiplier as a four-by-four matrix is
$$
\begin{aligned}
 \tau^5(d(A/\tau)W)^\dagger
 (\mathrm ip\gamma^4+\tau d(A/\tau))^{-1}W
 &=\frac{6\mathrm ip\tau^5\,\gamma_5-12\tau^6\mathbf1}{p^2+4\tau^2} .
\end{aligned}
$$
Its normalized spin trace is $-12\tau^6/(p^2+4\tau^2)$. The scalar kernel in the opening formula is the periodic inverse of $-\partial_4^2+4\tau^2$. Away from coincidence it solves the homogeneous equation, its derivative has jump $-1$ at coincidence, and it is even and periodic. The three constant spatial directions supply $\ell^3$. For constant profiles the zero Fourier coefficient is $-3\tau^4$ per physical four-volume, agreeing with $\|F\|_2^2=3\ell^4\tau^4$ in the Pauli norm. [Matrix and kernel checks](supercurrent_link_variation.py)

## 2. Convergence of the two-source integral at smooth backgrounds

More generally take any fixed smooth periodic connection $A$ whose massless Dirac operator has a positive singular gap. Sample its edge transports at $a=\ell/N$ and pull Craig's $\nabla^0$ back to its bundle with the [sampling isometry](smooth_gauge_force.md). In this isometry write $\alpha=\nabla^0-\nabla_A$. The established bounds are $\|\alpha\|_\infty\le C_A a^2$ and $\|F_{\nabla^0}-F_A\|_\infty\le C_A a$. Clifford multiplication by $\alpha$ has norm at most $C_Aa^2$. The inverse identity and the fixed gap thus give a difference of physical Dirac inverses of norm at most $C_A'a^2$. The sampled fields are strictly admissible for sufficiently large $N$.

For separated general smooth profiles, the [Bianchi and Dirac product identity, §4](separated_gluino_spectrum.md) writes the force as a finite sum of pairings of the physical inverse with two tests linear in the unshifted curvature. The tests on the first side use $\mathrm df$, those on the second use $h$. The explicit contact vanishes. Replacing the inverse costs at most $Ca^2$ since the two curvature norms stay bounded. With the fixed inverse at $A$, the term with two curvature differences costs at most $Ca^2$. In each single-difference term the test against $F_{\nabla^0}-F_A$ is a fixed smooth two-form, since the Dirac inverse at $A$ and its adjoint take the fixed smooth test at the opposite insertion to a smooth section by elliptic regularity. The identity
$$
 F_{\nabla^0}-F_A=\mathrm d_A\alpha+\alpha\wedge\alpha
$$
and integration by parts on the torus bound the first linear term in this identity by $C\|\alpha\|_\infty$, and the second by $C\|\alpha\|_\infty^2$. This proves the claimed $Ca^2$ bound for the pairing, uniformly as well on compact smooth families with a common gap. It uses only the fixed-background covariance of [Witten's prescription](https://arxiv.org/html/2611.05051v1#S2.SS2) and [Craig's reconstructed connection](https://arxiv.org/html/2610.09093v1#A1).

In the constant example the limiting sign is strict. At finite $N$ near its sampled links, the continued invertibility, the continuity of the conditional smeared coefficient and the strict admissibility margin leave the sign strict on an open neighborhood. The compact massless density is positive there by Majorana factorization. The size of a neighborhood supporting this sign in the [two-gluino Haar identity](supercurrent_link_variation.md) is quantified below.

## 3. Continuity for connections in the critical space in four dimensions

On the fixed physical torus, use a smooth reference connection $A$ with a positive gluino gap and its bundle metrics to form the Sobolev space $H^1$ of spinors with one square-integrable covariant derivative. Its dual with the $L^2$ pairing is $H^{-1}$. In a common bundle identification the conditional **separated** pairing of §2 extends locally Lipschitz continuously to $L^4$ one-form perturbations of $A$ in a sufficiently small $L^4$ ball.

Indeed $\not D_A^{-1}$ maps $L^2$ boundedly into $H^1$ by the gap and ellipticity. For an adjoint one-form $\alpha\in L^4$, Clifford multiplication by its adjoint action maps $H^1$ into $L^2$ with norm at most $C\|\alpha\|_4$, by the four-dimensional embedding $H^1\subset L^4$. Thus the Neumann series for $\not D_{A+\alpha}$ relative to $\not D_A$ gives a uniformly bounded inverse $L^2\to H^1$ for $\|\alpha\|_4$ small enough. Differences of two such inverses in this operator norm are bounded by $C\|\alpha_1-\alpha_2\|_4$ by the resolvent identity. Skew adjointness gives the same assertions from $H^{-1}$ to $L^2$. Equivalently, take the negative adjoint of the invertible map $H^1\to L^2$ to obtain the inverse of the distributional Dirac map $L^2\to H^{-1}$. Multiplication by $\alpha$ on this latter domain is defined by $L^4 L^2\subset L^{4/3}\subset H^{-1}$.

The curvature difference $\mathrm d_A\alpha+\alpha\wedge\alpha$ belongs to $H^{-1}$. Differentiation takes $L^2$ into $H^{-1}$, $L^4\subset L^2$ at fixed volume, and the quadratic product is in $L^2$ by Hölder. On this ball the difference of the curvatures in $H^{-1}$ is bounded by $C\|\alpha_1-\alpha_2\|_4$. Multiplication by fixed smooth tests preserves this estimate. In particular the two curvature tests in the Bianchi formula belong to $H^{-1}$.

For the source $v$ supported in $\operatorname{supp}h$ choose a smooth scalar $\chi$ equal to one near $\operatorname{supp}\mathrm df$ and zero near $\operatorname{supp}h$. Write out the localized inverse as
$$
 \chi\not D_{A+\alpha}^{-1}v
 =\not D_{A+\alpha}^{-1}\gamma(\mathrm d\chi)\not D_{A+\alpha}^{-1}v .
$$
Acting on the left with the distributional Dirac map gives the product rule, since $\chi v=0$. On the right the first inverse acting on $v$ maps $H^{-1}$ into $L^2$, and the remaining inverse maps $L^2$ into $H^1$. Its pairing with the other $H^{-1}$ test is consequently bounded. Differencing the two inverse factors separately gives the same Lipschitz bound into $H^1$. Differencing the curvature tests proves the assertion. Smooth perturbations are dense in the $L^4$ ball, so the extension agrees uniquely with the original conditional functional. Combining it with $\|\nabla^0-\nabla_A\|_\infty\le C_Aa^2$ recovers the sampled error in §2 directly. The proof has no bound on the spatial derivatives of $\alpha$.

In this same fixed small $L^4$ ball, strong $L^2$ convergence of a sequence $\alpha_j$ already implies convergence of the separated pairing. Take the ball radius strictly inside the Neumann bound above. Weak compactness places the $L^2$ limit $\alpha$ in the corresponding closed $L^4$ ball. The curvature tests converge in $H^{-1}$ because the derivative difference costs $C\|\alpha_j-\alpha\|_2$ and the quadratic difference in $L^{4/3}$ is bounded by $(\|\alpha_j\|_4+\|\alpha\|_4)\|\alpha_j-\alpha\|_2$. For every fixed $w\in L^4$, one has $\|(\alpha_j-\alpha)w\|_2\to0$. Approximate $w$ in $L^4$ by a bounded function, use the uniform $L^4$ bound for the error and $L^2$ convergence on the bounded function. In the resolvent identity take $w=\not D_{A+\alpha}^{-1}v$ for fixed $v\in L^2$. It gives strong convergence of the inverses into $H^1$. Density of $L^2$ in $H^{-1}$ and the uniform dual estimate give strong convergence $H^{-1}\to L^2$ on each fixed source. Composing the two inverse maps with $\gamma(\mathrm d\chi)$ now proves convergence of the localized inverses into $H^1$ on the separated sources, including the varying curvature tests just controlled.

## 4. Probability of links on which the sign persists

Fix the connection and nonnegative disjoint temporal profiles of the opening formula. In unit-volume Haar coordinates choose the [rooted maximal tree](sector_normalization.md) and put the sampled connection into the same tree gauge as the integrated links. Consider the event that, up to a common color rotation at the root, every free link is within fundamental operator distance $c a$ of its corresponding sampled link. Here $c>0$ is sufficiently small and fixed in physical units, $a=\ell/N$, and there are $3N^4+1$ free links. For $N\in3\mathbb N$ and $g^2=K/\log N$ at fixed $K>0$,
$$
 \lim_{N\to\infty}
 \frac{\log\mathbb P_{g,0}(\text{this tree-gauge neighborhood})}{N^4\log N}=-9 .
$$
On the entire event the real normalized spin trace of the separated force is bounded above by a fixed strictly negative number for all sufficiently large $N$.

To see the sign, undo the **fixed** vertex rotations of the sampled tree representative, aligning the common root rotation first. The tree links now coincide with the smooth samples. All other links differ by at most $ca$ in these same frames. In the pointwise polar isometry between the two reconstructed bundles the connection coefficients differ in cell coordinates by at most $Cca$. Indeed each cell depends smoothly on a fixed number of links through bounded spatial derivatives of the contour projector and its polar frame. These local estimates apply to the isometry defined by the two global projectors, which equals the identity at the sampled link field. Thus in the comparison to $A$ from §2 the physical connection difference is bounded in $L^\infty$ by $C c+C_Aa^2$. In particular the physical gluino gap stays bounded below and §3 preserves the strict sign for sufficiently small $c$. This argument allows curvatures varying on the cell scale.

For the lower probability bound use just one root orientation. The product Haar volume of this free-link box is at least $(c' a)^{9V+3}$, $V=N^4$, by the three-dimensional $SU(2)$ Haar ball volume. Each plaquette is within $C_Aa^2+4ca$ of identity, so the whole box is admissible and $S_g\le C V a^2$. In the physical bundle of the constant connection the physical potential is uniformly bounded. In cell units its Dirac operator differs from the free operator by multiplication of norm at most $C a$, and its least singular value is at least $c'_\tau a$ by the physical gap. By the singular-value min–max principle, beyond the flat momenta of magnitude at most $2C a$ its singular values are bounded below by half the corresponding flat singular values. The excluded flat states number at most $C_{\tau,\ell}$ since $Na=\ell$. The [periodic momentum sum](gluino_mass_bound.md) therefore gives for cell heat time $t\ge1$
$$
 \operatorname{Tr} e^{-t\not D^\dagger\not D}
 \le C_{\tau,\ell}e^{-(c'_\tau a)^2 t}+C V t^{-2}.
$$
Together with the uniform short-time subtraction, integration against $\mathrm dt/(4t)$ bounds the massless gluino weight below by $\exp[-C V-C_{\tau,\ell}(1+|\log a|)]$ on this box. The normalization $Z_0(g)\le e^{CV}$ follows from the uniform upper weight, Haar probability, and $S_g\ge0$. The logarithm of the event probability is therefore at least
$$
 (9V+3)\log(c'a)-CV-C V a^2/g^2-C_{\tau,\ell}(1+|\log a|).
$$
After division by $V\log N$ this gives the lower limit $-9$. For the upper bound, the event is contained in $\max_p\sqrt{s_p}\le C'a$ also after common color rotation. The [all-plaquette upper estimate, §2](plaquette_distribution.md) bounds its probability by $e^{C_K V}[C(a/g)^3]^{3(V-1)}$. Its logarithm gives the same upper limit. This exact rate concerns the specified neighborhood. The signed expectation over all links still requires a cancellation estimate.
