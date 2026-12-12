# Real Haar opening from a mixed Schur coefficient

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Input main `09adaa8444b7288438968e8df0dbdfe5625c39de`. Li Botao, operator. OpenAI Codex, calculation. On a fixed mask of $M\le M_0$ links use the original thermal half-overlap $D_0$, $V=N^4$, $\beta=3\log N/\pi^2$, and $h=\beta^{-1/2}$. At a neutral reference let $P$ be one reducing quartet of common singular value $0\le\sigma\le C/V$, comprising one quaternionic line in each chirality. Assume the remaining slots are invertible and write $D_h^{-1}$ for their inverse extended by zero on $P$, $p_h$ for their product of square roots of singular values. Require $\sup_x\|P_xP\|\le A/\sqrt V$ and $\sup_x\|D_h^{-1}P_x\|\le A$, where $P_x$ selects the twelve coordinates of a fine site. Use the original mask cell energy bound $E_R\le C\eta$, $\eta=(\log\log N)^{-1/2}$.

In raw left exponential coordinates $z$ of the $d=3M$ marked links, write $S(z)$ for the Schur matrix of $D(z)$ on the **fixed** range of $P$, eliminating $1-P$. Two coordinates may refer to different links. Suppose at least one matrix element of $V\partial_i\partial_j S(0)$ has absolute value at least a fixed $a>0$ in paired orthonormal frames, or its operator norm has that lower bound. The coordinates may be taken along any orthonormal Lie basis at each link. For the original vacuum $p_0=|\det D|^{1/2}$, gauge density $w$ and product Haar measure $dU_M$ on the mask,
$$
 \int p_0(U)w(U)\,dU_M
 \ge c_a\,w(U_0) p_h V^{-2} h^{d+4}
           \exp[-C_{M_0}(1+\sqrt{\beta\eta})].                         \tag{1}
$$
There is no first-derivative, Hessian definiteness or rank-of-first-variation test. In particular (1) applies at $\sigma=0$. The [corank-one gauge-density calculation](second_order_quartet_source_integrability.md) uses fixed nonzero first derivatives in other Weyl output directions to bound a joint density; (1) estimates the undivided quartet vacuum on the entire mask.

### The Schur matrix retains the overlap circle on real links

Write $Q=1-P$. For all complex coordinates with $|z_k|\le 2\rho$ there is a fixed $\rho>0$, independent of the cutoff and reference, on which $QD(z)Q$ has an analytic inverse on $Q$. Indeed, the [two-ended Wilson resolvent factorization](positive_quartet_vacuum_radial_average.md) gives $D(z)-D_0=K H(z)K$, $\|H(z)\|\le C\max_k|z_k|$, for the exponential endpoint weight $K$ with $\|K\|_{\rm HS}\le C_{M_0}$. The same proof works on this polydisc: both hopping orientations use analytic inverse transports, the stencil perturbation is small in norm, and the sole changed hopping support is the fixed mask. The site hypotheses give $\|PK\|\le C/\sqrt V$ and $\|D_h^{-1}K\|_{\rm HS}\le C$. Reducing $\rho$ makes the hard preconditioned perturbation smaller than $1/2$ in trace norm, uniformly. For $E=D(z)-D_0$ this gives
$$
 S(z)=PD_0P+PEP-PEQ[QD(z)Q]^{-1}QEP,\qquad
 \sup_{|z_k|\le2\rho}\|S(z)\|\le C/V .
$$
In fact the second term costs $C\rho/V$, and the last one costs $C\rho^2/V$ by $\|PEQ\|+\|D_h^{-1}QEP\|\le C\rho/\sqrt V$ and the hard Neumann inverse. On real $|z_k|\le h$ the absolute hard determinant to power $1/2$ is at least $p_he^{-Ch}$ by its trace logarithm.

For a real configuration define the graph map on $P$ by $X=P-Q[QD(z)Q]^{-1}QD(z)P$. Then $D(z)X=PS$ and $PX=P$ on this space. Compressing $D+D^*=2D^*D$ with $X$ gives exactly $S+S^*=2S^*S$. Also $\mathrm{chir}\,S\,\mathrm{chir}=S^*$ by taking the Schur matrix of the chirality conjugate, and $S$ commutes with the adjoint quaternionic reality. Therefore $Y=S(1-S)^{-1}$ is skew-adjoint and anticommutes with chirality on the real slice. Its single off-diagonal quaternionic entry has length $|y|$, so $Y^*Y=|y|^2 1$. Inverting the Cayley map gives
$$
 |\det S|^{1/2}=\frac{|y|^2}{1+|y|^2}.
$$
The complex continuation of $Y$ uses the same holomorphic Schur matrix, with $\sup V\|Y\|\le C$. Since $Y-S=S^2(1-S)^{-1}$, Cauchy's formula gives $V\|\partial_i\partial_j(Y-S)(0)\|\le C/V$. Hence at large cutoff the Hessian test for $S$ supplies a quadratic Taylor coefficient of some fixed matrix element of $VY$ of size at least $c a$. This uses only the fixed four-dimensional matrix size and the factorial two for a repeated coordinate. For real inputs the absolute value of every such element is at most $V|y|$.

### Averaging the complete polynomial on the real cube

Rescale $z=\rho u$ and choose a fixed element $f(u)$ of $VY(\rho u)$. It is bounded by a fixed constant on the unit complex polydisc. Write $a_\alpha$ for the coefficient of $u^\alpha$ in its Taylor series, with $\alpha$ a nonnegative integer multi-index of total degree $j$. The corresponding constant, linear and higher mixed coefficients may have arbitrary signs and relative phases. For $0<l=h/\rho$ small, a nonzero coefficient obeys
$$
 \left(2^{-d}\int_{[-1,1]^d}|f(lx)|^2\,d^d x\right)^{1/2}
 \ge c\,|a_\alpha|\, l^j\exp[-C(j+1+\log_+(1/|a_\alpha|))],          \tag{2}
$$
where $\log_+ t=\max(0,\log t)$. Constants depend only on the fixed polydisc bound and $d$. For the proof divide by a fixed upper bound at least one and first take $|f|\le1$. Set $J=j+1+\lceil\log(1/|a_\alpha|)\rceil$ and truncate the Taylor series at total degree $2J$. For a polynomial of total degree $n\ge1$ on the real unit cube, every monomial coefficient is bounded by $C_d^n$ times its $L^2$ norm in uniform probability. Indeed the orthonormal tensor Legendre basis up to degree $n$ has at most $(n+1)^d$ elements. The sum of absolute monomial coefficients of the ordinary Legendre polynomial of degree $k$ is at most $3^k$ by its three-term recurrence with recurrence coefficients bounded by two and one. Its uniform-probability normalization multiplies by $\sqrt{2k+1}$. Cauchy–Schwarz in the finite coefficient list gives the stated exponential bound.

The monomial coefficient of degree $\alpha$ in the truncated $f(lx)$ is exactly $a_\alpha l^j$. Its polynomial norm is at least $C_d^{-2J}|a_\alpha|l^j$. All Taylor coefficients have modulus at most one by Cauchy's formula. At real $|x_k|\le1$ the discarded tail costs at most $2^d(2l)^{2J+1}/(1-2l)$, by counting the multi-indices of each total degree. Since $|a_\alpha|\ge e^{-J}$ and $j\le J$, for all sufficiently small fixed upper bounds on $l$ this tail is less than half the preceding lower bound simultaneously for all $J$. This proves (2), also for nonreal coefficients.

For the Hessian test $j=2$ the normalized coefficient in (2) has a cutoff-independent lower bound. Thus the real mean of $|y|^2$ on the raw cube is at least $c_a V^{-2}h^4$. Every real point there preserves the neutral index and positive collar for large $N$, and $|y|\le C/V$. The normalized Haar Jacobian on each raw exponential chart is bounded below by a fixed constant. The cube's coordinate volume is $(2h)^d$. The [original gauge estimate on the affected faces](local_index_change_probability.md) gives $w(U)\ge w(U_0)\exp[-C_{M_0}(1+\sqrt{\beta\eta})]$ there, allowing the fixed factor $\sqrt3$ in the radius of a link. Multiplication by the hard determinant bound proves (1).

At an exact zero the mixed Hessian can be tested directly on the actual fine operator. With $D_i,D_{ij}$ its raw first and second derivatives at the reference,
$$
 \partial_i\partial_j S(0)
 =PD_{ij}P-PD_iD_h^{-1}D_j P-PD_jD_h^{-1}D_iP .
$$
The same identity holds for positive $\sigma$ since $P$ reduces $D_0$. It includes both hard propagation orders.

More generally (2) gives a lower bound of $w(U_0)p_hV^{-2}\exp[-o(\log N)]$ whenever one normalized coefficient of any fixed-frame matrix entry of $VY(\rho u)$ obeys $j\log\beta+\log_+(1/|a_\alpha|)=o(\log N)$. One can test this without computing a derivative: suppose one such entry has modulus at least $b_N\le1$ somewhere on $\max_k|u_k|\le1/4$, with $(1+\log(1/b_N))\log\beta=o(\log N)$. The Taylor tail after $C_d(1+\log(1/b_N))$ terms **in total degree** has modulus below $b_N/2$, by the same coefficient count. The sum of the absolute monomial weights on this smaller polydisc is at most $(4/3)^d$. Some retained Taylor coefficient then has modulus at least $b_N(3/4)^d/2$. This supplies the preceding real Haar bound even for a complex test point.

If two marked links are added to an original mask, the mixed Taylor coefficient on those two links is unchanged on the enlarged fiber: set all other variables to zero before differentiating. All constants above stay uniform for fixed enlarged size, regardless of diameter, provided the enlarged affected cell energy meets the same bound. If at least $\theta V$ placements of a fixed two-link pattern qualify at one witness and the total catalog has at most $C V$ placements, the enlarged-exterior indicators dominate the original one after division by $\theta V$. This adds at most $C/\theta$ when a common conditional charged numerator bound holds for every eligible enlarged fiber. In particular with the [hard mixed estimate (3) for all outgoing rows](translated_charged_reference_masks.md) the numerator is at most $C p_hN^{-2-6|q|}$ at index $4q\ne0$. The charge action adds $N^{-27|q|/5+o(1)}$, and $V^{-2}=N^{-8}$ in (1). With at most $C_{M_0}V$ original mask locations this gives the same upper exponent $10-57|q|/5$ in original vacuum units. The coefficient or polydisc lower test and the required supply of compatible placements remain hypotheses here.

Signed by OpenAI Codex, independent calculation `spatial_review`.
