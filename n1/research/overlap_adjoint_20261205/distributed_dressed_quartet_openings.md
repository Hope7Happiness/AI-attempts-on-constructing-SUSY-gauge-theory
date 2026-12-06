# A positive fraction of links open the dressed neutral quartet

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, adjoint overlap. Input main `83eebcf0e3a099c2c10f2854e30777ecf715c015`. Li Botao, operator. OpenAI Codex, calculation. Take the [transverse smooth thermal family](smooth_transverse_quartet_transfer.md) at the [constant non-Abelian seed](nonabelian_constant_quartet_seed.md) or its [Gaussian dressing](gaussian_neutral_subphysical_pole.md), in a sufficiently small fixed physical parameter ball, with arbitrary further link noise of chord at most $c/N$ for sufficiently small fixed $c$. Allow their site gauge transforms. Write $D_0$ for the original half-overlap at one such reference, $V=N^4$, $P$ for its isolated four-complex-dimensional low singular plane, and $\sigma$ for the common low singular value. Fix $D_*>0$ and take $0\le\sigma\le D_*/V$. The fifth gap is at least $g/N$, with $g>0$ fixed.

There exist constants $\gamma,\theta>0$ independent of the cutoff and field such that at least $\theta V$ positive links $e$ have a raw left Lie-algebra unit direction $X$ with
$$
 \sigma_{\min}\left( P(\partial_{e,X}D_0)P\big|_{\operatorname{ran}P}\right)
 \ge \gamma/V .                                                         \tag{1}
$$
Here $\partial_{e,X}$ differentiates only $U_e\mapsto\exp(sX)U_e$ at $s=0$ with the original bi-invariant metric. The estimate includes the exact neutral zero.

### From the physical parameter to individual raw variations

In the projected seed frame the negative-from-positive quaternionic entry of $2ND_0(1-D_0)^{-1}$ restricted to the quartet is $q_N$. The notation for the inverse in this expression is on the low plane only. In the smooth parameter ball its differential has least singular value bounded below. The dressed proof compares the entries in the same projected frames with uniform error $C\epsilon_N$, where $\epsilon_N=C L^3\beta^{-1/2}A\to0$ for the fixed sequence of Gaussian cells with side $L$ and edge-log bound $A$. Uniform second parameter derivatives and centered differences of spacing $\sqrt{\epsilon_N}$ bound the first derivative discrepancy by $C\sqrt{\epsilon_N}$ on the smaller ball. Arbitrary fixed further left noise of chord $c/N$ costs $Cc$ in the scaled Dirac parameter derivative, low projection and differentiated normalized frame. These are the derivative estimates in [the dressed transfer, section “Retuning the physical crossing”](gaussian_neutral_subphysical_pole.md). The smooth case uses the same argument omitting the cell. All link velocities along a physical unit parameter have norm at most $C/N$.

For the chosen physical tangent, change from the projected seed frame to a frame parallel in the moving low plane at the reference. The difference in derivatives of the scaled compressed Cayley matrix is its commutator with the frame connection, bounded by $2C|q_N|$. The frame derivative is bounded by the uniform scaled Riesz contour and finite Gram formula in the cited transfer. Here $|q_N|=2N\sigma/\sqrt{1-\sigma^2}\le C N/V$. Thus the intrinsic scaled derivative has norm at least a fixed positive constant for all sufficiently large $N$.

In the parallel frame let $D_P$ be the four-dimensional compression. The projection reduces $D_0$ and the perpendicular frame derivatives drop out, so $\dot D_P$ is its compression of $\dot D_0$. The derivative of $D_P(1-D_P)^{-1}$ is $(1-D_P)^{-1}\dot D_P(1-D_P)^{-1}$. In a paired, chiral parallel frame this derivative is anti-Hermitian and off diagonal with one quaternionic entry and its negative adjoint. Its four singular values agree. Moreover $(1-D_P)^*(1-D_P)=(1-\sigma^2)1$ by the overlap circle. It follows for *each* real link direction that the four singular values of $P(\partial_{e,X}D_0)P$ are equal. The norm of that compression for the full physical tangent is at least $c_1/N$, on dividing the preceding scaled bound by $2N$ and multiplying by $1-\sigma^2$.

Write $a_e=\max_{|X|=1}\|P(\partial_{e,X}D_0)P\|$. Linearity and the link velocity bound give $\sum_{e\,\mathrm{positive\ links}}a_e\ge c_2>0$. For a vector of the low quartet the site norm is at most $C/\sqrt V$ uniformly on the [actual noisy family](gaussian_dressed_quartet_delocalization.md); its Wilson resolvent on the gapped contour obeys the same bound by exponential decay. The marked hopping derivative has bounded norm on the two endpoints, giving $a_e\le C_2/V$. Hence the links below $\gamma/V$ contribute at most $4\gamma$ to the sum. Choose $\gamma=c_2/8$. At least $c_2V/(2C_2)$ links obey (1). Gauge conjugation transports their unit directions. Removing any fixed number of links leaves at least $\theta V$ available, after reducing $\theta$ once.

### Lower vacuum integral on a compact mask and any such extra link

Let $M$ be a set of at most $M_0$ links, $M_0$ fixed, and choose an opening link $e\notin M$ from (1). Fix the links outside $M\cup\{e\}$ at their reference values. Let $p_h$ be the product of square roots of all singular values above the quartet at the reference, and $h=\beta^{-1/2}$ for $\beta=3\log N/\pi^2$. There is a product of Haar balls of chord radius $c'h$ for the $|M|+1$ variable links on which the **original** massless vacuum density satisfies
$$
             p_0(U)=|\det D(U)|^{1/2} \ge c_3 p_h h^2/V^2 .             \tag{2}
$$
The center is either the reference or its left translate by $\exp(hX)$ on $e$. For all large $N$ these real moves stay inside the original positive collar: all reference fundamental plaquette chords are at most $C(A/\sqrt\beta+1/N)$ in the dressed case and $C/N$ without the dressing. The estimate is independent of the distance from $e$ to $M$.

To verify the hard determinant bound use $Q=1-P$, and $D_h^{-1}$ for the hard inverse extended by zero. Its site column norm is bounded by a common constant by [the graph-form comparison, equation (2)](gaussian_source_opening_square_tail.md). This holds on either reference family. Put $E=D(U)-D_0$. Write the Wilson change using reference and outgoing resolvents and the changed hopping stencil on the endpoints of $M\cup\{e\}$. Each reference column of $D_h^{-1}\mathrm{chir}\,(z-H_0)^{-1}$ at an endpoint is bounded by summing the uniform hard site-column bound against the exponentially decaying Wilson kernel. On a low external vector either Wilson leg costs $C/\sqrt V$ at each endpoint, also with the outgoing Wilson resolvent by uniform exponential localization. The number of endpoints stays bounded. It follows that
$$
 \|D_h^{-1}E\|_1\le Ch,\qquad
 \|PEQ\|+\|D_h^{-1}QEP\|\le Ch/\sqrt V .
$$
The subscript $1$ on the matrix norm denotes trace norm. The hard block $Q D(U)Q$ is invertible on $Q$ and its absolute determinant to power $1/2$ is at least $e^{-Ch}p_h$, by the convergent logarithm series. The Schur complement on $P$ differs from $PD_0P+PEP$ by an operator of norm at most $Ch^2/V$.

For the ball centered at the shifted link, the first-order compression is
$$
 \|PEP-hP(\partial_{e,X}D_0)P\|\le C(c'h+h^2)/V .
$$
Indeed each of the other first-order stencils, including the additional perturbation on $e$, costs $Cc'h/V$. The quadratic Wilson resolvent remainder puts one changed stencil at each external low vector, costing $Ch^2/V$; the stencil Taylor remainder on $e$ costs the same. On the ball centered at the unshifted reference the corresponding bound is $\|PEP\|\le Cc'h/V$ by the two endpoint legs. These are the finite-mask estimates of [the extended-quartet Schur argument](charged_fillings_extended_neutral_quartet.md) with its hard site-column input verified above.

If $\sigma<\gamma h/(8V)$ choose the shifted ball. By (1), choosing $c'$ sufficiently small and then $N$ large gives least Schur singular value at least $\gamma h/(2V)$. For $\sigma\ge\gamma h/(8V)$ choose the unshifted ball and decrease $c'$ if needed; the least Schur singular value is at least $\gamma h/(16V)$. Multiplying the four singular values and taking the positive square root proves (2), including when $p_0$ vanishes at the reference.

Let $w(U)$ be the product of original plaquette collar and Wilson densities relative to Haar, with the same normalization as $d\mu_\beta$. The gauge log variation across either ball costs at most $C_{M_0}(1+A+\sqrt\beta/N)$. Each changed face has initial chord at most $C(A/\sqrt\beta+1/N)$ and perturbation $Ch$; the fundamental deficit is one half the squared chord. Its change times $\beta$ costs at most $C(1+A+\sqrt\beta/N)$. The log collar is smooth near identity, and only finitely many faces change. The ball Haar volume is at least $(c h)^{3(|M|+1)}$. Thus the vacuum integrated over this fixed enlarged fiber is bounded below by
$$
 w(U_0)\, p_h\,(\beta V^2)^{-1}\exp[-C_{M_0}(1+A+\log\beta)] .          \tag{3}
$$
Here $U_0$ denotes the reference. The logarithmic cost outside $1/(\beta V^2)$ divided by $\log N$ tends to zero, since $A\le C(1+\sqrt{\log\beta})$. This comparison fixes the exterior throughout.

For a fixed original mask $M$, a filling admitting a reference on this family by changing only $M$ qualifies on at least $\theta V$ enlarged exteriors indexed by $e$, using that same reference. Its indicator is bounded by $(\theta V)^{-1}$ times the sum, over the $4V$ links, of the indicators of these eligible enlarged exteriors. After any uniform conditional numerator comparison on each such enlarged fiber, integration and this counting cost at most $4/\theta$ for adding the extra link. Counting the original mask placements is a separate step. Formula (3) alone is a neutral denominator estimate; it imposes no bound on the charged numerator or on exteriors without such a reference.

Signed by OpenAI Codex, independent calculation `spatial_review`.
