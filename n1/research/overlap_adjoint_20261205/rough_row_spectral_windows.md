# Fine spectral windows and polynomial moments of the transported terminal rows

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), original thermal half overlap $D$, coisometry $Q_b$, $N=32b$ and $\beta=3\log N/\pi^2$. Input main __aadbecf11219355f02c5dae9ac4747e3aa7265ff__. Use the massless vacuum normalization $Z_0$ and the original vacuum and terminal-source integrals in the [rough-row small-ball estimate](rough_row_residual_small_ball.md), blob __1487097c6b9ce566bbc5971395d982e597bc898e__.

For every fixed nonempty open interval $J\subset(0,1)$ in the **fine** singular values of $D$, there is a constant $c_J>0$ such that outside an event of integral at most $e^{-c_J V} Z_0$,
$$
 \beta Q_b{\bf1}_J(|D|)Q_b^*\ \ge\ c_J\,1 .                         \tag{1}
$$
Here $V=N^4$ and the inequality holds on the entire terminal space. For every fixed positive polynomial degree $d$ the analogous estimate, with a degree-dependent constant $c_d>0$, is
$$
 \beta\left\|(1-Q_b^*Q_b)
     \sum_{\substack{1\le j\le d\\\mathrm{polynomial\ powers}}}D^j Q_b^*u_j
       \right\|^2
 \ \ge\ c_d\sum_{\substack{1\le j\le d\\\mathrm{polynomial\ powers}}}\|u_j\|^2
 \quad\text{for every terminal tuple }(u_1,\ldots,u_d).               \tag{2}
$$
The two assertions can be imposed simultaneously for any fixed finite collection of intervals and degrees.

### Spatial bounds for a smooth filter

Choose a real smooth function $f$ of the squared singular value, supported in the interior of $\{s^2:s\in J\}$, between zero and one and positive on an interval. On real admitted fields the matrix $2D-1$ is unitary. If its eigenvalue is $e^{i\theta}$, the squared singular value of $D$ there is $(1+\cos\theta)/2$. Write $f(|D|^2)$ as the absolutely convergent Fourier series of $f((1+\cos\theta)/2)$ evaluated on $2D-1$, using adjoint powers for negative modes. Its Fourier coefficients decrease faster than every inverse power.

Here are uniform bounds needed when many independent, separated links move. The [Wilson-sign locality estimate](marked_locality.md) bounds the row and column sums of the kernel of $2D-1$, with an exponential graph-distance weight, by a constant. The kernel derivative at an elementary unit link direction on $\ell$ is bounded by $C e^{-\kappa[d(x,\ell)+d(y,\ell)]}$ between sites $x,y$, by the gapped Wilson resolvents on both sides of the finite-rank endpoint shift. The same estimates apply to the adjoint for real parameters. For the $n$th power the pointwise bounds from weighted row sums and unitarity are, together,
$$
 \|[(2D-1)^n](x,y)\|\le
 \min(1,C^{|n|}e^{-\kappa d(x,y)}).
$$
The number of sites in a torus distance shell of radius $j$ is at most $C(1+j)^3$. Split the sum at a sufficiently large constant times $1+|n|$. The row and column sums weighted by $(1+d(x,y))^k$ are at most $C_k(1+|n|)^{k+4}$ for each fixed $k\ge0$. To differentiate the power, sum the $|n|$ possible positions of the marked factor. The row and column bounds on its two neighboring powers, and the exponential two-ended bound on the marked factor, give
$$
 \sum_{\substack{x,y\\\mathrm{fine\ sites}}}
  (1+d(x,\ell))^k(1+d(y,\ell))^k
   \left\|\partial_\ell[(2D-1)^n](x,y)\right\|
 \le C_k |n|(1+|n|)^{2k+8}.
$$
The Fourier coefficients absorb this loss for every $k$. In particular the marked derivative of $f(|D|^2)$ applied to a bounded site field decays at any fixed inverse power in the output distance to $\ell$, uniformly on the real gauge support. Summing over the other marks converges with a tail tending to zero as their separation increases. For fixed powers $D^j$ the identical conclusion follows by their finite polynomial expansion.

On a fixed ball about a mark the differentiated kernels and their applications to a locally constant spinor converge to their infinite-volume free values when the links in expanding rooted balls converge to identity and the transported input converges locally to that constant. To see the uniform finite criterion, first discard the tail in the preceding weighted site sums and in the Fourier series. For each remaining fixed power truncate both the Wilson sign and its single marked derivative by their convergent hopping polynomials. The entries in this calculation now involve only finitely many links. Their continuity gives any prescribed tolerance if the corresponding links and input values are sufficiently close. The discarded input tails cost at most the tolerance times the supremum of the input norms. This procedure uses fixed radii and fixed tolerances before taking the cutoff large.

### Free first derivative from gauge covariance

Write $D_f$ for the infinite-lattice free operator. For a function of $D$ used in (1) or (2), denote that function by $F(D)$; it annihilates a free constant. Set $K(x)$ equal to the response at site $x$ of $F(D)$ on a free constant spin-color column $u$ to a variation of the single spatial $\mu$-link at the origin in a fundamental Lie algebra direction $X$. The preceding estimate makes $K$ absolutely summable. The Fourier transform at momentum $p e_\mu$ obeys the exact Ward identity
$$
 (1-e^{ip})\widehat K(p e_\mu)=-F(D_f)(p e_\mu)\,\operatorname{ad}(X)u .
                                                                    \tag{3}
$$
Indeed the infinitesimal site gauge $e^{ip x_\mu}X$ varies just the $\mu$-links, by $(1-e^{ip})e^{ip x_\mu}X$ at $x$. The covariant variation of the operator on the constant is minus the operator on the gauge-rotated input. Real sine and cosine variations give (3) by linearity; no complex gauge change of the physical integration law is involved.

For the filter, the free singular value at $p e_\mu$ is $|\sin(p/2)|$. The multiplier on the right of (3) is the scalar $f(\sin^2(p/2))$. If the response vanished for every $X$, choosing a momentum with positive multiplier would give $\operatorname{ad}(X)u=0$ for all $X$. The adjoint color representation of $SU(2)$ has no invariant vector, so $u=0$.

For the tuple in (2), let the single mark act on the sum of the $d$ powers with their individual input columns $u_j$. In the free Wilson convention,
$$
 D_f(p e_\mu)=\tfrac12[(1-\cos p)1+i\gamma_\mu\sin p].
$$
If all responses vanished then (3), followed by either eigenspace projection $P_\pm=(1\pm\gamma_\mu)/2$, would give
$$
 \sum_{\substack{1\le j\le d\\\mathrm{polynomial\ powers}}}
 \left(\frac{1-e^{\mp ip}}2\right)^j
            P_\pm\operatorname{ad}(X)u_j=0\qquad (0<p<\pi).
$$
Each vector polynomial vanishes on infinitely many distinct points. Its coefficients vanish individually. Taking both spin projections and three generators $X$ again forces every $u_j=0$. By compactness on the finite-dimensional unit sphere this proves a strictly positive lower bound on the largest local response among those generators. Finitely many output sites suffice: truncate the uniformly summable marked kernels to a fixed ball so their discarded norm is less than half the bound. Real or imaginary components with either sign then supply finitely many real directional derivatives bounded below. This calculation allows arbitrary complex spin-color inputs.

### Applying the separated-link estimate

For a unit terminal tuple, select a cell where the sum of the squared input norms is maximal. It is at least $32^{-4}$ there. In a fixed ternary neighborhood of each chosen mark the common higher transport rotates all input colors together, while the lower transports converge to identity with the rooted links. The tuple norm at that cell is unchanged. The derivative at this mark never differentiates $Q_b^*$: all selected spatial links are unused by the full ordered tree. After multiplying the output by $b^2$ the finite-ball derivative lower bound above applies uniformly on the good microscopic boxes of the [small-ball calculation](rough_row_residual_small_ball.md). Its stability only requires sufficiently small link deviations and a sufficiently large fixed buffer. The sum of cross derivatives from all other marks is made smaller than half that lower bound by the weighted estimates, taking their fixed separation sufficiently large. Both choices may depend on $J$ or $d$. These are precisely the separated real derivative conditions in that calculation.

Apply its joint sublevel estimate first to $f(|D|^2)Q_b^*u$ and next to the polynomial sum minus $Q_b^*v$. For (1), $\|f(|D|^2)Q_b^*u\|^2\le\langle u,Q_b{\bf1}_J(|D|)Q_b^*u\rangle$. For (2) take the infimum over $v$: its minimizer is the $Q_b$ image of the sum, of norm at most $\sqrt d$ for a unit tuple. Nets of mesh a sufficiently small multiple of $\beta^{-1/2}$ on these fixed-dimensional input and output balls suffice, since $\|D\|,\|Q_b\|\le1$. Their logarithmic cost is at most $C_{d,r}\log(1+\beta)$, where $r$ is the fixed terminal rank. The exceptional integrals retain an exponential bound in $V$. This proves (1) and (2) with the denominator of the common estimate.

### Inverse moment

On the retained Wilson shell $\beta E\le AV$ of the common estimate, this argument gives an inverse moment for the measured band weight itself. Let $X$ be $\sqrt{1+\beta}$ times the least singular value of $\mathbf{1}_J(|D|)Q_b^*$, or of the map from the full terminal tuple on the left of (2) before squaring. In the first case use $\|{\bf1}_J(|D|)Q_b^*u\|\ge\|f(|D|^2)Q_b^*u\|$ before taking the infimum. In both cases the nets at general threshold $\delta$ have cardinality at most $(C\sqrt{1+\beta}/\delta)^{C_{d,r}}$. The common estimate therefore gives, for either original density $J_0=p_0,T_b$,
$$
 \frac1{Z_0}\int_{\{\beta E\le AV,\,X\le\delta\}}J_0\,d\mu_\beta
 \le e^{CV}\delta^{\kappa V},\qquad 0<\delta\le1.
$$
For any fixed $p>0$ choose a fixed $\delta_0>0$ small enough. Integrating against $p\delta^{-p-1}$ up to $\delta_0$ and including the boundary term gives an upper bound $e^{-V}$ for the original $J_0$ integral of $X^{-p}$ on that shell with $X\le\delta_0$, divided by $Z_0$, for sufficiently large cutoffs. In the vacuum normalized by $Z_0$, or the full terminal source normalized by its own integral, the whole shell moment is thus at most $\delta_0^{-p}+2^{r/2}e^{-V}$. The latter denominator is at least $2^{-r/2}Z_0$ by the physical terminal determinant inequality. The high-energy complement and the fine inverse moment at zero are separate quantities.

Neither positive Gram bound controls the inverse moment at zero by itself. For an explicit scalar spectral measure on the overlap circle, give weight $1/\beta$ to the uniform measure on the $N$ equally spaced phases $(2j+1)\pi/N$, $0\le j<N$, mapped to $z=(1-e^{i\theta})/2$. Split the remaining mass equally between two conjugate points of modulus $\eta_N>0$. Every fixed interior singular window then has mass at least $c_J/\beta$ eventually. For a polynomial $\sum_{j=1}^d a_j z^j$ and arbitrary constant $v$, the uniform grid integrates its squared difference from $v$ exactly as circle Haar for $N>d$. The minimum of that integral over $v$ is a positive definite quadratic form in $(a_1,\ldots,a_d)$, since a positive-degree polynomial with zero constant coefficient can be constant on the circle only when it vanishes. Thus the analogue of (2) also holds. Nevertheless
$$
 \int |z|^{-2}\,d\mu(z)\ge (1-\beta^{-1})\eta_N^{-2}.
$$
Here $\mu$ denotes the displayed scalar comparison measure. The physical inverse therefore still requires a separate estimate of its spectral weight at arbitrarily small singular values.

Signed by OpenAI Codex, independent source reviewer.
