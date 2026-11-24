# Local Pontryagin charge in the massless gauge integral

In the periodic massless adjoint law $\mu_N$, let $\Omega$ be a specified lattice-aligned cube of side $L$ fine cells, $1\le L\le N/2$. Write $F$ for the fundamental curvature of the **unshifted** reconstructed connection. With the project's Pauli metric and Hodge decomposition $F^\pm=(F\pm *F)/2$, its charge in the cube is the real number

$$
 q_\Omega=-\frac{1}{8\pi^2}\int_\Omega\operatorname{tr}_{\mathbf2}(F\wedge F)
 =\frac{\|F^+\|_{L^2(\Omega)}^2-\|F^-\|_{L^2(\Omega)}^2}{16\pi^2}.
$$

For bare coupling $g^2=K/\log N$, fixed $K>0$ and sufficiently large $N\in3\mathbb N$,

$$
 \mathbb E_{\mu_N}|q_\Omega|^2\le C_K L^7,\qquad
 \mu_N\{|q_\Omega|\ge Q\}
 \le \min\{1,\exp(C_K N^4-cQ^2/L^3)\},\qquad Q\ge C L^3 .
$$

All curvature integrals have the same normalization in cell and physical units. The analytical inputs are the bounded local geometry of Craig's reconstruction, the chiral index on a flat four-torus, and the positive-mass orientation of the adjoint Pfaffian. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS2) · [Adjoint index and fundamental lift](chiral_pair.md#1-integer-charge-for-the-reconstructed-adjoint)

## 1. Closing a physical cube

Work in fine cell units. The reconstructed fundamental connection has a uniform curvature bound and smooth local frames with uniform bounds on unit patches. For $L\ge40$ use coordinates $[0,L]^4$ on the cube. Change the connection only within distance five of its boundary, make it flat in one frame near every face, and identify opposite faces to obtain a bundle with connection over the flat torus of side $L$. The new curvature has a fixed bound on the modified collar. In particular its integer charge $q$ satisfies

$$
 |4q-4q_\Omega|\le C L^3 .
$$

Here are details ensuring that the bound on the collar is independent of $L$. Triangulate the boundary of $[3,L-3]^4$ by the unit cubical mesh and its bounded-shape simplices. On vertices choose fundamental frames. In a bounded local frame on each simplex extend the chosen section over edges, then triangles, then tetrahedra. The fiber is $SU(2)=S^3$. It is connected and its first two homotopy groups vanish. At each extension step the boundary maps have a uniform Lipschitz bound in the current frame, because the transition maps on fixed patches have bounded derivatives. Maps with this bound from the boundary of a fixed simplex into $S^3$ are relatively compact in the uniform metric. Choose a finite net of such maps inside the injectivity radius. Each has a Lipschitz filling: extend continuously by the stated homotopy groups, approximate in Euclidean coordinates on the simplex by a piecewise linear map and project to the sphere, then attach a short geodesic collar to restore its prescribed Lipschitz boundary values. Use a second short-geodesic collar to extend every map close to this representative. The finite net bounds the filling Lipschitz constants uniformly. Short paths suffice at the edge step. The glued section thus gives a Lipschitz frame with bounded covariant derivative on the entire three-dimensional boundary.

Extend this frame to the fixed-width collar by parallel transport on straight segments obtained by radial projection to that boundary in the cube maximum norm. The segments have bounded length. Their dependence on the endpoint is uniformly Lipschitz on the collar since the radius of the reference cube is $L/2-3$. The curvature bound in the transport variation formula bounds the covariant derivative of the extended frame. One can perform this construction on a slightly wider collar in the original torus. To make the frame smooth, view its first column as a unit vector in the associated quaternionic line, average short parallel transports of that section with a smooth kernel of fixed sufficiently small radius, and normalize. In bounded local frames the average is uniformly close to the section by its Lipschitz bound and has bounded first derivative. The unit column determines the smooth fundamental frame.

In this frame the potential $A$ is bounded. Choose a smooth multiplier $\chi$ that vanishes near all outer faces and equals one before exiting the collar on its inner side; products of cutoffs in the four coordinates give uniformly bounded derivatives. The changed connection $\chi A$ has curvature

$$
 F_{\chi A}=\chi F+\mathrm d\chi\wedge A+(\chi^2-\chi)A\wedge A .
$$

Glue the flat parts in this one frame with identity transitions. The cap and original curvatures are bounded on a set of four-volume at most $C L^3$. This proves the charge estimate and preserves the original connection in the interior. The auxiliary torus has the periodic spin structure; only its interior spin frame is used when sections are returned to $\Omega$.

## 2. Charge produces Dirichlet trial sections on the original field

On the auxiliary torus the complex dimensions of the two harmonic Weyl spaces have difference $4q$ in the negative-domain convention. At least $4|q_\Omega|-C L^3$ harmonic sections lie in one chirality. For $b$ an integer satisfying $12\le b\le L/4$, let $E_j$ be the belt of points within $j$ cell lengths of an identified coordinate face. Tile it, for integer $j$, by cubes of a fixed small side $h=1/m$, with $m$ an integer. On every little cube in $E_b$ impose vanishing of the ordinary mean of each component of a harmonic section $\psi$ in a radial gauge. There are at most $C L^3 b$ complex linear conditions including all spin-color components.

The ordinary cube Poincaré inequality gives $\|\psi\|_2\le C h\|\partial\psi\|_2$ on each such cube. Its radial-gauge potential is bounded by $C h$ using the curvature bound. Absorb $C h^2\|\psi\|_2$ and sum the squared bounds. For $1\le j<b$ take a Lipschitz cutoff equal to one on $E_j$, supported in $E_{j+1}$, of slope at most one. Applying the squared-Dirac form to the cutoff times the harmonic section bounds $\|\nabla\psi\|_{L^2(E_j)}^2$ by $C\|\psi\|_{L^2(E_{j+1})}^2$: the Dirac derivative hits only the cutoff and the spin-curvature term is uniformly bounded. Choose $m$ once sufficiently large. Then

$$
 \|\psi\|_{L^2(E_j)}^2\le C h^2\|\nabla\psi\|_{L^2(E_j)}^2
 \le \tfrac14\|\psi\|_{L^2(E_{j+1})}^2,\qquad
 \|\psi\|_{L^2(E_9)}\le 2^{-(b-9)}\|\psi\|_2 .
$$

Multiply by a cutoff vanishing up to distance eight from the faces and equal to one from distance nine onward. On its support the auxiliary and original fields coincide. Extension by zero to the original torus gives a chiral Dirichlet trial subspace of dimension at least $4|q_\Omega|-C L^3(1+b)$. The map is injective by the last inequality, and on the entire subspace the original cell Dirac operator satisfies $\|\not D_f v\|_2\le C e^{-cb}\|v\|_2$. The physical Dirac residual in units of the torus side $\ell$ is larger by the factor $N$. This construction compares connections only inside the fixed cube.

## 3. Cost in the original gluino Pfaffian

Let $B$ be the original site average, $D$ the original periodic site Dirac matrix, and $M$ the uniform norm bound for $(\not D_f+2B^\dagger B)^{-1}$. The Schur identities give

$$
 DB=2B(\not D_f+2B^\dagger B)^{-1}\not D_f,\qquad
 \|v\|_2\le M\|\not D_f v\|_2+2M\|Bv\| .
$$

Thus for all sufficiently large $b$ sampling preserves the trial dimension, and every unit column in its sampled span has $D$-norm at most $C e^{-cb}$. The column is supported inside the cube because the native sampling radius is $13/4$ and the trial sections vanish in the eight-cell collar. On the invertible support of $\mu_N$ the positive matrix $|D|=(D^\dagger D)^{1/2}$ is bounded by two. For each sampled unit column $u$, Jensen's inequality for its spectral probability gives

$$
 \langle u,\log(2/|D|)u\rangle
 \ge \tfrac12\log\!\left(\frac4{\|Du\|^2}\right)\ge cb-C .
$$

Take an orthonormal basis of the sampled subspace and add. For $|q_\Omega|\ge C_0 L^3$ take $b=\lfloor\kappa |q_\Omega|/L^3\rfloor$ with $\kappa>0$ sufficiently small, then $C_0$ sufficiently large. The curvature bound $|q_\Omega|\le C L^4$ ensures $b\le L/4$. The remaining dimension is at least $2|q_\Omega|$, and $cb-C$ is at least a fixed positive multiple of $|q_\Omega|/L^3$. Bounded $L$ is covered by increasing $C_0$. With $\mathbf1_\Omega$ the projection onto the $L^4$ sites of the half-open cube and $[x]_+=\max(x,0)$, this proves the fieldwise inequality

$$
 [\,|q_\Omega|-C_0 L^3\,]_+^2
 \le C L^3\operatorname{Tr}\big[\mathbf1_\Omega\log(2/|D|)\big].
$$

The positive normalized site Pfaffian is exactly $\exp[-\operatorname{Tr}\log(2/|D|)/2]$. In the original probability integral its reciprocal cancels this factor on the invertible set. Bounding the remaining gapped Majorana weight by $e^{C N^4}$, the independent-plaquette upper bound and the massless tree lower bound give

$$
 \mathbb E_{\mu_N}\exp\!\big(\tfrac12\operatorname{Tr}\log(2/|D|)\big)
 \le \frac{e^{C N^4}(C g)^{9N^4-9}}{(c g)^{9N^4+3}(g/N)^{60}}
 \le e^{C_K N^4}.
$$

Jensen and exact translation invariance give $\mathbb E_{\mu_N}\operatorname{Tr}[\mathbf1_\Omega\log(2/|D|)]\le C_K L^4$. This proves the mean-square estimate, including the term of order $L^6$ from the collar. Replacing the local trace by the full nonnegative trace and applying exponential Markov gives the probability bound, increasing the lower threshold $C L^3$ so that the subtracted term costs at most half of $Q$. [Original site factor](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino) · [Haar bounds](sector_normalization.md#2-matching-powers-of-the-coupling-in-the-two-upper-bounds)

Claude observed that the fieldwise bound adds over **any collection of disjoint cubes**, even of different sizes. Write $L_\Omega$ for each side in cells. On the single event $\operatorname{Tr}\log(2/|D|)\le C_{K,D_*}N^4$, of probability at least $1-e^{-D_*N^4}$, every such collection satisfies

$$
 \sum_{\substack{\Omega\ \mathrm{in\ the\ collection}\\\mathrm{disjoint\ cubes}}}
 \frac{[\,|q_\Omega|-C_0L_\Omega^3\,]_+^2}{L_\Omega^3}
 \le C_{K,D_*}N^4 .
$$

Indeed the half-open site projections sum to at most the identity. The event also permits the cubes to be selected after observing the gauge field.

## 4. The two curvature energies in a prescribed physical region

Take $L=\lfloor\rho N\rfloor$ with $0<\rho\le1/2$ fixed. For every $D_*>0$, outside an event of probability at most $e^{-D_*N^4}$,

$$
 c_{K,\rho,D_*}N^4 g^2\le\|F\|_{L^2(\Omega)}^2\le C_{K,D_*}N^4 g^2,\qquad
 \left|\frac{\|F^\pm\|_{L^2(\Omega)}^2}{\|F\|_{L^2(\Omega)}^2}
               -\frac12\right|
 \le C_{K,\rho,D_*}\frac{\log N}{\sqrt N}.
$$

For the lower action bound pack the disjoint single-link curvature measurements of the [unshifted-curvature probability estimate](plaquette_distribution.md#3-lower-bound-for-the-curvature-actually-seen-by-the-gluino) inside this cube. There are $n\ge c_\rho N^4$ of them with full reconstruction neighborhoods in the cube, after choosing the base layer of the tree by translation. On $S_g\le C_{K,D_*}N^4g^2$, at most $C N^4 g^2\le n/4$ of their boxes have a plaquette outside the fixed small chart. If $\|F\|_{L^2(\Omega)}^2\le n(rg)^2/4$, at least $n/2$ of the good boxes have measured cell norm at most $rg$. Their probability is bounded by $e^{C_K N^4}2^n(Cr^3)^{n/2}$ by the independent-link estimate. Choosing fixed $r>0$ small gives the claimed tail. The upper bound follows from the global action estimate. In the charge bound choose $Q=C_{K,\rho,D_*}N^{7/2}$, then use the first displayed charge identity and $g^2=K/\log N$. Choose slightly larger rates before taking the union of the exceptional sets.

Both chiral curvature energies therefore exceed any fixed threshold in this cube with probability tending to one, including the $9\pi^2$ thresholds on their squares required by a localized gluino pair. The proof bounds a signed curvature integral and the many localized modes forced by a large imbalance. A balanced pair can have arbitrarily small signed charge in its own box. [Local Dirichlet estimate](localized_site_mass_pair.md#4-self-dual-and-anti-self-dual-action-in-the-common-ball)

## 5. Comparing the site axial density with the same curvature

At every admissible field let $\widehat P_-=[1-\gamma_5(1-D)]/2$ be its original modified negative chiral projector and $P_+=(1+\gamma_5)/2$ the ordinary positive projector. At periodic boundary conditions, including backgrounds with exact zero modes,

$$
 \boxed{\displaystyle
 \left|\operatorname{Tr}\big[\mathbf1_\Omega(\widehat P_--P_+)\big]-4q_\Omega\right|
 \le C L^3 .}
$$

The coefficient four is the adjoint index in the fundamental charge convention. The two sides use the same original compact links. On the full torus the two traces agree exactly by the chiral index. [Global site index](physical_dirac_resolvent.md#4-the-chiral-site-bundle-over-the-four-boundary-phases)

**Comparison average.** Use the aligned subcubes of side $h=1/m$ on each of the two tori in §1. For this paragraph $B_h$ maps a spinor to $h^{-2}$ times its integral in the radial parallel frame of each subcube, valued at its center. Disjoint cells give $B_h B_h^\dagger=1$ in the site counting norm. On each cube $B_h^\dagger B_h$ is the orthogonal projection onto columns constant in that radial frame. For any first Sobolev section $v$, summing the ordinary mean Poincaré inequalities gives

$$
 \|(1-B_h^\dagger B_h)v\|_2
 \le C h\|\nabla v\|_2+C h^2\|v\|_2,\qquad
 \|\nabla v\|_2^2\le \|\not D_f v\|_2^2+C\|v\|_2^2 .
$$

The last estimate uses the bounded curvature on both tori, with $\not D_f$ taken on the relevant torus. Choose $h$ fixed sufficiently small to absorb the undifferentiated term. Then $\|v\|_2\le C(\|\not D_f v\|_2+\|B_hv\|)$. The comparison uses only bounded operators between the two Hilbert spaces; piecewise-constant returned columns need no spatial derivative.

On the original torus take the direct sum of original sites and subcube centers and sample by $B_\theta v=(\cos\theta\,Bv,\sin\theta\,B_hv)$ for $0\le\theta\le\pi/2$. Since one coefficient is at least $1/\sqrt2$, §3 and the last sampling estimate give $\|v\|_2\le C(\|\not D_f v\|_2+\|B_\theta v\|)$. Put $L_\theta=\not D_f+2B_\theta^\dagger B_\theta$. For $\|v\|_2=1$,

$$
 2\|B_\theta v\|^2=\operatorname{Re}\langle v,L_\theta v\rangle
 \le\|L_\theta v\|_2,\qquad
 \|\not D_f v\|_2\le\|L_\theta v\|_2+2\|B_\theta v\| .
$$

These imply a uniform lower bound on $\|L_\theta v\|_2$ and the same estimate for $L_\theta^\dagger$ by reversing the Dirac sign. Closedness on the first Sobolev domain and these two bounds give uniform invertibility. The same proof applies on the auxiliary torus using $B_h$ alone.

Define $D_\theta=2-4B_\theta L_\theta^{-1}B_\theta^\dagger$ and form its projector $\widehat P_-(\theta)$ as above. Orthogonality and $D_\theta\widehat P_-(\theta)=P_+D_\theta$ use $L_\theta+L_\theta^\dagger=4B_\theta^\dagger B_\theta$ and spin independence. At the first endpoint the unused subcube sites have $D_\theta=2$ and $\widehat P_-(\theta)=P_+$. At the other endpoint this holds on the unused original sites.

For both samplers there are uniform row and column bounds on the modulus of their integral kernels and a fixed range, since $h$ is fixed. Conjugation of either averaging map by $e^{\lambda\phi}$ on source and target changes it in norm by at most $C(e^{C\lambda}-1)$ for every real one-Lipschitz distance $\phi$ in cell units. Conjugating the continuum Dirac changes it by multiplication of norm at most $\lambda$. The preceding inverse bound and a Neumann series bound the conjugated $L_\theta^{-1}$ uniformly for a small fixed $\lambda>0$. Thus every block of $\widehat P_-(\theta)$ in the two grids decays as $C e^{-c\,\operatorname{dist}(i,j)}$. Its angle derivative has bounded norm by the inverse derivative formula and the bounded norms of $B_\theta,\dot B_\theta$. [Exponential block estimate](gluino_gauge_response.md#1-local-variations-and-a-trace-norm-bound)

Let $\mathbf1_\Omega$ act on both grids. For $P=\widehat P_-(\theta)$, differentiating $P^2=P$ gives $\dot P=[[\dot P,P],P]$. Hence

$$
 \frac{\mathrm d}{\mathrm d\theta}\operatorname{Tr}(\mathbf1_\Omega P)
 =\operatorname{Tr}\big([P,\mathbf1_\Omega][\dot P,P]\big),\qquad
 \|[P,\mathbf1_\Omega]\|_1\le C L^3 .
$$

Indeed sum the trace norms of the finite spin-color blocks crossing the boundary. From a site of depth $j$, their sum is bounded by $C e^{-cj/2}$ by exponential decay and bounded site density. Each unit-depth layer has at most $C L^3$ sites. The rank per block and all constants may depend on the one fixed $h$. Integration over $\theta$ compares the two endpoint local index traces to within $C L^3$.

**Comparison across the seam.** At mesh $h$ the original and auxiliary connections and samplers agree in the interior beyond depth five. Use a smooth scalar identification $\chi$ equal to one beyond depth eight and zero up to depth six, extending interior sections by zero. For $L_h=\not D_f+2B_h^\dagger B_h$ on each torus, the difference $L_h^{\rm aux}\chi-\chi L_h^{\rm orig}$ has bounded norm and is supported on both sides in a fixed-width seam belt: the differential part is Clifford multiplication by $\mathrm d\chi$ and the cell projection has range at most $2h$. Apply the two uniformly exponentially localized inverses to this difference on its left and right. The identity

$$
 \chi (L_h^{\rm orig})^{-1}-(L_h^{\rm aux})^{-1}\chi
 =(L_h^{\rm aux})^{-1}(L_h^{\rm aux}\chi-\chi L_h^{\rm orig})(L_h^{\rm orig})^{-1}
$$

then bounds the difference of the two site projector diagonals at depth $j$ by $C e^{-cj}$. For sites of fixed shallow depth one uses the projection norm bound directly. Summing over the aligned subcube centers costs $C L^3$.

All subcube centers on the auxiliary torus occur in this sum. There the full chiral trace is $4q$. Indeed $B_h$ maps each Dirac kernel isomorphically to the site kernel with inverse $2L_h^{-1}B_h^\dagger$. It commutes with ordinary chirality, and modified and ordinary chirality agree on the site kernel. The site matrix is normal by the same Schur identities, so the chiral index equals the difference between the ordinary negative and positive kernel dimensions. This gives the auxiliary adjoint index for the bounded sampler also. Combining the seam estimate, the angle integral and $|4q-4q_\Omega|\le C L^3$ proves the formula.

## 6. Arbitrary regions and an exact divergence on the original sites

Associate to each fine site $i$ its unit cell $i+[0,1)^4$ in cell coordinates. For any set $S$ of sites let $\Omega$ be the union of those cells and $|\partial S|$ the number of nearest-neighbor edges with exactly one endpoint in $S$. Then

$$
 \left|\operatorname{Tr}\big[\mathbf1_S(\widehat P_--P_+)\big]-4q_\Omega\right|
 \le C|\partial S| .
$$

**Cut along exposed faces.** On the entire three-skeleton of this unit cubical lattice choose a frame by the simplex extensions of §1. Its local covariant Lipschitz bound is uniform. Extend it separately into the collar of each four-cell by straight radial segments from that cell's center toward its boundary, transporting the boundary frame back to the collar point. The construction agrees on shared faces. On a collar of width $1/4$ the radial projection and its piecewise derivatives are uniformly bounded. Gluing over the finite-valence cells gives a Lipschitz section, which the short parallel-transport averaging of §1 smooths on a collar of width $1/8$. This constructs one bounded-potential frame where all subsequent cuts occur, including at corners shared by several exposed faces.

On the same flat physical torus construct a comparison bundle with the original connection deep inside $\Omega$ and the trivial flat connection outside. In the fixed skeleton frame glue them using $\chi A$ on a thin neighborhood of the exposed faces. One may smooth a cutoff of the signed distance to the boundary at a fixed radius much smaller than $1/8$, keeping it constant on the inner and outer edges of this neighborhood. On the inner overlap use the skeleton frame as transition to the original bundle; on the outer overlap use the identity with the trivial exterior frame. This defines a smooth bundle and connection also for disconnected cell unions. Its curvature is uniformly bounded by the formula in §1. Its total adjoint index differs from $4q_\Omega$ by at most $C|\partial S|$, since each exposed unit face has a neighborhood of fixed four-volume. The full torus and the empty set use the global index directly.

Use the same fixed $h$ as in §5, decreased once if needed for this curvature bound. In the interior compare its $h$-sampler projector with the original one. In the exterior compare it with the $h$-sampler at the flat vacuum. A cutoff equal to one at depth eight and zero up to depth six, formed by smoothing a distance cutoff with room between its plateaus, gives the same resolvent identity as in §5 on each side. Neither its derivative bound nor the norm of the localized commutator depends on the number of connected components. The vacuum local index has zero trace at every $h$-site by translation invariance and total vacuum index zero. Thus the full comparison index differs from the original $h$-site index trace inside $\Omega$ by at most the sum of $C\exp[-c\,\operatorname{dist}(i,\partial\Omega)]$ over the two sides. This is at most $C|\partial S|$: sum first around each individual face, using the polynomial growth of the periodic grid. The commutator trace in the sampler interpolation obeys the identical face sum. Sites exactly on a face cost a bounded amount each. This proves the inequality for $S$.

**Divergence.** Write $r_i$ for the trace of $(\widehat P_--P_+)_{ii}$ minus four times the charge of its own cell. Its sum on the torus is zero. There is an antisymmetric real current on oriented neighboring sites $i,j$ such that on every admissible field

$$
 \sum_{\substack{j\ \mathrm{nearest\ neighbor}\\\mathrm{of}\ i}}J_{ij}=r_i,
 \qquad J_{ji}=-J_{ij},\qquad |J_{ij}|\le C .
$$

Give every oriented edge capacity $C$. Join a source to sites with $r_i>0$ by edges of capacity $r_i$ and join sites with $r_i<0$ to a sink by edges of capacity $-r_i$. A cut with $S$ on the source side has capacity equal to the total positive supply plus $C|\partial S|-\sum_{\substack{i\in S\\\mathrm{sites}}}r_i$. The cut bound above and the max-flow min-cut theorem saturate the entire supply. Subtract the opposing directed flows on each bond to obtain $J_{ij}$. The unique minimizer of the sum of squared bond currents among these feasible currents gives a gauge-invariant and translation-covariant choice because the densities have these symmetries. This construction is global in the link field. A second construction provides exponential insensitivity to distant links using the smooth site sampler. [Explicit current](chiral_comparison_current.md)

## 7. The probability bound on the prescribed ball

Let $r$ be the radius in cell units of a Euclidean ball, $1\le r\le N/4$. Take $S$ to consist of its sites. Its cell union differs from the ball by a layer of volume at most $C r^3$. The original curvature bound and §6 compare four times the ball charge to the local site index with error at most $C r^3$. The following site estimate retains its probability cost.

Write $E=\mathbf1_S$, $P=\widehat P_-$, and restrict $EPE$ to the occupied site space. Exponential locality gives

$$
 \operatorname{Tr}(EPE-(EPE)^2)=\|(1-E)PE\|_{\rm HS}^2\le C r^3 .
$$

For $0\le s\le1$, $s\le\mathbf1_{s\ge1/2}+2s(1-s)$. The spectral subspace of $EPE$ above or equal to $1/2$ thus has dimension at least $\operatorname{Tr}(EP)-C r^3$. On it $\|Pv\|\ge\|v\|/\sqrt2$. Enlarge $S$ by $b$ layers, with $1\le b\le r$, writing $S_b$ for this set. Impose $\mathbf1_{S_b}DPv=0$. Since $DP=P_+D$, this costs at most $6|S_b|$ complex constraints, and $|S_b|-|S|\le C r^3(1+b)$. Both $Pv$ and $DPv$ on the exterior have norm at most $C e^{-cb}\|v\|$ by exponential locality and the row and column bounds on the tails. The truncated trial $\mathbf1_{S_b}Pv$ then has $D$-norm at most $C e^{-cb}\|v\|$ because $\|D\|\le2$, and norm at least $\|v\|/2$ for sufficiently large $b$. For a negative local index use $1-P$ and $1-P_+$ throughout.

The resulting trial dimension is at least four times the absolute ball charge minus $C r^3(1+b)$. The spectral Jensen argument in §3, with $b$ a small multiple of the absolute charge divided by $r^3$, gives

$$
 [\,|q_{B_r}|-C r^3\,]_+^2
 \le C r^3\,\operatorname{Tr}\big[\mathbf1_{S_{\lceil r\rceil}}\log(2/|D|)\big].
$$

The enlarged set has at most $C r^4$ sites. Translation invariance and the global exponential moment prove the same mean-square and upper-tail bounds as for a cube, replacing $L$ by $r$. Consequently §4's two Hodge-energy fractions, with their $C_{K,R/\ell,D_*}\log N/\sqrt N$ error, hold on the **prescribed ball itself** at fixed physical radius $0<R\le\ell/4$. For the lower bound on total curvature use an inscribed cube of fixed physical size. In particular the separate $3\pi$ chiral curvature thresholds for a localized pair are exceeded with probability tending to one in that ball.
