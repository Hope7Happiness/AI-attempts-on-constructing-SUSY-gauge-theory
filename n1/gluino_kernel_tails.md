# A transverse four-gluino zero in the compact gauge measure

Fix the physical torus of side $\ell$ and the periodic massless adjoint gluino. Take real nonnegative smooth time profiles $f,h$ of positive integral with supports close enough to $\ell/2,0$, respectively, that $\cos(2\pi(t-s)/\ell)<-1/2$ on their product. Write $\mathcal I$ for the real spin trace divided by four of the bare supercurrent force pairing with its Clifford-contracted spectator at one invertible link field. Use the original admissible Haar measure weighted by $e^{-S_g/g^2}\mathcal W(\not D)$ and normalized to probability, with zero theta angles. Here $\not D$ is the physical Dirac operator of Craig's unshifted connection, and the positive Majorana weight uses the project's subtraction and spacing units. [Pairing and color factors](temporal_supercurrent.md) · [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3)

At every sufficiently fine spacing and every $g>0$ there is a gauge-invariant open set $\mathcal U$ and a number $c_{\mathcal U}>0$ such that for all sufficiently large real $T$,
$$
\left|\mathbb P_{g,0}(\mathcal U\cap\{\pm\mathcal I>T\})
       -c_{\mathcal U}T^{-6}\right|\le C_{\mathcal U}T^{-7}
$$
for both signs, with the **same** $c_{\mathcal U}$. In particular $\langle|\mathcal I|^6\rangle_{g,0}=\infty$ at every such fixed cutoff. The conditional pairing has finite second moment under the full measure by the previously established bound on the least Dirac singular value. On $\mathcal U$, deleting both tails $|\mathcal I|>T$ changes the signed expectation by at most $C'_{\mathcal U}T^{-6}$. The constants here may depend on the cutoff. [Full-measure second moment, §3](separated_gluino_spectrum.md)

## 1. Four effective Dirac coordinates

Use a real adjoint frame on the trivial bundle with Pauli generators $T_j=-\mathrm i\sigma_j/2$. Let $P$ be the orthogonal projection onto the four constant spinors of color $T_3$ and $Q=1-P$. One identifies this subspace isometrically with external spin space by the constant section $\ell^{-2}T_3\eta$ for each unit spinor $\eta$. For any connection in this frame $P\not DP=0$ because $[A_\mu,T_3]$ is orthogonal to $T_3$. Wherever $Q\not DQ$ is invertible on the complementary space, let $G_Q$ denote its inverse there, extended by zero on $P$. The Schur complement and its kernel lift are
$$
S=P\not DP-P\not D G_Q\not DP,\qquad
E=P-G_Q\not DP .
$$
They act from the constant subspace. Direct block multiplication gives $\not D E=P S$, $E^\dagger\not D E=S$, and, for invertible $S$,
$$
\not D^{-1}=G_Q+E S^{-1}E^\dagger .
$$
The off-diagonal maps are bounded finite-rank maps since the constant spinors are smooth. These formulas hold on the first Sobolev domain. The same compression maps $\ker S$ isomorphically to $\ker\not D$.

The charge conjugation matrix $C$ and the chirality matrix $\gamma_5$ give the antiunitary $\mathcal Jv=(C\gamma_5)^{-1}\bar v$. It has square $-1$ in the project's conventions and commutes with the Euclidean Clifford vectors, the real adjoint connection and $P,Q$. Chirality anticommutes with $\not D$ and commutes with $P,Q$. Hence $S$ is anti-Hermitian, odd in chirality, and commutes with this antiunitary. In a complex Clifford basis a matrix commuting with the antiunitary has real coefficients. The odd basis matrices are the four vectors, which are Hermitian, and the four distinct threefold products, which are anti-Hermitian. Thus $S$ is a real linear combination of the matrices
$$
\gamma^1\gamma^2\gamma^4,\quad
\gamma^2\gamma^3\gamma^4,\quad
\gamma^3\gamma^1\gamma^4,\quad
\gamma^1\gamma^2\gamma^3 .
$$
Write $\mathbf s$ for the four real coefficients in that order. The four matrices mutually anticommute and each squares to $-1$, so $S^2=-|\mathbf s|^2\mathbf1$. [Real spin structure](gauge_measure.md) · [Schur and Clifford replay](gluino_kernel_tails.py)

## 2. A surjective unfolding by periodic gauge potentials

Start with the flat Cartan potential $A_4=\alpha T_3$, $A_j=0$ for $j=1,2,3$, with $k=2\pi/\ell$ and $\alpha=k/2$. Its kernel is exactly $P$. Neutral nonconstant momenta have gap $k$, and charged temporal momenta are shifted by $\pm\alpha$, with gap $\alpha$. A real potential variation in the first two Pauli colors can be specified by its complex combination
$$
V^1+\mathrm i V^2=(u+\mathrm i y v)e^{\mathrm i l\cdot x}
$$
where $u,v$ are real coordinate one-forms, $l$ is a reciprocal momentum and $y$ a real parameter. Add $zV$ to the connection with $z$ real. The coefficient of $z^2$ in the neutral Schur matrix is
$$
\frac{y}{|p|^2}\,[\gamma(u)\gamma(p)\gamma(v)
                 -\gamma(v)\gamma(p)\gamma(u)],\qquad p=l+\alpha\,\mathrm dx^4 .
$$
Here $\gamma(u)=\gamma^\mu u_\mu$ in the Euclidean coordinate frame. Indeed $\operatorname{ad}V$ sends $T_3$ to $V^2T_1-V^1T_2$. In the two unitary charged color coordinates $(w^1\pm\mathrm iw^2)/\sqrt2$ the resulting spin maps are $-\mathrm i\gamma(u+\mathrm i yv)e^{\mathrm il\cdot x}/\sqrt2$ and its opposite-charge counterpart $+\mathrm i\gamma(u-\mathrm i yv)e^{-\mathrm il\cdot x}/\sqrt2$. Their complementary inverses are $-\mathrm i\gamma(p)/|p|^2$ and $+\mathrm i\gamma(p)/|p|^2$. Sandwich them between these columns and their Hermitian adjoints. Their constant and $y^2$ terms cancel and their linear terms give the display. Distinct $l$ have vanishing cross terms by orthogonality in each charge separately.

Use the sum of four such variations, with four independent parameters $y_1,\ldots,y_4$. In the table a coordinate label denotes the corresponding one-form $\mathrm dx^\mu$.

| Momentum $l$ | $u$ | $v$ |
|---|---|---|
| $0$ | $1$ | $2$ |
| $k\,\mathrm dx^4$ | $2$ | $3$ |
| $2k\,\mathrm dx^4$ | $3$ | $1$ |
| $k\,\mathrm dx^1$ | $2$ | $3$ |

In the real basis of §1 the derivative matrix of $[z^2]S$ in these coordinates has diagonal entries
$$
-\frac2\alpha,\qquad -\frac2{k+\alpha},\qquad
-\frac2{2k+\alpha},\qquad -\frac{2k}{k^2+\alpha^2}.
$$
Its only off-diagonal entry is $-2\alpha/(k^2+\alpha^2)$ in row two, column four. It is invertible. The value at $\mathbf y=0$ is zero although the perturbation itself is nonzero.

Now give the abelian background a small time-dependent electric curvature by taking
$$
A_1=\delta\cos(kx^4)T_3,\qquad A_2=\delta\sin(kx^4)T_3,
\qquad A_3=0,\qquad A_4=\alpha T_3
$$
with $\delta>0$ sufficiently small. The neutral kernel stays constant and the complementary gap stays positive by bounded perturbation. Since $Q\not D P$ vanishes at $z=0$, the smooth function $S/z^2$ extends to $z=0$ by the exact quadratic Schur product. Its value and its first $\mathbf y$ derivatives depend continuously on $\delta$. The implicit function theorem at $(\delta,z,\mathbf y)=(0,0,0)$ gives a zero of $S/z^2$ at small $\mathbf y$ for each sufficiently small $\delta,z$. The four $\mathbf y$ derivatives of $S$ at any such root with $z\ne0$ span all four real directions. The resulting continuum kernels have exactly four modes.

## 3. An exact regular zero at finite gauge spacing

Fix one small $\delta>0$ and one small $z\ne0$ in §2. Write $\mathbf y_*$ for its continuum root. Choose $z$ small enough that the source trace in §4 is nonzero there. The continuum complementary inverse remains bounded on a closed ball about $\mathbf y_*$. Sample this family by physical link transports at $a=\ell/N$ and pull Craig's reconstructed connection to the original real adjoint bundle with the sampling isometry. On this ball the physical potential and its first derivatives in $\mathbf y$ differ from the smooth family's by at most $C a^2$ in supremum norm. For each parameter this is the first-variation sampling estimate for the affine connection family in that parameter. Its constants are uniform on the compact ball. At $z=0$ the preservation of the neutral line is also exact. Every Cartan transport fixes $T_3$, so Craig's neutral projector is the projector onto the real unit column of vertex weights. Its induced connection vanishes, including across periods. [Craig, Appendix A.1–A.2](https://arxiv.org/html/2610.09093v1#A1) · [Sampling and its first derivative, §1](smooth_gauge_force.md)

The resolvent identity on $Q$ gives an error at most $C a^2$ for $G_Q$ and each first parameter derivative, using $\partial G_Q=-G_Q(\partial\not D)G_Q$. The two off-diagonal blocks have finite rank and obey the same error bounds because $P$ projects onto smooth constants. Therefore the four sampled coefficients $\mathbf s_N$ and their Jacobian differ from their continuum counterparts by at most $C a^2$ on the ball. If $M$ is the invertible continuum Jacobian at $\mathbf y_*$, restrict the ball until the derivative of $\mathbf y-M^{-1}\mathbf s_N(\mathbf y)$ has norm at most $1/2$ for all sufficiently large $N$. Its displacement at $\mathbf y_*$ is at most $Ca^2$. The contraction theorem supplies an exact root $\mathbf y_N$ with $|\mathbf y_N-\mathbf y_*|\le 2Ca^2$. The least singular value of the four-direction Jacobian there is bounded below independently of $N$. The physical complementary gap and the matched-action upper bound are uniform too. Roots at different spacings thus converge to the same smooth physical connection.

Transversality is intrinsic to the space of links. At a root the identity $E^\dagger\not D E=S$ gives $\dot S=E^\dagger\dot{\not D}E$ because $\not D E=0$. A parameter-dependent bundle frame adds a commutator with $\not D$, which vanishes in this compression. A change of kernel basis is an invertible congruence respecting chirality and the real structure. One may thus switch from the sampling isometry to a single smooth polar identification for all nearby links. Surjectivity on the four sampled directions implies surjectivity on the link space itself.

In rooted link coordinates a reducible configuration has all rooted holonomies in one Cartan circle. Its neutral gluino constants then give four kernel vectors. If these exhaust the kernel, every compressed first link variation vanishes, since the matrix element of any adjoint one-form between $T_3$ and $T_3$ is zero. A gauge-frame commutator again drops out. Thus the transverse roots just constructed have irreducible link holonomies. In a chart choose two noncommuting rooted holonomies. Their Pauli vectors are nonparallel and fix a smooth local frame for common color rotations by orthonormalization. Product Haar measure on the rooted links gives a smooth positive density on the resulting slice after integration of the residual rotation. Gauge directions have zero compression at the root, so the submersion theorem on this slice gives coordinates $(\mathbf s,\xi)$. The remaining real coordinates are denoted by $\xi$. Restrict to $|\mathbf s|<r_0$ and an open box of $\xi$ with compact closure inside the chart. Its pullback to all links is the gauge-invariant event used below. [Rooted Haar variables](sector_normalization.md)

## 4. The physical source couples to this kernel

Let $W\eta=\gamma(F)\eta$ for the physical unshifted adjoint curvature and a constant external spinor $\eta$. At disjoint supports the conditional pairing is the negative real normalized spin trace of $(\gamma(\mathrm df)W)^\dagger\not D^{-1}(hW)$. This uses the Bianchi product rule and retains the project's two fundamental trace factors. Inserting the Schur inverse from §1 gives real smooth functions $A(\mathbf s,\xi)$ and a real four-component covector $L(\mathbf s,\xi)$ with
$$
\mathcal I=A(\mathbf s,\xi)
       +\frac{L(\mathbf s,\xi)\cdot\mathbf s}{|\mathbf s|^2}.
$$
Here $A$ in this formula is the scalar contribution of $G_Q$, while $L$ is the traced coefficient of the linear Schur numerator between the two lifted tests. Dot denotes the Euclidean pairing in the four coordinates of §1. [Unshifted Bianchi identity](separated_gluino_spectrum.md#4-moving-the-curvature-derivative-onto-the-physical-test)

At the smooth abelian background with $\delta>0$ fixed, $E=P$. For the inverse numerator $\gamma^1\gamma^2\gamma^4$ the normalized spin trace of $(f\not DW)^\dagger P(\gamma^1\gamma^2\gamma^4)P(hW)$ equals
$$
-\ell^2\delta^2 k^3\int_0^\ell\!\int_0^\ell
       f(t)h(s)\cos(k(t-s))\,\mathrm dt\,\mathrm ds>0 .
$$
Indeed write $e_1(t)=\delta\cos(kt)$ and $e_2(t)=\delta\sin(kt)$. The force rows are $\gamma^j e_j''$ and the spectator columns $\gamma^4\gamma^j e'_j$ for $j=1,2$, combined in the single neutral color. The spin traces for $(j,k)=(1,2),(2,1)$ in these two factors are $1,-1$ and the diagonal traces vanish. The zero-mode projection supplies $\ell^2=\ell^3\ell^3/\ell^4$. Equivalently move the derivative onto $f$ using $P\not D=0$. This last form only requires convergence of undifferentiated curvatures. At the abelian samples they differ by at most $C a$ from the smooth curvature. First fix $z\ne0$ sufficiently small at the continuum root. Its coefficient differs continuously from the displayed abelian value as $z\to0$. At the sampled roots of §3 the physical potential converges in supremum norm, the curvature error is at most $Ca$, and the complementary resolvent identity implies convergence of $E$. Thus the same component of $L$ is bounded away from zero independently of $N$ at the sampled roots in this frame. On a sufficiently small quotient chart at each root, $|L(0,\xi)|$ is bounded below there as well. The same argument applies to the discrete simultaneous time-origin average of the profiles, since the positive display is independent of a common time translation and the sampling bounds are uniform in those translations.

## 5. Pfaffian, Haar density and signed integration

In physical units add $\kappa P$ to $\not D$ with any fixed $\kappa>0$ to compute a local determinant ratio. Its Schur matrix is $S+\kappa P$ on the constant subspace, so the shifted fine operator has a bounded inverse throughout a smaller chart. The finite-rank change has smooth kernel and leaves all local ultraviolet heat subtractions the same. At an invertible field interpolate by $\not D+t\kappa P$ for $0\le t\le1$. Its skew Schur part gives invertibility along the path. The differentiated heat identity for a smoothing perturbation is $\tfrac12\operatorname{Re}\operatorname{Tr}[(\not D+t\kappa P)^{-1}\kappa P]$. The compressed inverse is $(S+t\kappa P)^{-1}$. Integrating the finite-dimensional logarithmic derivative gives exactly
$$
\frac{\mathcal W(\not D)}{\mathcal W(\not D+\kappa P)}
=\left|\frac{\det_{\mathbb C}S}{\det_{\mathbb C}(S+\kappa P)}\right|^{1/2}
=\frac{|\mathbf s|^2}{\kappa^2+|\mathbf s|^2}.
$$
The same subtraction point is used in numerator and denominator. In cell units both operators and their lift are multiplied by $a$, so this ratio is unchanged. The shifted weight is smooth and strictly positive on the chart by its gap and the differentiated subtracted heat prescription. Thus the **original normalized gauge probability** is $w(\mathbf s,\xi)|\mathbf s|^2\,\mathrm d^4\mathbf s\,\mathrm d\xi$ there, with smooth positive $w$ incorporating the gauge action, the shifted weight, the denominator $\kappa^2+|\mathbf s|^2$, the Haar Jacobian and the original partition function. [Witten’s real-adjoint weight and finite-rank variation, §3](fermion_refinement.md)

Set $\mathbf s=r\omega$ with $|\omega|=1$. The radial density is $r^5 w(r\omega,\xi)\,\mathrm dr\,\mathrm d\omega\,\mathrm d\xi$, where $\mathrm d\omega$ is surface area on the unit three-sphere. The difference between $\mathcal I$ and $L(0,\xi)\cdot\omega/r$ is uniformly bounded on the chart. Consequently for a sufficiently large fixed $C$, the radial event $\pm\mathcal I>T$ lies between radii $(\pm L(0,\xi)\cdot\omega)_+/(T+C)$ and $(\pm L(0,\xi)\cdot\omega)_+/(T-C)$, in the sense of inclusion of the intervals starting at zero. Here $x_+=\max(x,0)$. Replacing $w(r\omega,\xi)$ by $w(0,\xi)$ costs at most $C_{\mathcal U}T^{-7}$. The positive-hemisphere sixth moment is $5\pi^2/64$ for a unit covector, by the sphere area $2\pi^2$ and the uniform coordinate moment $(1\cdot3\cdot5)/(4\cdot6\cdot8)$. Thus the common coefficient is
$$
c_{\mathcal U}=\frac{5\pi^2}{384}
       \int w(0,\xi)|L(0,\xi)|^6\,\mathrm d\xi>0 .
$$
Integration of the tail probabilities gives local absolute moments finite for $0<p<6$ and infinite for $p\ge6$. The one-sided first tail moments each have magnitude $(6/5)c_{\mathcal U}T^{-5}$ with error at most $C_{\mathcal U}T^{-6}$, so the leading terms cancel in the signed sum.

At $g^2=K/\log N$ the same leading coefficients hold on this chart for the [retained low site pairing](supercurrent_contact_subtraction.md#4-a-finite-site-formula-even-at-coincident-supports). At fixed $N$ the physical pairing differs from this low term by a smooth bounded function of the links there, since the complementary site multiplier vanishes near zero and the fine operator is gapped. The bounded-action centers admit charts small enough that the rank rule keeps the low term throughout. A bounded shift of $\mathcal I$ changes its one-sided tail only within the $C_{\mathcal U}T^{-7}$ error. The constants and the coverage of regular and singular kernel neighborhoods as $N$ increases enter the full continuum problem.

## 6. A two-sided lower tail uniform in the threshold and spacing

Fix the period and profiles above, $N\in3\mathbb N$, $V=N^4$, and $g^2=K/\log N$ with $K>0$. There are $C_0,C_K,c,T_0>0$ such that for every sufficiently large $N$, every $T\ge T_0$ and either sign,

$$
\mathbb P_{g,0}\!\left(\max_p\|1-U(p)\|\le C_0a,\ \pm\mathcal I>T\right)
\ge e^{-C_K V}(ca)^{9V+3} T^{-6} .
$$

Here $U(p)$ is the fundamental plaquette holonomy and the maximum ranges over all elementary plaquettes. The result also holds for the discrete time-origin average. In particular if $T_N\ge T_0$ and $\log T_N/(V\log N)\to0$, the logarithm of either displayed event probability divided by $V\log N$ tends to $-9$. The prefactor in the lower bound is allowed to decay with the spacing.

**Four integration variables in a varying tree gauge.** Keep the fixed four-parameter family and the ball about $\mathbf y_*$ in §3. Fix one spanning tree of the periodic lattice. For each $\mathbf y$ keep its sampled tree links fixed. On each of the $3V+1$ remaining edges multiply the sampled link on the left by an independent $SU(2)$ matrix within operator distance $\rho$ of one, all in the common smooth frame. For each fixed $\mathbf y$ the integral over these Haar balls of any nonnegative gauge-invariant integrand is bounded above by its original Haar integral. Indeed for arbitrary prescribed tree links a vertex gauge transformation sets them to identity. The induced left and right translations on the remaining Haar variables have Jacobian one. It follows by averaging over the parameter ball and Fubini that one may first fix *all* multiplying matrices in their balls and then integrate in $\mathbf y$. This gives a lower bound even if many different parameters describe the same gauge orbit. [Rooted Haar identity, §1](sector_normalization.md)

Take $\rho=ca$ with fixed $c>0$ sufficiently small. In the same physical bundle the difference of this connection from the smooth family, with one derivative in $\mathbf y$, is bounded in supremum norm by $C(c+a^2)$. For the link change use the sampled frame map $W$ in the [sampling isometry](smooth_gauge_force.md), project it with the perturbed projector and normalize its Gram matrix. The local inputs consist of finitely many link factors and short transports on bounded cell boxes. They and their first cell derivatives lie in fixed neighborhoods with bounded first and second matrix derivatives of the reconstruction. The link errors are at most $\rho$, and their $\mathbf y$ derivatives are bounded by $C\rho a$ since each sampled link derivative is at most $Ca$. Differentiating the local projector and Gram formula once in a cell coordinate and once in $\mathbf y$ therefore changes the cell potential and its $\mathbf y$ derivative by at most $C\rho$. Rescaling the potential costs $1/a$. All estimates use the original smooth frame before imposing any tree gauge. Plaquette distances throughout these trial fields are at most $C_Aa^2+4\rho$.

The $C^1$ bound for the Schur coefficients follows as in §3. Shrink the fixed parameter ball and choose $c$ before increasing $N$. The map $\mathbf y\mapsto\mathbf s$ is then one-to-one on the ball, its image contains a fixed ball $|\mathbf s|<r_1$, and its Jacobian and inverse Jacobian are uniformly bounded. In fact, for every target in this smaller ball, $\mathbf y-M^{-1}(\mathbf s(\mathbf y)-\mathrm{target})$ contracts the parameter ball into itself. The constants are uniform in the multiplying matrices.

**The source at rough trial connections.** On the chosen physical torus use the Sobolev space $H^1$ of spinors with one square-integrable derivative and its dual $H^{-1}$. Relative to the smooth root the trial potential difference $\alpha$ is small in $L^\infty$. Its curvature difference $\mathrm d_A\alpha+\alpha\wedge\alpha$ is small in $H^{-1}$ by integration by parts. Thus the two separated curvature tests in §4 are bounded in $H^{-1}$ and approach the root tests uniformly as the parameter radius, $c$ and $a$ decrease. The inverse on $Q$ is uniformly bounded from $L^2$ into $H^1$ by ellipticity at the smooth root and the resolvent identity for the bounded perturbation. The kernel lift $E$ and its difference from the smooth root lift are controlled in $H^1$ by the same identity. Consequently $L$ is uniformly close to the nonzero root covector in §4. For the translated profiles take the mean of these covectors. The same estimate holds uniformly in the common time origin.

For the regular scalar term $A(\mathbf s,\xi)$ in §4, set $R=(\not D+\kappa P)^{-1}$ as in §5. It and its adjoint map $L^2$ to $H^1$ uniformly by the same bounded perturbation of the smooth root. By duality $R$ also maps $H^{-1}$ to $L^2$. Let $v$ be the test supported in $\operatorname{supp}h$, and take a smooth cutoff $\chi$ equal to one near $\operatorname{supp}\mathrm df$ and zero near $\operatorname{supp}h$. Then

$$
\chi Rv=R\,[\gamma(\mathrm d\chi)+\kappa[P,\chi]]\,Rv .
$$

The bracket on the right is a bounded $L^2$ operator. This yields a uniform $H^1$ bound for the localized inverse on $H^{-1}$, also for translated profiles. The block formula gives $G_Q=R-E(S+\kappa P)^{-1}E^\dagger$. The subtracted finite-rank term has the same mapping bound using the $H^1$ bound on $E$. This proves a uniform bound on the regular pairing. The argument allows derivatives of the trial potential to grow with $N$. [Separated inverse proof, §3](temporal_supercurrent.md)

**The radial integral.** The shifted weight in the original cell subtraction satisfies $\mathcal W(\not D+\kappa P)\ge e^{-CV}$ on these trial fields, with the physical operator and shift both rescaled by $a$ when taking the heat integral. For short cell times $t\le1$ the unshifted subtracted trace costs $CVt$. The squared-operator difference for the shift has finite rank and trace norm at most $Ca^2$, since $\not DP$ is bounded in physical units on the constant subspace throughout the trial fields. Duhamel's formula costs at most $Ca^2t$. At $t\ge1$ the shifted physical operator has a uniform singular gap and differs from the free Dirac operator by uniformly bounded multiplication and a bounded finite-rank map. Min–max below a fixed physical momentum then costs a fixed number of modes. Above twice the perturbation norm each singular value is bounded below by half the corresponding free value. The cell heat trace is bounded by $C e^{-c'a^2 t}+CVt^{-2}$ using the free torus count. Its integral against $\mathrm dt/t$ costs at most $C(V+|\log a|)$. This proves the lower bound. By §5 the original weight is therefore at least $e^{-C'V}|\mathbf s|^2$ throughout the smaller ball. The gauge exponent costs at most $CVa^2/g^2\le C_K V$ by plaquette coercivity, and $Z_0(g)\le e^{CV}$. [Subtracted determinant](fermion_refinement.md) · [Gauge action in terms of plaquettes](plaquette_coercivity.md)

For each sign choose a fixed solid cone of directions $\omega$ on which the signed root covector evaluates above three quarters of its norm. By the uniform source estimate the signed $L\cdot\omega$ is then at least half that norm. The regular term is bounded. For some fixed $d>0$ and $T_0$ the shell $d/T<|\mathbf s|<2d/T$ in this cone lies in $\{\pm\mathcal I>T\}$ for every $T\ge T_0$. Its $|\mathbf s|^2\,\mathrm d^4\mathbf s$ integral is a positive constant times $T^{-6}$. Each fixed choice of the multiplying matrices gives at least this factor times $e^{-C_KV}$ in the normalized parameter integral. The product Haar volume of the balls is at least $(ca)^{9V+3}$ after decreasing $c$. This proves the joint lower bound. For the limiting equality, the original independent-plaquette comparison bounds the probability of the same event by $e^{C_KV}[C(a/g)^3]^{3(V-1)}$. Dividing both logarithms by $V\log N$ gives the claim. [All-plaquette upper estimate, §2](plaquette_distribution.md)
