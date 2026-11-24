# Gluino fluctuations at fixed coarse links in the original gauge integral

Take a cubic periodic lattice with $N\in3\mathbb N$ fine sites per axis, $V=N^4$, $V_c=V/81$, and $g^2=K/\log N$ with fixed $K>0$. Let $\mu$ be the normalized original exactly massless $SU(2)$ gauge measure, including the integrated gluino. Write $U=\pi U_f$ for the products along the three-link coarse paths and $D=D(U_f)$ for the coarse Dirac matrix obtained by blocking the fine reconstructed connection. With $T(U)=\mathbb E_\mu[D\mid U]$, set
$$
\operatorname{Tr}\mathbb E_\mu[(D-T)^\dagger(D-T)\mid U]
 =\mathbb E_\mu[\|D-T\|_{\rm HS}^2\mid U].
$$
Here $\|M\|_{\rm HS}^2=\operatorname{Tr}(M^\dagger M)$ sums all coarse site, color and spin entries. Conditional expectation is taken entrywise in the coarse site frames. The trace is gauge invariant. [Physical block and positive orientation](physical_gluino_block.md) · [Fine massless normalization](sector_normalization.md)

**Theorem.** For each $A>0$ there are constants $0<c_{K,A}<C_{K,A}$ such that, for all sufficiently large $N$,
$$
\boxed{\displaystyle
(\pi_*\mu)\left\{
c_{K,A}g^2\le
\frac{\mathbb E_\mu[\|D-T(U)\|_{\rm HS}^2\mid U]}{V_c}
\le C_{K,A}g^2
\right\}\ge1-e^{-A V_c}.}
$$
The unconditional mean divided by $V_c$ also lies between positive multiples of $g^2$. It is the minimum mean-square error per coarse site among all measurable predictions of $D$ from the coarse links. The same conclusions hold for the positive gauge law with density $e^{-S_g/g^2}\mathcal W(L_f)$ restricted to fine charge zero. Under this latter law the conditional trace in the theorem is exactly $\operatorname{Tr}(\bar D+\bar D^\dagger-\bar D^\dagger\bar D)$ for the physical coarse Grassmann density $Z_0(U,\chi)$. It therefore measures the axial contraction of its four-gluino coefficient. Both laws integrate every coarse gauge link. Their conditional expectations generally differ.

## 1. Joint Haar coordinates with the full power of the coupling

Make the root-identity forest transformation on the fine links, and retain the coarse links $U$. The tree-gauge value of a free fine edge $e$ is $H_e$. If it stays within one rooted cell, put $R_e=\mathbf1$. If it crosses to the next rooted cell, take for $R_e$ the directed coarse link between those roots. Put $G_e=H_e R_e^{-1}$. Under residual root rotations it transforms by conjugation at its initial root. At fixed $U$ right translation gives independent Haar measure on the $240V_c$ variables $G_e$ before weighting.

In the original fine links $G_e$ is precisely the holonomy along the root path, the edge, the reverse of the final root path, and the inverse coarse path if needed. The closed word on the periodic cover has at most 20 steps, and sorting adjacent axes inserts at most 190 conjugates of fine plaquettes. Consequently $\|1-G_e\|$ is bounded by a sum of at most 190 fine plaquette deviations. The number of such words using a specified fine plaquette is bounded uniformly, by their finite extent and periodic translates. A coarse plaquette is a product of nine transported fine plaquettes. Squaring both bounds, summing and using global fine plaquette coercivity gives
$$
\sum_{\substack{e\\\text{free fine edges}}}\|1-G_e\|^2
+\sum_{\substack{p\\\text{coarse plaquettes}}}\|1-U(p)\|^2
\le C_1 S_g(U_f).
$$
The norms here are fundamental operator norms. There is no bound on individual coarse links in this estimate. [Forest words](vacuum_gauge_integral.md#1-tree-gauge-at-fixed-coarse-links) · [Nine-plaquette identity](gauge_spacing.md#2-exact-integrations-and-a-local-plaquette-bound) · [Global fine coercivity](plaquette_coercivity.md)

Resolve the coarse Haar measure by its tree rotations, $3(V_c-1)$ independent coarse plaquettes and four closing links. The rotations can be retained as independent Haar variables. The total number of group coordinates with a Gaussian upper weight is exactly
$$
240V_c+3(V_c-1)=3(V-1).
$$
Write $G_e=\exp u_e$ using its principal Pauli logarithm off the Haar-null cut locus. Its closed log ball has radius $2\pi$. The Haar Jacobian is bounded and $\|1-\exp u_e\|=2\sin(|u_e|/4)\ge |u_e|/\pi$. Thus the fine-coordinate upper weight is bounded by a constant per edge times $e^{-c|u_e|^2/g^2}\mathrm d^3u_e$. Use independent isotropic Cartesian Gaussians on these $\mathfrak{su}(2)$ variables. On the selected coarse plaquettes use independent normalized densities proportional to $e^{-c\|1-U(p)\|^2/g^2}$ relative to Haar, and retain Haar on the cycles and rotations. This defines the comparison probability $\nu_g$ on the full Gaussian coordinate space, extending the physical density by zero outside the fine log ball. The two fine laws in the theorem obey
$$
\mathrm d\mu\le e^{C_K V_c}\,\mathrm d\nu_g,\qquad
\mathbb E_\mu e^{S_g/(2g^2)}\le e^{C'_K V_c}.
$$
For each estimate reserve at most half the action for the independent Gaussian weights, using a sufficiently small fixed $c>0$. The fine determinant or the fine lifted weight is bounded above by $e^{C_2V}$. Each of the $3(V-1)$ normalized group factors costs at most $B g^3$ before normalization. The physical partition is at least $(b g)^{9V+3}(g/N)^{60}$. The charge-zero lifted partition is at least the physical one since the additional physical factor $\operatorname{Pf}(CD)/\operatorname{Pf}(2C)$ is between zero and one, by the common orientation and $\|D\|\le2$. At logarithmic coupling the logarithms of the remaining powers of $g$ and $N$ are absorbed in $C_K V_c$. This proves both estimates and gives $\mathbb E_\mu S_g\le C_K V_c g^2$. Conditional on all the coarse links, rotations of the individual fine Gaussian log coordinates determined by those coarse links preserve their independence and covariance under $\nu_g$. [Tree Haar coordinates and partition lower bound](sector_normalization.md) · [Gapped factor at this physical step](physical_gluino_block.md#1-the-exact-density-with-coarse-spinors-retained)

## 2. Comparing two fine connections without identifying their bundles

For two admissible fine link fields in the same site frames, let $\delta_e$ be the norm of the difference of the two fundamental link matrices at fine edge $e$. For the corresponding coarse site operators,
$$
\|D_1(x,y)-D_2(x,y)\|
\le C_3\sum_{\substack{e\\\text{fine edges}}}
e^{-\lambda[d(x,e)+d(y,e)]}\delta_e,\qquad
\|D_1-D_2\|_{\rm HS}^2\le C_4\sum_{\substack{e\\\text{fine edges}}}\delta_e^2 .
$$
The periodic distances are in coarse units. The second claim follows from the first by Cauchy–Schwarz with the displayed positive kernel. Its sums over $e$ at fixed $(x,y)$ and over $(x,y)$ at fixed $e$ are uniformly bounded.

**Proof.** Craig embeds both real adjoint bundles in the same ambient vertex color space by smooth orthogonal projectors $\Pi_1,\Pi_2$. On the real adjoint component the connection is the projected derivative. Use $J=\Pi_1|_{\operatorname{im}\Pi_2}$ as a bundle map from the second to the first, tensoring by spin identity. This map may be singular. Let $G_i=(3L_{f,i})^{-1}$ for the two fine fields. The resolvent identity in their respective bundles is
$$
G_1J-JG_2=G_1[J(3L_{f,2})-(3L_{f,1})J]G_2 .
$$
The first-order symbols on the right cancel because $J$ commutes with Clifford multiplication. The Dirac part is multiplication by a covariant derivative of $J$. The averaging part is a smooth kernel of bounded range. On each unit box their norms are bounded by a uniform constant times the sum of the $\delta_e$ in a fixed enlargement of the box. The same local bound holds for $B_1J-B_2$ and $B_1^\dagger-JB_2^\dagger$.

For these bounds use the projector contour, its spatial derivative, the vertex frames and the segment equation for parallel transport. Each expression just listed vanishes for identical local link data. When the two local data sets are close, their difference is bounded by the sum of local link differences by the smooth formulas on the open reconstruction chart with a strict margin at the fine bound. Equivalently use the projector resolvent identity and differentiate it spatially. When a local difference exceeds a fixed chart radius, the individual uniform coefficient bounds give the same inequality by increasing the constant. In particular no interpolation staying admissible on the entire torus is required. [Craig, Eqs. (146)–(154)](https://arxiv.org/html/2610.09093v1#A1.SS2) · [Real adjoint restriction](blocked_gluino.md#4-input-from-admissible-links)

Insert $J$ in the difference of $B_iG_iB_i^\dagger$. The three terms are
$$
B_1G_1(B_1^\dagger-JB_2^\dagger)
+B_1(G_1J-JG_2)B_2^\dagger
+(B_1J-B_2)G_2B_2^\dagger .
$$
The two resolvents have the uniform exponential block bounds of the [physical lift](physical_block_fluctuations.md#2-a-derivative-detected-in-each-test-region). Decomposing the local differences into fixed-size boxes proves the first inequality, after absorbing their fixed range into its constant.

Now draw two independent fine configurations conditionally on $U$ under either law. The root-identity forest representatives give the same site matrices $D_i$ by coarse gauge covariance. The fixed fine edges agree, and on each free edge
$$
\delta_e=\|G_{e,1}R_e-G_{e,2}R_e\|
\le\|1-G_{e,1}\|+\|1-G_{e,2}\|.
$$
Here $G_{e,i}$ denotes the group coordinate of §1, whereas $G_i$ in the preceding proof denotes the resolvent. Thus the Hilbert–Schmidt difference squared is bounded by $C_5(S_g(U_{f,1})+S_g(U_{f,2}))$. Half of the conditional mean of that squared difference is the conditional variance trace. Consequently it is bounded by $C_5\mathbb E_\mu[S_g\mid U]$. Conditional Jensen and the exponential moment of §1 bound the probability of exceeding $C_{K,A}V_cg^2$ by $e^{-(A+2)V_c}$, and give the stated mean upper bound.

## 3. Fluctuations invisible to every coarse predictor

For any deterministic measurable matrix $T(U)$ and any fixed $A>0$, there is a constant $b_{K,A}>0$ independent of the predictor such that
$$
\mu\{\|D-T(U)\|_{\rm HS}^2\le b_{K,A} V_cg^2\}
\le e^{-(A+2)V_c}
$$
for sufficiently large $N$. We give the local measurement and its conditioning explicitly.

At the flat field the derivative along the repeated three-Pauli curve in the forest is $(26/9)d(A_0)$ on constant spinors, where $A_0=(T_1,T_2,T_3,0)$ and $d(A_0)$ has least singular value one. A single free scalar-log derivative of a block $D(x,y)$ obeys
$$
\|\partial_e D(x,y)\|\le C_6 e^{-\lambda[d(x,e)+d(y,e)]}.
$$
This follows by differentiating $B(3L_f)^{-1}B^\dagger$ in local bundle frames, with a bounded localized insertion between inverses and the two differentiated-row terms. It holds at every admissible fine field. Local changes of frames at the site ends are included in the row variations. In the forest the tangent components of the repeated curve are uniformly bounded. Fix an arbitrary unit input spin-color vector at flat links. Project the output at $x$ onto the direction of its periodic derivative using the real part of the spin-color inner product. The resulting derivative has magnitude at least $26/9$, summed over input sites $y$ and free scalar-log coordinates. Truncating both sums at a fixed distance from $x$ loses less than half by the two-sided exponential estimate. In the finitely many remaining terms there is a pair $(e,y)$ and a scalar direction with derivative at least $b>0$ after choosing its sign. The radii and $b$ are independent of $N$. Translate this scalar matrix measurement and its selected edge by coarse translations. [Constant derivative and forest tangent](physical_block_fluctuations.md#2-a-derivative-detected-in-each-test-region)

Around each measurement take a contractible coarse cube of a fixed large radius with a fixed tree rooted at its center. Use its coarse transports to choose the local root-site frames. They depend only on $U$. In these frames the measured quantity is the real matrix element between the specified unit spin-color vectors at $x$ and $y$. Its target formed from $T(U)$ is fixed when conditioning on the coarse links. The scalar log on the selected edge refers to the same local color frame at its initial root. Small coarse plaquettes in this cube make all its tree-gauge coarse links close to the identity because each edge plus tree paths bounds a fixed finite plaquette filling. Small $|u_e|$ for the free fine edges then makes all fine links close to the identity in the interior, since each is $G_e R_e$, a fixed last link, or a tree identity.

In a sufficiently large such cube, sufficiently small fixed bounds on these coarse plaquettes and fine logs ensure that the selected derivative of the measurement is at least $b/2$. To justify the derivative comparison across general exterior fields, use the flat polar frame on the interior where the local links are small. Multiply its isometry from the flat bundle into the physical one by a smooth cutoff equal to one near $x,y,e$, supported inside this cube. Between these local regions, the difference of the physical and flat resolvents is bounded by $C_7(\delta+e^{-\lambda' R})$ in these frames, where $\delta$ bounds the interior fine logs and $R$ is their distance to the cutoff annulus. Indeed the resolvent identity of §2 with this cutoff map has coefficient $C_8\delta$ in the interior (including the connection derivative of the polar frame) and bounded coefficients in the annulus, including the cutoff gradient and the finite-range averaging commutator. Outside its range the coefficients vanish. In the differentiated formula only the values of these localized inverses between the measurement and insertion neighborhoods occur. The edge derivatives of the local connection, vertex frames and radial rows there differ from their flat values by $C_9\delta$, by smoothness through two link derivatives in the local polar frame. One can use this frame on that neighborhood throughout the edge variation and extend a local identification to the rest by the polar map between nearby field projectors, agreeing with the original identification outside a fixed enlargement of the edge. To obtain such an agreement on the overlap, the change between the two identifications is close to identity at small variation and its matrix logarithm can be multiplied by a fixed spatial cutoff. Differentiating the cutoff change produces only a bounded local commutator and the matching endpoint frame derivatives. Equivalently all terms involving that infinitesimal frame change cancel in the derivative of the site matrix. The log coordinate variation of $G_eR_e$ also tends to the same flat Pauli variation since the local $R_e$ is near identity. First increase the cube radius and then decrease the local bounds to obtain $b/2$. This proof uses the gap on the whole fine field and local flat charts only where tested.

Pack $n\ge c_* V_c$ disjoint enlarged cubes at sufficiently large fixed separations, for all sufficiently large tori. For a fixed measurement the sum of its absolute derivatives in the selected scalar coordinates of the other cubes is at most $b/4$ by the exponential estimate. Local coarse frames introduce only unitary matrices independent of the selected coordinates. On the action event $S_g\le H_A V_cg^2$, §1 bounds the number of cubes violating one of the local plaquette or log thresholds by $C_{10}H_A V_cg^2$. Across the disjoint boxes each violation costs a separate fixed positive amount in the left side of the first inequality of §1. This number is at most $n/4$ for sufficiently large $N$. The probability of the excluded action event is at most $e^{-(A+4)V_c}$ for large fixed $H_A$.

For any chosen $j$ good boxes condition under $\nu_g$ on the coarse links and all but the $j$ selected scalar log coordinates. In each chosen box rotate the fine log coordinates by its coarse tree frame first. Their conditional one-coordinate densities are bounded by $C_{11}/g$. For two points at which all $j$ measurements lie within $rg$ of their targets, interpolate the selected coordinates by straight segments. The coarse frames and targets are fixed. The small log balls are convex and every changed fine plaquette stays admissible inside a good box when its threshold was chosen sufficiently small. Interpolate only between points that meet the good-box conditions. Along the segment the diagonal derivative is at least $b/2$ and each off-diagonal row sum is at most $b/4$. In a row of largest coordinate displacement this bounds the displacement by $8rg/b$. The slice volume is at most $(8rg/b)^j$, so its physical probability is at most $e^{C_K V_c}(C_{12}r)^j$. [Simultaneous scalar-coordinate bound](physical_block_fluctuations.md#3-a-simultaneous-bound-for-many-response-measurements)

The measured site pairs have distinct rows. The sum of their squared deviations from target is at most $\|D-T(U)\|_{\rm HS}^2$, by the unit spin-color test norms and frame unitarity. If this latter norm squared is at most $n r^2g^2/4$, at most $n/4$ centers fail the scalar target test. Apart from the excluded action event at least $n/2$ boxes are then good and satisfy the target test. The preceding probability bound, summed over selections, is at most $e^{C_K V_c}2^n(C_{12}r)^{n/2}$. Take $r$ small using $c_*$ to prove the claimed lower tail. This estimate keeps $T(U)$ fixed under every varied fine link.

Finally set $T(U)=\mathbb E_\mu[D\mid U]$. Except on a set of projected probability at most $2e^{-(A+2)V_c}$, the conditional probability of the lower-tail event is at most $1/2$, by Markov's inequality. On its complement the conditional variance trace is at least $b_{K,A} V_cg^2/2$. Combining with §2 proves the theorem. The assertion about the optimal predictor is orthogonal projection in the finite matrix $L^2(\mu)$ space. In the charge-zero lifted law, applying the fixed-field Ginsparg–Wilson identity before conditioning identifies this same trace with the contracted quartic in the [coarse axial Ward equation](physical_gluino_block.md#3-the-four-gluino-coefficient-forced-by-gauge-fluctuations).

## 4. A comparison with the independently defined coarse gauge measure

Fix a function $f$ holomorphic on a neighborhood of $[-2,2]$ and real on that interval. On a fixed physical torus of side $\ell$, take $a=\ell/N$ with $N\in9\mathbb N$. Use $D$ of the three-to-one fine block and the independently constructed one-cell Dirac matrix $D_{3a}$ of the original regulator at spacing $3a$, both on $V_c$ sites. Let $\mu_a,\mu_{3a}$ denote their respective original source-free massless gauge probabilities, using bare couplings squared $K/\log N$ and $K/\log(N/3)$. Then
$$
\left|\frac1{V_c}\mathbb E_{\mu_a}\operatorname{Tr}f(\gamma_5D)
      -\frac1{V_c}\mathbb E_{\mu_{3a}}\operatorname{Tr}f(\gamma_5D_{3a})\right|
\le C_{K,f}\left[\frac1{\log N}+\frac1{\log(N/3)}\right].
$$
Both normalized traces converge in mean absolute difference to the same free cell spectral integral. This includes $f(t)=\exp(-s t^2)$ for each fixed $s>0$ in coarse cell units. The corresponding physical heat time is $s(3a)^2$.

**A bound at each root.** In either construction $H=\gamma_5D$ denotes the corresponding Hermitian site matrix, of norm at most two. For $H_0$ at flat links, write $F_x(U_f)=\operatorname{tr}_{\rm spin,color} f(H)(x,x)$ and $F_x(\mathbf1)$ for its vacuum value. Changing the gauge links changes this trace by at most
$$
|F_x(U_f)-F_x(U'_f)|
\le C_f\sum_{\substack{e\\\text{input edges}}}e^{-\lambda_f d(x,e)}
       \|U_{f,e}-U'_{f,e}\|.
$$
For the three-cell average this follows from §2. For the one-cell average the identical bundle-map proof uses the one-cell radial gap. To pass to $f$, use its contour integral on a fixed contour in its holomorphy domain enclosing $[-2,2]$. For a one-Lipschitz $\phi$, absolute row and column sums bound $\|e^{t\phi}H e^{-t\phi}-H\|$ by $C|t|$ for small real $t$. Choose $t$ using the fixed contour distance and invert by a Neumann series. Insert the difference of $H$ between the two resolvents, take the diagonal and sum their exponential kernels. This proves the displayed bound.

In a fixed small sup-norm chart about identity put $U_{f,e}=\exp u_e$. For any two scalar Pauli log coordinates on edges $e,e'$, there is also the uniform bound
$$
|\partial_{e'}\partial_e F_x|\le C_f e^{-\lambda_f[d(x,e)+d(x,e')]} .
$$
Indeed, differentiate the contour resolvent twice. In differentiating $D$ use the site rows and the lifted continuum inverse. A link derivative inserts a bounded operator near its edge between two inverses, or differentiates a local row at an end. Two derivatives insert either two such factors or a local second derivative supported near both edges, which vanishes when their fixed neighborhoods are disjoint. The near-flat polar chart makes the continuum first-order symbol fixed. Each resulting diagonal term is a chain from $x$ visiting both edges and returning to $x$, with a fixed number of exponentially decaying local inverse blocks or site resolvents. The total distance bounds half the sum of the two displayed distances up to the fixed ranges. Retain half the exponent to sum intermediate boxes, decreasing $\lambda_f$ once. Taking the finite spin-color trace proves the bound. At $u=0$ each first derivative of $F_x$ is a color-invariant linear functional on the adjoint tangent of a single link and therefore vanishes.

Choose a separate fine tree gauge rooted at each tested coarse site $x$. Write $H_e^{(x)}$ for the fundamental link in this frame. To apply the second derivative bound on a chart, keep each link with $\|1-H_e^{(x)}\|\le\delta$ and replace every other link by identity. Choose fixed $\delta>0$ so all retained logs and the radial segment scaling them to zero lie inside the small chart and fine admissibility. The difference of the link from its replacement is at most $\delta^{-1}\|1-H_e^{(x)}\|^2$. Apply the first derivative-free comparison bound to this replacement, then use Taylor's formula from the vacuum on the small chart. The summed second derivative is bounded using $2|u_e||u_{e'}|\le |u_e|^2+|u_{e'}|^2$, the exponential summability, and $|u_e|\le C\|1-H_e^{(x)}\|$ on the retained logs. Thus, for every fine field irrespective of charge,
$$
|F_x(U_f)-F_x(\mathbf1)|\le
C_f\sum_{\substack{e\\\text{input edges}}}e^{-\lambda_f d(x,e)}\|1-H_e^{(x)}\|^2 .
$$
The site trace is gauge invariant, so choosing these frames separately does not alter the test.

**Summing the tree loops.** Use coordinate-ordered root paths in centered integer representatives of the fine torus. For an edge at distance $r$ from $x$ that does not wrap these representatives, the path to its start, the edge, and the reversed path to its end form a closed word of length at most $C(1+r)$. Distances here may be in coarse units since a coarse cell is at most three input cells wide. Sorting the word gives at most $C(1+r)^2$ plaquettes within distance $C(1+r)$ of $x$, counted with multiplicity. Therefore $\|1-H_e^{(x)}\|^2$ is at most $C(1+r)^2$ times the sum of the squared deviations of those plaquettes with multiplicity. Edges wrapping the representatives have $r$ at least a fixed fraction of the period, and $\|1-H_e^{(x)}\|\le2$. In an integer distance shell the number of roots near a specified plaquette, the number of edges per root, and each filling multiplicity are bounded by fixed powers of $1+r$. Their product is summable against the exponential. Summing over $x$ and using input plaquette coercivity gives
$$
\frac{1}{V_c}\sum_{\substack{x\\\text{coarse sites}}}|F_x(U_f)-F_x(\mathbf1)|
\le C_f\left[\frac{S_g(U_f)}{V_c}+e^{-\lambda_f' N}\right].
$$
For the independently generated field, $U_f$ on the right denotes that input field at $3a$, with its own unit-coupling action. Its period is $N/3$, which only changes $\lambda_f'$ by a fixed factor. The action mean per input site is bounded by $C_K$ times its squared coupling under either original gauge probability, with 81 input sites per output site in the first measure and one in the second. The two vacuum matrices coincide by $L^2$ dilation and the identical output-cell weights. Taking expectations now proves the comparison. [Original action moment](sector_mass_matching.md) · [Free blocked Dirac symbol](blocked_gluino.md)

The flat matrix is translation invariant. Its symbol $D_0(p)$ at coarse cell momentum $p$ comes from the free Bloch Schur complement with the same smooth radial weights. The free gap and exponential locality give a continuous periodic symbol. Periodization of the infinite-volume gapped inverse gives the periodic inverse by its defining equation and uniqueness, so each finite torus samples the symbol at its allowed momenta. Thus the common limiting value is
$$
\frac{1}{(2\pi)^4}\int_{[-\pi,\pi]^4}
\operatorname{tr}_{\rm spin,color} f(\gamma_5D_0(p))\,\mathrm d^4p .
$$
This is a gauge-invariant ultraviolet spectral observable. The estimate allows a fixed holomorphy contour and a fixed bound on $f$ there. A cutoff-independent *physical* inverse Dirac operator or a supercurrent test with physical separations requires separate infrared bounds.

For the conditional mean $T(U)$ the centering error of this spectral test satisfies
$$
\left|\mathbb E_\mu[\operatorname{Tr}f(H)\mid U]
-\operatorname{Tr}f(\gamma_5 T(U))\right|
\le \tfrac12\sup_{[-2,2]}|f''|\,\mathbb E_\mu[\|D-T(U)\|_{\rm HS}^2\mid U] .
$$
In eigenbases of $H$ and $\gamma_5 T(U)$, sum the scalar Taylor remainder $f(s)-f(t)-f'(t)(s-t)$ with weights given by the squared basis overlaps. The sums of the linear and squared differences give respectively $\operatorname{Tr}[f'(\gamma_5T)(H-\gamma_5T)]$ and $\|H-\gamma_5T\|_{\rm HS}^2$. Conditional expectation kills the linear term. For $f(t)=t^2$ the centering error before taking the absolute value is exactly the variance trace bounded above and below in the theorem.
