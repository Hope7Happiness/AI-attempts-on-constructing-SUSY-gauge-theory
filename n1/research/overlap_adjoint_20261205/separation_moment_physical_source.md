# Eighth separation moment of the physical four-gluino insertion

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input main `f71ffad77f68964d7859793cf61fcd9eed133609`. Li Botao, operator. OpenAI Codex, derivation. Use the thermal adjoint overlap on the side $N=32b$ torus, the transported block average $Q_b$, and the original unnormalized gauge measure $d\mu_\beta$. The [November complementary minor](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Minors.lean#L45-L74) keeps the unsaturated coordinates. Here the saturated Majorana factor has an additional spatial estimate before integrating any remaining poles.

On a kernel with precisely four complex zero modes in the selected chirality, let $E$ be its paired isometric inclusion and $p_{\rm red}$ the product of square roots of all positive singular values, counting multiplicities. The [physical source](chiral_terminal_zero_modes.md) is $B=p_{\rm red}\sqrt{\det_{\mathbb C}(E^*Q_b^*Q_bE)}$ there. Extend the source and its local coefficients by zero elsewhere. Write $C_{xy}$ for the [ordered two-bilinear coefficient](local_quartet_contact_mass.md), including its factor $p_{\rm red}$ and coincident sites. With $d_N$ the torus graph distance, on every gauge field and translated grid,
$$
 B\ \le\ C\sum_{\substack{x,y\\\mathrm{ordered\ fine\ sites}}}
   \min\!\left(1,\frac{(1+d_N(x,y))^8}{b^8}\right) C_{xy}.                 \tag{1}
$$
The constant depends only on the fixed geometry. No curvature event or determinant ratio occurs. The exponent eight is optimal for a bound uniform on arbitrary paired four-dimensional subspaces. Optimality on exact overlap zero modes is open.

### Ordered insertion of two site projections

The proof also applies to a paired isometry $E$ of quaternionic dimension $n\ge2$, including both chiralities when required. On its domain let $A_x=E^*P_xE$, with $P_x$ the orthogonal fine site projection, and write $\operatorname{tr}$ for the real part of the quaternionic trace (one half of the complex trace on these Hermitian operators and their products). Then $A_x\ge0$ and their site sum is identity. The single-site probability $p_x=\operatorname{tr}(A_x)/n$ and ordered pair probability
$$
 \pi_{xy}=\frac{\operatorname{tr}(A_x)\operatorname{tr}(A_y)
                    -\operatorname{tr}(A_xA_y)}{n(n-1)}
$$
have the same normalization, $\sum_{y\;\mathrm{sites}}\pi_{xy}=p_x$. Positivity follows by diagonalizing $A_x$ and reading the nonnegative diagonal entries of $A_y$. For $n=2$, $p_{\rm red}\pi_{xy}=C_{xy}$ also at $x=y$. For general $n$, the mixed derivative at $t=s=0$ of the quaternionic determinant of $1+tA_x+sA_y$ is $n(n-1)\pi_{xy}$, including $x=y$. This determinant on positive matrices is the product of the $n$ real quaternionic eigenvalues, equivalently the positive square root of the complex determinant. Expanding $\frac12\log\det_{\mathbb C}(1+tA_x+sA_y)$ through degree two gives the stated derivative. These are two local insertions with the other kernel lines saturated by the identity.

Omit zero-marginal sites. In the real Hilbert space of traceless quaternionic Hermitian matrices with inner product $\langle H,G\rangle=\operatorname{tr}(HG)$ put
$$
 v_x=\sqrt{\frac{n}{n-1}}\left(\frac{A_x}{\operatorname{tr}A_x}
                                  -\frac1n\,1\right),\qquad
 K(x,y)=\frac{\pi_{xy}}{p_x}=p_y(1-\langle v_x,v_y\rangle).
$$
The $p$-mean of $v_x$ is zero. Its squared norm is at most one since a positive trace-one matrix has sum of squared eigenvalues at most one. Thus $K$ is a Markov transition with stationary law $p$. The covariance operator $M=\sum_{x\;\mathrm{sites}}p_x\,v_x\otimes v_x$ on the real Hilbert space satisfies $0\le M\le1$. Composing the transition twice gives
$$
 K^2(x,y)=p_y(1+\langle v_x,Mv_y\rangle),\qquad
 K(x,y)+K^2(x,y)=p_y(2-\langle v_x,(1-M)v_y\rangle)\ge p_y .            \tag{2}
$$
For any $s\ge1$ use the graph triangle inequality on a stationary two-step path. Its expected $(1+d_N)^s$ between endpoints is bounded by $2^s$ times the one-step expectation, since $(u+v)^s\le2^{s-1}(u^s+v^s)$. Hence some fine site $z$ satisfies
$$
 \sum_{x\;\mathrm{sites}}p_x(1+d_N(x,z))^s
 \le \sum_{x,y\;\mathrm{sites}}p_xp_y(1+d_N(x,y))^s
 \le (1+2^s)\sum_{x,y\;\mathrm{sites}}\pi_{xy}(1+d_N(x,y))^s .          \tag{3}
$$
The first inequality uses the average over $z$ of law $p$. In particular (3) holds with several color lines at one site and for noncommuting compressed site projections.

### Physical block averaging in four dimensions

For $s=4n$ let $R$ be the $s$th root of the left side of (3), so $R\ge1$. A torus ball of radius $R$ contains at most $C R^4$ sites and a shell of integral radius $j$ at most $C(1+j)^3$. For the latter choose nearest signed representatives in each cyclic coordinate, then count nonnegative four-part compositions of $j$ with at most sixteen choices of signs. Cauchy–Schwarz inside the ball, and weighted Cauchy–Schwarz outside, yield
$$
 \sum_{x\;\mathrm{sites}}\sqrt{p_x}
 \le C R^2+
 R^{s/2}\left[\sum_{\substack{x:\ d_N(x,z)>R\\\mathrm{sites}}}
                     (1+d_N(x,z))^{-s}\right]^{1/2}
 \le C_n R^2.
$$
Here $s>4$ and the tail is at most $C_s R^{4-s}$. Consequently $(\sum_{x\;\mathrm{sites}}\sqrt{p_x})^{2n}\le C_n R^{4n}=C_n R^s$.

Within each terminal cell $Q_b$ sums isometric spin and adjoint transports with coefficient $b^{-2}$. Taking the quaternionic Hilbert–Schmidt norm of the sum and then summing cell norm squares bounds $\|Q_bE\|_{\rm HS}$ by $b^{-2}\sum_{x\;\mathrm{sites}}\sqrt{n p_x}$. The arithmetic-geometric mean of the $n$ eigenvalues of its Gram matrix gives
$$
 \sqrt{\det_{\mathbb C}(E^*Q_b^*Q_bE)}
 \le \left(\frac{\|Q_bE\|_{\rm HS}^2}{n}\right)^n
 \le C_n\sum_{\substack{x,y\\\mathrm{ordered\ sites}}}
 \pi_{xy}\min\!\left(1,\frac{(1+d_N(x,y))^{4n}}{b^{4n}}\right).          \tag{4}
$$
For the last inequality use (3) and $1+d_N\le1+2N\le65b$. Thus the untruncated distance power is at most $65^{4n}$ times its truncated value. This step uses the fixed number of terminal cells per direction. At $n=2$, multiplication by $p_{\rm red}$ gives (1). Two orthogonal quaternionic color lines at one fine site give $A_x=1$ at that site, a purely coincident pair and Gram matrix $b^{-4}1$. Its physical volume is exactly $b^{-8}$ for every transport, excluding a larger exponent with a fixed constant on general trial planes.

### Normalization in the original gauge integral

Let $Z_0$ denote the original massless vacuum integral, $x_b=2/(b+1)$ and $V=N^4$. Translation of all fine links, with the unitary that moves the thermal seam, leaves the local coefficient and measure covariant. Write $0$ for one fixed fine site. Equation (1) gives
$$
 \frac{x_b^2}{Z_0}\int B\,d\mu_\beta
 \le C x_b^2 V\sum_{z\;\mathrm{displacements}}
 \min\!\left(1,\frac{(1+d_N(0,z))^8}{b^8}\right)
          \frac{\int C_{0z}\,d\mu_\beta}{Z_0}.                          \tag{5}
$$
For a fixed set of microscopic displacements the multiplier outside their coefficient sum is at most $C_{\rm set} b^{-6}$, since $x_b^2 V b^{-8}=4\cdot32^4 b^{-4}/(b+1)^2$. Thus even a bound $C_{\rm set} b^6$ on that sum in vacuum units suffices for its term on the right. For macroscopic separations the sum still needs an upper bound of order $b^{-2}$ for this comparison. No estimate for those unrestricted gauge integrals follows from (4).

For the complete terminal Pfaffian with kernel of complex dimension $2n$, (4) may replace the saturated Gram factor in the [exact complement formula](profile_ordered_terminal_source.md). All $r-2n$ remaining physical pole factors in that formula stay inside the same integral, where $r$ is the fixed complex terminal rank. The estimate is pointwise before multiplication by any of those positive factors. In particular it controls the kernel geometry at mixed and accidental null spaces of quaternionic dimension at least two, while the vacuum sector has its original pole problem.

Signed by OpenAI Codex.
