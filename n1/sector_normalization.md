# Gauge integration in charge zero and charge one

Fix the physical periodic four-torus of side $\ell$. Let $N\in3\mathbb N$, $V=N^4$, $a=\ell/N$, and $g>0$ be the number of sites per axis, the site count, the physical spacing, and the bare coupling. Use the sufficiently small fixed fundamental threshold in the [global plaquette estimate](plaquette_coercivity.md), zero theta angles and zero gluino mass. Write $Z_0(g)$ for the unnormalized source-free integral; its weight vanishes outside charge zero. For the two nonnegative disjoint physical profiles in the [chiral-pair theorem](chiral_pair.md), the corresponding charge-one integral in lattice mass units is $a^{-2}Z_0(g)\langle O_a(f)O_a(h)\rangle_{g,0}$.

There are $b,B,C>0$, independent of $N,g$, for which the following inequalities hold on all sufficiently fine lattices and $0<g\le g_0$. Constants in the charge-one lower bound may also depend on $\ell,f,h$ and one fixed smooth connection.

$$
\begin{aligned}
 (bg)^{9V+3}(g/N)^{60}
 &\le Z_0(g)\le (Bg)^{9V-9},\\
 (bg)^{9V+3}e^{-C/g^2}
 &\le a^{-2}Z_0(g)\langle O_a(f)O_a(h)\rangle_{g,0}
 \le (Bg)^{9V-9} e^{-4\pi^2/g^2}.
\end{aligned}
$$

## 1. Independent plaquette variables for the Haar integral

A rooted spanning tree on the periodic lattice has $V-1$ edges. Fixing its links to one leaves $3V+1$ independent Haar links. Indeed the original tree variables can be replaced successively by their rooted path products, with unit Haar Jacobian. Rotating the other edges at their endpoints is a Haar translation in each independent variable. The rooted site rotations integrate to one for a gauge-invariant integrand. The residual common rotation at the root can be left unquotiented.

Among the remaining variables one can use $3(V-1)$ actual elementary plaquettes and four cycle links as independent Haar variables. The construction in dimension $d$ is recursive, starting with a circle with one closing link. In the last coordinate, called $t$, use all nonwrapping vertical edges for the tree and join the vertical columns by the lower-dimensional tree at $t=0$. If there are $M$ sites in a slice and $n$ layers, retain the following plaquettes.

- At each $0\le t<n-1$, take one vertical plaquette over every positive horizontal edge on that layer. Once the links on the layer below are known, these determine every horizontal link on the next layer. With the vertical tree links fixed to one, the plaquette is the lower horizontal link times the inverse upper one.
- Each column has one vertical closing link. Keep the closing link of the root column. At $t=n-1$ take the vertical plaquettes above the $M-1$ edges of the horizontal tree at $t=0$. Starting at the root, each determines the closing link of one new column by left and right translation and, if needed, inversion.
- At $t=0$ retain the recursively chosen horizontal plaquettes and cycle links.

The reconstruction order is the base slice, the horizontal layers in increasing $t$, and then the closing links along the horizontal tree. Every new variable has Haar Jacobian one, even when the link products do not commute. The count is $(d-1)(n-1)M+(M-1)+(d-2)(M-1)=(d-1)(nM-1)$. In four dimensions this gives $3(V-1)$ plaquettes and four unconstrained group elements. Products of the constrained plaquette weights may now be integrated with the other elementary plaquettes dropped in an upper bound. [Exact noncommuting reconstruction](sector_normalization.py)

## 2. Matching powers of the coupling in the two upper bounds

At zero mass the unnormalized gluino weight is bounded by $e^{CV}$ throughout the admissible region. For two physical mass insertions, after division by $a^2$, the four-zero-mode coefficient is bounded by the same exponential. The first bound follows from the finite site Pfaffian and gapped heat factor. For the second, the product of the two Grams has polarized Pfaffian coefficient at most one for the stated profiles, and the four-zero-mode prime weight is bounded by $e^{CV}$. On its support $S_g\ge8\pi^2$. [Chiral insertion and heat estimate, §§2–3](chiral_pair.md)

The unit-coupling action bounds $c$ times the sum of squared distances of all plaquettes from one. In the source-free integral retain only the independent plaquettes of §1. In the chiral integral first use half the action for $e^{-4\pi^2/g^2}$ and use the other half for the independent plaquettes. Extend the resulting positive bounds to all Haar variables. For each of the selected plaquettes the class angle $\theta\in[0,\pi]$ gives the integral

$$
 \frac2\pi\int_0^\pi \sin^2\theta\,
 e^{-4c\sin^2(\theta/2)/g^2}\,\mathrm d\theta\le C_c g^3 .
$$

Here $c>0$ may include the factor $1/2$. Use $\sin(\theta/2)\ge\theta/\pi$ and $\sin^2\theta\le\theta^2$, then integrate the upper Gaussian on the positive real axis. Absorbing $e^{CV}$ into the volume-independent constant inside $(Bg)^{9V-9}$ proves both upper bounds.

## 3. The source-free lower bound in tree coordinates

The coordinate tree in §1 has root paths of length at most $4(N-1)$. Take the three constant Pauli link rotations of size $t=cg/N$ from the [massless partition estimate](massless_partition_bound.md). Their normalized site Pfaffian is at least $e^{-CV}t^6$. After tree gauge fixing, each free link is a product of at most $8(N-1)+1$ original links or inverses; hence each is within $C g$ of one. On the cube of half-width $g$ in the $3(3V+1)=9V+3$ real free log coordinates around this center one has $S_g\le CVg^2$ and all plaquettes are strictly admissible for small enough $g_0$.

On each complex radius of this cube the finite site Pfaffian is holomorphic on $|z|\le3$ with modulus at most $e^{CV}$. The positive real radial integral on $[1/2,1]$ is at least $e^{-C'V}t^{60}$ by the one-variable interpolation inequality in the massless partition proof. The gapped factor and the product of Haar coordinate Jacobians are bounded below by $e^{-C'V}$. Integrating the cube with radial density $(9V+3)r^{9V+2}$ costs at most another exponential in $V$ in the lower bound. This proves the first lower inequality.

## 4. A lower trial integral for the saturated charge-one numerator

Take the fixed smooth charge-one connection $A$ with exactly four complex gluino zero modes, all in the same chirality, constructed by [gluing and sampling](charge_one_background.md). At its sampled links, both Gram matrices for the chosen profiles have a smallest eigenvalue bounded below by a positive constant for all sufficiently large $N$. The unit-coupling action there is bounded independently of $N$. We need a quantitative lower bound on the primed gluino weight at this center.

In physical units the reconstructed Dirac operator differs, under a unitary bundle identification, from $\not D_A$ by a bounded term of norm at most $C_Aa$. Its nonzero singular values have a uniform positive gap for large $N$. Their count below $R$ is at most $C_A(1+R)^4$ for $R\ge0$. For the fixed $A$ this follows by bounding the heat trace at time $(1+R)^{-2}$ by $C_A(1+R)^4$ using the local heat parametrix; bounded perturbation and the singular-value min–max inequality transfer the count. Let $H(t)$ be the full squared-Dirac heat trace in the unit-cell coordinates. The physical eigenvalues are multiplied by $a$ in those coordinates. Integrating the counting bound against the Gaussian and using the physical gap at $a^2t\ge1$ gives, for $a\le1$,

$$
 H(t)-4\le
 \begin{cases}
 C_Aa^{-4}t^{-2},&1\le t\le a^{-2},\\
 C_Ae^{-\delta_A^2(a^2t-1)},&t\ge a^{-2},
 \end{cases}
$$

for some $\delta_A>0$. In the second line use the heat trace above the kernel at $t=a^{-2}$ and its spectral gap afterwards. The integral of $(H(t)-4)/t$ on $[1,\infty)$ is bounded by $C_A V$. The subtracted short-time integral has absolute value at most $CV$. Removing the four zero modes by the positive-mass limit contributes a fixed finite additive constant to the logarithm. Thus the dimensionless prime weight $\lim_{m\downarrow0}m^{-2}\mathcal W(\not D+m)$ is bounded below by $e^{-C_AV}$. [Proper-time normalization](fermion_refinement.md)

Use §1 to put the sampled links in tree gauge. Vary each free link by left multiplication by the exponential of a Pauli vector with components in $[-g,g]$. On this cube all plaquette distances are bounded by $C_Aa^2+Cg$. Every point is in the original charge-one component for $N$ large and $g_0$ small, by the same bound along the cube radii. Global plaquette comparison now gives

$$
 S_g\le C_A+C Vg^2 .
$$

The coefficient after removing $a^2$, the gauge exponential and the gapped factor $\mathcal W(L)$ is a finite sum of the site Pfaffian minors including the source contact. At the trial center it is at least $e^{-C_AV}$, by the prime bound, the Gram bounds, the positive orientation and $\mathcal W(L)\le e^{CV}$. It is nonnegative throughout the real cube, also where extra zero modes kill the insertion. These assertions follow from Witten's zero-mode prescription applied before integrating the fundamental links. [Witten, §2.3, Eqs. (28)–(30)](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Finite site source formula](fermion_refinement.md)

For the radial interpolation the same coefficient is holomorphic and bounded by $e^{C V}$ on $|z|\le3$, uniformly in the tree-gauged centers just used. Here is the extension on a possibly nontrivial bundle. In each cell the inputs occur in finitely many products in Craig's polar maps, spatial weight multiplications and contour resolvents. On the real admissible slice all their matrix inverses and spectral contours have a common margin. Along a link radius continue a real adjoint by the holomorphic matrix obtained from $M(\bar z)^\dagger$; all local matrices and their first spatial derivatives change by at most $C|z|g$ in operator norm. The contour projection onto the complexified color space then differs from the center projection by the same bound, including its first spatial derivatives. Local bounds are uniform on the cover. The polar identification between the two nearby image projections on the real slice extends holomorphically. For projections $P_0,P_z$ it is given on $\operatorname{im}P_0$ by $P_zP_0(P_0P_zP_0)^{-1/2}$, with the inverse square root restricted to $\operatorname{im}P_0$. This identifies the whole bundle with that at the center, without choosing a global frame. In these identifications the Dirac connection changes by bounded multiplication of norm $C|z|g$. The covariant average and its continued adjoint change by the same bound by finite support, the radial transport equation and bounded overlap. The fine operator $L=\not D+2B^\dagger B$ has a uniform inverse at the real center, so a Neumann series supplies its continued inverse. The site Schur matrix $2\mathbf1-4BL^{-1}B^\dagger$ consequently has bounded norm on the disk. [Craig, Appendix A, Eqs. (144)–(153)](https://arxiv.org/html/2610.09093v1#A1.SS2) · [Gapped block and source minors](fermion_refinement.md)

A Pfaffian minor of a bounded matrix on $12V$ spin-color site components costs at most $e^{CV}$ by its determinant square. Contracting four site sources sums at most a polynomial in $V$ times such minors, with bounded source and contact coefficients. This proves the required holomorphic bound. The radial interpolation of §3 now costs $e^{-C_AV}$ at the charge-one center. Integrating the cube with its $9V+3$ real coordinates, the bounded Haar Jacobians, the gapped factor and the gauge exponent proves the second lower inequality.

## 5. The remaining relative normalization

Taking the logarithm of the ratio of the two integrals gives

$$
-\frac{C}{g^2}-C V+12\log g
\ \le\
\log\!\left(\frac{\langle O_a(f)O_a(h)\rangle_{g,0}}{a^2}\right)
\ \le\
-\frac{4\pi^2}{g^2}+C V+72|\log g|+60\log N
$$

for $g_0\le1$, enlarging $C$ if necessary. Along $g^2=K/\log N$ with fixed $K>0$, each unnormalized integral in the theorem has the same limit of its scaled logarithm:

$$
\lim_{N\to\infty}\frac{\log Z_0(g)}{V\log\log N}
=\lim_{N\to\infty}
\frac{\log\!\big(a^{-2}Z_0(g)\langle O_a(f)O_a(h)\rangle_{g,0}\big)}
     {V\log\log N}
=-\tfrac92 .
$$

The power $9V$ comes from local gauge integration and cancels in the ratio. The remaining $CV$ error does not control the finite renormalized correlation on the logarithmic trajectory. If instead $g^{-2}/V\to\infty$ then the upper bound forces the separated bare correlation divided by $a^2$ to vanish.

The same comparison bounds actual gauge-link fluctuations. Jensen's inequality applied to $\langle e^{S_g/(2g^2)}\rangle_{g,0}=Z_0(\sqrt2g)/Z_0(g)$ gives

$$
 \frac{\langle S_g\rangle_{g,0}}{2g^2}
 \le CV+72|\log g|+60\log N .
$$

Translation invariance and plaquette coercivity therefore bound the expectation of $\|1-U(p)\|^2$ on each specified plaquette by $C g^2[1+(|\log g|+\log N)/V]$. For the ordered projection of a $b$-by-$b$ square of fine plaquettes (here $b$ is an integer side length), its boundary is the product of $b^2$ transported elementary plaquettes. Unitarity and Cauchy–Schwarz bound the expected squared distance of its boundary holonomy from one by $C b^4g^2[1+(|\log g|+\log N)/V]$. At $g^2=K/\log N$ the probability that this square violates the fixed coarse plaquette threshold tends to zero whenever $b^4/\log N\to0$. This includes each specified plaquette of the physical three-to-one projection even though its violation has strictly positive probability at every spacing in the even-coarse-period example. [Physical Haar comparison](gauge_spacing.md)
