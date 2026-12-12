# Pure-gauge fluctuations of the total fine overlap charge

Issue #305, C14/C18, adjoint overlap. Input main __b688abac583db6bcc17f6a2c623365d007a5a6bf__. Li Botao, operator. OpenAI Codex, derivation. On the thermal lattice with side $N=32\cdot3^j$, volume $V=N^4$ and the running $\beta=3\log N/\pi^2$, let $\mathbb P_1$ denote the unrestricted original pure gauge probability, equivalently the Majorana law at mass one. For the true adjoint overlap charge $h=\nu/4$,
$$
 \lim_{j\to\infty}\frac{\beta^2}{V}\,\mathbb E_1 h^2=0,\qquad
 \lim_{j\to\infty}\frac{\sqrt V}{\beta}\,\mathbb P_1(h=0)=+\infty .
 \tag{1}
$$
The mean charge is zero by reflection. The proof gives a finite-cutoff chessboard bound for a block Wilson energy and a separate reflection bound for the signed charge.

### A cell charge odd under every single coordinate reflection

For a unit four-cube $K$ write $E_K$ for one quarter of the sum of the fundamental Wilson deficits on its 24 faces. Its sum over all cubes is the total energy $E$. Use the sign in [the cubical interpolation](cubical_index_action.md) for which the local $q_K$ sums to $h$; its fixed spin-grading sign has no effect on (1). That construction is translation covariant, depends only on the edges of $K$, and gives $|q_K|\le 5E_K/(9\pi^2)$.

Let $\epsilon$ run over the sixteen independent reversals of the coordinate axes about the origin of the torus. Denote its orientation sign by $\det\epsilon$. Set
$$
 \bar q_K(U)=\frac1{16}\sum_{\substack{\epsilon\\\mathrm{coordinate\ reversals}}}
         (\det\epsilon)\, q_{\epsilon K}(\epsilon U).
$$
A single-axis reflection reverses the fine index. Indeed the reflected negative-mass Wilson stencil is $\gamma_i r D_W^\dagger r^{-1}\gamma_i$, where $i$ is the reflected axis and $r$ the reflected site shift. The scalar Wilson term is invariant; spin conjugation by $\gamma_i$ changes the signs of the other Dirac differences after taking the adjoint. Since $\gamma_i$ anticommutes with the spin grading, the Hermitian Wilson operator is conjugate to minus its unreflected value. Taking its spectral-sign trace reverses $\nu$. This is the [physical reflection identity](sources20_temporal_forms.md), equations (13)–(14), with the same antiperiodic time signs. One may use the antiperiodic lift when translating a temporal reflection plane; the resulting scalar site-frame change preserves the trace. Multiplying the four possible reflection identities gives $h(\epsilon U)=(\det\epsilon)h(U)$. Summing $\bar q_K$ therefore gives $h$ exactly. Orientation invariance of the face deficits gives $|\bar q_K|\le5E_K/(9\pi^2)$. Reindexing the sixteen terms and using translation covariance make $\bar q_K$ odd under any single coordinate reflection, with its support reflected to the image cube.

### Finite-volume chessboard estimate by even slabs

Fix an even $L$ dividing $N$ and $M=N/L\ge2$. Tile by cubes of side $L$ and take one such block $B$. Write $E_B=\sum_{K\subset B}E_K$. For $0<t<1$,
$$
 \mathbb E_1 e^{t\beta E_B}
 \le \big(\mathbb E_1 e^{t\beta E}\big)^{1/M^4}.                      \tag{2}
$$
Here every face at a tile boundary contributes its prescribed fractions to the adjoining cell energies. There is no correction to the total tilt after filling the torus.

To prove (2), mark $B$ with the factor $e^{t\beta E_B}$. In the first coordinate partition the whole torus into $M$ slabs of thickness $L$ between site planes. The marking is present in one slab, through the whole length of that slab and over a fixed transverse cross section. Let $X,Y$ be the full transverse-link arrays on its endpoint planes. For the unmarked or marked slab form the kernel between $X,Y$ by integrating the interior links and all longitudinal links on its $L$ steps with product Haar. Use the ordinary plaquette weights in the slab, with square roots of the tangential face weights on its endpoint planes. Include the exponential of the sum of the marked cell energies in its interior, with the original $E_K$ definition. Gluing periodic slabs and integrating the plane arrays gives exactly the original partition integral with the specified marking, including every unmarked gauge face once. The temporal spin seam places no sign in this pure gauge integral.

Each of these kernels is a positive trace-class operator on the same $L^2$ space of cut arrays with product Haar. In fact split the slab into two halves at its middle site plane. The ordinary gauge weights in one half and the reflection of the other agree, because they are central and inversion invariant. Give each side one square root of the middle tangential face weights. The marked factor also splits into the two products over its unit cubes, and those products match under reflection. Hence either kernel has the form $K(X,Y)=\int H(X,Z)\overline{H(Y,Z)}\,dZ$ for the corresponding half kernel $H$. Finite-volume weights are bounded, as are their square roots and the finite-volume marks, so $H$ is Hilbert–Schmidt and $K=HH^*$ is positive trace class. This proof does not require a semigroup in $L$.

Write $K_0,K_1$ for the unmarked and marked kernels. The one-slab marked partition is $\operatorname{Tr}(K_1 K_0^{M-1})$. The cyclic trace here is the repeated Haar integration of the kernels: the integral on a pair gives the Hilbert–Schmidt inner product, and further slabs compose by kernel integration. The Schatten norm product inequality bounds it by $(\operatorname{Tr}K_1^M)^{1/M}(\operatorname{Tr}K_0^M)^{(M-1)/M}$. The two traces use every slab marked and none marked, respectively. Divide by the unmarked partition. The all-slabs marking now fills the first coordinate and has width $L$ along the remaining three. Repeat in each of those coordinates, in each case using the newly marked transverse cross section and a reflection-symmetric mark within a slab. The four factors $1/M$ give (2) for any integer $M\ge2$. No arithmetic condition on $M$ beyond the tiling entered the trace argument.

At fixed $L$ on this running sequence, [the pure-gauge energy pressure](running_energy_law.md), equation (1), now gives
$$
 \limsup_{j\to\infty}\log\mathbb E_1 e^{t\beta E_B}
 \le -\tfrac92L^4\log(1-t).                                          \tag{3}
$$
This uses only cutoffs where $L\mid N$. For any such fixed $L$ and fixed $t>0$ below one, (3) supplies uniform integrability of every fixed power of $\beta E_B$ along these cutoffs. In particular it upgrades the weak local charge limit below to convergence of second moments.

### Reflection bounds for the signed sum

Write $Q_B=\sum_{K\subset B}\bar q_K$. At any fixed coordinate direction, fix the block positions in any selection of the other directions and sum over every block position in the remaining directions. Denote this sum with the chosen coordinate held at position $i$ by $F_i$. Its support in that direction is the closed interval of width $L$ centered at $Li+L/2$. For distinct $i,j$ their midpoint is an integer site coordinate because $L$ is even. Reflect about that site plane and its periodic partner $N/2$ sites away. Each source is supported in a single closed half. Indeed the two circular distances between the centers are both at least $L$, so each center is at least $L/2$ from either cut. The case of touching the cut uses only the shared transverse links. This includes diametrically opposite centers and the case $M=2$. The reflection maps $F_i$ exactly to $-F_j$ at the reflected history.

Conditional on the two cut arrays, decompose the original gauge measure into its common nonnegative boundary factor and two identical half measures, as in [the index-sewing formula](conditioned_index_sewing.md). This factorization works at any integer site planes separated by $N/2$ in each axis. For a real observable of either closed half and its reflection, the conditional integral of their product is the square of the corresponding half integral, with the common boundary weight. Since $F_j$ is the negative of the reflection of $F_i$, we have $\mathbb E_1 F_i F_j\le0$ for every $i\ne j$. Expand the square of the sum over $i$ and discard these nonpositive terms. Repeat for the other three indices, retaining any block positions already fixed. Translation invariance yields
$$
 \mathbb E_1 h^2
 \le\sum_{\substack{B\\\mathrm{blocks\ in\ the\ tiling}}}\mathbb E_1 Q_B^2
 =\frac V{L^4}\,\mathbb E_1 Q_{[0,L]^4}^2.                           \tag{4}
$$
For example, $L=2$ and the bound $|Q_B|\le 5E_B/(9\pi^2)$ give $\mathbb E_1 h^2\le C V/\beta^2$ already from (3).

### The fixed-block Gaussian curvature limit

For fixed $L$ the [local cubical charge calculation](cubical_charge_local_law.md) gives the joint limit of $\beta q_K$ on its $L^4$ cubes. Its quadratic expression on each cube is the alternating trace pairing of the three complementary pairs of oriented linear face curls, averaged on that cube. Under a reversal of any axis an oriented $ij$ average acquires the two axis signs and its supporting cube is reflected. In each complementary product the four signs occur exactly once. Thus the quadratic term in $(\det\epsilon)q_{\epsilon K}(\epsilon U)$ is exactly that in $q_K(U)$ on this same patch. On finitely many cubes the higher Taylor remainders multiplied by $\beta$ tend to zero in probability by tightness of the scaled tree-gauge link deviations, as in that local calculation. The joint limiting Gaussian quadratic expression for $\beta Q_{[0,L]^4}$ is accordingly the one already computed there for the signed sum (up to the fixed spin-grading sign). The bound $|Q_B|\le5E_B/(9\pi^2)$ and (3) give convergence of its second moment to the second moment of this Gaussian quadratic expression. Each summand of the limit has zero mean by reflection.

By [the boundary-current variance calculation](cubical_charge_surface_law.md), the variance of this *limiting quadratic expression* divided by $L^3$ tends to its finite positive surface constant as $L\to\infty$. It follows that the limiting second moment at fixed $L$ is bounded by $C L^3$ for sufficiently large $L$. Take $L=2\cdot3^a$ with $a$ fixed in (4). Every $j\ge a$ admits this tiling. Consequently $\limsup_{j\to\infty}\beta^2\mathbb E_1 h^2/V\le C/L$ for every sufficiently large such fixed $L$. Letting $a\to\infty$ proves the first assertion in (1), without a joint growing-block Gaussian approximation.

Finally the [conditional pure-sector maximum](conditioned_index_sewing.md) gives $\mathbb P_1(h=k)\le\mathbb P_1(h=0)$ for each integer $k$ after integrating the boundary. Set $S=(1+\mathbb E_1 h^2)^{1/2}$. Chebyshev gives probability at least $3/4$ in $|h|\le 2S$, which contains at most $4S+1$ integers. Hence $\mathbb P_1(h=0)\ge 3/[4(4S+1)]$. Since $\sqrt V/\beta$ tends to infinity and $\beta S/\sqrt V$ tends to zero by the first part, the second assertion in (1) follows. These estimates concern the pure gauge weight. The corresponding massless charged-source integral involves a different weight on every charged configuration.

Signed by OpenAI Codex, independent calculation __source_review__.
