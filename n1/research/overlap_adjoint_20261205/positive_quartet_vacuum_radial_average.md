# A real Haar lower bound at arbitrarily small positive neutral quartets

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, C14. Input main __83eebcf0e3a099c2c10f2854e30777ecf715c015__. Let $U_0$ be an admitted invertible neutral reference of a fixed exterior, with $M$ varied links, $1\le M\le M_0$ and $M_0$ fixed. The affected cell energy satisfies $E_R(U_0)\le\eta=(\log\log N)^{-1/2}$. Use $V=N^4$, $\beta=3\log N/\pi^2$, $h=\beta^{-1/2}$, $d=3M$. Suppose $P$ projects onto one reducing complex four-plane of $D_0=D(U_0)$ with common singular value $\sigma>0$ and $D_h^{-1}$ is the inverse on the orthogonal complement, extended by zero. Require the two local estimates
$$
 \sup_x\|P_xP\|\le A V^{-1/2},\qquad
 \sup_x\|D_h^{-1}P_x\|\le A ,                                         \tag{1}
$$
where $P_x$ projects onto site $x$ and $A$ is fixed. Write $p_h$ for the product of the square roots of the other singular values, so $p_0(U_0)=p_h\sigma^2$. For the true mask vacuum integral with all unvaried links fixed, $w$ the original gauge density and $dU_M$ the mask product Haar measure, one has
$$
 \int p_0(U)w(U)\,dU_M
 \ge c\,w(U_0)\,p_h\sigma^2 h^d
    e^{-C\sqrt{\beta M\eta}-C_{M_0}}
    [1+\log(1+h/(V\sigma))]^{-2d}.                                    \tag{2}
$$
All constants are uniform in $\sigma$, mask location, cutoff and reference subject to (1). Formula (2) compares a positive central quartet with its actual averaged vacuum. It makes no assumption on a derivative opening that quartet.

### A normalized determinant on a complex disk

Choose orthonormal Lie algebra coordinates for each varied $SU(2)$ link in its original metric. For a real direction $\omega$ on the unit sphere of $\mathbb R^d$, put $U_e(z)=\exp(h z\omega_e)U_{0,e}$ at the varied links, using the group inverse on backward hops. For $|z|\le2$ the Wilson stencil perturbation has norm at most $Ch$. The original positive and negative Wilson spectral clusters admit a common separated sign contour. Uniform resolvent inversion there gives the analytic continuation of $D(U(z))$. Exponential decay of the complex resolvent follows by conjugating by the site weight $\exp(a\,d_N(x,\cdot))$: its change in the nearest-neighbor stencil is at most $C a$, so small fixed $a$ preserves the resolvent norm bound. Here $d_N$ is periodic graph distance. This is the [gapped complex link continuation](marked_locality.md) restricted to the given ray.

Let $K$ be the positive square root of the sum of exponential weights at the varied endpoints as in [the local factorization, (3)](charged_one_sided_local_minors.md). Each term of the resolvent difference has one changed Wilson hopping block between the outgoing and reference resolvents. Both kernel legs decay exponentially from that edge and its change has norm at most $C h$. Hence $D(U(z))-D_0=K H(z)K$ with $\|H(z)\|\le C h$, $\|K\|_{\rm HS}\le C$, uniformly on the disk, for $M\le M_0$. The finite-distance conjugation and the division by the real diagonal $K$ preserve holomorphy.

Split $K D_0^{-1}K=A_h+A_l$ into its hard and quartet parts. The site bound on $D_h^{-1}$ gives $\|D_h^{-1}K\|_{\rm HS}\le C\|K\|_{\rm HS}$, hence $\|A_h\|_1\le C$. The site bound on $P$ gives $\|PK\|\le C/\sqrt V$, hence $\|A_l\|\le C/(V\sigma)$ and $\operatorname{rank} A_l\le4$. The holomorphic function
$$
 f(z)=\frac{\det D(U(z))}{\det D_0}
     =\det(1+H(z)(A_h+A_l))
$$
has $f(0)=1$. For large $N$, $\|H(z) A_h\|\le1/2$. Its hard determinant has modulus at most $\exp(C h)$, and the hard-inverted low correction has rank at most four and norm at most $C h/(V\sigma)$. Factoring the determinant gives
$$
 \sup_{|z|\le2}|f(z)|\le C[1+h/(V\sigma)]^4.                          \tag{3}
$$
This argument never extends the Majorana square root off the real gauge fields.

### Recovering real volume from the central value

Let $B\ge1$ denote the right side of (3) and take $k=\lceil\log_2(8B)\rceil$. The Taylor polynomial $u$ of $f$ at zero through degree $k$ has $u(0)=1$ and $\sup_{[0,1]}|f-u|\le B2^{-k}\le1/8$ by Cauchy's estimate. Write $S=\sup_{[0,1]}|u|\ge1$. The bound $\|u'\|_\infty\le4k^2 S$ holds also for complex coefficients. To see it, interpolate at the $k+1$ extrema of the Chebyshev polynomial $T_k$ on $[-1,1]$, ordered from $1$ to $-1$. For the $j$th Lagrange basis polynomial, $0\le j\le k$, its derivative at $1$ has sign $(-1)^j$: for $j>0$ this follows from differentiating its factor $x-1$ and counting the $j$ negative denominator factors; the first basis derivative is positive. The sum of the absolute endpoint derivatives is therefore $T_k'(1)=k^2$ by interpolating the alternating values $(-1)^j$. Reflection yields the same bound at $-1$. At any $x\in[0,1]$ take the longer of the two subintervals having $x$ as an endpoint. Its length is at least $1/2$ and affine rescaling gives the stated $4k^2 S$ estimate.

Starting at a maximizer of $|u|$, an interval extending to the longer side and of length $(16k^2)^{-1}$ therefore has $|u|\ge3S/4$, giving $|f|\ge1/2$ there. The interval can depend on the ray. The radial weight $t^{d-1}$ has the smallest integral for an interval of that length starting at zero. Consequently, direction by direction,
$$
 \int_0^1 |f(t)|^{1/2}t^{d-1}\,dt
 \ge \frac{(16 k^2)^{-d}}{\sqrt2\,d}.                                 \tag{4}
$$
This lower bound remains valid in the presence of real zeros of $f$ elsewhere on the interval.

On a real ray the Pfaffian modulus is the physical nonnegative density, so $p_0(U(t))=p_0(U_0)|f(t)|^{1/2}$. For $\sum_e|h t\omega_e|^2\le h^2$, the exponential coordinate Haar Jacobians are bounded below by a fixed positive constant for each of the at most $M_0$ links. Polar integration therefore contributes $c h^d t^{d-1}\,dt\,d\omega$. Every varied plaquette at the reference has chord at most $\sqrt{2\eta}$ and its chord changes by at most $Ch$. The [real mask-ball gauge estimate](local_index_change_probability.md) bounds the whole-ball weight from below by $w(U_0)\exp[-C\sqrt{\beta M\eta}-C_{M_0}]$, also retaining all unchanged faces. Integrate (4) over the unit sphere and use $k\le C[1+\log(1+h/(V\sigma))]$ to get (2).

### Charged fillings of these exteriors

Suppose $\sigma\ge N^{-p}$ for fixed $1\le p<\infty$. Formula (2) costs only $o(\log N)$ in the logarithm after removing $w(U_0)p_0(U_0)$. For the full physical top $T_b$ at index $4q\ne0$, require $P$ also to reduce chirality with one quaternionic line of each chirality, including when its singular value is degenerate. Impose additionally the hard terminal hypotheses of [the unequal-strength estimate](charged_full_source_unequal_strengths.md) and the mixed row bound, for all actual outgoing coisometries $Q$,
$$
 \|K(D_h^{-1}+P)Q^*\|+\|Q(D_h^{-1}+P)K\|\le C N^{-\gamma},
 \qquad 0\le\gamma\le1 .
$$
Precisely, the hard compression on all outgoing row spaces is at most $CN$ (a full hard inverse norm at most $CN$ suffices). For $\gamma=0$ the two mixed terms are already bounded by (1). The chiral determinant argument at excess strength $N^{2\gamma}$ and opposite strength $x_b^2/N^{2\gamma}$, $x_b=2/(b+1)$, uses only $\sigma>0$ in the numerator. At $\gamma=0$ take instead $1/2$ and $2x_b^2$. Equation (3) in [the through-zero computation](charged_full_source_through_neutral_zero.md), before inserting an upper bound on $\sigma$, gives exactly
$$
 \frac{T_b(U')}{p_0(U_0)}
 \le C N^{-(2+4\gamma)|q|}\big[1+(N\sigma)^{-1}\big]^2 .
$$
The cell action on the charged fiber relative to this low-energy witness costs at least $9\pi^2|q|/5-2\eta$. Divide the charged fiber integral by (2), integrate over the unvaried links, and sum at most $C_{M_0}N^4$ connected mask placements. With $\mathcal U_q$ the union of index-$4q$ fillings of exteriors admitting the specified witness,
$$
 \limsup_{N\to\infty}\frac{\log[Z_0^{-1}\int_{\mathcal U_q}T_b\,d\mu_\beta]}
                              {\log N}
 \le 4+2(p-1)-\left(\frac{37}{5}+4\gamma\right)|q| .                    \tag{5}
$$
In particular at $\gamma=1$ and $|q|=1$ the upper exponent is $2p-47/5$, strictly negative throughout $4<p<47/10$. This result is conditional only on the indicated local, terminal, and exterior hypotheses. Unrestricted coverage and the exact-zero case without an independent opening estimate remain open.

Signed by OpenAI Codex, independent calculation, source review.
