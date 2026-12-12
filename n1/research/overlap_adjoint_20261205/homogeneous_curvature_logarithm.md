# Constant link curvature in the adjoint Majorana pressure

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. Use the [thermal half-overlap](free_anchor.md) on the original $V=N^4$ sites. Fix constant fundamental links $U_\mu=\exp(i a H_\mu)$, where $H_\mu$ is traceless Hermitian of operator norm at most one in each of the four coordinate directions. Write $K_\mu$ for the Hermitian generator of the induced adjoint link $\exp(i a K_\mu)$ and $p(U)$ for the massless Pfaffian with the free orientation. For absolute $C,a_0>0$ and $1/N\le a\le a_0$,
$$
 \log\frac{p(U)}{p(1)}
 \le \frac{Va^4\log(1/a)}{24\pi^2}
    \sum_{\substack{\mu<\nu\\\mathrm{coordinate\ planes}}}
       \operatorname{Tr}_{\rm ad}[K_\mu,K_\nu]^2 + CVa^4.       \tag{1}
$$
At $p(U)=0$ use $\log 0=-\infty$. If $U_4=1$ the absolute error after subtracting the displayed commutator term is at most $CVa^4$. Each commutator is anti-Hermitian, so its squared trace is nonpositive. All constants are uniform over the four bounded generators. This extends the [two-axis calculation](constant_noncommuting_plaquette_pfaffian.md) to arbitrary relative color directions, with possible temporal resonance in the one-sided result.

### Remove all one-direction terms on the thermal grid

Write $p$ for a principal Brillouin momentum. The free half-overlap has one common singular value $q(p)$ on spin and color. It is smooth positive off zero and bounded above and below by constant multiples of $|p|$ near zero, by the [free stencil](free_anchor.md). Define a smooth periodic replacement for its logarithm equal to $\log a$ at $|p|\le a$, to $\log q(p)$ at $|p|\ge2a$, and to $\log a+\chi(|p|/a)\log(q(p)/a)$ on the intermediate shell, with a fixed smooth cutoff $\chi$ constant near its endpoints. Call this function $f_a$. For every coordinate $\mu$,
$$
  \|\partial_\mu^5 f_a\|_{L^1}\le C/a .
$$
On the transition shell the fifth derivative costs $Ca^{-5}$ over volume $Ca^4$. Outside that shell derivatives of $\log q$ of orders $h=1,\ldots,5$ cost $C_h |p|^{-h}$ near zero. This follows by differentiating the free analytic $q^2$ with its quadratic zero and using $q^2\ge c|p|^2$. Thus five integrations by parts in a largest-frequency coordinate bound the Fourier coefficient at any nonzero integer frequency $m$ by $C/(a|m|^5)$. The Fourier series converges absolutely in four dimensions. The sum on the entire thermal grid of any translate of $f_a$ minus the unshifted sum is bounded by
$$
 \frac{CV}{aN^5}
 \sum_{\substack{m\in\mathbb Z^4\setminus\{0\}\\\mathrm{Fourier\ aliases}}}|m|^{-5}
 \le C/(Na)\le C .
$$
Only multiples of $N$ survive grid averaging, and the thermal half shift contributes a phase of modulus one. This bound includes translations taking a momentum exactly to zero.

For one nontrivial link the twelve block log singular values are four spin copies of the three translates by the eigenangles of $aK_\mu$ in that direction. Replace those logarithms and the corresponding free logarithms by $f_a$ in the single-direction differences. Subtract these four differences from the full-minus-free block log determinant. Their full-grid sums change the desired result by at most an absolute constant. Choose a fixed large $K$ and $a_0$ with $K a_0<1/2$. If $|p|>Ka$, all these shifted momenta avoid the cap. On $|p|\le Ka$ each capped logarithm differs from $\log a$ by at most $C_K$. The full block singular values are at most $C_Ka$ there, by smoothness of the Wilson polar factor at the free zero. Since the unshifted free logarithm differs from $\log a$ by at most $C_K+\log_+(a/|p|)$, the low ball costs at most $C_K Va^4$ on the upper side. Indeed the thermal grid has $|p|\ge\pi/N$, and at most $C V t^4$ points in $|p|\le t$ for $t\ge\pi/N$. Integrate this count at $t=a e^{-u}$ for $u\ge0$. Here $\log_+ x=\max(0,\log x)$.

For $U_4=1$ each full singular value also exceeds $|\sin p_4|/14$ by the [static temporal bound](static_cell_row_sharpness.md). For $|p|\le Ka$, summing $1+\log_+(a/|p_4|)$ first on the odd temporal grid costs $C_K Na$ and there are at most $C_K(Na)^3$ spatial choices. This proves the soft lower estimate as well. A general lower estimate fails already for $U_1=U_2=U_3=1$, $U_4=\exp[i\pi\sigma_3/(2N)]$ with $\sigma_3=\mathrm{diag}(1,-1)$. One charged temporal shift is $-\pi/N$, cancelling the lowest positive thermal momentum. This example fits the domain with $a=\pi/(2N)$.

### The mixed fourth derivative

For each direction introduce a separate amplitude in its exponential only for Taylor expansion. Reflection of momentum and amplitude in the same direction leaves the real block determinant modulus invariant. Indeed the corresponding Wilson cosine term is unchanged, its sine term flips sign, and conjugating spin by $\gamma_\mu\gamma_5$ flips just this Clifford matrix. This conjugation intertwines the full polar factors. All high-region momentum sets are invariant under coordinate sign flips modulo the torus, including the half-shifted time grid. We may average the real log determinant over the sixteen independent amplitude signs *inside the high-region sum*. After the four one-direction subtractions, only monomials even in each variable and supported on at least two distinct directions survive. The fourth-degree terms therefore have two powers in each of two distinct directions.

For $Ka<|p|=s<s_0$ use the [local complex stencil expansion](constant_noncommuting_plaquette_pfaffian.md) on the four-amplitude polydisk of radius $cs$. Its proof uses only the uniform bound on the sum of the norms of the four generators. The lattice matrix differs by at most $Cs^2$ from its homogeneous linearization with free inverse norm at most $C/s$ throughout the smaller polydisk, giving a relative analytic log determinant bounded by $Cs$. The fourth-coefficient substitution error is at most $Cs^{-3}$. The analytic full log determinant relative to free is bounded by $C$ there. The sign-averaged higher mixed terms at common amplitude $a$ thus cost at most $C(a/s)^6$, choosing $K$ large. On the outer compact region $s\ge s_0$ a fixed polydisk and the same subtractions give $Ca^4$ per momentum. The dyadic and Riemann sum estimates of the two-axis proof now apply pairwise, uniformly in color.

For a given coordinate plane the six terms in the quartic trace have two cyclic word classes. Their angular spin traces are $4/3$ and $-8/3$ on $S^3$, with multiplicities four and two, by the [explicit Clifford traces](constant_noncommuting_plaquette_pfaffian_review.md). Hence before the logarithm and Majorana factors their angular color sum is
$$
 \frac{16}{3}\operatorname{Tr}_{\rm ad}
 (K_\mu^2 K_\nu^2-K_\mu K_\nu K_\mu K_\nu)
 =-\frac{8}{3}\operatorname{Tr}_{\rm ad}[K_\mu,K_\nu]^2.
$$
Multiply by $-1/8$ from the logarithm of the Pfaffian and by the radial measure $|S^3|/(2\pi)^4=1/(8\pi^2)$. The radial integral gives $\log(1/a)$ with an additive bounded error. This yields (1) and the static two-sided bound. For the orthogonal unit Pauli directions the squared commutator trace is $-32$, recovering $-4/(3\pi^2)$.

### Optimal power in the gauge-frame comparison

For the same two Pauli directions with equal angle $a$, $E=2V\sin^4 a$ is the sum of fundamental plaquette deficits. The adjoint links $R_1,R_2$ are spin-one rotations by $2a$ about orthogonal axes. The sum over positive bonds of squared Hilbert–Schmidt chords in any periodic site frame equals the covariant difference energy of the three unit columns of its adjoint frame matrices. Fourier transforming with the periodic color grid, the operator on each such column has symbol
$$
  \sum_{\substack{\mu\\\mathrm{positive\ directions}}}
  (1-e^{ip_\mu}R_\mu)^*(1-e^{ip_\mu}R_\mu).
$$
In each of directions one and two retain one eigenline of $R_\mu$ whose phased eigenvalue is nearest to $1$. Every other line has chord at least $\sin a$ since the three eigenvalues $1,e^{\pm2ia}$ are pairwise separated by at least $2\sin a$ for $0<a<a_0$. In a common orthonormal basis the eigenlines are the rotation axis and the two normalized circular polarizations in its perpendicular plane. The absolute overlap of any selected line for the first rotation with any selected line for the second is at most $1/\sqrt{2}$. The two complementary orthogonal projections therefore sum to at least $(1-1/\sqrt{2})1$, by the two eigenvalues $1\pm|\langle u,v\rangle|$ of the sum of the line projections on their span. Parseval and the total squared norm $3V$ of the frame columns give, for every periodic gauge $g$,
$$
 \sum_{\substack{e=(x,y)\\\mathrm{positive\ bonds}}}
  \|\operatorname{Ad}(g_x^{-1}U_e g_y)-1\|_{\rm HS}^2
 \ge 3(1-1/\sqrt{2})V\sin^2a
 =\frac{3(1-1/\sqrt{2})}{\sqrt2}\sqrt{VE}.
$$
The identity frame costs $16V\sin^2 a$. Thus the [deterministic gauge estimate](quaternion_averaged_gauge_frame.md) attains its energy power on these fields when $Na$ grows. The logarithmic Pfaffian calculation resolves cancellations that this link norm loses. The gauge probability of a neighborhood of these fields has not entered (1).

Signed by OpenAI Codex.
