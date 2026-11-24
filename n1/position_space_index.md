# A separated site-gluino bound from a bundle on the physical torus

Fix a ball of physical radius $0<R<\ell/4$ on the periodic four-torus of side $\ell$. Put $a=\ell/N$ for the gauge spacing. At every invertible admissible gauge field use the original contact-subtracted site covariance $G=D^{-1}-1/2$, with $D$ the dimensionless site Dirac matrix. At physical measurement mass $m\ge0$ the chiral propagator from the negative to the positive site spinors is

$$
P_+G(1+amG)^{-1}P_-,
\qquad P_\pm=(1\pm\gamma_5)/2 .
$$

The bracket at a pair of site centers is a matrix on spin and adjoint color. Its squared Hilbert–Schmidt norm times $a^2/2$ is the fermion-connected, opposite-chirality Majorana contraction at this field. The mass in this formula couples to the original sampled bilinear. The compact gauge probability throughout is the one with exactly zero dynamical gluino mass. [Original source and mass normalization](chiral_pair.md#7-two-original-site-masses-at-fixed-physical-separation) · [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS3)

There are a physical separation $h>0$ and a physical mass $\Lambda>0$, specified below independently of $N$, the links and the bare coupling. Let $\Sigma$ consist of the ordered pairs of sites with at least one center in the prescribed ball and with periodic physical distance at least $h$. For all sufficiently fine cutoffs,

$$
\boxed{\displaystyle
\frac{1}{\Lambda}\int_0^\Lambda
 \frac{a^2}{2}\sum_{\substack{(i,j)\in\Sigma\\\mathrm{site\ pairs}}}
 \left\|\big[P_+G(1+amG)^{-1}P_-\big]_{ij}\right\|_{\rm HS}^2\,\mathrm dm
 \ \ge\ \frac{3\pi^2}{512\Lambda^2}.}
$$

The inequality holds before the gauge integration. At exactly zero measurement mass the index on disjoint balls gives a lower bound on the original unweighted distant correlation through $c_Kg^{-1/2}$ lattice cells on the trajectory $g^2=K/\log N$ (§5).

## 1. The chiral index in a prescribed ball

Choose a smooth Hermitian rank-two projection $p(x)$ on an auxiliary $\mathbb C^4$, constant outside the ball. To specify its charge, map the ball of radius $R$ to the unit four-sphere in $\mathbb R^5$ by $(r,\omega)\mapsto(\sin F(r)\,\omega,\cos F(r))$ in centered polar coordinates. Take $F$ increasing from zero to $\pi$, linear through the origin and constant $\pi$ on an outer collar. Extend by its south-pole value. The map, written $n$, has degree $+1$ in the outward orientation since a regular value near the north pole has one positive preimage.

On the auxiliary copy take the four Hermitian Euclidean Clifford matrices and their oriented product as the fifth. Write $\gamma(n)$ for their Clifford contraction with the sphere vector and set $p=(1-\gamma(n))/2$. The projected connection on its image is $p\,\mathrm d$ and its squared curvature has trace $\operatorname{tr} p(\mathrm dp)^4$, with wedge products understood. At the north pole on the four oriented unit tangent vectors this trace is $-(4!)/8=-3$ because each derivative contributes $-\gamma_\mu/2$ and the trace of $p\gamma_5$ is $-2$. Rotation covariance gives $-3$ times the sphere volume form. The degree-two trace $\operatorname{tr}p(\mathrm dp)^2$ vanishes by the Clifford trace. Thus

$$
-\frac1{8\pi^2}\int_{T^4}\operatorname{tr}p(\mathrm dp)^4
=\frac{3}{8\pi^2}\operatorname{vol}(S^4)=1 .
$$

Couple the continuum gluino in the auxiliary space to $\mathrm d+[p,\mathrm dp]$. This unitary connection preserves $p$ because $[[p,\mathrm dp],p]=-\mathrm dp$. Its restriction to the image is the projected connection above. For a fundamental gauge field of charge $q$, the negative-domain Dirac index in that subbundle is

$$
2(4q)+3=8q+3 .
$$

Indeed the degree-four Chern character of the tensor product is twice that of the adjoint plus three times that of the auxiliary subbundle. Both degree-two traces vanish. Use the original negative-domain index sign and the flat tangent bundle. Invertibility of the periodic physical gluino implies $q=0$. The index shift is therefore three. The complementary subbundle has the opposite auxiliary charge. [Atiyah–Singer, *The index of elliptic operators III*](https://annals.math.princeton.edu/1968/87-3/p07) · [Adjoint trace convention](chiral_pair.md#1-integer-charge-for-the-reconstructed-adjoint)

Let $L=\not D_f+2B^\dagger B$ be the original gapped cell operator, with radial sampler $B$ and $\|L^{-1}\|\le M$, $M\ge1$. In the following operator comparisons the original matrices act by the identity on the auxiliary factor. Use a prime for the ambient auxiliary connection, including its parallel transport in $B'$. Write $\|\mathrm dp\|_\infty$ for the supremum of the matrix operator norm of its directional derivative over physical unit vectors. In fine cell units, unitarity of transport and the $13/4$ sampling radius give

$$
\|\not D'_f-\not D_f\|\le4a\|\mathrm dp\|_\infty,\qquad
\|B'-B\|\le(13/4)a\|\mathrm dp\|_\infty,\qquad
\|L'-L\|\le17a\|\mathrm dp\|_\infty .
$$

The second inequality follows by integrating the transport equation along a sampling segment. In its generator, $[p,\mathrm dp]$ on a unit vector has the same norm as $\mathrm dp$ on that vector by its off-diagonal form relative to $p$. The scalar averaging weights have row and column integrals one. Both samplers are contractions. Hence for $17Ma\|\mathrm dp\|_\infty\le1/2$ the primed inverse has norm at most $2M$. In $D=2-4BL^{-1}B^\dagger$, replacing the inverse costs at most $136M^2a\|\mathrm dp\|_\infty$ and replacing the two samplers against the original inverse costs at most $26Ma\|\mathrm dp\|_\infty$. Set

$$
\Lambda=16(136M^2+26M)\|\mathrm dp\|_\infty,\qquad b=a\Lambda .
$$

The original modified negative projector is $P=[1-\gamma_5(1-D)]/2$. The site multiplier $p$ has entries $p(ai)$ and commutes with $D'$ and $P'$ because the reconstructed auxiliary connection preserves it. Accordingly

$$
\|P-P'\|\le b/32,\qquad \|[p,D]\|\le b/8 .
$$

The site restriction $D':\operatorname{im}pP'\to\operatorname{im}pP_+$ has the continuum index computed above. In fact $B'$ identifies each continuum kernel with its site kernel, with inverse $2(L')^{-1}(B')^\dagger$ there. Site Ginsparg–Wilson chirality identifies the Weyl cokernel with ordinary positive-chirality zero modes of the full normal matrix, and its Weyl kernel with negative-chirality zero modes. These arguments apply on the preserved auxiliary subbundle even at zero modes of its Weyl operator. Consequently $\dim\operatorname{im}pP'=\dim\operatorname{im}pP_++3$ at the original invertible background. [Exact site kernel and cokernel maps](physical_dirac_resolvent.md#4-the-chiral-site-bundle-over-the-four-boundary-phases)

## 2. A bounded integral of physical site propagators

Write $V=D|D|^{-1}$ for the unitary polar factor of the original invertible matrix, where $|D|=(D^\dagger D)^{1/2}$. The relations $DP=P_+D$ and $[P,|D|]=0$ imply $P_+V=VP$. On $\operatorname{im}pP'$ the map $pP_+V$ has a kernel of dimension at least three. For a unit vector $v$ in this kernel, $pv=P'v=v$ and

$$
\|[p,P_+V]v\|=\|P_+Vv\|=\|Pv\|
 \ge \sqrt{1-(b/32)^2}.
$$

Use the polar integral

$$
 V=\frac2\pi\int_0^\infty D\big(|D|^2+u^2\big)^{-1}\,\mathrm du .
$$

The contribution from $u\ge b$ to its commutator with $p$ has norm at most $2\|[p,D]\|/(\pi b)\le1/(4\pi)$. Indeed the integrand is the lower-left block of the average of the resolvents at $\pm\mathrm i u$ of the Hermitian matrix with lower-left block $D$, upper-right block $D^\dagger$ and zero diagonal. Each resolvent commutator costs at most $\|[p,D]\|/u^2$.

The chiral-even part of the integrand is $|D|^2/[2(|D|^2+u^2)]$, since $D^\dagger=\gamma_5D\gamma_5$ and $D+D^\dagger=|D|^2$. Its integral below $b$, including $2/\pi$, has norm at most $b/\pi$. For the other chiral block put $G_t=G(1+tG)^{-1}$, with $t$ the site mass in fine units. The finite-rank resolvent identity gives $G_t=B(\not D_f+t B^\dagger B)^{-1}B^\dagger$ at the original invertible field. The opposite-chirality block only sees $G(1-t^2G^2)^{-1}$, since $G^\dagger=-G$ and $\gamma_5G=-G\gamma_5$. The identities

$$
-G^2=|D|^{-2}-1/4,\qquad D=(1/2-G)|D|^2,\qquad
t=\frac{u}{\sqrt{1+u^2/4}}
$$

give the negative of the integrated positive-from-negative block below $b$ as

$$
K=\frac2\pi\int_0^b P_+G_tP_-\,\frac{\mathrm du}{1+u^2/4}.
$$

Its norm is at most one. At singular value $s$ the modulus of the unsliced odd multiplier is $\sqrt{1-s^2/4}\,(2/\pi)\arctan(b/s)\le1$. Apply the two commutator error bounds to each vector in the three-dimensional kernel above. For $b\le1/4$,

$$
\|[p,K]v\|\ \ge\
\sqrt{1-(b/32)^2}-\frac1{4\pi}-\frac{2b}{\pi}>\frac12 .
$$

All estimates in this section are uniform through arbitrarily small singular values of the original site matrix on its invertible set.

## 3. Fixed physical separation and the measurement mass

Partition each physical circle into $\max(4,\lceil1296\ell\|\mathrm dp\|_\infty\rceil)$ equal intervals of length $h$. Two product cubes are neighbors when their cyclic grid indices differ by at most one in every coordinate, including the same cube. On a neighboring pair the corresponding block of $[p,K]$ has norm at most $4h\|\mathrm dp\|_\infty$. Subtract the constant auxiliary matrix at the center of the first cube on both sides of its block of $K$. The two distances to this center are at most $h$ and $3h$, respectively, and $K$ commutes with constant auxiliary matrices. There are at most 81 neighbor blocks in every block row and column. The scalar Schur bound on the matrix of block norms gives at most $1/4$ for the operator retaining all these neighbor blocks.

The remaining operator thus has norm at least $1/4$ on every unit vector of a three-dimensional subspace. Its squared Hilbert–Schmidt norm is at least $3/16$. Its $(i,j)$ block is $K_{ij}\otimes(p_i-p_j)$, with $p_i=p(ai)$. Such a block vanishes when both centers are outside the ball. Non-neighbor cubes are at physical distance at least $h$, and $\operatorname{tr}[(p_i-p_j)^2]\le4$ for the two rank-two projections. Consequently

$$
\sum_{\substack{(i,j)\in\Sigma\\\mathrm{site\ pairs}}}\|K_{ij}\|_{\rm HS}^2
\ge\frac3{64}.
$$

Under the mass change in §2 the integration measure in $K$ becomes $\mathrm dt/\sqrt{1-t^2/4}$. With $t(b)=b/\sqrt{1+b^2/4}$ its weight obeys

$$
\int_0^{t(b)}\frac{\mathrm dt}{1-t^2/4}
=2\operatorname{arsinh}(b/2)\le b,\qquad t(b)\le b .
$$

Cauchy–Schwarz in the direct sum of Hilbert–Schmidt spaces for the selected rows gives

$$
\frac3{64}\le\frac{4b}{\pi^2}\int_0^b
 \sum_{\substack{(i,j)\in\Sigma\\\mathrm{site\ pairs}}}
 \|(P_+G_tP_-)_{ij}\|_{\rm HS}^2\,\mathrm dt .
$$

Taking $t=am$ proves the opening bound. The integrand is nonnegative, so the same bound holds under the original massless gauge probability. The set of noninvertible fields has zero source-free probability. For positive mass the expression measures the connected Wick contraction at fixed gauge field. The full dynamical connected correlation at a positive sea mass also contains gauge covariances of one-point functions.

There are $\lfloor\ell/(2R)\rfloor^4$ disjoint open balls of radius $R$ on a product grid. Translating the same $p$ to each ball gives the same $h$ and $\Lambda$. Each ordered pair belongs to at most two of their sets $\Sigma$. Summing gives the opening lower bound times $\lfloor\ell/(2R)\rfloor^4/2$ for the sum over all ordered pairs at distance at least $h$. For a fixed radial profile scaled to $R$, the product $R\Lambda$ is independent of $R$.

## 4. The unmodified massless correlation

The image of $P$ is the graph of $2G$ over the ordinary positive chirality. Indeed $D$ maps it bijectively to $\operatorname{im}P_+$, and $D^{-1}z=z/2+Gz$ for a positive spinor $z$. Take the kernel of $pP_+P:\operatorname{im}pP'\to\operatorname{im}pP_+$. It has dimension at least three. For a vector $v$ in this kernel put $w=Pv$, $z=P_+w$. Then $pz=0$. With $\epsilon=b/32$ from §1, $pv=P'v=v$ gives

$$
\|z\|\le\|(1-p)w\|\le\epsilon\|v\|,\qquad
 \langle v,pw\rangle=\|Pv\|^2\ge(1-\epsilon^2)\|v\|^2,\qquad
 pw=2pP_-GP_+(1-p)z .
$$

Thus $v\mapsto z$ is injective there. On its image $pP_-GP_+(1-p)$ increases every norm by at least $(1-\epsilon^2)/(2\epsilon)$. Its squared Hilbert–Schmidt norm is the sum of the squared $(-,+)$ chiral block norms with weight $\operatorname{tr}[p_i(1-p_j)]$. Twice this weight equals $\operatorname{tr}[(p_i-p_j)^2]$ because the two projections have equal rank. This weight is symmetric in $i,j$, so $G^\dagger=-G$ allows exchange of chiralities in the sum. The three singular values and the original Majorana factor give

$$
\boxed{\displaystyle
\frac{a^2}{2}\sum_{\substack{i,j\\\mathrm{ordered\ site\ pairs}}}
   \operatorname{tr}[(p_i-p_j)^2]\,\|(P_+GP_-)_{ij}\|_{\rm HS}^2
 \ \ge\ \frac{3a^2(1-\epsilon^2)^2}{4\epsilon^2}
 =\frac{768}{\Lambda^2}\left(1-\frac{b^2}{1024}\right)^2.}
$$

The true zero-mass connected two-site correlation has this same lower bound after weighting and summing. Its single means vanish by the chiral selection rule. At a balanced $(2,2)$ kernel the saturated Majorana coefficient adds a nonnegative product of Gram forms. This exhausts the contributing kernels for the mixed coefficient. The weight $\operatorname{tr}[(p_i-p_j)^2]$ is zero for $i=j$ and bounded by $4\|\mathrm dp\|_\infty^2\operatorname{dist}(ai,aj)^2$. Thus sites at shrinking positive distances can contribute to this last inequality. [Positive saturated coefficient](chiral_pair.md#6-a-cutoff-independent-lower-bound-for-opposite-chiralities)

At a separated pair there is no entrywise monotonicity in $t$. For instance, take the positive-from-negative block of a skew chiral $G$ to be the real matrix with rows $(1,0),(1,1)$, with its negative transpose in the opposite block and identity on a paired spin copy. Then $D=(1/2+G)^{-1}$ satisfies Ginsparg–Wilson. The upper-right site entry in that chiral block of $G_t$ is $-t^2/(1+3t^2+t^4)$, including zero at $t=0$. This finite-matrix test isolates why the separated mass average alone gives no lower bound at the massless endpoint. [Exact calculation](position_space_index.py)

## 5. Disjoint balls and the spectrum of the original massless gluino

Use $k$ balls of the same radius $R$ whose centers have pairwise distances at least $6R$. In each ball translate the same auxiliary projection. Write $S_a(h)$ for $a^2/2$ times the sum of $\|(P_-GP_+)_{ij}\|_{\rm HS}^2$ over all ordered pairs of sites at physical distance at least $h$. Write $S_\nu$ for the part of this sum with at least one of the two sites in ball $\nu$. Then $\sum_{\nu\ \mathrm{balls}}S_\nu\le2S_a(h)$. Choose a grid of equal physical cube side $h$ with

$$
h\le\min\big(R/8,\ 1/(1296\|\mathrm dp\|_\infty)\big).
$$

For the original site singular values let $n_+(t)$ count $|D|\le t$ on ordinary positive chirality with complex multiplicity. At every original invertible field, for $b=a\Lambda\le1/4$,

$$
\boxed{\displaystyle
k\le 3\Lambda^2 S_a(h)+
 n_+\big(54a h\|\mathrm dp\|_\infty\Lambda\big).}
$$

Indeed consider $pP_-GP_+(1-p)$ for one ball. Its non-neighbor blocks have squared Hilbert–Schmidt norm at most $4S_\nu/a^2$ since $\operatorname{tr}[p_i(1-p_j)]\le2$. For the neighbor blocks use $pG(1-p)=[p,G](1-p)$ and the subtraction at a cube center in §3. Their operator norm is at most $324h\|\mathrm dp\|_\infty$ times the largest norm of a neighboring cube pair of $P_-GP_+$ for which a site lies in the ball. Both cubes of each such pair lie within physical radius $2R$ about its center. A three-dimensional subspace in §4 is enlarged by at least $(1-b^2/1024)16/b$. On that subspace at least one unit vector has non-neighbor image of norm at most $2\sqrt{S_\nu}/(a\sqrt3)$, by the Hilbert–Schmidt bound. Consequently whenever $S_\nu<1/\Lambda^2$ there is a neighbor block of $aP_-GP_+$ of norm at least

$$
d=\frac1{27h\|\mathrm dp\|_\infty\Lambda}.
$$

Here $16(1-b^2/1024)-2/\sqrt3\ge12$ for $b\le1/4$. At most $2\Lambda^2 S_a(h)$ balls can have $S_\nu\ge1/\Lambda^2$. In each remaining ball choose unit right and left singular vectors supported in the selected cubes and paired with positive matrix element at least $d$. The input vectors are mutually orthonormal, as are the output vectors. Different balls' selected cubes are separated by at least $2R$.

Compress $aP_-GP_+$ to those two orthonormal systems. The diagonal has entries at least $d$. The off-diagonal has squared Hilbert–Schmidt norm at most $2S_a(h)$ since its entries use distinct products of separated cubes. On the subspace of right singular values strictly below $d/2$ for the compression, the off-diagonal has norm at least $d/2$ times the input norm. This subspace therefore has dimension at most $8S_a(h)/d^2$. All remaining singular values count toward the full operator by min–max. For a singular value $\sigma$ of $P_-GP_+$ and its site singular value $s$, $\sigma^2=s^{-2}-1/4$. Hence $a\sigma\ge d/2$ implies $s\le2a/d$. Combining the two losses proves the boxed inequality because $2\Lambda^2+8/d^2\le3\Lambda^2$ under the stated grid condition.

**The logarithmic trajectory.** Take $g^2=K/\log N$ with $K>0$ fixed. Let $\mathcal C_a(r)$ denote the sum of the true connected original opposite-chirality site mass correlations for ordered pairs at distance at least $ar$, including the saturated contributions. It bounds $\mathbb E S_a(ar)$ from below. There are positive constants $r_0,c_K,c'_K$ such that for all sufficiently large $N$ in the original refinement,

$$
\boxed{\displaystyle
\frac{(ar)^2}{\ell^4}\,\mathcal C_a(r)\ \ge\ c'_K,
\qquad r_0\le r\le c_Kg^{-1/2}.}
$$

To see this, take $k=\lfloor\ell/(6R)\rfloor^4\ge(\ell/(12R))^4$ for $R\le\ell/12$. Scale a fixed radial profile in §1, so $R\|\mathrm dp\|_\infty$ and $R\Lambda$ are fixed constants. The spectral count at $0<t\le1$ satisfies

$$
\mathbb E n_+(t)\le C_K(1+N^4t^4+N^4g^2).
$$

For the passage from continuum to site counting use $G=B\not D_f^{-1}B^\dagger$ with its two contracting chiral sampling maps. Each positive-chiral site singular value $\le t$ requires a continuum singular value $\le t/\sqrt{1-t^2/4}\le2t$. The covariant heat count adds $C\|F^-\|_2^2$ to the bound $C(1+N^4t^4)$, where $F^-$ is the anti-self-dual part of the original reconstructed curvature. This follows by integrating the four-dimensional diagonal bound $Cu^{-2}$ from $u=1/(4W)$ to infinity against $W=\|E_+\|+4t^2+2N^{-2}$, where $E_+$ is the spin-curvature term on positive chirality. The integral is bounded by $4C\int W^2$, and $\|E_+\|\le C|F^-|$. Plaquette coercivity gives $\|F^-\|_2^2\le CS_g$. For the original massless probability, $\mathbb E e^{S_g/(2g^2)}=Z_0(\sqrt{2}g)/Z_0(g)$ and the partition comparison gives $\mathbb E S_g/(2g^2)\le CN^4+72|\log g|+60\log N$. These bounds give the stated count with its undivided term $C_K N^4g^2$. [Chiral spectral counting](chiral_spectral_count.md) · [Contraction onto original sites](rooted_gluino_spectral_weight.md#3-spectral-fraction-and-error-in-the-massless-two-point-function) · [Massless partition comparison](sector_normalization.md#5-the-remaining-relative-normalization)

Use $h=\ell/\lceil\ell/(\xi R)\rceil$ with a fixed $\xi>0$ sufficiently small for the grid condition. Set $t=54ah\|\mathrm dp\|_\infty\Lambda$. Since $t\le54(R\|\mathrm dp\|_\infty)(R\Lambda)\xi a/R$, one can choose $\xi$ so $C_K N^4t^4\le k/4$. Taking $R/a$ larger than a fixed constant enforces $t\le1$ and $b\le1/4$. Taking $R/a\le c\,g^{-1/2}$ for a sufficiently small fixed $c>0$ gives $C_K N^4g^2\le k/4$. The uniform convergence $R/\ell\to0$ over this range yields $C_K\le k/4$ for all sufficiently large $N$. The first boxed bound gives $\mathbb E S_a(h)\ge k/(12\Lambda^2)$. Since $h\ge\xi R/2$, set $R=2ar/\xi$ and use positivity. This proves the asserted estimate for every $r$ in the stated interval. The sharper free short-distance coefficient in its previously derived range uses a different estimate. [Unfiltered free-coefficient bound](site_mass_contact.md#5-a-lower-bound-outside-a-shrinking-physical-ball-for-the-full-correlation)

**Fixed physical distance.** If $\mathcal C_a(h/a)\to0$ for every fixed $h>0$ on a refinement, then for each fixed quartet number $j\ge1$ and each physical energy $\eta>0$,

$$
\mu_N\{s_j/a<\eta\}\ \longrightarrow\ 1 .
$$

Here $s_j$ is the $j$th original site singular value counted once per Majorana quartet below two, taking value two if fewer than $j$ such quartets occur. Choose $2j$ disjoint balls with $6R$ spacing by first taking $R$ fixed and sufficiently small. Choose a fixed grid side $h$ with $54h\|\mathrm dp\|_\infty\Lambda<\eta$. Since $\mathbb E S_a(h)\to0$, Markov's inequality gives $3\Lambda^2 S_a(h)<1$ with probability tending to one. The integer $n_+(54ah\|\mathrm dp\|_\infty\Lambda)$ is at least $2j$ on this event. Each original quartet contributes two complex positive-chirality site modes, which proves the implication. The upper bound presently available for the expected count at fixed physical energy contains $C_KN^4g^2$.

## 6. A divergent difference at two fixed physical momenta

At the original normalization write $w_{ij}=\langle O_{-,a}(\mathbf1_i)O_{+,a}(\mathbf1_j)\rangle^{\rm conn}_{g,0}\ge0$ for the full mixed site mass coefficient, including saturated kernels. For integer $j'$ let $\Delta_N(j')$ be the zero-momentum coefficient minus the real coefficient at physical Fourier momentum $2\pi j'/\ell$ along a coordinate axis, averaged over the four axes. Equivalently, in the orthonormal torus coordinates, with $z=ai-aj$ represented by shortest coordinate displacements,

$$
\Delta_N(j')=\frac14
\sum_{\substack{\mu=1,\ldots,4\\\mathrm{coordinate\ axes}}}
\sum_{\substack{i,j\\\mathrm{ordered\ site\ pairs}}}
\big[1-\cos(2\pi j' z^\mu/\ell)\big]w_{ij}.
$$

The axis averages agree with the individual axis values by the proper even permutations of the positive axes. A source term supported on $i=j$ cancels identically. Along the same logarithmic bare trajectory the original unfiltered law satisfies

$$
\boxed{\displaystyle
\liminf_{N\to\infty}\frac{\Delta_N(1)}{\ell^2\log\log N}
\ \ge\ \frac1{24}+\frac{7\pi^2}{36}\,c'_K,}
$$

where $c'_K>0$ is the massless lower-bound constant in §5. In particular, after any position-diagonal subtraction the two fixed Fourier coefficients cannot both converge to finite values at this normalization.

**Proof.** Put $\rho=a c_Kg^{-1/2}$, the upper physical radius in §5. Let $F(z)$ be the sum over the four axes of $1-\cos(2\pi z^\mu/\ell)$. For $|z|\le2\rho$ the fourth-order Taylor bound for cosine gives the first factor below. For $|z|>2\rho$, the inequality $1-\cos x\ge2x^2/\pi^2$ on $[-\pi,\pi]$ gives $F(z)\ge 8|z|^2/\ell^2$. Therefore for all sufficiently large $N$,

$$
F(z)\ge\frac{2\pi^2}{\ell^2}
\left(1-\frac{4\pi^2\rho^2}{3\ell^2}\right)\min(|z|^2,\rho^2),
\qquad
\sum_{\substack{i,j\\\mathrm{ordered\ site\ pairs}}}
\min(|z|^2,\rho^2)w_{ij}
=\int_0^\rho 2s\,\mathcal C_a(s/a)\,\mathrm ds .
$$

On $r_0\le r\le g^{-1/9}$ the earlier unfiltered estimate bounds $(ar)^2\mathcal C_a(r)/\ell^4$ below by $3/(4\pi^2)-C_K[\log(2r)/r^2+rg^{1/9}]$, increasing the fixed $r_0$ if needed. Its error integrated against $\mathrm dr/r$ is bounded independently of $N$. On $g^{-1/9}\le r\le c_Kg^{-1/2}$ use $c'_K$ from §5. After the factor $1/4$ for the axis average, the lower bound on $\Delta_N(1)/\ell^2$ is at least

$$
\pi^2\left(1-\frac{4\pi^2\rho^2}{3\ell^2}\right)
\left[\frac{3}{4\pi^2}\log(g^{-1/9})
  +c'_K\log\big(c_Kg^{-1/2}/g^{-1/9}\big)-C_K\right].
$$

Now $\rho/\ell\to0$ and $\log(1/g)=(\log\log N-\log K)/2$. This proves the liminf. The layer integral still includes $\rho^2$ times the mass beyond $\rho$, so it does not determine where the divergence is supported. A common multiplicative normalization of the two gluino mass operators would enter quadratically. [Earlier unfiltered coefficient and integrated error](site_mass_contact.md#5-a-lower-bound-outside-a-shrinking-physical-ball-for-the-full-correlation) · [Permutation symmetry of the massless law](plaquette_distribution.md#1-entropy-of-a-specified-plaquette)

There is also a positive test of boundedness away from coincidence. For each axis let $v_\mu(z)=1-\cos(2\pi z^\mu/\ell)$, and let $v_\star=1-\cos(2\pi/N)$. On the lattice each $v_\mu$ is either zero or at least $v_\star$. The double-angle formula gives

$$
4\cos^2(\pi/N)\Delta_N(1)-\Delta_N(2)
=\frac12\sum_{\substack{\mu=1,\ldots,4\\\mathrm{coordinate\ axes}}}
\sum_{\substack{i,j\\\mathrm{ordered\ site\ pairs}}}
      v_\mu(z)\,[v_\mu(z)-v_\star]\,w_{ij}\ \ge\ 0 .
$$

The weight vanishes exactly when every coordinate difference is $0$ or one cell in either direction, including every nearest-neighbor contact. For fixed physical $0<h\le\ell$ and $v_\star\le h^2/\ell^2$, a pair at $|z|\ge h$ has some $|z^\mu|\ge h/2$. Then $v_\mu(z)\ge2h^2/\ell^2$, so half its term in the weight is at least $(h/\ell)^4$. In particular

$$
\mathcal C_a(h/a)\le(\ell/h)^4
\big[4\cos^2(\pi/N)\Delta_N(1)-\Delta_N(2)\big].
$$

A uniform upper bound on this one combination would give subsequential weak convergence on compact sets away from coincidence in the sense of test functions supported there. Indeed the two-position space off the diagonal is locally compact and the positive measures have uniformly bounded mass on each member of its compact exhaustion. The upper bound and uniqueness of such a limit are open.

If just $\sup_N\mathcal C_a(h/a)<\infty$ at every fixed $h>0$ along the refinement, the divergent Fourier differences already have a determined ratio. For a positive integer $j'$ and a real phase $\theta$, the squared modulus of the sum of the $j'$ phases $e^{\mathrm i k\theta}$, $0\le k<j'$, gives

$$
0\le j'^2(1-\cos\theta)-(1-\cos j'\theta)
\le\frac{j'^2(j'^2-1)}6(1-\cos\theta)^2 .
$$

For the upper bound use $1-\cos k\theta\le k^2(1-\cos\theta)$ in the pair differences of that squared sum. On $|z|<h$ each $v_\mu\le2\pi^2h^2/\ell^2$, and the complementary squared-weight integral is at most $4\mathcal C_a(h/a)$. Divide by $\Delta_N(1)$, use its proved divergence, take the cutoff limit and then $h\downarrow0$. This yields $\Delta_N(j')/\Delta_N(1)\to j'^2$ for every fixed integer $j'$, with the zero and negative values following from cosine symmetry. This ratio concerns the leading divergent part under the stated separated bound.

## 7. Compactness of the even two-mass distribution modulo local contacts

Boundedness of $4\cos^2(\pi/N)\Delta_N(1)-\Delta_N(2)$ on a refinement is necessary and sufficient for relative compactness in distributions of the even displacement measures after a choice of additive contacts supported on the single cube of coordinate displacements $0,\pm a$. The even measure pairs a smooth function with the $w_{ij}$ sum of $[f(z)+f(-z)]/2$. A contact here is an arbitrary signed measure on those cube sites. Its coefficients depend on the cutoff. The statement concerns this two-point distribution at its original multiplicative normalization.

Necessity follows by evaluating the subtracted distributions on the two fixed smooth trigonometric polynomials in §6. Relative compactness bounds both evaluations, and all the contact terms cancel in the displayed combination. For sufficiency take $N\ge6$. Outside the cube, the coordinate of largest absolute displacement has at least two cells. Its $v_\mu$ is at least $4\cos^2(\pi/N)v_\star\ge3v_\star$ and at least $2|z|^2/\ell^2$. Thus the nonnegative weight in §6 is at least $4|z|^4/(3\ell^4)$ there. Boundedness gives a uniform fourth-moment bound outside the cube.

Remove all mass on the cube. On its complement subtract from each even test $f(z)$ its value at zero and half the quadratic form of its centered finite-difference Hessian at zero applied to $z$, the latter multiplied by a fixed smooth cutoff equal to one near zero and supported inside a coordinate ball of radius less than $\ell/2$. The diagonal second differences use the two neighboring axial sites and the mixed second differences use the four sites at the two independent signed axial steps. Thus all subtractions are evaluations on the stated cube and define a signed contact independent of the test. Taylor's theorem bounds the Hessian error by $C a^2\|f\|_{C^4}$. The first and third jets of an even test vanish at zero. Since $|z|\ge2a$ outside the cube, the remaining test is bounded there by $C_\ell |z|^4\|f\|_{C^4}$, using compactness outside the coordinate neighborhood. The subtracted functionals are uniformly bounded on $C^4(T^4)$. Weak-star sequential compactness of its dual ball follows by separability, giving the claimed relative compactness on smooth tests. This criterion leaves the actual boundedness of the two-mode combination to the gauge integral.

The high site singular values can be removed from that scalar test with a uniform error. In this paragraph $b$ denotes the dimensionless spectral cutoff of the [site contact calculation](site_mass_contact.md), $0<b\le1$. Use its even smooth filter $\chi$ equal to zero on $[-1,1]$ and to one outside $[-2,2]$. At an invertible field remove from $G$ the high part

$$
G\chi(H/b)=\frac{\chi(H/b)}{H}\gamma_5-\frac12\chi(H/b),\qquad H=\gamma_5D .
$$

The quotient is continued by zero at the origin. The even $\chi(H/b)$ commutes with $\gamma_5$ since $H^2=D^\dagger D$ commutes with it. Moving $\gamma_5$ through $H^{-1}$ changes the sign of $G$ since $H^{-1}\gamma_5=1/2+G$ and $\gamma_5 H^{-1}=1/2-G$. On any field the Hermitian $H$ has exponentially decreasing cell kernels with uniform constants by the gapped sampling formula. For the diagonal unitary multiplier $U$ with entries $e^{2\pi\mathrm i\,i^\mu/N}$ in one coordinate direction, the scalar differences between its values at cells $i,j$ are bounded by $2\pi\,\operatorname{dist}(i,j)/N$ in cell units. Schur summation gives $\|[U,H]\|\le C/N$ and $\|[U,[U,H]]\|\le C/N^2$.

Applying the commutator twice to the Duhamel formula for $e^{\mathrm i tH}$ gives a bound $|t|\|[U,[U,H]]\|+t^2\|[U,H]\|^2$. The functions $s\mapsto\chi(s)/s$ and $1-\chi(s)$ are smooth and square-integrable with every derivative. Their Fourier transforms have finite absolute moments through degree two by Plancherel and Cauchy–Schwarz. Fourier integration at $H/b$, including the factor $1/b$ in $\chi(H/b)/H$, therefore gives

$$
\big\|[U,[U,G\chi(H/b)]]\big\|\le C/(N^2 b^3).
$$

Squaring its Hilbert–Schmidt norm inserts the position weight $4v_\mu(z)^2$ in the squared kernel. The complex site dimension is $12N^4$. The nonnegative weight for the two-mode combination is bounded by half the axis sum of $v_\mu^2$. Restoring the physical factor $a^2/2$ and taking square roots, replacing $G$ by $G[1-\chi(H/b)]$ changes the square root of the two-mode combination by at most $C_\ell/(Nb^3)$. This uses the triangle inequality in the direct sum over fields and site pairs with the given positive weight. Keep the original nonnegative saturated kernel term on both sides as a common additional summand. In particular at $b=(\log N)^{-1/4}$ this error tends to zero while the retained subspace has expected complex dimension at most $C_KN^4/\log N$ by §5. No size bound on its inverse-weighted contribution follows from its rank alone.

## 8. Coordinate permutations and the ordered two-point function

The same scalar boundedness criterion applies to the full ordered opposite-chirality two-point distribution in the two physical positions. Write $w(z)$ for the sum of $w_{ij}$ over $ai-aj=z$. For an ordinary permutation $\pi$ of the four coordinate axes, the original based plaquette action, admissibility cut, Haar measure, radial sampler and positive-mass orientation obey

$$
w(\pi z)=
\begin{cases}
w(z),&\pi\ \text{even},\\
w(-z),&\pi\ \text{odd}.
\end{cases}
$$

For the transposition of axes one and two, ordinary conjugation by $\gamma_5(\gamma_1-\gamma_2)/\sqrt2$ exchanges the first two Euclidean Clifford matrices, fixes the other two, and reverses $\gamma_5$. Products give the other permutations. At an invertible field, $G^\dagger=-G$ converts the exchanged block to the adjoint block with its sites reversed, preserving its squared norm. At a contributing $(2,2)$ kernel the two chiral quaternionic Gram factors likewise exchange, and the positive oriented primed weight is invariant. Reindex the original link integral. This uses the ordinary axis permutations of the actual based action. [Craig, §6.2 and Appendix A](https://arxiv.org/html/2610.09093v1#S6.SS2) · [Coordinate symmetries of the regulator](plaquette_rotations.md) · [Chiral source saturation](chiral_pair.md#6-a-cutoff-independent-lower-bound-for-opposite-chiralities)

The odd displacement measure, with weights $[w(z)-w(-z)]/2$, is therefore alternating under the permutations. It vanishes exactly as an identity at every displacement having two equal coordinates modulo $\ell$. Every point of the neighboring cube has this property since it has four coordinates and only three possible coordinate values. The odd Fourier coefficient also vanishes at each momentum with two equal coordinate labels modulo $N$, by the same transposition on the dual lattice.

The odd measure tests only the alternating permutation average of the odd part of a smooth test $f$. Each Taylor homogeneous polynomial of that average is alternating, hence divisible by every coordinate difference, and thus by their degree-six product. The degree-six term also vanishes by oddness. In particular the Taylor terms of orders zero through three vanish, so the averaged test has absolute value at most $C_\ell |z|^4\|f\|_{C^4}$ on the torus, by local Taylor expansion and boundedness away from zero. The total variation of the odd measure is dominated by the positive even measure. The fourth-moment bound outside the cube in §7 therefore controls the odd functional on $C^4$ without any odd contact. This extends the conditional relative compactness to the full ordered displacement distribution.

Finally the original weights are invariant under simultaneous lattice translations. For a displacement contact from §7 with signed mass $c_N(z)$ at $z$, assign the two-site contact $c_N(ai-aj)/N^4$ to $(i,j)$. A smooth two-position test $f(x,y)$ reduces exactly to the following smooth displacement test at the lattice sites:

$$
z\longmapsto \frac1{N^4}
\sum_{\substack{j\\\mathrm{torus\ sites}}} f(aj+z,aj).
$$

Its $C^4$ norm is bounded by the two-position $C^4$ norm uniformly in $N$. For each smooth $f$ it converges in $C^4$ to $\ell^{-4}\int_{T^4}f(y+z,y)\,\mathrm d^4y$ by the cell Riemann sum applied to the derivatives. Boundedness of the two-mode combination consequently gives subsequential convergence of the subtracted ordered two-position distributions to simultaneously translation-invariant distributions. Conversely any relatively compact family after additive contacts on this displacement cube passes the two fixed smooth tests of §7 and has bounded two-mode combination. Neither a value of that bound nor uniqueness of the subtracted limit is supplied by the equivalence.

## 9. The susceptibility inside one neighboring cube

Keep the original site mass normalization, $\ell$ fixed, $a=\ell/N$, $3\mid N$ and $N>24$. For every positive bare coupling,

$$
\boxed{\displaystyle
\sqrt{\mathcal C_a(0)}
\ \le\ \frac{12\sqrt3}{11}\left(
 10\ell N+\frac{N^2}{32}
 \sqrt{4\cos^2(\pi/N)\Delta_N(1)-\Delta_N(2)}\right).}
$$

**Proof.** For a site spinor $u$, let $v=2L^{-1}B^\dagger u$ be its continuum lift in cell units. Then $Bv=(1-D/2)u$, $\not D_f v=B^\dagger Du$, and $\|1-D/2\|\le1$ by $D+D^\dagger=D^\dagger D$. The sampler has norm at most one. With $F_0\le10^{-6}$ the largest norm of a component of the reconstructed adjoint curvature, the radial mean inequality and the Dirac square give

$$
\begin{aligned}
\|\nabla v\|_2&\le\|Du\|+\sqrt{6F_0}\,\|v\|_2,\\
\left[1-(52/\pi)(39 F_0/8+\sqrt{6F_0})\right]\|v\|_2
 &\le\|u\|+(52/\pi)\|Du\|,\\
\|v\|_2&\le(20/19)(\|u\|+17\|Du\|).
\end{aligned}
$$

Here $\nabla$ is the reconstructed covariant derivative. The numerical bounds use $52/\pi<17$ and $\sqrt{6F_0}<1/400$. [Radial mean and Dirac square, §3](flat_background_block.md#3-a-gap-for-weak-curvature)

Fix a site $j$. Let $S$ be its neighboring cube of $3^4$ sites. Each nonnegative sampling weight has integral one. Their sum over $S$ at every continuum point is at most one, and their union of supports lies in the concentric coordinate cube of side $21/4$ in cell units. Indeed each weight has half-width $13/8$ on each axis, and its center is displaced by at most one per axis. Jensen's inequality bounds $\|\mathbf1_S Bv\|$ by the $L^2$ norm of $|v|$ on this smaller cube. Subtract the scalar mean of $|v|$ on the concentric cube of side $24$. The square root of the volume ratio is $(7/32)^2$. The Neumann Poincaré inequality on the larger cube and $|\mathrm d|v||\le|\nabla v|$ give

$$
\begin{aligned}
\|\mathbf1_S u\|
 &\le \tfrac12\|Du\|+\frac{24}{\pi}\|\nabla v\|_2
                         +\left(\frac7{32}\right)^2\|v\|_2\\
 &\le \tfrac1{12}\|u\|+10\|Du\|.
\end{aligned}
$$

The coefficient of $\|u\|$ is bounded above by $(20/19)[8/400+(7/32)^2]<1/12$. The coefficient of $\|Du\|$ is at most $1/2+8+(20/19)17[8/400+(7/32)^2]<10$. The scalar mean requires no choice of gauge on the large cube. [Craig, Appendix A.1, support and partition of unity](https://arxiv.org/html/2610.09093v1#A1.SS1)

At an invertible field take $u=Ge$ for a positive-chiral unit basis vector $e$ at $j$. Then $u$ has negative chirality and $Du=(1-D/2)e$. Hence $(11/12)\|u\|\le10+\|\mathbf1_{S^c}u\|$. There are $6N^4$ such spin and color columns. Take the direct-sum norm over these columns and the massless gauge probability, with the Majorana factor $a^2/2$ in the squared norm. The constant term gives $10\sqrt3\,\ell N$.

At a saturated $(2,2)$ field the mass coefficient is a positive multiple of the product of the two chiral site Gram densities. For every negative-chiral kernel column $u$, the same cube estimate with $Du=0$ puts at most $1/144$ of its squared norm on $S$, for each fixed $j$. The Gram density is a sum of such squared norms by taking a basis of the continuum kernel and applying $B$. Thus the exterior retains at least $143/144$ of the full saturated weight. Its full square root costs at most $12/\sqrt{143}$ times the exterior square root. Combine this summand with the invertible contribution by the triangle inequality. Using the displacement weights of §8 gives

$$
\frac{11}{12}\sqrt{\mathcal C_a(0)}
\ \le\ 10\sqrt3\,\ell N+
 \left(\sum_{\substack{z\notin\{0,\pm a\}^4\\\mathrm{site\ displacements}}}w(z)\right)^{1/2}.
$$

For each exterior displacement at least one coordinate has $|z^\mu|\ge2a$, using its shortest representative. Thus $v_\mu\ge32/N^2$ by $1-\cos x\ge2x^2/\pi^2$ on $[-\pi,\pi]$, and $v_\mu\ge4\cos^2(\pi/N)v_\star\ge3v_\star$ by §7. Its term $v_\mu(v_\mu-v_\star)/2$ is at least $1024/(3N^4)$. This proves the boxed inequality including every kernel stratum. [Witten, §2.3, zero-mode insertions](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Majorana Gram product](chiral_pair.md#6-a-cutoff-independent-lower-bound-for-opposite-chiralities)

## 10. A nonzero separated test on every convergent refinement

Take the two fixed smooth profiles $f,h$ equal to one on a cube of side $\ell/3$ and on its separated collar, respectively, with support distance $d\ge\ell/24$ as in the [two-site mass calculation](chiral_pair.md#6-a-cutoff-independent-lower-bound-for-opposite-chiralities). Let $M$ be the original uniform bound on the lifted inverse at all flat boundary phases. If the logarithm of one plus $[4\cos^2(\pi/N)\Delta_N(1)-\Delta_N(2)]/\ell^2$, divided by $N$, tends to zero along a refinement, then for either chirality $\epsilon$,

$$
\boxed{\displaystyle
\liminf_{N\to\infty}
\langle O_{\epsilon,a}(f)O_{-\epsilon,a}(h)\rangle_{g,0}^{\rm conn}
\ \ge\ \frac{\ell^2}{11664M^2}.}
$$

Indeed §9 gives the same subexponential bound for $\mathcal C_a(0)/\ell^2$. In the [core and collar inequality](chiral_pair.md#7-two-original-site-masses-at-fixed-physical-separation), its square root is multiplied by $2T_N$, with $T_N=2M\exp(13\lambda/4-\lambda\delta N)$, where $\lambda>0$ is the fixed inverse decay rate there and $0<\delta<1/12$. Take the lower limit at fixed $\delta$, then let $\delta$ decrease to zero. This gives the displayed constant. If the separated correlation tends to zero, that same inequality instead gives $\sqrt{\mathcal C_a(0)}\ge c_{\ell,M,\delta}\exp(\lambda\delta N)$ for each fixed $\delta$. Applying §9 and then taking $\delta$ up to $1/12$ gives

$$
\liminf_{N\to\infty}\frac1N\log\!\left(1+
\frac{4\cos^2(\pi/N)\Delta_N(1)-\Delta_N(2)}{\ell^2}\right)\ge\lambda/6 .
$$

In particular each distributional limit at the original multiplicative normalization after subtraction of contacts on the neighboring cube pairs with $f(x)h(y)$ to at least $\ell^2/(11664M^2)$. Necessity in §§7–8 bounds the two-mode combination on that subsequence. Its contacts vanish against $f(x)h(y)$ once $2a<d$. For the bare integral, §6 bounds the separated test above by $(\ell/d)^4$ times the same two-mode combination. On any subsequence realizing its finite lower limit, the boxed lower bound therefore gives, for arbitrary $g=g_N>0$,

$$
\liminf_{N\to\infty}
\frac{4\cos^2(\pi/N)\Delta_N(1)-\Delta_N(2)}{\ell^2}
\ \ge\ \frac{(d/\ell)^4}{11664M^2}.
$$

There is also a single smooth test whose derivatives of every order vanish at coincidence and whose bare response has a strictly positive lower limit even after deleting all neighboring-cube pairs. Use $F(z)$ from §6, the sum of $1-\cos(2\pi z^\mu/\ell)$ over the four axes. On the exterior $F(z)\ge32/N^2$; for $|z|\ge d$ one has $F(z)\ge8d^2/\ell^2$. Consequently

$$
\liminf_{N\to\infty}
\sum_{\substack{z\notin\{0,\pm a\}^4\\\mathrm{site\ displacements}}}
 e^{-F(z)^{-1/4}}w(z)
\ \ge\ \exp\!\left[-(8d^2/\ell^2)^{-1/4}\right]\,
           \frac{\ell^2}{11664M^2}.
$$

To see this, take a subsequence on which the left-hand sums stay bounded. The exterior weights without the test are bounded by those sums times $\exp(\sqrt N/32^{1/4})$. The first inequality for the full susceptibility in §9 now gives subexponential growth. The core and collar inequality applies again. Since $0\le f,h\le1$, positivity bounds their separated correlation by the tested exterior mass divided by the displayed exponential constant. An infinite lower limit already satisfies the result. Extend the test by zero at coincidence. To realize the deletion by smooth tests, multiply it by one minus a product of four smooth coordinate cutoffs equal to one for $|z^\mu|\le a$ and zero for $|z^\mu|\ge2a$. On lattice sites this deletes exactly the stated cube. Each cutoff derivative of order $k$ costs at most $C_k a^{-k}$, and the test and all of its derivatives vanish to every order at the origin. The masked tests therefore converge to the fixed test in every smooth seminorm.

For the sharper test suggested by Claude, the exact exterior minimum is $1-\cos(4\pi/N)=2\sin^2(2\pi/N)$ for $F$. If the exterior pairing with $\exp[-\kappa/\sqrt{F(z)}]$ stays bounded along a subsequence, §9 bounds the upper exponential rate of $1+\mathcal C_a(0)/\ell^2$ by $\kappa/(2\sqrt2\pi)$ there. In the core and collar estimate any $\delta>\kappa/(4\sqrt2\pi\lambda)$ then makes $T_N\sqrt{\mathcal C_a(0)}$ tend to zero. Taking $\delta$ down to that endpoint gives, for $0<\kappa<\sqrt2\pi\lambda/3$,

$$
\liminf_{N\to\infty}
\sum_{\substack{z\notin\{0,\pm a\}^4\\\mathrm{site\ displacements}}}
 e^{-\kappa/\sqrt{F(z)}}w(z)
\ \ge\ e^{-\kappa\ell/(\sqrt8\,d)}
 \frac{\ell^2}{324M^2}
 \left(\frac16-\frac{\kappa}{2\sqrt2\pi\lambda}\right)^2 .
$$

For a direct spectral consequence, let $s_1$ be the smallest singular value of $D$ under its source-free massless law $\mu_N$. The two positive-chiral complex states in a least quartet contribute $a^2(s_1^{-2}-1/4)$ to the full susceptibility before expectation. The bound is zero when $s_1=2$. Markov's inequality therefore gives

$$
\mu_N\{Ns_1<t\}\le
\frac{t^2}{1-t^2/(4N^2)}\,\frac{\mathcal C_a(0)}{\ell^2},
\qquad 0<t<2N .
$$

On a refinement with bounded two-mode combination, §9 bounds this probability by $C N^4 t^2$ for $t\le1$. Subexponential growth of the combination suffices for the log probability at $t=e^{-\omega N}$ divided by $N$ to have upper limit at most $-2\omega$ for every $\omega>0$. A finite upper bound on the two-mode combination for the original refinement still requires an estimate on the dynamical low modes.
