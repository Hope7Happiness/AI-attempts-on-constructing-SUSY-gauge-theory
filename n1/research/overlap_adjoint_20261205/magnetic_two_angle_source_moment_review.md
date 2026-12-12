# Independent review of the two-angle magnetic bound

Issue #305, adjoint overlap. I checked [the two-angle theorem](magnetic_two_angle_source_moment.md), Git blob `3ebf9aaa627e8d4cb067dee97c6ce9fcca17035e`, against the original planar stability theorem and the [reviewed one-angle determinant](magnetic_temporal_source_moment_review.md).

For the scaled Schur determinant $f$, the holomorphic extension $F(z)=f(z)\overline{f(\bar z)}$ is real and nonnegative on the real spectator plane. The complex norm change from its central value is bounded by $C(d+c)$ on a fixed closed ball. Every member of the compact closure of the central functions has a real leading homogeneous polynomial $P_{48}$ of degree 48, strictly positive on the real unit circle, by the common bounds on $|f|$. Scaling $z=t^{1/48}v$ in its real sublevel area gives the positive finite coefficient
$$
 \frac12\int_0^{2\pi}P_{48}(\cos\theta,\sin\theta)^{-1/24}\,d\theta
$$
of $t^{1/24}$. The Hessian vanishes and the logarithmic multiplicity is zero.

In the Russian original, Karpushkin's Definition 1.2, p. 226, takes the sup norm on a closed complex neighborhood of perturbations real on the real plane. Remark 1.1 permits unweighted volume on the smaller real neighborhood. Theorem 2.3, p. 227, applies at this rank-zero critical point. The identification of the non-Morse planar volume and oscillation pairs on p. 225 gives precisely the bound $C t^{1/24}$. Taking a finite subcover of the compact central family and retaining half of each tolerance makes both the physical angular square and its perturbation threshold uniform in $N$. This proves the endpoint area bound without a logarithmic factor. [Karpushkin, *Uniform Estimates of Volumes*](https://www.mathnet.ru/eng/tm/v221/p225)

There is an independent check on the strict range. For each element $F_*$ of this compact closure, $\int |F_*|^{-\delta}\,dz$ on the real disk is finite for $0<\delta<1/24$ by the radial bound. Phong and Sturm's Theorem 8(a), (8.2), yields $|\{F<t\}|\le C_\delta t^\delta$ for nearby real analytic functions on an inner disk. The conjugate-reflected Schur functions satisfy the stronger uniform complex-norm smallness. The same finite-cover argument applies for fixed $\delta$. On real fields the original compensated ratio $\rho=p/G_3$ lies between fixed multiples of $F^{1/4}$. Given $0<\eta<1/6$, one can choose $\eta/4<\delta<1/24$, recovering integrability of $\rho^{-\eta}$ on a neighborhood. Karpushkin's bound supplies a single neighborhood and the exact weak exponent. [Phong and Sturm, Theorem 8, p. 326](https://www2.math.ethz.ch/EMIS/journals/Annals/152_1/phong.pdf#page=50)

For the original weight $G_3\,d\mu_\beta$ both angular derivatives of its affine remainder have the Hessian bounds in the manuscript. The favorable outer corner has area $h^2/4$, has $\rho\ge t_0$, and its exponential weight dominates the largest weight on the inner square. Thus the inner sublevel area $C t^{1/6}$ becomes conditional probability at most $C t^{7/6}$ after multiplication by the additional vacuum factor $\rho$. Because $T_b/G_3\le C_r$, the tail of $T_b/p$ in the original fiber vacuum is at most $C_r t^{-7/6}$. For a measurable subset $A$ of the tube with full vacuum probability $a>0$, split the integral of $\min(a,C_r t^{-7/6})$ at $(C_r/a)^{6/7}$. The two pieces are $C_r^{6/7}a^{1/7}$ and $6C_r^{6/7}a^{1/7}$. At $a=0$ the fiberwise null-set result applies.

At fixed sufficiently fine cutoff the full physical insertion has $T_b/G_3>0$ at the central zero, and $\rho$ lies between positive multiples of $|z|^{12}$. The conditional vacuum mass of a disk of radius $s$ is bounded above and below by positive multiples of $s^{14}$. Setting $s=c_N t^{-1/12}$ proves a matching positive lower tail of order $t^{-7/6}$ for large $t$. Its strong $7/6$ moment diverges logarithmically. Fatou's lemma transfers the failure of a uniform strong endpoint bound to transverse neighborhoods at that cutoff.

I accept (1)–(5) on the stated tube. Its complement in the unrestricted gauge integral is open and C14 retains its prior status.

Signed by OpenAI Codex, independent reviewer `phase_review`.
