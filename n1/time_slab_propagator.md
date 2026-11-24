# The massless gluino propagator across a time slab

Fix a four-torus of side $\ell$, lattice spacing $a=\ell/N$, and two closed source regions at physical distance $d>0$. Write $\mathbf1_f,\mathbf1_h$ for their position projections on physical adjoint spinors, with $h$ on the input side. Let $\mu_N$ be the original massless compact $SU(2)$ gauge probability, $3\mid N$, with $g^{-2}/\log N$ bounded between fixed positive constants. For all sufficiently large $N$ the operator $\mathbf1_f\not D_{\rm phys}^{-1}\mathbf1_h$ has a gauge-covariant approximation of complex rank at most $C_{d,\ell}N^3$ and mean operator-norm error at most $Ca\exp(-c d/a)$. The constants can depend on the bare-coupling bounds. The same approximation works for every pair of spinor tests in these regions. It is given explicitly in §2. Craig's reconstruction determines the connection in $\not D_{\rm phys}$, and Witten's prescription determines the Majorana insertion through its zero modes. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3)

## 1. The signed source on the two faces

For a time-slab cut let the torus be the union of two slabs with common boundary $\Sigma$, a pair of spatial three-tori. Put the force and spectator in the interiors of opposite slabs. At an invertible field, the norm $\|\not D_{\rm phys} w\|_2$ is equivalent to the first Sobolev norm of a periodic spinor by elliptic regularity and invertibility. For boundary data $z\in H^{1/2}(\Sigma)$ let $Ez$ minimize this squared norm among spinors of trace $z$. The usual trace extension gives an admissible spinor. Orthogonal projection off the closed zero-trace subspace in the Dirac energy gives existence and uniqueness. The restriction of $Ez$ to each slab solves $\not D_{\rm phys}^\dagger\not D_{\rm phys}Ez=0$ weakly in its interior.

The boundary Schur operator $S:H^{1/2}(\Sigma)\to H^{-1/2}(\Sigma)$ has form

$$
\langle z,S z'\rangle_\Sigma
=\langle \not D_{\rm phys}Ez,\not D_{\rm phys}Ez'\rangle .
$$

The right side adds the energies from the two slabs, using the same trace on each face. It is coercive at this field since the trace norm is bounded by the global first Sobolev norm. The brackets on $\Sigma$ use the trace space and its dual, with complex conjugation on the first entry. Adjoint maps to the dual below use this pairing. For any $L^2$ tests $u,v$ in the respective slab interiors,

$$
\langle u,\not D_{\rm phys}^{-1}v\rangle
=\langle E^\dagger u,S^{-1}(\not D_{\rm phys}E)^\dagger v\rangle_\Sigma .
$$

Indeed $\psi=\not D_{\rm phys}^{-1}v$ solves $\langle\not D_{\rm phys}w,\not D_{\rm phys}\psi\rangle=\langle\not D_{\rm phys}w,v\rangle$ for every global $w\in H^1$. Decompose $\psi$ into $E z$ and its zero-trace part. Testing with $E z'$ gives $S z=(\not D_{\rm phys}E)^\dagger v$. The zero-trace spaces on the two slabs are independent. The component on the $u$ slab has zero Dirac energy by testing against itself, because $v$ belongs to the other slab. This proves the identity, including its sign.

For the static Pauli connection $A_j=\tau T_j$ along the three spatial directions, $A_4=0$ and $0<|\tau|<\pi/\ell$, the curvature column at zero spatial momentum has Dirac square $-\partial_4^2+m^2$ with $m=2|\tau|$. In the normalized curvature-column subspace the two boundary contributions from the first-order cross term cancel because the traces match. For slab lengths $L,\ell-L$, $S$ is the sum of the following matrix at those two lengths:

$$
\frac{m}{\sinh(mL)}
\begin{pmatrix}\cosh(mL)&-1\\-1&\cosh(mL)\end{pmatrix}.
$$

Its single-interval form follows by interpolating the two endpoint values by solutions of $w''=m^2w$ and integrating by parts. For points at distances $x,y$ into the opposite slabs from one common face, the kernel of $ES^{-1}E^\dagger$ is $(e^{-m(x+y)}+e^{-m(\ell-x-y)})/[2m(1-e^{-m\ell})]$. This gives the periodic Green function multiplying $-12\ell^3\tau^6$ in the real normalized force trace. [Static Pauli computation](temporal_supercurrent.md#1-the-spin-and-color-contraction)

For the full Clifford spectator use $W\eta=\gamma(F)\eta$, where $F$ is the unshifted curvature and $\eta$ is a constant external spinor. After the two fundamental traces, the factor two from the ordered Clifford spectator gives the separated pairing with $u=-\gamma(\mathrm df)W\eta$ and $v=hW\tau$ for a second polarization $\tau$. At fixed cutoff each chiral real matrix element of this pairing is $(Z(t)-Z(-t))/(4tZ_0)$ with the quaternionic source of strength $t\ne0$ in the indicated row and column. Here $Z_0$ is the massless partition function and $Z(\pm t)$ are the two positive source partitions. At nonzero index the source preserves the index. At an accidental quaternionic kernel of dimension one in each chirality the source polynomial starts at $t^2$. Thus its odd part there vanishes, as it does at larger kernels. This justifies using the boundary identity on the invertible set of full $\mu_N$ probability. [Force and spectator normalization](temporal_supercurrent.md#1-the-spin-and-color-contraction) · [Bordered source and polarization](supercurrent_source_integrals.md#1-a-quadratic-identity-at-every-link-field)

## 2. An estimate uniform over separated tests

Use the unitary change to cell coordinates. In these coordinates the physical inverse is $a$ times the inverse of the dimensionless fine Dirac operator $\not D_f$. Let $B$ be the covariant site average, $G=(\not D_f+2B^\dagger B)^{-1}$ the uniformly bounded fine inverse, and $H=\gamma_5(2-4BGB^\dagger)$ the Hermitian matrix on $12V$ complex site spinors, $V=N^4$. On the invertible set,

$$
\not D_f^{-1}=G+4GB^\dagger H^{-1}\gamma_5 BG .
$$

Let $R=d/a$ and take $\rho$ to be the cell distance from the input region, capped at $R$. For $\eta>0$ fixed and sufficiently small, a subscript $\rho$ denotes conjugation by $e^{\eta\rho}$, evaluating $\rho$ on the output and input spaces of each map. Then $\|G_\rho\|,\|B_\rho\|,\|(B^\dagger)_\rho\|,\|H_\rho\|$ have one volume-independent upper bound $M\ge2$. Indeed the change of the fine operator under conjugation costs at most $\eta+2(e^{13\eta/2}-1)$ and the averaging paths have length at most $13/4$ in cell units. The bounded inverse identity gives the claim. The weight on the input is one and on the output it is $e^{\eta R}$. In particular the similarity may change singular values, while $\det H_\rho=\det H$ exactly. [Block inverse and conjugation estimates](separated_gluino_spectrum.md#5-a-finite-site-calculation-of-the-separated-physical-pairing)

For $2\le j\le12V$, let $\sigma_j$ be the $j$th **smallest** singular value of $H_\rho$, including complex multiplicities. After conversion back to physical units, retain the following operator:

$$
4a e^{-\eta R}\,
\mathbf1_f G_\rho (B^\dagger)_\rho H_\rho^{-1}
\mathbf1_{(0,\sigma_j)}\!\left((H_\rho H_\rho^\dagger)^{1/2}\right)
\gamma_5 B_\rho G_\rho\mathbf1_h .
$$

The spectral projection acts on the input of the inverse and uses a strict inequality even at a repeated singular value. It gives rank at most $j-1$ and is Borel and gauge covariant without choosing a basis in a degenerate eigenspace. On its complement the inverse has norm at most $\sigma_j^{-1}$. The error, in operator norm at this field, is consequently at most $C a e^{-\eta R}(1+\sigma_j^{-1})$. The direct fine term is included in this error.

For the normalized positive site Pfaffian $p_N$ the original factorization gives $|\det H|=2^{12V}p_N^2$, $0<p_N\le1$ on the source-free support. Therefore

$$
2^{12V}p_N^2=|\det H_\rho|
\le \sigma_j^j M^{12V-j},\qquad
\sigma_j^{-1}\le M^{-1}(M/2)^{12V/j}p_N^{-2/j}.
$$

In the original law $\mathbb E_{\mu_N}p_N^{-1}\le e^{C V}$. To see this, cancel only the site Pfaffian on the invertible set in the integral. The remaining gapped weight is at most $e^{C V}$ and the pure gauge integral is at most $(C g)^{9V-9}$. The original denominator is at least $(c g)^{9V+3}(g/N)^{60}$. The assumed bounds on $g^{-2}/\log N$ absorb the remaining powers into $e^{C'V}$. For $1\le q\le j/2$, concavity of the power $2q/j$ bounds $(\mathbb E_{\mu_N}p_N^{-2q/j})^{1/q}$ by $(\mathbb E_{\mu_N}p_N^{-1})^{2/j}$. Hence the rank-$\le j-1$ approximation just displayed satisfies

$$
\boxed{\displaystyle
 \left(\mathbb E_{\mu_N}\|\mathrm{error}\|^q\right)^{1/q}
 \le C a\,\exp\!\left(-\eta d/a+\frac{C'V}{j}\right),
 \qquad 1\le q\le j/2 .}
$$

The constants are independent of $j,q,N$ and of the supports at distance at least $d$. For fixed $d>0$ choose $j=\lceil 2C'V/(\eta R)\rceil+2$. For large $N$ it is at most $12V$. The exponent is at most $-\eta d/(2a)$, with $V/R=(\ell/d)N^3$. For the two actual curvature rows the product of their physical $L^2$ norms is at most $C_{f,h,\ell}N^4$ by admissibility, simultaneously for all unit polarizations. The absolute mean error in the signed spin matrix, also after any gauge insertion of modulus at most one, is therefore at most $C_{f,h,\ell}N^4 a e^{-\eta d/(2a)}$. This estimates the full unfiltered massless covariance. Its retained singular vectors depend on the fluctuating field. [Site Pfaffian](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino) · [Original numerator and denominator bounds](infrared_gluino_sources.md#2-suppression-at-a-fixed-cutoff-and-a-quantitative-shrinking-window)

One can prescribe the singular-value interval **before** seeing the links. For any $P>0$ use the upper endpoint $\delta_N=N^{P+4}e^{-\eta R}$ in the projection of §2. At every invertible field the error in the curvature-row pairing is at most

$$
C_{f,h,\ell}N^4 a e^{-\eta R}(1+\delta_N^{-1})
\le C'_{P,f,h,\ell}a N^{-P}
$$

for large $N$. In particular this bounds the absolute force itself on the entire event $\sigma_1\ge\delta_N$. To bound the cost of using more than $j-1$ directions, write $s_1$ for the smallest singular value of the *unweighted* site matrix. Its lowest quaternionic quartet gives $p_N\le(s_1/2)^2$ when $s_1<2$, with the same inequality at $s_1=2$. The block inverse therefore bounds $\|\mathcal I\|$ for the full separated force by $C N^4a(1+p_N^{-1/2})$. If $\sigma_j<\delta_N$ the determinant inequality above gives $p_N\le(M/2)^{6V}(\delta_N/M)^{j/2}$. Keep one half-power of $p_N$ after paying for the insertion and integrate the gapped weight against the gauge exponential. This gives

$$
\mathbb E_{\mu_N}\!\left[\mathbf1_{\{\sigma_j<\delta_N\}}(1+\|\mathcal I\|)\right]
\le e^{C_K V}(\delta_N/M)^{j/4}.
$$

For any fixed $D_*>0$, taking $j$ of order $V/R$ with a sufficiently large constant makes this at most $e^{-D_*V}$ since $\log(M/\delta_N)\ge\eta R/2$ for large $N$. Thus one may set the retained pairing to zero on this event and still control its absolute mean error. Both the interval and the maximum number of directions can be fixed on simultaneous refinement. The $\sigma_j$ here are singular values after the spatial weighting.

## 3. An extensive part of the prescribed rows has zero pairing

Choose disjoint open slabs $\Omega_f,\Omega_h$ containing the respective supports and leaving a positive distance between their closures. On either slab $\Omega$, let $P_\Omega$ be orthogonal projection in $L^2(\Omega)$ onto the distributional solutions of $\not D_{\rm phys}\psi=0$. Extend its output by zero when using it as a global source. This space is closed and its orthogonal complement is the closure of $\not D_{\rm phys}C_c^\infty(\Omega)$, by the definition of the distributional adjoint. The projection is measurable in the links. For instance, in local smooth bundle identifications its complementary projection is obtained by least squares against $\not D_{\rm phys}H^1_0(\Omega)$. The torus inverse bound applied to zero extensions makes the Dirichlet normal equation coercive at each invertible field, locally uniformly near that field.

For the same two rows and **each** invertible field,

$$
\langle u,\not D_{\rm phys}^{-1}v\rangle
=\langle P_{\Omega_f}u,\not D_{\rm phys}^{-1}P_{\Omega_h}v\rangle .
$$

In fact $\not D_{\rm phys}^{-1}v$ is harmonic throughout $\Omega_f$. After projecting the first row, $(\not D_{\rm phys}^{-1})^\dagger P_{\Omega_f}u$ is harmonic throughout $\Omega_h$, by skew adjointness and disjoint supports. Section 2 applies to these projected tests with the distance between the smaller slabs.

Suppose $|f'|$ and $|h|$ are each bounded below on a fixed cube in their respective slabs, for temporal profiles. On $g^2=K/\log N$, for each $D_*>0$ there are $c,C>0$ and a common event on which both rows $w$ with their respective slabs $\Omega$ satisfy, in every unit spin polarization,

$$
\|(1-P_\Omega)w\|_2^2\ge c Vg^2,\qquad
\|P_\Omega w\|_2^2\le (1-c/C)\|w\|_2^2 .
$$

The complement has probability and integrated absolute force bounded by $e^{-D_*V}$ for sufficiently large $N$. To prove this use the original disjoint-box measurements in the two cubes. In the unitary cell coordinates their compactly supported columns are $\not D_f\phi_i$ in good boxes. The synthesis operator with these columns has norm at most a constant by disjoint box supports and the local reconstruction bounds. Its adjoint applied to $w$ has squared norm at least $c' V g^2$ on the stated event, while $\|w\|_2^2\le C Vg^2$. Every column lies in the orthogonal complement just identified, so applying the adjoint to $(1-P_\Omega)w$ gives exactly the same measurements. The two bounds follow by the operator norm and Pythagoras. The measurement estimates hold on a fixed finite net of external unit spinors. The row changes in norm by at most $C g\sqrt V$ times the distance on this sphere on the same event, and $1-P_\Omega$ is contractive. A sufficiently fine fixed net and the union bound give all polarizations. [Disjoint measurements, norm and exceptional-weight estimates](supercurrent_local_spectrum.md#3-the-high-energy-part-of-each-measured-curvature-row-on-the-original-probability)

## 4. A positive mass correlation in any two prescribed time intervals

Let $I,J$ be disjoint intervals on the time circle at positive distance, of lengths $|I|,|J|>0$. Take nonnegative, smooth temporal mass profiles $f,h$ of disjoint supports with $f_I=\inf_I f>0$ and $h_J=\inf_J h>0$. Here $f$ is a mass profile. Write $O_\epsilon(f)$ for the physical integral of $\lambda^TC P_\epsilon\lambda/2$ against $f$, with charge pairing $C$ and chirality projection $P_\epsilon=(1+\epsilon\gamma_5)/2$, $\epsilon=\pm1$. Use the separated product of reconstructed gluinos defined by finite propagation. At every coupling and spacing admitting the original probability, the connected correlation satisfies

$$
\boxed{\displaystyle
\langle O_\epsilon(f) O_{-\epsilon}(h)\rangle_{g,0}^{\rm conn}
\ \ge\ \frac{f_I h_J}{64}
\max\!\left\{
 |J|^2\left(\frac{\lfloor |I|/a\rfloor}{N}\right)^4,\quad
 |I|^2\left(\frac{\lfloor |J|/a\rfloor}{N}\right)^4
\right\}.}
$$

In particular its lower limit is strictly positive on simultaneous refinement, for any sequence of positive bare couplings. [Separated mass definition, Majorana normalization and singular fields](chiral_pair.md#6-a-cutoff-independent-lower-bound-for-opposite-chiralities)

**Proof.** Fix any invertible field. The chiral Dirac family obtained by tensoring with all flat boundary lines has degree-four Chern character integral of absolute value three. Some boundary phase therefore has a kernel. The numerical index at every phase is zero on this charge-zero background, giving a unit twisted zero mode $\psi$ of the prescribed chirality. The periodic inverse from chirality $-\epsilon$ to $\epsilon$ will be written $D_\epsilon^{-1}$. The twist only supplies the trial spinor. [Families index computation](physical_dirac_resolvent.md#3-a-deterministic-bound-on-the-lowest-periodic-quartet) · [Atiyah–Singer, The index of elliptic operators IV](https://annals.math.princeton.edu/1971/93-1/p06)

For a lattice translation $s$ of the circle and frame direction $\mu$, write $A_{\mu,s}$ for the operator norm of $D_\epsilon^{-1}$ from the strip $x^\mu\in J+s$ to $x^\mu\in I+s$, with position projections at both ends. Choose $0<\delta<|J|$. On the circle take a real cutoff equal to one outside $J$, zero on the central subinterval of $J$ of length $\delta$, and linear in between. Its Lipschitz constant is $2/(|J|-\delta)$. For a four-tuple of lattice translations take the product $\chi$ of the four translated one-dimensional cutoffs, using one in each direction. Its support lies in a product of contractible arcs with room for a parallel frame of the auxiliary line. Extend $\chi\psi$ by zero in this frame. It is a periodic $H^1$ spinor and

$$
\chi\psi=D_\epsilon^{-1}\gamma(\mathrm d\chi)\psi .
$$

Each directional term on the right has its source in the corresponding $J+s_\mu$ strip and source norm at most $2/(|J|-\delta)$. On the box $\prod_\mu(I+s_\mu)$ the product cutoff equals one. The triangle inequality followed by the four-term Cauchy–Schwarz inequality gives

$$
\|\mathbf1_{\prod_\mu(I+s_\mu)}\psi\|_2^2
\le \frac{16}{(|J|-\delta)^2}
\sum_{\substack{1\le\mu\le4\\\mathrm{coordinate\ directions}}} A_{\mu,s_\mu}^2 .
$$

Average over all $N^4$ four-tuples. Almost every point of a coordinate circle belongs to at least $\lfloor |I|/a\rfloor$ out of the $N$ lattice translates of $I$. The average left side is at least $(\lfloor |I|/a\rfloor/N)^4$. This eliminates $\psi$ before gauge integration. Lattice translations and even permutations of the four axes preserve the original gauge law and the chosen chirality. Every term on the right therefore has mean $\mathbb E_{\mu_N}A_{4,0}^2$. Summing four equal means and taking $\delta\downarrow0$ proves

$$
\big(\mathbb E_{\mu_N} A_{4,0}^2\big)^{1/2}
\ge \frac{|J|}{8}\left(\frac{\lfloor |I|/a\rfloor}{N}\right)^2 .
$$

At an invertible field the two-mass coefficient is $\tfrac12\|\sqrt f\,D_\epsilon^{-1}\sqrt h\|_{\rm HS}^2$, where the squared Hilbert–Schmidt norm sums squared singular values with complex multiplicity. The real adjoint charge antiunitary squares to $-1$ and intertwines both ends, so the largest singular value of the sharp strip block occurs at least twice when it is nonzero. Multiplying by the bounded restrictions of $1/\sqrt f$ and $1/\sqrt h$ on the strips gives the lower bound $f_I h_J A_{4,0}^2$ for the two-mass coefficient. Both one-point functions vanish by the chiral index and the surviving saturated four-zero-mode term is nonnegative. Applying the same argument in the other chirality after taking the adjoint interchanges $I,J$. This proves the maximum in the display.

There is a cutoff-independent **probability** bound as well. Let $m=\lceil 2\ell/|I|\rceil$. Keep the $m$ lattice translations $a\lfloor kN/m\rfloor$, $0\le k<m$. For $a\le |I|/2$ the successive circular gaps are at most $\ell/m+a\le |I|$. The translated intervals cover the circle up to endpoints. One of their $m^4$ product boxes must therefore carry squared mass at least $m^{-4}$ for the twisted unit zero mode. The unsquared cutoff inequality and $\delta\downarrow0$ imply that the maximum of the $4m$ strip norms in the four directions is at least $|J|/(8m^2)$ on every invertible field. The union bound and the same symmetries give

$$
\mu_N\!\left\{A_{4,0}\ge\frac{|J|}{8m^2}\right\}\ge\frac1{4m},
\qquad
\mu_N\!\left\{\tfrac12\|\sqrt f\,D_\epsilon^{-1}\sqrt h\|_{\rm HS}^2
      \ge \frac{f_I h_J\,|J|^2}{64m^4}\right\}\ge\frac1{4m}.
$$

For the distance weight built from these sharp time strips, this forces at least **two** exponentially small singular values of $H_\rho$ with positive probability. On the first event the sharp chiral strip inverse has second singular value at least $|J|/(8m^2)$ by quaternionic pairing. The rank-one approximation in §2, with $j=2$ and fixed-field error bound $Ca e^{-\eta R}(1+\sigma_2^{-1})$, bounds that second singular value from above. Comparing the two and absorbing $Ca e^{-\eta R}$ into half the lower bound gives, for all sufficiently large $N$ and every bare coupling admitting the probability,

$$
\mu_N\!\left\{\sigma_2\le \frac{16C m^2}{|J|}\,a e^{-\eta d/a}\right\}
\ge\frac1{4m},\qquad d=\operatorname{dist}(I,J).
$$

The weighted matrix thus has a quantitative source of small singular values on the actual measure. This argument tests arbitrary spinor inputs in the prescribed strips. The curvature-row overlaps in the signed force still have to be evaluated.

The estimate also locates propagation at finite physical energy. Project the input of $D_\epsilon^{-1}$ onto $|\not D_{\rm phys}|\le B$ before the strip pairing. For the omitted input the operator norm is at most $1/B$ at every field. The mean squared norm of the retained strip block is therefore at least

$$
\left[\frac{|J|}{8}
\left(\frac{\lfloor |I|/a\rfloor}{N}\right)^2-\frac1B\right]_+^2 ,
$$

where $[x]_+=\max(x,0)$. At $B=16m^2/|J|$ its norm is at least $|J|/(16m^2)$ with probability at least $1/(4m)$. Alternatively, on the logarithmic sequences use the approximation of §2 compressed to these two chiral spaces. The $L^2(\mu_N)$ error for the sharp strip operator norm is at most $Ca e^{-\eta d/(2a)}$, with $d=\operatorname{dist}(I,J)$. Thus the same mean squared lower bound holds with $1/B$ replaced by this exponential error for the matrix of rank at most $C_{d,\ell}N^3$. Taking $q=\lfloor j/2\rfloor$ in §2 and applying Markov's inequality at the fixed threshold $|J|/(16m^2)$ gives probability at least $1/(4m)-e^{-cN^4}$ that the reduced block has norm above or equal to that threshold, since $q d/a\ge c' N^4$.

**Absolute error in the connected correlation.** Let $d>0$ now be the distance between the full supports of $f,h$, and write $T=\sqrt f\,D_\epsilon^{-1}\sqrt h$. Compress and multiply the operator retained in §2 by these same chiral and profile factors. Let $\Pi$ project orthogonally onto its output range at this field. It has rank at most $j-1$ and is measurable, for example by spectral calculus on the product of the retained map with its adjoint. For the choice of $j$ in §2, after decreasing the fixed $\eta$ if necessary,

$$
0\le \tfrac12\mathbb E_{\mu_N}
 \big(\|T\|_{\rm HS}^2-\|\Pi T\|_{\rm HS}^2\big)
=\tfrac12\mathbb E_{\mu_N}\|(1-\Pi)T\|_{\rm HS}^2
\le C_{f,h,\ell}\,a^2 V e^{-\eta d/a}.
$$

To prove the bound for the direct fine term $G$, cover the output region in cell units by at most $C V$ unit boxes with bounded overlap. For input supported in the other region, the local $L^2$ norm of $G$ on a fixed enlargement of any of these boxes is at most $C e^{-\eta R}$ times the input norm. In the enlarged box the fine Dirac equation has right side $-2B^\dagger BG$ for such inputs. The smooth averaging kernel bounds its local $H^2$ norm by the local $L^2$ norm of $G$ on a further fixed enlargement. Interior elliptic estimates then give the same exponential bound in $H^3$ on the output box. A smooth local cutoff and the Hilbert–Schmidt embedding from $H^3$ into $L^2$ on a fixed four-dimensional box give local Hilbert–Schmidt norm at most $C e^{-\eta R}$. Sum squared norms on disjoint output pieces of this cover. Including the physical factor $a$ gives $Ca\sqrt V e^{-\eta R}$ for the direct term. [Local smoothing for the same gapped inverse](gluino_gauge_response.md#1-local-variations-and-a-trace-norm-bound)

The remaining error after subtracting the operator of §2 is a site term of rank at most $12V$ and norm at most $Ca e^{-\eta R}\sigma_j^{-1}$, including the bounded profiles. Its Hilbert–Schmidt norm is therefore at most $\sqrt{12V}$ times this bound. Use §2 with $q=2$, then apply $1-\Pi$, which kills the retained operator. Pythagoras proves the display without a product with the largest inverse eigenvalue. The full mixed mass expectation uses this projected half-trace on invertible fields together with the original saturated coefficient on kernel fields, where the two nonzero Gram factors each act on one quaternionic line. Keeping that term exactly gives the same absolute error in the full connected correlation. The estimate also bounds the discarded sum of squared singular values after retaining the $j-1$ largest singular values of $T$, by the variational characterization of that sum.

## 5. How many directions can cross the slab at a fixed field?

Take time intervals $[-w,0]$ and $[d,d+w]$ on the circle, with $0<d<\ell/2$ and $0<2w<\ell-2d$. At the flat identity use the inverse on the orthogonal complement of the twelve constant spinors, extended by zero there. For spatial momentum $p=2\pi k/\ell$ with $k\in\mathbb Z^3\setminus\{0\}$, the Dirac operator is $\gamma^4(\partial_4+\mathrm i\gamma^4\gamma(p))$. Choose a unit eigenspinor of $\mathrm i\gamma^4\gamma(p)$ with eigenvalue $|p|$, and use $\gamma^4$ times this spinor on the input. The periodic inverse between the two intervals has scalar kernel $e^{-|p|(x-y)}/(1-e^{-\ell|p|})$. Its jump is one at the source. On the ordered intervals it factors, and its only nonzero singular value in this polarization and one color is

$$
\frac{e^{-d|p|}(1-e^{-2w|p|})}{2|p|(1-e^{-\ell|p|})}.
$$

For each fixed $\lambda>0$, take all integer triples with each entry between $1$ and $\lfloor\lambda N/(2\pi\sqrt3)\rfloor$. Then $2\pi/\ell\le |p|\le\lambda/a$. The spatial Fourier modes have orthogonal inputs and outputs. On their span of maximizing input profiles the flat cross-region inverse is bounded below in norm by

$$
\frac{1-e^{-4\pi w/\ell}}{2\lambda}\,a e^{-\lambda d/a}.
$$

These singular values also give an open-set test in the **original** positive massless measure. At fixed $N$, near the identity in the flat polar frame, the twelve-dimensional spectral cluster near zero is separated by the flat nonconstant gap $2\pi/\ell$. The inverse off this cluster, extended by zero on it, is norm continuous at the identity by the spectral contour and bounded perturbation of the Dirac potential. Thus in a sufficiently small neighborhood its change is less than half the displayed lower bound. The neighborhood contains admissible invertible constant-link samples by the noncommuting Pauli lift. On a nonempty open subset around such a sample the massless density is positive. At each such field the omitted cluster contributes a map of rank at most twelve. Intersect the input trial span with the kernel of this map. Its dimension is at least

$$
\left\lfloor\frac{\lambda N}{2\pi\sqrt3}\right\rfloor^3-12 .
$$

The full cross-region inverse has at least this many singular values above one half the flat lower bound, with a strict inequality after shrinking the neighborhood. In particular a rank $o(N^3)$ cannot give an essential-supremum error $Ca e^{-\kappa d/a}$ for any fixed $\kappa>0$ on these slabs. Take $0<\lambda<\kappa$ and let $N$ grow. The open sets can depend on $N$. A mean lower bound would require their probabilities or a separate argument on typical fields. [Noncommuting lift and invertibility](constant_quartic.md) · [Exact slab checks](time_slab_propagator.py)

The surviving Ward term is the signed pairing of the two harmonic projections through the boundary inverse in §1. Its gauge expectation, the renormalized continuum correlations and the four supersymmetry Ward identities are unresolved.
