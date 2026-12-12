# Massless terminal source at exceptionally small neutral poles

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, adjoint overlap. Li Botao, operator. OpenAI Codex, proof at input main __09adaa8444b7288438968e8df0dbdfe5625c39de__. All integrals use the original thermal overlap at zero bare gluino mass, fixed terminal resolution, $N=32b$, $V=N^4$, $\beta=3\log N/\pi^2$. Let $Z_0$ be the full vacuum integral, $p_0$ its fermionic density, $T_b$ the complete nonnegative physical terminal density, and $d\mu_\beta$ the gauge law.

At a neutral field let $\sigma$ be the smallest singular value of the half-overlap $D$. Require one reducing quartet at this value with one chiral quaternionic line in each chirality. For its orthogonal projection $P$, let $D_h^{-1}$ be the complementary inverse, extended by zero on $P$. Fix $A,C_E,\delta>0$. Use the event $E(s)$ where $\sigma\le s$, the total fundamental plaquette deficit is at most $C_E V/\beta$, and
$$
 \|Q_bD_h^{-1}Q_b^*\|\le AN,\qquad
 V^{-1}\|D_h^{-1}\|_{\rm HS}^2\le A^2,\qquad
 \#\{x:V |u(x)|\,|w(x)|\ge\delta\}\ge\delta V.                        \tag{1}
$$
Here $u,w$ are unit vectors in the opposite quaternionic lines. Their site norms are independent of their paired frames. Here $Q_b$ is the actual transported terminal row coisometry. The first hypothesis tests the hard inverse only between those physical rows. The second averages squared hard columns over the full lattice. The last asks that the two wavefunctions be simultaneously present on a positive fraction of sites. The hard operator may have norm as large as $A\sqrt V$.

There is a cutoff-independent constant $C$ such that, for $0<s\le1/(2V)$ and sufficiently large $N$,
$$
 \frac1{Z_0}\int_{E(s)}T_b\,d\mu_\beta
 \le C N^6\beta^6(Vs)^4,\qquad
 \frac1{Z_0}\int_{E(s)}p_0\,d\mu_\beta
 \le C\beta^6(Vs)^6.                                                   \tag{2}
$$
At $s=\varepsilon N^{-11/2}\beta^{-3/2}$ the first bound becomes $C\varepsilon^4$. Thus for every $\varepsilon_N\downarrow0$ the contribution of this class below that threshold tends to zero in the original vacuum units. An exact neutral zero in the class contributes zero integrated terminal mass by continuity from above at fixed sufficiently large $N$. The quartic power resolves simultaneous smallness of all four real chiral mass coordinates. It applies also where all first variations vanish.

### What the global means imply on selected masks

Average the following nonnegative sum over all fine sites $x$, with $d_N$ the periodic graph distance, $P_y$ the site projection:
$$
 \sum_{\substack{y\\\mathrm{fine\ sites}}}
 \frac{V(|u(y)|^2+|w(y)|^2)+\|D_h^{-1}P_y\|_{\rm HS}^2}
      {(1+d_N(x,y))^6}.
$$
Its spatial average is bounded by a fixed constant using (1), normalization of both vectors and summability of the weight on $\mathbb Z^4$. Choose a fixed upper threshold large enough to remove fewer than $\delta V/8$ centers by Markov's inequality. The retained rescaled amplitudes and hard column norms at offset $z$ are then at most $C(1+|z|)^3$ in any site frame. Remove also the centers within $\lfloor\beta^{1/16}\rfloor$ of a fundamental plaquette of chord above $\beta^{-1/8}$. This costs $o(V)$ by the energy estimate in [the two-link opening](rough_quartet_two_link_opening.md). At all retained centers of (1), fix rooted spin and gauge frames on the growing boxes.

Take any sequence of these centers. Pointwise subsequences of the rescaled chiral vectors have a common polynomial bound and solve the free overlap equation in the limit. Indeed the exponential Wilson tails times this polynomial are summable; the residual of either vector at a fixed offset is at most $C(1+|z|)^3\sigma$ after rescaling, since $P$ reduces the normal $D$. The point-supported Fourier argument in the linked proof gives polynomial solutions. By Fatou their squared norms remain summable with weight $(1+|z|)^{-6}$. A nonconstant polynomial of degree $k\ge1$ has a leading homogeneous part bounded away from zero on an open cone of unit directions, and hence contributes at least $c L^{2k-2}$ from each disjoint dyadic shell of radii $L,2L$ for all large $L$. Thus both solutions are constant, with product of norms at least $\delta$ at the root. For each fixed source offset the hard-column norm is uniformly bounded. Its weak $\ell^2$ limit solves the free point-source equation because $P$ has vanishing local entries. Uniqueness of the free $\ell^2$ Green column and exponential localization against the polynomial envelopes give the same mixed-derivative limits as for pointwise bounded inputs.

The [nine-direction Hessian proof](rough_quartet_hessian_pencil.md) now applies at these centers. To specify the order, its free spin-color test and large fixed separations can be chosen from the lower product $\delta$ and the uniform upper bounds at the retained root. This fixes the 72-link shape before enlarging $N$. For its endpoint weight $K$, the polynomial envelopes give $\|PK\|\le C/\sqrt V$ and $\|D_h^{-1}K\|_{\rm HS}\le C$ by the exponential decay in $K$. These are precisely the marked estimates in [the real Schur bound](higher_order_real_fiber_opening.md); no global supremum over columns is needed. They give a uniformly bounded holomorphic continuation of $V S(1-S)^{-1}$ in a fixed raw polydisc, where $S$ is the fixed-$P$ Schur complement. The ninth singular value of the Hessian of every real unit component of its quaternionic off-diagonal entry is bounded below at zero. These statements hold uniformly by the fixed-box subsequence argument, with the full shape in the box eventually.

Finally, the sum over translates of the energy in the cells meeting the fixed shape is at most a fixed multiple of the total deficit. Choose a fixed $C_1$ so that at most $\delta V/8$ centers have affected energy exceeding $C_1/\beta$. Also discard translates where the total descendant count $n_M$ of changed terminal-tree edges exceeds $N^2$, counting each affected path once per marked edge it uses. Averaging over translates costs at most $C b$ descendants per fixed marked edge: each of the $V$ paths has length at most $4b$. Markov's inequality removes a fraction at most $C/N$. Throughout the real chart the new coisometry $Q'$ differs from $Q_b$ by at most $C b^{-2}\sqrt{n_M}\le C/N$ in Hilbert–Schmidt norm by the [tree row estimate](translated_charged_reference_masks.md). The preceding tests hold on at least $\theta V$ masks at each field in $E(s)$, for some fixed $\theta>0$. On each real raw cube of radius a fixed multiple of $h=\beta^{-1/2}$ about such a field, the original gauge weight $w(U)$ lies between $c w(U_0)$ and $C w(U_0)$. Indeed every affected reference plaquette has chord at most $C/\sqrt{\beta}$, changes by at most $C h$, and its Wilson exponent changes by at most $C\beta(h/\sqrt{\beta}+h^2)$. There are only a fixed number of affected plaquettes. Their collar factors have a uniform positive lower bound near identity; all unchanged factors cancel. Constants may depend on the size and diameter of the fixed shape.

### Conditional comparison on a neighborhood of each witness

Choose a qualifying center at a reference field $U_0\in E(s)$. Write $p_h$ for the product of the square roots of the hard singular values there. In the real neighborhood just described the hard compression remains invertible. Its determinant magnitude to power one half is between $c p_h$ and $C p_h$, and its inverse has norm at most $C\sqrt V$. To see the norm bound, precondition its perturbation by $D_h^{-1}$ as in the [hard Schur factorization](higher_order_real_fiber_opening.md). The preconditioned operator has trace norm at most $Ch$ and the inverse is a bounded Neumann factor times $D_h^{-1}$, whose norm is at most its Hilbert–Schmidt norm $A\sqrt V$. Both off-diagonal graph factors in the block Gaussian elimination have norm at most $Ch/\sqrt V$ before the identity is added: use $\|D_h^{-1}K\|_{\rm HS}$ for the column, $\|K D_h^{-1}\|_{\rm HS}$ for the row (equal by normality), and $\|PK\|\le C/\sqrt V$. The two triangular changes of basis and their inverses consequently have bounded norms.

Let $y$ be the quaternionic off-diagonal entry of $S(1-S)^{-1}$ and let $F=Vy$ in this fixed frame. The four singular values of $S$ all equal $|y|/\sqrt{1+|y|^2}$ by its real overlap-circle identity. If the smallest singular value of the full moving $D$ is $\le s$, the smallest singular value of its block diagonalization is $\le C s$. The hard block has lower bound $c/\sqrt V$, larger than $Cs$ at all sufficiently large cutoffs. Hence $|F|\le C V s$ on this sublevel. This tests the true pole even though the Schur projection was frozen at the reference.

For all fields in this neighborhood, $T_b\le C p_h N^{-2}$. To retain every moving terminal row, write $D'$ for the varied operator, $Q'$ for its physical coisometry, $B$ for its hard block, and $G=D_h^{-1}$. Extend $B^{-1}$ by zero on $P$. On the hard space the endpoint factorization $D'-D=K H K$ gives
$$
 B^{-1}-G=-G K(1+H K G K)^{-1}H K G .
$$
Indeed this is the rectangular inverse identity with the hard projections absorbed by $G$; $\|H\|\le Ch$. Both outer localized inverse factors have bounded Hilbert–Schmidt norms, so $\|B^{-1}-G\|\le Ch$. Also
$$
 \|Q'GQ'^*\|
 \le \|Q_bGQ_b^*\|+2\|G\|\|Q'-Q_b\|
 \le AN+C\sqrt V/N\le C N .
$$
Thus the actual outgoing hard row compression stays bounded by $CN$, even if other hard inverse directions exceed $N$. For $t_b=(bc_b)^{-1}\le96/N$, append the terminal rows as the two off-diagonal entries $\sqrt{t_b}Q'^*,-\sqrt{t_b}Q'$ of a block matrix with diagonal entries $D',1_r$, where $r$ is the fixed terminal rank. Its determinant equals $\det(D'+t_b Q'^*Q')$. Eliminating $B$ gives its determinant times the determinant of the following matrix on $P$ and those $r$ rows:
$$
 \begin{pmatrix}
 S & \sqrt{t_b}(P Q'^*-P D' B^{-1}Q'^*)\\
 -\sqrt{t_b}(Q'P-Q' B^{-1}D'P) & 1_r+t_b Q' B^{-1}Q'^*
 \end{pmatrix}.
$$
Scale the first four rows and columns by $\sqrt N$. The upper diagonal then has norm at most $CN/V$. The off-diagonal entries are bounded by $C\sqrt{Nt_b}$ by the two graph bounds. The remaining block is bounded by the outgoing hard row estimate. The scaled matrix has fixed dimension and bounded determinant, and the scale factor in that determinant was $N^4$. Taking the square root and multiplying by the original terminal prefactor $c_b^{r/2}\le1$ gives the claimed bound, including at exact zeros. On the same sublevel $p_0\le C p_h s^2$ by the Schur determinant identity.

Put $d=216$, the number of raw real link coordinates of this fixed shape. On a chart of radius $C h$ the [real Hessian density estimate](schur_hessian_source_density.md) bounds the Haar volume of $|F|\le C V s$ by $C h^{d-8}(V s)^4$, uniformly in $F(0)$ and the first derivative. A fixed smaller chart has original vacuum mass at least $c w(U_0)p_h V^{-2}h^{d+4}$. Indeed the scalar Hessian lower bound yields a raw coordinate second derivative with a fixed lower bound on $V S$ up to a fixed dimensional factor, using $V(Y-S)=O(1/V)$ with its Cauchy derivatives, $Y=S(1-S)^{-1}$. Apply the [real Taylor coefficient bound](higher_order_real_fiber_opening.md), with the uniform two-sided gauge comparison above. Equivalently one can integrate the complement of a ball of radius $c h^2$ in the image of $F$ using the density estimate. Thus the source sublevel mass in the outer chart is at most $C N^{-2} V^2 h^{-12}(V s)^4$ times the vacuum mass of the inner chart. The corresponding vacuum sublevel factor is $C h^{-12}(Vs)^6$.

### Whole measure and overlap of the chart centers

Fix the translate and every exterior link. In the compact product of its 72 link groups choose a maximal collection of qualifying witnesses over this exterior separated by distance $h$ in the product bi-invariant metric. Compactness makes the collection finite; all other qualifying witnesses lie in the union of the radius-$h$ balls. Those balls lie in the outer charts with fixed rescaling of the cube radius. Choose the inner charts of the previous paragraph inside the radius-$h/3$ balls. These are disjoint, and their vacuum mass sums to at most the full vacuum integral on the same exterior. This uses *no* lower bound on the Haar size of the set of witnesses. It gives the two conditional inequalities with constants independent of the exterior. Qualifying sets are measurable in the completed product measure (finite-dimensional parameter projections); no common measurable choice of the covering centers is needed to integrate the resulting inequality between fiber integrals.

At least $\theta V$ of the $V$ translates qualify on each input field of $E(s)$. Sum their conditional inequalities and divide by $\theta V$, using the unrestricted vacuum on each right-hand side. Substitution of $V=N^4$ and $h^{-12}=\beta^6$ gives (2). The same upper estimate for $T_b$ bounds absolute terminal words with their fixed row constants and bounded gauge spectators by [the scalar source criterion](terminal_normalization_equivalence.md). The interval above the threshold in (2), the configurations failing (1), and the other nullity and index sectors still enter the full C14 integral.

Signed by OpenAI Codex.
