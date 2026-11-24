# Almost parallel adjoint color in a physical box

Use the original periodic massless $SU(2)$ measure $\mu_N$ at $V=N^4$, $N\in3\mathbb N$ and $g^2=K/\log N$, with $K>0$ fixed. In a cube of $m=\lfloor\rho N\rfloor$ vertices per axis, $0<\rho<1$, use all positive internal edges. Their number is $e=4(m-1)m^3$ and the vertex count is $v=m^4$. One may also use the whole periodic torus, with $\rho=1$, $m=N$, $e=4V$ and $v=V$.

Let $E_N(\delta)$ be the event that one can choose a real Pauli color unit vector $n_x$ at every vertex in the box such that

$$
\frac1e\sum_{\substack{(x,y)\\\mathrm{internal\ edges}}}
 |n_x-\operatorname{Ad}U_{xy}\,n_y|^2\le\delta^2 .
$$

The norm is the original invariant color metric. The minimum over the unit spheres is continuous in the links. The event is gauge invariant and allows arbitrary Abelian flux and arbitrary exterior links. For every sequence $0<\delta_N<g$ with $\delta_N/g\to0$,

$$
\boxed{\displaystyle
\lim_{N\to\infty}
 \frac{\log\mu_N(E_N(\delta_N))}
      {V\log(g/\delta_N)}=-6\rho^4 .}
$$

The same limit holds with $\mu_N(E_N(\delta_N))$ replaced by

$$
\mathbb E_{\mu_N}\!\left[
 \mathbf1_{E_N(\delta_N)}
 \left(1+\sup_{0<t\le\infty}\|\mathcal I_{<t}(f,h)\|\right)\right],
$$

where $\mathcal I_{<t}$ is the original separated supercurrent force after Bianchi with both curvature rows and cutoff $t$ in torus units. The smooth physical profiles $f,h$ are fixed. The supremum may be taken on a countable dense set of thresholds together with infinity by the discrete spectrum and the existence of the full pairing. For every $D>0$ there is also $c_{K,\rho,D}>0$ such that this expectation at $\delta=c_{K,\rho,D}g$ is at most $e^{-DV}$ for all sufficiently large $N$. In particular these estimates bound the absolute contribution from $E_N(\delta)$ even on exteriors where a specified resampling leaves a small quartet. They apply when the box lies inside just one of the two physical test regions. [Two-source pairing](separated_gluino_spectrum.md#4-moving-the-curvature-derivative-onto-the-physical-test) · [Resampling event](infrared_gluino_sources.md#7-removal-of-a-polynomial-infrared-window-in-the-separated-ward-insertion)

## 1. Independent plaquettes along a column

Use the rooted tree with all nonclosing vertical edges in direction four fixed to one. Among its independent Haar coordinates are the three vertical plaquettes over the three positive horizontal edges at each spatial vertex of every nonclosing layer. Their matrices are based at the lower vertex, in the common tree frames. This is important when testing several plaquettes with the same color. By translating the box, use layers $0,\ldots,m-1$. Fix an integer $L\ge1$ and group the lower vertices in each column into disjoint strings of $L$ successive levels. Use the $(m-1)^3$ spatial anchors away from the upper three faces and discard at most $L-1$ levels in each column. This gives

$$
b_N=(m-1)^3\lfloor(m-1)/L\rfloor
$$

disjoint groups of $3L$ independent plaquette variables. This count also applies on the full periodic torus by omitting its seams in the upper estimate. [Rooted Haar change of variables](sector_normalization.md#1-independent-plaquette-variables-for-the-haar-integral)

For a realization of the unit vectors in the event, the angle error in transporting $n_x$ around a plaquette, measured by Euclidean chord length, is bounded by the sum of its four edge errors by unitarity. The sum of their squared plaquette errors is at most a constant times $e\delta^2$ since the edge incidences are bounded. Down a vertical tree line the difference between the color at a level and the color at the first level is bounded by the sum of the intervening edge errors. Squaring, summing over $L$ levels, and using Cauchy–Schwarz costs at most $L^2$ times the sum of their squares. Replacing the test of each plaquette by the color at the first level costs at most twice this color difference in chord norm.

For a selected admissible plaquette write $U(p)=\cos\theta\,\mathbf1-\mathrm i\sin\theta\,\sigma\cdot u$ in the Pauli matrices, with unit $u$ and $0\le\theta<\pi/2$. The vector $p_j=2\sin\theta\,u$ for this plaquette, labelled $j$ inside its group, satisfies $|(\operatorname{Ad}U(p)-1)n|=|p_j\times n|$ exactly. Zero angle gives $p_j=0$. The preceding estimate implies

$$
\sum_{\substack{\text{selected column groups}}}
 \ \min_{|n|=1}\ \sum_{\substack{j\\\mathrm{plaquettes\ in\ group}}}
       |(p_j/g)\times n|^2
 \ \le C L^2 e(\delta/g)^2 .
$$

## 2. Cost of a common color direction

By plaquette coercivity, retain $e^{-c\|1-U(p)\|^2/g^2}$ on every one of the $3(V-1)$ independent Haar plaquettes in the gauge exponential. Normalize each to a probability and keep independent Haar on the four cycles. Each one-plaquette normalization lies between $c' g^3$ and $C'g^3$. For any selected plaquette restricted to admissible angles, the resulting law of $q_j=p_j/g$ has density bounded by $C e^{-c'|q_j|^2}$ in three-dimensional Pauli Lebesgue measure. This follows from the smooth coordinate $2\sin\theta\,u$ on the admissible chart, the bounded Haar Jacobian there, and $4\sin^2(\theta/2)\ge\sin^2\theta$. The unrestricted coordinates can be integrated out. [Global coercivity](plaquette_coercivity.md) · [One-plaquette comparison](plaquette_distribution.md#1-entropy-of-a-specified-plaquette)

For one group let $y$ be the minimum of the sum of its squared cross products in §1, and choose a minimizing direction $n$. Among the nonzero $q_i$, choose an index $i$ such that the squared sine of its angle to $n$ is at most $y/\sum_j |q_j|^2$, with the sum over this group. Such an index exists by averaging with weights $|q_j|^2$. Write $\widehat q_i=q_i/|q_i|$. The norm of the difference of the two perpendicular plane projections for $n$ and $\widehat q_i$ is their angle sine. Therefore

$$
 \sum_{\substack{j\ne i\\\mathrm{plaquettes\ in\ group}}}|q_j\times\widehat q_i|^2\le4y .
$$

The case that all vectors vanish has zero Lebesgue measure. For $u_0\ge1$ bound $e^{-u_0 y}$ by the sum of the $3L$ exponentials of $-u_0/4$ times the left side for each possible anchor $i$. For every remaining vector integrate its two coordinates perpendicular to $\widehat q_i$ against the Gaussian bound. Each costs at most $C/(1+u_0)$ together; its parallel coordinate and the anchor integral cost bounded constants. The one-group integral on the selected admissible plaquettes is at most $3L\,C^{3L}(1+u_0)^{-(3L-1)}$.

The massless Majorana weight $\mathcal W$ and $\mathcal W/s^2$ are both at most $e^{CV}$ at invertible fields, with $s$ the least gluino energy in cell units. The second estimate retains the lowest quaternionic quartet in the long-time heat integral. Thus $\mathcal W/s\le e^{CV}$ directly **before** the Haar integration. The product of the two physical curvature row norms is at most $C_{f,h,\ell}S_g\le C_{f,h,\ell}V$ and the physical inverse, even with the cutoff, has norm at most $\ell/(Ns)$ on this support. These factors multiply the upper Haar comparison by at most $e^{C_{f,h,\ell}V}$. Dividing by the original massless partition bound $(cg)^{9V+3}(g/N)^{60}$ and including all independent-plaquette normalizations leaves at most $e^{C_KV}$, allowing dependence on the fixed tests. [Quartet weight](separated_gluino_spectrum.md#3-the-massless-probability-at-the-lower-end-of-the-window) · [Partition normalization](sector_normalization.md)

Use $u_0=(g/\delta)^2$ and the last estimate of §1 in the exponential Markov inequality. For each fixed $L$ this gives

$$
\mathbb E_{\mu_N}\!\left[\mathbf1_{E_N(\delta)}
 \left(1+\sup_{0<t\le\infty}\|\mathcal I_{<t}(f,h)\|\right)\right]
\le e^{C_{K,L,f,h,\ell}V}(\delta/g)^{\,2(3L-1)b_N},\qquad 0<\delta\le g .
$$

For fixed $L$, $2(3L-1)b_N/V\to(6-2/L)\rho^4$. Divide the logarithm by $V\log(g/\delta_N)$, take the upper limit and then send $L$ to infinity. Taking $L=1$ and $\delta/g$ a sufficiently small fixed constant also proves the stated exponential bound for any $D$. The fixed test norm prefactor is polynomial in $N$ and can be absorbed for large $N$ after choosing $c_{K,\rho,D}$.

## 3. Lower bound in the original massless law

Choose a spanning tree containing a tree of the box. This leaves exactly $e-v+1$ free internal edges. For the whole torus use any rooted spanning tree. On every positively oriented edge put the seed log $H_e=\tau T_\mu$ in directions $\mu=1,2,3$ and zero in direction four, with $\tau=c_0\min(\delta,g/N)$ for a small constant $c_0>0$. Fix the tree links at $\exp H_e$ and take free links $\exp(H_e+z\xi_e)$ for $1/2\le z\le1$. In the box allow the $T_3$ coefficient of each free $\xi_e$ a width $c_1g$ and its two perpendicular coefficients a width $c_0\delta$; on all other free edges use width $c_1g$ in every direction. Widths here are half-widths of the symmetric intervals. Choosing $c_0$ small ensures that the constant trial $n_x=T_3$ has error at most $\delta$ on each internal edge. Indeed the pure $T_3$ exponential fixes it and the unitary exponential is Lipschitz in the skew logarithm. Product Haar on the free links with any fixed tree prescription integrates every gauge-invariant function to its original Haar integral. This applies separately at each fixed $z$.

All link logs on the real trial have norm at most $C g$. The action costs at most $e^{C V}$ in the inverse Boltzmann factor and the gapped gluino heat weight is at least $e^{-CV}$. At $z=0$ the positive normalized site Pfaffian is at least $e^{-CV}\tau^6$. The uniform constant-link seed proof applies at every $0<\tau\le c g/N$: the complementary Fourier modes keep at least half their respective vacuum singular values, and the three constant quartets give the sixth power. The normalized site Pfaffian is holomorphic with modulus at most $e^{CV}$ on $|z|\le3$ on each such radius. Its integral over the real interval is therefore at least $e^{-C'V}\tau^{60}$ by the radial interpolation inequality and positivity. [Seed and Pfaffian interpolation](massless_partition_bound.md#2-a-holomorphic-site-pfaffian-on-radial-lines-of-link-logarithms)

For the free variables the real Haar Jacobian, including $z^{9V+3}$, is bounded below by $e^{-CV}$ times the Pauli Lebesgue density. Average over the real $z$ interval and divide by $Z_0(g)\le(Cg)^{9V-9}$. The result is

$$
\mu_N(E_N(\delta))\ge e^{-C_KV}g^{12}\tau^{60}
                      (\delta/g)^{2(e-v+1)} .
$$

Here $2(e-v+1)/V\to6\rho^4$ and $|\log\tau|\le C+\log N+|\log g|+\log(g/\delta)$ for $0<\delta\le g$. This proves the lower limit even when $\delta/g$ decays faster than every inverse power of $N$. The positive weighted expectation dominates the same probability, which finishes both equalities.

## 4. The scalar Laplacian of the physical gluino connection

Let $\lambda_0$ be the lowest eigenvalue of $(\nabla^0)^\dagger\nabla^0$ on real adjoint scalars on the physical torus of side $\ell$, using the actual unshifted connection in the gluino Dirac operator. For fixed $K,f,h,\ell$ and all sufficiently large $N$, with constants independent of $R$,

$$
\begin{aligned}
\mathbb E_{\mu_N}\!\left[\mathbf1_{\ell^2\lambda_0\le R}
 \left(1+\sup_{0<t\le\infty}\|\mathcal I_{<t}(f,h)\|\right)\right]
 &\le \exp\!\left(C_KV-\frac{c_K V\log N}{(1+R)^2}\right),
 &&0\le R\le\sqrt{\log N},\\
\mu_N\{\ell^2\lambda_0\le R\}
 &\ge\exp\!\left(-C_KV-\frac{C_K V\log N}{(1+R)^2}\right),
 &&1\le R\le\sqrt{\log N}.
\end{aligned}
$$

For any fixed $0<R<1$ the lower bound $e^{-C_{K,R}V\log N}$ also holds. The proof tests parallel transport by the reconstructed connection itself. The two holonomies used below can be measured inside a fixed number of cells.

**Two loops with a common moving base point.** At the vacuum, a single positive horizontal edge has nonzero derivative on a component of the unshifted curvature at an interior cell point. The derivative in the three Pauli coordinates is a nonzero real scalar times the color identity, by constant color covariance. For example linearizing the input $A_1(x)=x^4 T_3$ reproduces $F_{41}=T_3$, so one of its finitely many contributing horizontal edges has this property. Place a small rectangle in that $41$ plane where the coefficient has a fixed strict sign. At the vacuum the derivative of the log of its reconstructed holonomy equals, up to orientation, the integral of that curvature derivative over the rectangle, by ordinary Stokes at first order. Repeat this rectangle and its distinguished edge at a disjoint translate beyond the reconstruction range. Join each rectangle to the same interior base point by a stem, traverse it and return on the reversed stem. At the flat reference a change of a stem has zero derivative on the loop holonomy. Moving both loops and their stems together by a sufficiently small $x$ in an open ball leaves both diagonal coefficients bounded away from zero, uniformly on the closure of a smaller ball of positive volume. [Reproduction and horizontal curvature response](electric_curvature.md#1-two-measurements-made-by-varying-one-horizontal-link)

Tile the torus except for $O(N^3)$ cells with fixed-size disjoint cubes, each carrying a translate of this pair in its interior. Keep the two distinguished edges per cube off the base and closing layers of the vertical tree and their adjacent vertical plaquette pairs disjoint across all the edges. This can be done by placing the two patterns at distinct spatial horizontal positions, well inside a sufficiently large fixed cube, then repeating that cube. Use a fixed-width collar to reconstruct the whole cube. The enlarged cubes have bounded overlap, and their collars exclude the distinguished edges of neighboring cubes.

Call a cube good when every plaquette in its enlargement has distance from one at most a small **fixed** $\eta$. Choose a local tree avoiding both distinguished edges. Every tree-frame link in the enlargement then has log norm at most $C\eta$ by finite plaquette fillings. Use the local polar frame obtained by projecting the flat color columns with Craig's cell projector and orthonormalizing. At the common base point the two reconstructed adjoint holonomies have principal rotation vectors in $\mathbb R^3$, meaning that exponentiation of the cross-product operator gives the corresponding rotation. Those vectors and their first link derivatives are smooth in the local logs uniformly in $x$, by the cell construction and the transport equation along fixed-length paths. The derivative with respect to the two distinguished log coordinates is block diagonal with the two nonzero scalar color blocks at the identity. Choose $\eta$ small enough that on the entire convex log box it differs from this vacuum matrix by less than half its least singular value. The inverse Lipschitz estimate along segments bounds the joint Haar volume of preimages by a constant times their six-dimensional output volume. The local tree excludes both varied edges, hence all its frame changes are fixed in this conditional integration.

For any two such small rotations, the condition that they both move the same unit color by chord length at most $\epsilon$ forces their rotation vectors to have perpendicular components of length at most $C\epsilon$ relative to that color. Indeed for a rotation by angle $\theta$ the chord is $2|\sin(\theta/2)|$ times the axis sine. Choose the longer of the two rotation vectors. Relative to its direction the shorter vector then has perpendicular component at most $2C\epsilon$, by the projection estimate of §2. Their lengths are bounded by a fixed constant. Integration in the longer vector, one parallel coordinate of the shorter one, and its two perpendicular coordinates gives volume at most $C\epsilon^2$. Zero vectors are included by continuity or by their zero Lebesgue measure. These bounds are uniform for each allowed common base point.

Replace the two independent vertical plaquette coordinates adjacent to each distinguished edge $H_t$ by $E_{t-1}$ and $E_{t-1}E_t$, with $E_t=H_t H_{t+1}^{-1}$ in the global tree gauge. Holding the product fixed varies just $H_t$. The new coordinates remain independent Haar before weighting. Plaquette coercivity still controls the sum of their squared deviations since $\|1-E_{t-1}E_t\|^2\le2(\|1-E_{t-1}\|^2+\|1-E_t\|^2)$. The normalized Gaussian upper comparison thus gives conditional density at most $C/g^3$ per distinguished edge relative to Haar, independently across them. This argument applies to the positive weight $1+\sup_t\|\mathcal I_{<t}\|$ by the unnormalized bound in §2; the single overall cost is at most $e^{C_KV}$. Consequently for a specified good cube and specified $x$, the two-rotation condition costs at most $C\epsilon^2/g^6$ in the comparison, conditional on the other coordinates. For any selection of cubes the conditional bounds multiply. [Independent edge changes](plaquette_distribution.md#3-lower-bound-for-the-curvature-actually-seen-by-the-gluino)

**A low kinetic energy forces the two-loop condition.** On the event $\ell^2\lambda_0\le R$ normalize a real section $\phi$ on the torus in cell units by

$$
\int|\phi|^2=V,\qquad
\int|\nabla^0\phi|^2\le VR/N^2,\qquad
\int|\phi|^4\le C V(1+R)^2 .
$$

The last inequality follows from $|\mathrm d|\phi||\le|\nabla^0\phi|$ and the scalar $H^1\to L^4$ Sobolev inequality on the unit torus after rescaling. The omitted $O(N^3)$ cells carry at most $CV(1+R)/\sqrt N$ of the squared norm. The sum of the squared masses $(\int_{\rm cube}|\phi|^2)^2$ over the cubes is at most $C V(1+R)^2$ by Cauchy–Schwarz on each fixed cube. Discard cubes carrying mass below a sufficiently small fixed constant; together they carry at most $V/4$. By Cauchy–Schwarz on the remaining masses, at least $c V/(1+R)^2$ cubes then have mass above that constant.

Take $\epsilon=N^{-1/2}$. At most $VR/(N^2\epsilon^2)$ cubes have $\|\nabla^0\phi\|_{L^2(\mathrm{cube})}>\epsilon$. This is smaller than half the preceding lower count uniformly in the stated range of $R$ for large $N$. On every retained cube scalar Poincaré applied to $|\phi|$ gives $\||\phi|-\overline{|\phi|}\|_{L^2}\le C\epsilon$, where the bar is the cube mean. The mass lower bound makes this mean at least a fixed positive constant. On at least three quarters of the small base-point ball $|\phi(x)|$ is therefore bounded below by a fixed constant.

For either piecewise smooth loop with translated path $x+\gamma(u)$, differentiate the section along the path after parallel transport to its start. Integration and Cauchy–Schwarz give

$$
\int_{\rm ball}|(1-\operatorname{Hol}_{x+\gamma})\phi(x)|^2\,\mathrm d^4x
\ \le\ {\rm length}(\gamma)
 \int_\gamma\int_{\rm ball}|\nabla^0\phi(x+y)|^2\,\mathrm d^4x\,|\mathrm dy|
\ \le C\epsilon^2 .
$$

All translates stay inside the cube and the adjoint transport is isometric. This step uses spatial averaging over a positive-volume ball; no trace estimate along an isolated curve is required. A low eigenfunction is smooth at fixed field. By Chebyshev, for a fixed positive fraction of the base points both rotations move the same unit vector $\phi(x)/|\phi(x)|$ by at most $C'\epsilon$. Draw one uniform base point per cube independently. For any specified selection on which the fraction condition holds, its indicator is bounded by a constant to the power of the selection size times the probability that all the sampled conditions hold. Integrating these auxiliary base points retains the conditional Haar upper bound.

If at least $c V/(1+R)^2$ retained cubes are bad, bounded overlap and coercivity imply $S_g\ge c'V\eta^2/(1+R)^2$. Keeping half the action exponential and integrating the remaining Haar comparison gives upper bound $\exp(C_KV-c'V\eta^2/[g^2(1+R)^2])$. Otherwise at least $c''V/(1+R)^2$ good cubes satisfy the fraction condition, after adjusting the constants. Sum over their possible selections at cost at most $2^{CV}$. The probability cost per tested cube is $C/(N g^6)$; for fixed $K$ its log is at most $-\tfrac12\log N$ for large $N$. Both alternatives give the asserted upper bound, including the original absolute Ward weight.

**A trial section in the full Haar integral.** Use §3's real link trial with internal errors at most $\delta=c_0'\sqrt R/N$ from links in the common $T_3$ subgroup. For bounded $R>0$ one can take the entire torus. The exactly Abelian reference has a parallel unit neutral color for Craig's adjoint connection, even when the Abelian links fluctuate. In local polar frames on the trial cube the true connection differs by at most $C\delta$ in cell units from this reference. The constants are uniform since all link logs are small, the reference preserves the same neutral line, and the cell map uses a fixed finite stencil with bounded first link derivatives including one spatial derivative. In a fixed global vertex trivialization one may project the flat columns and normalize them on both fields throughout the cube. In that frame the reference connection annihilates $T_3$ identically. On the full torus the constant test thus has torus Rayleigh quotient at most $C N^2\delta^2$.

For $R$ above a fixed large constant take instead a cube with $m=\lceil C_0 N/\sqrt R\rceil\le N$ and all its internal links in the trial of §3. If this choice would give a side larger than the torus, use the full torus. Use a fixed smooth nonzero scalar bump scaled into its middle half, times the neutral unit color. All links entering its reconstruction stay in the trial. The torus Rayleigh quotient is bounded by $C N^2/m^2+C N^2\delta^2$. Choose $C_0$ large and $c_0'$ small so it is at most $R$. In the range $1\le R\le\sqrt{\log N}$ the number of restricted edges is at most $C V/(1+R)^2$, with a larger constant for the bounded-$R$ case. The lower cube integral of §3 is uniform in its side and yields the stated exponent, since $\log(g/\delta)\le C_K\log N$ and the seed costs only a fixed power of $N$ at $R\ge1$. The full-torus trial at $0<R<1$ gives the fixed-$R$ bound. This also shows which order of probability cost can be realized by a scalar mode supported in a proper physical box.

**Low Dirac modes.** For each $D>0$ choose $c_{K,D}>0$ sufficiently small in $R=c_{K,D}\sqrt{\log N}$. The upper estimate gives exceptional weighted expectation at most $e^{-DV}$. Off this event every normalized gluino eigenspinor $\psi$ with $\ell|\not D_{\rm phys}|$ energy at most $B$ satisfies

$$
 -\ell^2\langle\psi,E_{\rm spin}\psi\rangle
 =\ell^2\|\nabla^0\psi\|_2^2-\ell^2\|\not D_{\rm phys}\psi\|_2^2
 \ge c_{K,D}\sqrt{\log N}-B^2 .
$$

Here $E_{\rm spin}=\not D_{\rm phys}^\dagger\not D_{\rm phys}-(\nabla^0)^\dagger\nabla^0$ is Clifford multiplication by gauge curvature in the squared-Dirac formula. The scalar lower bound applies separately to real and imaginary parts of each spin component in the constant periodic spin frame. At every invertible field a periodic adjoint quartet has torus energy at most $2\pi$ by the boundary-phase index, so the conclusion applies to an actual low mode with fixed $B=2\pi$. It quantifies cancellation between kinetic energy and spin curvature in the original fluctuating measure. The inverse energy and the relative overlaps with the two physical curvature tests on this event are still needed in the supercurrent equation. [Periodic eigenvalue bound](physical_dirac_resolvent.md#3-a-deterministic-bound-on-the-lowest-periodic-quartet) · [Chiral spin curvature](chiral_spectral_count.md) · [Magnetic trial](localized_gluino_spectrum.md)

There is an unconditional inverse-energy-weighted version. Let $r=\ell|\not D_{\rm phys}|$ and let $P_B$ be its spectral projection onto $(0,B]$, at any fixed $B\ge2\pi$. Restrict inverse powers to this range. For every $D>0$ and all sufficiently large $N$,

$$
\frac{\mathbb E_{\mu_N}\operatorname{Tr}
 [P_B r^{-1/2}(-\ell^2 E_{\rm spin})r^{-1/2}P_B]}
 {\mathbb E_{\mu_N}\operatorname{Tr}[P_B r^{-1}]}
\ge c_{K,D}\sqrt{\log N}-B^2-e^{-DV}.
$$

The preceding form bound holds on the entire spectral subspace since $\|r\psi\|\le B\|\psi\|$ there. On every field it holds with zero in place of $c_{K,D}\sqrt{\log N}$ by positivity of the scalar Laplacian. The Dirac counting estimate gives $\operatorname{rank}P_B\le C_B(1+S_g)\le C_B' V$ on invertible fields. Thus $\operatorname{Tr}(P_B r^{-1})\le C_B'V/(Ns)$, and its unnormalized Majorana-weighted integrand has the same $e^{C_B V}$ upper bound used in §2. Running §4's exceptional-set bound with this weight gives inverse-weighted exceptional mass at most $e^{-2DV}$ by decreasing $c_{K,D}$ if needed. The denominator is at least $4/B$ by the periodic quartet. Taking the trace of the two form bounds with the positive inverse-energy weight proves the ratio after absorbing the polynomial factor. [Spectrum count](chiral_spectral_count.md)

## 5. The massless scalar inverse and the endpoint of the spin-curvature operator

Let $K_0=(\nabla^0)^\dagger\nabla^0$ in physical units, acting componentwise on spinors when needed. At every invertible field $\lambda_0>0$. In the original massless gauge measure,

$$
\mathbb E_{\mu_N}\|(\ell^2K_0)^{-1}\|
\le \frac{C_K}{\sqrt{\log N}} .
$$

Indeed take a real adjoint scalar eigenfunction $\phi$ of $\lambda_0$ with unit physical $L^2$ norm. For any constant periodic spinor $\xi$, the Pauli inner products $(\nabla^0_\mu\phi,\nabla^0_\nu\phi)$ are a real symmetric Gram matrix in the orthonormal spacetime frame. In $\|\not D_{\rm phys}(\phi\xi)\|_2^2$ only the symmetric Clifford product survives. Consequently

$$
 \|\phi\xi\|_2^2=|\xi|^2,\qquad
 \|\not D_{\rm phys}(\phi\xi)\|_2^2=\lambda_0|\xi|^2,
 \qquad (Ns)^2\le\ell^2\lambda_0 .
$$

These hold for every linear combination of the four constant spin polarizations. The same argument shows that a zero scalar eigenfunction would give a Dirac kernel. By the last inequality, multiplying the unnormalized integrand by $(\ell^2\lambda_0)^{-1}$ costs at most $(Ns)^{-2}$. The quartet estimate $\mathcal W/s^2\le e^{CV}$ therefore permits the **entire** small-eigenvalue probability proof of §4 with this inverse as the weight. In particular its integral on $\ell^2\lambda_0<c_{K,D}\sqrt{\log N}$ is at most $e^{-DV}$. On the complement the inverse has norm at most $1/(c_{K,D}\sqrt{\log N})$. This proves the claimed mean bound, even for link-dependent unit test rows on both sides of the scalar propagator.

Place the spin curvature between the two scalar inverse square roots. On an invertible background let

$$
 T=-K_0^{-1/2}E_{\rm spin}K_0^{-1/2},
 \qquad
 1-T=K_0^{-1/2}\not D_{\rm phys}^\dagger\not D_{\rm phys}K_0^{-1/2}.
$$

The second equality is a form identity on $L^2$. At each fixed smooth field $T$ is compact self-adjoint since the scalar inverse square root is compact and the curvature multiplication is bounded. The squared Dirac operator is positive and invertible at this field. Thus $1-T$ is positive and has a bounded inverse: a zero would give a Dirac kernel, and the only possible accumulation point of the spectrum of $T$ is zero. Define $\lambda_4(T)$ by its fourth upper min–max value, including the essential value zero if fewer than four positive eigenvalues exist. Then

$$
0<1-\lambda_4(T)\le\frac{(2\pi)^2}{\ell^2\lambda_0},
\qquad
\mathbb E_{\mu_N}[1-\lambda_4(T)]\le \frac{C_K}{\sqrt{\log N}} .
$$

Take the four-dimensional periodic Dirac subspace through energy $2\pi/\ell$ guaranteed by the boundary-phase index, or four states inside it if it is larger. In its image under $K_0^{1/2}$ the Rayleigh quotient of $1-T$ is $\|\not D_{\rm phys}\psi\|_2^2/\|K_0^{1/2}\psi\|_2^2\le(2\pi)^2/(\ell^2\lambda_0)$. The image has the same dimension since $K_0$ is positive. Min–max and the mean scalar inverse estimate prove both displays. In particular four eigenvalues approach one in probability. For $0\le u<1$, $K_0+uE_{\rm spin}=(1-u)K_0+u\not D_{\rm phys}^\dagger\not D_{\rm phys}\ge(1-u)K_0$, which yields

$$
\mathbb E_{\mu_N}\|[\ell^2(K_0+u E_{\rm spin})]^{-1}\|
 \le\frac{C_K}{(1-u)\sqrt{\log N}},
\qquad
\|(\ell^2\not D_{\rm phys}^\dagger\not D_{\rm phys})^{-1}\|
 \ge \frac1{(2\pi)^2}
$$

on the full-probability support for the last inequality. The gauge probability and its Majorana weight are held fixed throughout this comparison.

At the physical coefficient $u=1$ the exact separated inverse between smooth rows $u_1,v_1$ is

$$
\langle u_1,\not D_{\rm phys}^{-1}v_1\rangle
=\big\langle K_0^{-1/2}u_1,\,
 (1-T)^{-1}K_0^{-1/2}\not D_{\rm phys}^\dagger v_1\big\rangle .
$$

It follows by inversion of the positive form factorization and $\not D^{-1}=(\not D^\dagger\not D)^{-1}\not D^\dagger$ on the smooth test domain. Inserting the original two curvature rows retains their relative matrix elements. Uniform control of these matrix elements at the endpoint eigenvalues of $T$ would be needed to use this identity in the continuum Ward proof.

There is a mean-square approximation for the actual first-order gluino propagator with tests of bounded $L^2$ norm. Let $Q$ here be the unitary polar factor of $\not D_{\rm phys}K_0^{-1/2}$. This product is bounded by the Clifford contraction bound $\|\not D\psi\|\le2\|\nabla^0\psi\|$ and at each fixed invertible smooth field maps onto $L^2$, since $K_0^{-1/2}$ maps onto the first Sobolev space. Its absolute part is $(1-T)^{1/2}$. For $0<\delta\le1/2$ define the retained inverse by keeping the spectral projection $\mathbf1_{1-T<\delta}$ between the scalar inverse square root and this polar inverse. In physical units,

$$
\mathbb E_{\mu_N}\left\|
 \ell^{-1}\not D_{\rm phys}^{-1}
-\ell^{-1}K_0^{-1/2}\mathbf1_{1-T<\delta}(1-T)^{-1/2}Q^\dagger
\right\|^2
\le \frac{C_K}{\delta\sqrt{\log N}} .
$$

Indeed the squared norm of the discarded operator is at most $\|(\ell^2 K_0)^{-1}\|/\delta$ at each invertible field. The bound holds for every choice of link-dependent unit rows by operator norm. In particular the right side tends to zero at $\delta=(\log N)^{-1/4}$. The retained operator is finite rank. Its rank is at most $C(1+\|F_{\nabla^0}\|_2^2)$: on the inverse-square-root image of its spectral subspace the scalar kinetic form is at most $2\langle |E_{\rm spin}|\rangle$ as a form on each vector. Add $\ell^{-2}$ to the scalar Laplacian and $2\ell^{-2}$ to the potential $2\|E_{\rm spin}(x)\|$ to make the comparison strict. The four-dimensional heat-kernel counting inequality then gives $C\int(2\|E_{\rm spin}(x)\|+2\ell^{-2})^2\,\mathrm d^4x\le C'(1+\|F_{\nabla^0}\|_2^2)$. Its proof uses the scalar diamagnetic heat bound on the shifted covariant Laplacian and applies to the full spin-color multiplicity. Consequently the expected retained rank is at most $C_K(1+N^4/\log N)$ on the physical sequence. The two physical curvature rows in the Ward insertion have a growing norm product; its control and that of the retained inverse at the endpoint remain necessary. [Heat-kernel counting argument](chiral_spectral_count.md#2-counting-the-spectrum) · [Original curvature moment](plaquette_distribution.md#3-lower-bound-for-the-curvature-actually-seen-by-the-gluino)

## 6. Unit color sections and the flat Dirac inverse on simultaneous refinement

Fix positive upper and lower bounds on $g^{-2}/\log N$, $3\mid N$, and keep the physical period $\ell$ fixed. For every $D_*>0$ there is $c>0$ independent of $N$ and an event on which every smooth real adjoint section $n$ of pointwise Pauli norm one obeys

$$
 \ell^{-2}\int_{\mathbb T_\ell^4}|\nabla^0 n|^2\,\mathrm d^4x
 \ \ge\ c N^2 g^2 .
$$

The expectation of $1+\sup_{0<t\le\infty}\|\mathcal I_{<t}(f,h)\|$ on the exceptional set is at most $e^{-D_*N^4}$ for all sufficiently large $N$. The two physical profiles are fixed, smooth and separated. The unit-length condition requires the section to occupy the whole torus. The lowest scalar eigenvalue in §4 permits localization.

**The two loop measurements in cell units.** Use the disjoint cubes of §4, each with the two small reconstructed loop holonomies based at the same variable point. There are at least $c_0 V$ cubes for a fixed $c_0>0$, where $V=N^4$. Their enlargements have bounded overlap. The exceptional weighted expectation on $S_g>B_0 Vg^2$ is bounded by $\exp[(C-B_0/2)V]$. Indeed keep half the gauge exponential for the independent-plaquette integral of §2, using the same uniform Majorana bound with a single inverse. Choose $B_0$ large in terms of $D_*$. On the complement at most $C B_0 V/M^2$ cubes have any enlarged plaquette of distance exceeding $Mg$, by coercivity. Fix $M$ so this removes fewer than $c_0 V/4$ cubes. In the others all local tree logs are bounded by $CMg$. On the base-point ball of §4 the two principal rotation vectors have lengths at most $CMg$ by smoothness at the identity. Section 4 bounds the inverse of their joint Jacobian in the six distinguished edge coordinates.

Suppose some unit section has cell energy $\int_{\mathbb T_N^4}|\nabla^0 n|^2\le c_1 V\delta^2$, where $0<\delta\le g$. With $c_1$ fixed sufficiently small at most $c_0 V/4$ cubes have energy exceeding $\delta^2$. In each remaining cube §4's transport inequality averaged over the base-point ball gives a set of at least half its volume on which both holonomies move the *same unit vector* by at most $C\delta$. In fact one inserts $n(x)$ in both inequalities and uses $|n(x)|=1$ everywhere.

At any chosen base point in a good cube, order the rotation vectors by length. The shorter vector has perpendicular component at most $C\delta$ relative to the longer one's axis, by the two-rotation estimate in §4. The longer vector has volume at most $C(Mg)^3$. The shorter vector has at most $CMg$ of parallel length and perpendicular disk area at most $C\delta^2$. The conditional Haar comparison density costs at most $C g^{-6}$ in the two distinguished coordinates. Thus the small-motion condition together with goodness costs at most $C_M(\delta/g)^2$ per specified cube. The estimate includes either length ordering. Independently average one base point per cube. For any specified selection whose good fraction is at least one half in every cube, this averaging costs at most two per cube. As in §4 the disjoint distinguished coordinates give a product conditional bound. After eliminating $n(x)$, the condition depends only on the two rotations and the preceding probability bound covers all sections simultaneously.

At least $c_0 V/2$ cubes must pass both tests. Their possible selections and the original normalized Haar density comparison together cost at most $e^{C'V}$. Take $\delta/g$ a sufficiently small fixed positive constant to give an upper bound $e^{-(D_*+1)V}$, and use the same margin in the action tail. Off the resulting exceptional set all unit sections have cell energy greater than $c_1 V\delta^2$. Conversion to physical energy multiplies by $(\ell/N)^2$, proving the result including the absolute current weight. [Two reconstructed loops and conditional coordinates](#4-the-scalar-laplacian-of-the-physical-gluino-connection) · [Couplings in this range](joint_one_loop.md#4-fixed-physical-scale-and-the-compact-massless-gauge-probabilities)

**The complementary inverse.** In any smooth isometric adjoint bundle identification with any flat periodic $SU(2)$ reference, let $Q$ now project onto $\ell|\not D_{\rm flat}|>B$ at that reference, for $B\ge0$. Write $G_Q$ for its Dirac inverse on this subspace, extended by zero elsewhere. On the event just proved, simultaneously in the reference, its gauge and $B$,

$$
\begin{aligned}
 \|Q(\not D_{\rm phys}-\not D_{\rm flat})QG_Q\|
 &\ge\frac{\sqrt c\,Ng}{\sqrt2(B+2\pi)},\\
 \sup\sigma\!\left(
 |G_Q|Q(\not D_{\rm phys}^\dagger\not D_{\rm phys}
        -\not D_{\rm flat}^\dagger\not D_{\rm flat})Q|G_Q|
                       \big|_{\operatorname{ran}Q}\right)
 &\ge\frac{c N^2g^2}{(B+2\pi)^2}.
\end{aligned}
$$

The second operator is defined by its bounded quadratic form at each fixed smooth link field. Here $\sup\sigma$ denotes its largest spectral value, and $|G_Q|=(G_Q^\dagger G_Q)^{1/2}$. All comparisons act on the original physical spinors. The massless measure is supported on charge zero. [Domain and original two-source density](supercurrent_link_variation.md#1-differentiate-the-source-before-removing-the-mass)

To prove these estimates, take a parallel flat unit color $n$ and a constant spinor $\eta$ of norm one. Their normalized product is $\ell^{-2}n\eta$. Put $p=2\pi(\lfloor B/(2\pi)\rfloor+1)$ and multiply this product by each of the phases $\exp(\pm\mathrm i p x^1/\ell)$. Both columns belong to $Q$ and have flat Dirac norm $p/\ell$. On either, the Dirac difference is the same phase times $\ell^{-2}\gamma(\nabla^0 n)\eta$. Its squared norm is $\ell^{-4}\int|\nabla^0 n|^2$. Indeed the Pauli Gram matrix of the four real derivatives of $n$ is symmetric, and the Clifford anticommutator contracts it with the Euclidean metric. The output is pointwise perpendicular in color to $n$, so it is orthogonal to the flat Dirac output.

In every flat color Fourier sector the two phase conjugates of $1-Q$ select balls of radius $B$ with centers separated by $2p>2B$ in torus momentum. These are orthogonal projections with orthogonal ranges, including at central holonomy. At least one of the two modulated Dirac differences therefore retains half of its squared norm after projection by $Q$. Testing $Q(\not D_{\rm phys}-\not D_{\rm flat})QG_Q$ on the flat Dirac image of that column proves the first bound. For the second, test its quadratic form on the normalized column itself. Its $|G_Q|$ eigenvalue is $\ell/p$. The cross term vanishes by color orthogonality, leaving exactly $\ell^{-2}\int|\nabla^0 n|^2/p^2$. Use $p\le B+2\pi$.

In particular for $B/(Ng)\to0$ the latter self-adjoint relative perturbation has norm tending to infinity on these events. The powers of this operator in the Neumann inverse expansion have norms equal to the corresponding powers of its norm. The flat expansion of the relative squared inverse therefore diverges there even after removing the flat modes through $B$. This includes the logarithms required by analytic two-loop scale matching. The absolute signed-current weight on the exceptional set is bounded above independently of any expansion. The signed expectation on its complement is the remaining physical integral. [Coefficient in the opposite order of limits](flat_supercurrent_measure.md#2-the-absolute-coefficient-in-the-original-haar-integral)

## 7. Concentration or large spin-curvature cancellation for an actual low mode

For a nonzero adjoint field $\phi$ on the physical torus let $R=\ell^4\|\phi\|_4^4/\|\phi\|_2^4$, its dimensionless inverse participation ratio. It equals one for pointwise constant norm. Under the hypotheses of §6, outside an exceptional set with the same absolute-current bound $e^{-D_*V}$, **all** smooth real adjoint scalars satisfy

$$
 \frac{\ell^2\|\nabla^0\phi\|_2^2}{\|\phi\|_2^2}
 \ \ge\ cN^2g^2 e^{-C R}.
$$

The constants are independent of $N,\phi,R$. The same estimate holds for complex adjoint spinors with adjusted constants. In particular, for $P_t=\mathbf1_{(0,t]}(\ell|\not D_{\rm phys}|)$, every normalized $\psi\in\operatorname{ran}P_t$ on that event satisfies

$$
 -\ell^2\langle\psi,E_{\rm spin}\psi\rangle
 \ \ge\ c N^2g^2\exp[-C\ell^4\|\psi\|_4^4]-t^2,\qquad
 E_{\rm spin}=\not D_{\rm phys}^\dagger\not D_{\rm phys}
                         -(\nabla^0)^\dagger\nabla^0 .
$$

This applies to either projected curvature row, and to their linear combinations whenever nonzero, after $L^2$ normalization. For bounded $R,t$ the required negative spin-curvature matrix element grows at least as $c_R N^2g^2-t^2$. Conversely a normalized field with $\ell\|\nabla^0\phi\|_2\le N^\eta$ for fixed $\eta<1$ must have $CR\ge 2(1-\eta)\log N+\log(cg^2)$.

**Proof.** Rescale to cell coordinates with $\int|\phi|^2=V$ and first suppose $\int|\phi|^4\le mV$ for an integer $1\le m\le c_2/g^2$. The $O(N^3)$ omitted cells in the cube packing carry at most $C V\sqrt{m/N}$ of the squared norm, by Cauchy–Schwarz. Cubes of mass $\int_{\rm cube}|\phi|^2$ below a sufficiently small fixed number carry at most $V/4$ in total. The sum of squared cube masses is at most $CmV$ since their volumes are fixed. Thus at least $c_3 V/m$ cubes have mass above the fixed number.

Keep the action cutoff of §6. Use the good plaquette threshold $M g$ with $M=M_0\sqrt m$. Choose $M_0$ sufficiently large that fewer than $c_3 V/(4m)$ cubes are bad, and then $c_2$ sufficiently small that $M_0\sqrt m\,g$ is inside the common invertibility chart for the loop derivatives. If $\int|\nabla^0\phi|^2\le c_4 V\delta^2/m$ with sufficiently small $c_4$, fewer than $c_3 V/(4m)$ cubes have gradient energy exceeding $\delta^2$. On each remaining cube of mass above threshold the scalar inequality $|\mathrm d|\phi||\le|\nabla^0\phi|$ and Poincaré give $\||\phi|-\overline{|\phi|}_{\rm cube}\|_2\le C\delta$. The mean is bounded below by a positive constant since the cube mass is bounded below. Hence $|\phi(x)|$ exceeds a fixed positive threshold on at least three quarters of the base-point ball when $\delta$ is sufficiently small. The averaged transport inequality of §4 now gives some fixed positive fraction of the ball on which both rotations move $\phi(x)/|\phi(x)|$ by at most $C\delta$.

With $M=M_0\sqrt m$, the six-dimensional rotation-volume estimate of §6 costs $C m^2(\delta/g)^2$ per specified cube. The independent base-point factors, the selections and the density comparison cost in total at most $e^{C'V}$. There are at least $c_3 V/(2m)$ required cubes. Choose $\delta=g e^{-A m}/m$ with $A$ large in terms of $D_*$. The resulting upper bound is $e^{-(D_*+2)V}$, uniformly in these integers $m$. The action tail can be made at most this small as well. Summing over the $O(g^{-2})$ choices and taking $m=\lceil R\rceil$ gives the claimed lower bound since $m^{-3}e^{-2Am}\ge c e^{-C R}$.

For $\lceil R\rceil> c_2/g^2$ use §4's independent bound $\ell^2\lambda_0\ge c'\sqrt{\log N}$ on its corresponding event. Its Haar proof uses only the upper and lower bounds on $g^{-2}/\log N$. Choose $C$ so $N^2g^2 e^{-C R}\le1$ throughout this remaining range for sufficiently large $N$. Combining the two events with a margin in their exponential rates proves the simultaneous scalar assertion.

In a parallel spin frame the four complex spin components give eight real adjoint scalar fields. One has squared norm at least $\|\psi\|_2^2/8$ and fourth norm to the fourth power at most $\|\psi\|_4^4$. Its participation ratio is at most $64$ times that of $\psi$, and its gradient energy is bounded by the total. This proves the spinor estimate. For $\psi\in\operatorname{ran}P_t$, insert $\ell^2\|\not D_{\rm phys}\psi\|_2^2\le t^2$ in the defining quadratic form of $E_{\rm spin}$ to obtain the displayed sign and coefficient. [Lichnerowicz form in the original measure](#4-the-scalar-laplacian-of-the-physical-gluino-connection) · [Both projected current rows](supercurrent_local_spectrum.md#4-concentration-with-extensive-plaquette-energy-in-every-physical-cube)
