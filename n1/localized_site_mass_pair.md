# Local chiral Dirac modes forced by a vanishing separated site correlation

Use the periodic massless gauge law $\mu_N$, the fixed period $\ell$, the spacing $a=\ell/N$ and the two opposite-chirality site masses on the separated cube and collar of the [two-site estimate](chiral_pair.md#7-two-original-site-masses-at-fixed-physical-separation). Fix $0<d<\ell/24$. In addition to that one correlator, consider the unfiltered positive sum

$$
 \sum_{\substack{i,j\ \mathrm{lattice\ sites}\\ \operatorname{dist}(ai,aj)\ge d}}
 \langle O_{-,a}(\mathbf1_i)O_{+,a}(\mathbf1_j)\rangle^{\rm conn}_{g,0}.
$$

Assume that the cube–collar correlation tends to zero and that the logarithm of one plus this sum divided by $\ell^2$ is $o(N)$. These two hypotheses hold in particular if the displayed sum tends to zero, since the support gap of the cube and collar profiles exceeds $\ell/24$.

There is $c_d>0$ such that, with probability tending to one, some ball of radius $3d$ centered at a lattice site supports **both** a unit positive-chirality spinor and a unit negative-chirality spinor with

$$
 \ell\|\not D_{\rm phys}\psi_+\|_2\le e^{-c_dN},\qquad
 \ell\|\not D_{\rm phys}\psi_-\|_2\le e^{-c_dN}.
$$

Here $\not D_{\rm phys}=a^{-1}\not D_f$ under the unitary change from cell to physical coordinates. These first Sobolev trial sections have closed support in the ball and zero boundary trace for the original periodic connection. Each has an orthogonal partner under charge conjugation. In the prescribed ball of radius $4d$ about the origin, the lower limit of the probability of these same two bounds is at least $\pi^2d^4/(2\ell^4)$.

## 1. The two columns lie in one ball

On the invertible support of $\mu_N$, put $G=D^{-1}-1/2$ for the contact-subtracted site inverse. The expectation of $a^2/2$ times the sum of squared complex Hilbert–Schmidt block norms of $P_-G$ over all the displayed distant pairs is at most the full sum. This uses the nonnegative $(2,2)$ kernel term. Let $0<\omega<\lambda/12$ for the decay rate $\lambda$ of the gapped cell inverse in the two-site estimate. Markov's inequality and the subexponential hypothesis imply that the square root of the unscaled sum of distant squared norms is at most $\sqrt2 N e^{\omega N/2}$ with probability tending to one. The same event controls the opposite chiral block since $G^\dagger=-G$. By the vanishing hypothesis the least site singular value satisfies $Ns_1<e^{-\omega N}$ with probability tending to one. Intersect these events. [Source positivity and the singular-value implication](chiral_pair.md#7-two-original-site-masses-at-fixed-physical-separation) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3)

At each such field the positive-to-negative block has operator norm $\|G\|=\sqrt{s_1^{-2}-1/4}\ge Ne^{\omega N}/2$. In local orthonormal site spin-color bases it is a square matrix of size $6N^4$. Some entry has absolute value at least $e^{\omega N}/(12N^3)$, since the operator norm is bounded by the size times the maximum entry. For large $N$ the sites of this row and column must have distance less than $d$. Write them as $i$ and $j$. Take the column of $G$ at the chosen basis vector of site $j$ and the column of $G$ at the chosen basis vector of site $i$. Skew adjointness gives the same large entry in modulus in both columns, whose outputs have opposite chiralities.

Restrict each column to sites at distance less than $d$ from its input. The norm discarded from each column is at most $\sqrt2 N e^{\omega N/2}$. The original columns have $D$-image of norm at most one, since $DG=1-D/2$ is the average of the identity and the unitary $1-D$. Also $\|D\|\le2$. The restricted columns retain the large entry and are both supported in $B_{2d}(ai)$. Normalize each to obtain a site column $v$ with

$$
 N\|Dv\|
 \le 12N^4e^{-\omega N}(1+2\sqrt2 N e^{\omega N/2})
 \le C N^5 e^{-\omega N/2}.
$$

This uses the same large matrix entry for the two columns. Small eigenvalues of the two chiral squares alone do not locate their trial sections in a common ball.

## 2. Return to the physical connection

For $v$ of chirality $\epsilon$ from §1 use the cell lift $w=2L^{-1}B^\dagger v$, with $L=\not D_f+2B^\dagger B$. The exact identities $Bw=(1-D/2)v$, $\not D_f w=B^\dagger Dv$ give

$$
 \|P_\epsilon w\|\ge\|BP_\epsilon w\|\ge1-\|Dv\|/2,\qquad
 \|\not D_f P_\epsilon w\|\le\|Dv\|.
$$

The output beyond $B_{5d/2}(ai)$ has norm at most $4M\exp(13\lambda/4-\lambda dN/(2\ell))$ by the weighted inverse estimate, with $M$ the common bound on $\|L^{-1}\|$. Multiply $P_\epsilon w$ by a cutoff equal to one through radius $5d/2$ and decreasing to zero at radius $3d$, with cell gradient bounded by $2a/d$. The lost norm is exponentially small. The Dirac product rule and normalization thus give, on returning to physical units,

$$
 \ell\|\not D_{\rm phys}\psi_\epsilon\|_2
 \le C_{d/\ell,M,\lambda}
       \left(N^5e^{-\omega N/2}+e^{-\lambda dN/(2\ell)}\right).
$$

Any fixed $0<c_d<\min(\omega/2,\lambda d/(2\ell))$ works eventually. Charge conjugation preserves the support, norms and chirality and squares to $-1$. [Block and kernel identities](physical_dirac_resolvent.md#1-a-finite-unitary-matrix-counts-the-physical-modes) · [Craig's local reconstruction](https://arxiv.org/html/2610.09093v1#A1)

Every site within distance $d$ of the center of a qualifying ball of radius $3d$ is the center of a qualifying ball of radius $4d$. The number of such sites divided by $N^4$ tends to the Euclidean four-ball volume $\pi^2d^4/(2\ell^4)$. The small balls lie inside the injectivity radius. Translation invariance identifies the mean of this fraction of qualifying sites with the probability for the specified center. This proves the claim for the fixed ball. Measurability also follows by expressing the two local infima of $\|\not D_{\rm phys}\psi_\epsilon\|_2^2$ as the first Dirichlet eigenvalues of the corresponding chiral squares on the ball, using the closed first-order quadratic forms on the first Sobolev space with zero boundary values.

## 3. An electric-curvature consequence on that same ball

Use $R=3d$ for the ball selected at each field and $R=4d$ for the ball about the prescribed center. Take an orthonormal frame on this Euclidean ball with any chosen unit direction as its $\nu$ axis. Craig's smooth connection across all cell faces has bounded physical curvature at each cutoff, with a cell-unit bound independent of $N$. [Reconstruction and uniform frames](fermion_refinement.md#2-an-extensive-short-time-bound) Write $\nabla_\mu$ for the physical covariant derivatives and $F_{\nu\mu}=[\nabla_\nu,\nabla_\mu]$ for their adjoint curvature on the spinors. Clifford multiplication gives $\gamma^\nu\not D_{\rm phys}=\nabla_\nu+K$, with tangential operator
$K=\sum_{\substack{\mu\ne\nu\\\mathrm{orthonormal\ axes}}}\gamma^\nu\gamma^\mu\nabla_\mu$ formally self-adjoint on each transverse slice. The commutator $[\nabla_\nu,K]$ is the Hermitian matrix $\sum_{\substack{\mu\ne\nu\\\mathrm{orthonormal\ axes}}}\gamma^\nu\gamma^\mu F_{\nu\mu}$, preserving chirality.

For a chiral trial section $v$ in the ball, let $E(s)$ be the essential supremum of the positive part of the largest eigenvalue of this commutator on its chirality and on the transverse slice at centered coordinate $s$. On the interval $[-R,R]$ take the scalar weight $\phi$ solving $\phi''=E$, $\phi(-R)=\phi(R)=0$. It is convex. With $w=e^\phi v$, integration by parts on the support gives

$$
\begin{aligned}
 \|e^\phi\not D_{\rm phys}v\|_2^2
 &=\|\nabla_\nu w\|_2^2+\|(K-\phi')w\|_2^2
   +\langle w,(\phi''-[\nabla_\nu,K])w\rangle\\
 &\ge \|\nabla_\nu w\|_2^2
 \ge \frac{\pi^2}{4R^2}\|w\|_2^2.
\end{aligned}
$$

For the last bound apply the interval Dirichlet inequality to $|w|$ on each line, extended by zero across the boundary of the ball, using $|\partial_\nu|w||\le|\nabla_\nu w|$. The calculation holds first for smooth compactly supported sections and extends in the zero-boundary form norm. The bounded function $E$ gives a weight with bounded second weak derivative. The interval Green function gives the exact oscillation of this weight, hence

$$
 \frac{2R}{\pi}\|\not D_{\rm phys}v\|_2
 \ \ge\ \|v\|_2 \exp\!\left[
 -\max_{|t|\le R}\int_{-R}^R
 \frac{(R+\min(t,s))(R-\max(t,s))}{2R}\,E(s)\,\mathrm ds\right].
$$

The Green function is at most $R/2$, and its integral in $s$ at fixed $t$ is $(R^2-t^2)/2$. Applying the inequality to each unit section of §2 forces **both** bounds below, on the same ball for each chirality and every unit direction,

$$
 R\int_{-R}^R E(s)\,\mathrm ds\ \ge\ 2c_dN+2\log\frac{\pi\ell}{2R},
 \qquad
 R^2\sup_{|s|\le R}E(s)\ \ge\ 2c_dN+2\log\frac{\pi\ell}{2R}.
$$

For fixed $R/\ell$, the latter bound requires $a^2\sup E(s)\ge (\ell/R)^2[2c_dN+2\log(\pi\ell/(2R))]/N^2$ in cell units. Admissibility supplies a fixed upper bound in those units. All curvatures here belong to the unshifted physical gluino connection. The probability of the local paired Dirichlet event on the logarithmic gauge trajectory remains undetermined. [Exact column and commutator checks](site_mass_contact.py)

## 4. Self-dual and anti-self-dual action in the common ball

Let $F^\pm=(F\pm *F)/2$ now denote the fundamental curvature two-forms of the unshifted connection, with $*$ the four-dimensional Hodge star and the Pauli inner product $-2\operatorname{tr}_{\mathbf2}(XY)$ of two Lie algebra elements $X,Y$. The norm of a two-form sums the squared norms of its components over unordered coordinate planes once. In either ball from §2 the two trial sections imply, for a constant independent of $N$ and the field,

$$
 \|F^+\|_{L^2(B_R)},\ \|F^-\|_{L^2(B_R)}
   \ \ge\ 3\pi-Ce^{-2c_dN/3},\qquad
 \frac12\int_{B_R}|F|^2\,\mathrm d^4x\ \ge\ 9\pi^2-C'e^{-2c_dN/3}.
$$

The integral is the continuum Yang–Mills action of the gluino connection on this ball, in the original Pauli convention.

**Spin-color coefficient.** On chirality $\epsilon$ let $E_\epsilon$ be the Hermitian curvature term of $\not D_{\rm phys}^\dagger\not D_{\rm phys}=\nabla^\dagger\nabla+E_\epsilon$. For $\epsilon=-$ it contains only $F^+$, and for $\epsilon=+$ only $F^-$. Each of the three independent plane components of $F^{-\epsilon}$ contributes twice its Weyl Clifford matrix times the adjoint color generator. The Weyl trace of two such Clifford matrices in the three plane directions is $-2\delta_{ij}$ in that orthonormal basis. The adjoint trace of two color generators is minus twice their Pauli inner product. Hence on the six complex spin-color components,

$$
 \operatorname{Tr}E_\epsilon=0,\qquad
 \operatorname{Tr}E_\epsilon^2=8|F^{-\epsilon}|^2,\qquad
 \|E_\epsilon\|\le\sqrt{8/3}\,|F^{-\epsilon}|.
$$

Indeed each eigenvalue occurs twice by quaternionic symmetry. The three eigenvalues counted once sum to zero. For any one of them, the other two have squared sum at least half its square. This proves the last bound. [Chiral spin curvature](self_dual_spectrum.md#1-multiplicities) · [Pauli trace forms](chiral_pair.md#1-integer-charge-for-the-reconstructed-adjoint)

**The weighted spinor estimate.** For one unit trial section $v$ write $D_{\rm phys}=\not D_{\rm phys}$ here. Clifford contraction $c$ from one-forms with spinor values satisfies $cc^\dagger=4$. For a unit real covector $\xi$ and a unit spinor $n$, the orthogonal projection of $\xi\otimes n$ onto $\ker c$ has squared norm $1-\|\gamma(\xi)n\|^2/4=3/4$. Pair with $\nabla v$ and take $n=v/|v|$ away from its zero set. The complementary pairing is bounded by $|D_{\rm phys}v|/4$. Maximizing over $\xi$ gives the almost-everywhere inequality

$$
 |\mathrm d|v||\ \le\ \frac{\sqrt3}{2}|\nabla v|+\frac14|D_{\rm phys}v|.
$$

The weak derivative of $|v|$ vanishes almost everywhere on its zero set. This is the projected-gradient proof of the refined Kato estimate with the Dirac remainder retained. [Calderbank–Gauduchon–Herzlich, §§1,3](https://arxiv.org/abs/math/9909116)

For any $\eta>0$ put $h=(|v|^2+\eta^2)^{1/2}$, $k=h^{-2/3}$ and $u=h^{2/3}-\eta^{2/3}$. For fixed $\eta$, $kv$ and $u$ have zero boundary trace and are first Sobolev functions by the Lipschitz chain rule. In the spin curvature identity tested against $kv$, the term from differentiating $k$ is $-(2/3)\int k|\mathrm dh|^2$, since $\operatorname{Re}\langle v,\nabla v\rangle=h\,\mathrm dh$. The preceding pointwise bound gives
$|\nabla v|^2\ge(4/3)|\mathrm dh|^2-(2/3)|\mathrm dh|\,|D_{\rm phys}v|$.
On the other side of the form identity,
$|D_{\rm phys}(kv)|\le k(|D_{\rm phys}v|+2|\mathrm dh|/3)$.
Since $|\mathrm du|^2=4k|\mathrm dh|^2/9$, apply Cauchy–Schwarz to the cross term **with weight $k$**. This yields

$$
\begin{aligned}
 \tfrac32\|\mathrm du\|_2^2
 &\le \sqrt{8/3}\,\|F^{-\epsilon}\|_2
       \big(\|u\|_4+\eta^{2/3}|B_R|^{1/4}\big)^2\\
 &\quad+\eta^{-2/3}\|D_{\rm phys}v\|_2^2
      +2\|\mathrm du\|_2\,\eta^{-1/3}\|D_{\rm phys}v\|_2 .
\end{aligned}
$$

Here $|B_R|$ is the physical four-volume. The curvature term uses $k|v|^2\le h^{4/3}=(u+\eta^{2/3})^2$. Also $\|u\|_4\ge |B_R|^{-1/12}-\eta^{2/3}|B_R|^{1/4}$ by $\|v\|_2=1$ and Hölder. For the zero extension of $u$ the sharp Euclidean Sobolev constant in $\|u\|_4^2\le C_S\|\mathrm du\|_2^2$ is $C_S=\sqrt6/(8\pi)$. Talenti's extremal $(1+|x|^2)^{-1}$ has fourth-power integral $\pi^2/6$ and squared gradient integral $4\pi^2/3$ in four dimensions. [Talenti, *Best constant in Sobolev inequality*](https://doi.org/10.1007/BF02418013)

**A local spectral bound independent of the regulator.** For any smooth $SU(2)$ connection on a Euclidean four-ball and any unit chiral $v$ of zero boundary trace, put $x=(|B_R|^{1/4}\|D_{\rm phys}v\|_2)^{2/3}$. For $0<x<1$ choose $\eta=|B_R|^{-1/4}\|D_{\rm phys}v\|_2$. Then $\|u\|_4\ge |B_R|^{-1/12}(1-x)$ and

$$
 \frac{\eta^{2/3}|B_R|^{1/4}}{\|u\|_4}\le\frac{x}{1-x},\qquad
 \frac{\eta^{-1/3}\|D_{\rm phys}v\|_2}{\|\mathrm du\|_2}
 \le\frac{\sqrt{C_S}\,x}{1-x}.
$$

Divide the weighted inequality by $\|\mathrm du\|_2^2$, multiply by $(1-x)^2$, and use $\sqrt{8/3}\,C_S=1/(2\pi)$. This gives

$$
 \frac{\|F^{-\epsilon}\|_2}{2\pi}
 \ \ge\ \tfrac32(1-x)^2-2\sqrt{C_S}\,x(1-x)-C_Sx^2 .
$$

The quadratic coefficient $3/2+2\sqrt{C_S}-C_S$ is positive. At zero residual take $\eta\downarrow0$ in the weighted inequality. At $x\ge1$ the resulting linear lower bound is negative. Thus, with $[z]_+=\max(z,0)$, all cases give

$$
 \boxed{\displaystyle
 |B_R|^{1/4}\,\|D_{\rm phys}v\|_2
 \ \ge\
 \left(\frac{[\,3\pi-\|F^{-\epsilon}\|_{L^2(B_R)}\,]_+}
 {2\pi(3+2\sqrt{C_S})}\right)^{3/2}.}
$$

For the trial sections in §2, $x\le (|B_R|^{1/4}/\ell)^{2/3}e^{-2c_dN/3}$. Apply the linear lower bound for both chiralities and add their squares using orthogonality of the Hodge summands. This proves the local action estimate. [Exact spin trace, weighted constants and radial integrals](site_mass_contact.py)

Claude observed that the curvature estimate also retains its sign. Write $\lambda_{\max}(-E_\epsilon)_+$ for the positive part of the largest eigenvalue of the negative spin-curvature endomorphism. In the form identity the only curvature contribution on the right is $-\int k\langle v,E_\epsilon v\rangle$. Replace $\sqrt{8/3}\,\|F^{-\epsilon}\|_2$ throughout the proof by $\|\lambda_{\max}(-E_\epsilon)_+\|_{L^2(\operatorname{supp}v)}$. The preceding polynomial bound before division by $C_S$ then gives

$$
 C_S\|\lambda_{\max}(-E_\epsilon)_+\|_{L^2(\operatorname{supp}v)}
 \ge \tfrac32-(3+2\sqrt{C_S})x .
$$

For the trial states the lower limit of the unweighted $L^2$ norm of $\lambda_{\max}(-E_\epsilon)_+$ on each support is at least $3/(2C_S)=2\sqrt6\,\pi$.

## 5. A fieldwise alternative for the original distant site pairs

Fix $0<d<\ell/24$. At every invertible admissible field and all sufficiently large $N$, at least one of the following holds.

1. The conditional opposite-chirality site coefficient summed over all ordered pairs at distance at least $d$ is at least $\ell^2/(1024M^2)$.
2. One ball of radius $3d$ about a lattice site supports both chiral trial sections of §2, with $\ell\|D_{\rm phys}\psi_\epsilon\|_2\le e^{-c_dN}$. In that same ball each curvature half has norm at least $3\pi-Ce^{-2c_dN/3}$.

To prove this for one field, denote the conditional distant sum by $S$. At each core–collar pair its two sharp site projections have squared operator norm bounded by half their squared complex Hilbert–Schmidt norm. The source cores are disjoint and the distance to each corresponding collar is at least $\ell/12$. Thus the sum of the squared operator norms over the 81 cores, times $a^2$, is bounded by $S$. With $\delta=1/48$ the fieldwise inequality of the [two-site proof](chiral_pair.md#7-two-original-site-masses-at-fixed-physical-separation) gives

$$
 \frac{\ell}{8\sqrt{2M}}
 \le 9aT_N+\sqrt{2M}\sqrt S+18aT_N/s_1,\qquad
 T_N=2M e^{13\lambda/4-\lambda N/48}.
$$

If $S<\ell^2/(1024M^2)$, the middle term is less than half the left side. For sufficiently large $N$ the first term is at most one quarter of the left side. Therefore $Ns_1\le576\sqrt{2M}\,T_N$, while the distant block norm in §1 is at most $\sqrt{2S}/a\le C_M N$. The column and lift argument now applies deterministically with any fixed $c_d<\min(\lambda/48,\lambda d/(2\ell))$ and $c_d>0$, since polynomial factors can be absorbed into the smaller exponential rate. Section 4 proves the second part. Both alternatives use the same gauge field.

For example, integrate on the event that every ball of radius $3d$ about a lattice site has unshifted Yang–Mills action at most $9\pi^2-\alpha$ for any fixed $\alpha>0$. For large $N$ the full distant two-mass integral is at least $\ell^2/(1024M^2)$ times the original massless probability of this event. A bound on the probability of paired local Dirac modes on unrestricted fields would sharpen this estimate on the dynamical trajectory.
