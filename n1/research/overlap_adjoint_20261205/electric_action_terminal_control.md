# Electric variation and a cutoff-independent physical source bound

Issue #305, adjoint overlap C14. Input main `87d5cca5fe6f0fd5118dbaffd97bed03236aa23b`. Li Botao, operator. OpenAI Codex, calculation. Consider the unit thermal torus, with the [November negative-height Wilson stencil and half overlap](source_transfer.md), fine side $N=32b$ and terminal rank $r=12\cdot32^4$. For spatially constant links in one Cartan direction with identity temporal links, write the direction-one link at integer time $t$ as $\exp(i\alpha_t\sigma_3)$ and take the other spatial links to be identity. The full unscaled Wilson energy of this field in the normalization of the gauge exponential is
$$
 E_{\rm el}=N^3\sum_{t\ {\rm time\ slices}}[1-\cos(\alpha_{t+1}-\alpha_t)] .
$$
For each fixed $E\ge0$ the physical bound is uniform in the **entire** set $E_{\rm el}\le E$, with unrestricted temporal profile and spatial holonomy. For the massless fine overlap $D$,
$$
 \liminf_{N\to\infty}\ \inf_{E_{\rm el}\le E}\ 2N s_{\min}(D)
 \ge \pi e^{-\sqrt{E/24}},\qquad
 \limsup_{N\to\infty}\ \sup_{E_{\rm el}\le E}\frac{T_b}{p_0}
 \le \left(\frac12+\frac{64}{\pi}e^{\sqrt{E/24}}\right)^{r/2}.          \tag{1}
$$
The infimum and supremum here are within this class. Below we also bound the full original source integral on open, nonabelian link neighborhoods of the class.

### Exact temporal estimate on the Cartan profiles

Choose real lifts of the successive fundamental angular increments in $[-\pi,\pi]$. Their squared sum is at most $CE/N^3$ by the cosine inequality. Their sum is an integer multiple of $2\pi$ of modulus at most $C\sqrt E/N$, hence is zero for large $N$. The real lift $\alpha_t$ is then periodic. A periodic fundamental site frame $\exp(2\pi i k x_1\sigma_3/N)$ shifts its mean by $2\pi k/N$. Choose the mean in $[-\pi/N,\pi/N]$. Linearly interpolate the charged continuum potential through $a_N(t/N)=2N\alpha_t$. Its mean has modulus at most $2\pi$. Since the largest increment tends uniformly to zero,
$$
 \int_0^1|a_N'(t)|^2\,dt=4N^3\sum_{t\ {\rm time\ slices}}
  (\alpha_{t+1}-\alpha_t)^2\le 8E(1+o(1)).
$$
The error is uniform at the stated $E$. Each sequence has a uniformly convergent subsequence with limit $a$ and $\|a'\|_2^2\le8E$, by Cauchy–Schwarz on intervals and weak lower semicontinuity. The changes of site frames preserve the fine singular values and terminal determinant.

Let $F$ be the periodic primitive of $a-\int_0^1 a$. For two circle points separated by $d\in[0,1]$,
$$
 |F(t+d)-F(t)|\le \frac{d(1-d)}{\sqrt{12}}\|a'\|_2 .
$$
Indeed the mean-zero periodic inverse of $-\partial_t^2$ has kernel $G(x)=(x^2-x+1/6)/2$ on $[0,1]$, whose first derivative jumps by $-1$. Apply it to $-F''=-a'$. The squared norm of its translate difference is $[d^2(1-d)^3+(1-d)^2d^3]/12$, from the centered linear functions on intervals of lengths $1-d,d$. Thus $\max F-\min F\le\sqrt{E/24}$.

In charged color $\sigma=\pm1$ and spatial momentum with transverse components zero, left multiplication by $\gamma_4$ reduces the continuum Dirac operator to two scalar temporal operators $\partial_t\pm(p_1+\sigma a(t))$ on the eigenspaces of $i\gamma_4\gamma_1$. Conjugate each by multiplication by $e^{\pm\sigma F(t)}$. The remaining constant-coefficient inverse has norm at most $1/\pi$ by the odd thermal Fourier frequencies. The product of the two multiplication norms is at most $e^{\max F-\min F}$. If a transverse momentum is nonzero, squaring the singular operator adds $p_2^2+p_3^2\ge4\pi^2$ to the positive parallel squared operator by Clifford anticommutation. The neutral color is free. This gives the first bound in (1) for the limiting Dirac operator.

For the actual sequence of fine overlaps, the supremum link change from the free frame is $O_E(N^{-1})$. The [Wilson sign contour and free Fourier compactness argument](reflected_half_terminal_response.md) therefore gives a bounded spatial and temporal first Sobolev norm for any sequence of unit spinors with bounded $2N\|Dv\|$. Adjoint consistency on smooth tests persists for the varying profiles: approximate $a$ uniformly by a fixed smooth potential. The change in $2ND$ from replacing $a_N$ with that potential is at most a constant times their supremum distance, by the gapped Wilson contour. The corresponding continuum difference is a bounded multiplication operator with the same type of bound. Taking the smooth approximation error to zero gives consistency. After subsequence extraction the spinors converge strongly in $L^2$ and $2NDv$ converges weakly to the continuum operator applied to that unit limit. Weak lower semicontinuity and the preceding spectral estimate give (1) uniformly by contradiction. The terminal bound follows from the [exact determinant](thermal_flat_terminal_source.md), $\|Q_b\|=1$ and $2N/b=64$. The [smooth electric pulse](reflected_half_terminal_response.md) has $E_{\rm el}$ tending to a constant times $M^2$ when its four fixed bump shapes are scaled by $M$. Its terminal response grows at least as $2^{-r/2}e^{8M}$, so the square-root energy order in this exponential comparison is necessary as $E$ increases.

### A nonabelian temporal reflection estimate

For any fixed smooth reflected $SU(2)$ connection in a periodic temporal gauge with identity temporal links, let $A(t)=\gamma_4\sum_{j\ {\rm spatial\ axes}}\gamma_j\nabla_j(t)$ on the spatial spin-color Hilbert space, with $\nabla_j$ the spatial covariant derivative. Then $A(t)$ is selfadjoint, $A(-t)=A(t)$, and $A'(t)$ is multiplication by the corresponding electric curvature with its spin matrices. Write $L=\int_0^{1/2}\|A'(t)\|\,dt$. The full continuum massless singular gap, and the liminf of $2Ns_{\min}(D)$ on its smooth lattice samples, are at least
$$
 e^{-L/4-1/32}.                                                         \tag{2}
$$
This bound permits arbitrary spatial magnetic fields in the smooth reference. The constant in the limit depends only on $L$; its onset in the fine cutoff can depend on the reference.

Write $\epsilon$ for the least singular value of $\partial_t+A(t)$, obtained from the Dirac operator by the unitary $\gamma_4$. A smooth compact-torus singular pair $u,v$ for $\epsilon>0$ obeys
$$
 u'=-A u+\epsilon v,\qquad v'=A v-\epsilon u,\qquad
 \|u\|_{L^2}=\|v\|_{L^2}=1.
$$
For a kernel vector use the first equation with $v=0$ and $\epsilon=0$. In the derivative of $\langle u(-t),u(t)\rangle$ the two $A$ terms cancel, and the same holds for $v$. At the endpoints of the half interval the antiperiodic seam changes the sign of the terminal square. Cauchy–Schwarz for the two complementary time intervals gives
$$
 \|u(0)\|^2+\|u(1/2)\|^2\le\epsilon,\qquad
 \|v(0)\|^2+\|v(1/2)\|^2\le\epsilon .
$$
Here the norms at fixed times are spatial. For $w=(u,v)$ the time equation has selfadjoint part $S=\operatorname{diag}(-A,A)$ and constant skew-adjoint part $K(u,v)=(\epsilon v,-\epsilon u)$. Where $w$ is nonzero put $g=\log\|w\|$ and $\bar S=\langle w,Sw\rangle/\|w\|^2$. Direct differentiation gives $g'=\bar S$ and
$$
 g''=\frac{\langle w,S'w\rangle+2\|(S-\bar S)w\|^2
                 +2\operatorname{Re}\langle (S-\bar S)w,Kw\rangle}{\|w\|^2}
 \ge-\|A'\|-\epsilon^2/2 .
$$
At zeros one can append a constant scalar coordinate of size $\delta>0$ to $w$ and zero blocks to $S,K$, then send $\delta$ to zero. Smoothness justifies all spatial operator pairings. On a half interval the Dirichlet Green function for $-\partial_t^2$ is bounded by $1/8$ and its integral by $1/32$. Hence $g$ is bounded above by its linear endpoint interpolant plus $L/8+\epsilon^2/64$; reflection gives the same bound on the second half. For a kernel, the zero endpoint values and the appended scalar force $u=0$. Otherwise $\|w\|_{L^2}^2=2$ gives $2\le2\epsilon e^{L/4+\epsilon^2/32}$. Equation (2) follows for $\epsilon\le1$, and directly for larger $\epsilon$. For fixed smooth links in a global smooth frame the [sampled Wilson consistency and compactness proof](reflected_half_terminal_response.md) applies to this spatially varying connection as well: each covariant shift has its covariant first derivative on smooth tests, the links have free-frame chord $O(N^{-1})$, and the free Sobolev estimate gives the same strong compactness. This proves the claimed lattice liminf.

### Positive-volume neighborhoods in the original gauge integral

Take the union of link neighborhoods, in suitable site frames, of the entire Cartan class at fixed $E$. If $g=\pi e^{-\sqrt{E/24}}$, (1) gives $s_{\min}(D)\ge g/(4N)$ on the references for all sufficiently large $N$. On admitted fields the gapped Wilson contour bounds the overlap change in operator norm by $C$ times the maximum fundamental link chord between the two fields. Consequently on the neighborhood of chord radius $g/(8CN)$ the fine gap is at least $g/(8N)$. The same statement with $g=e^{-L/4-1/32}$ holds around each fixed smooth nonabelian reference of (2) at sufficiently large $N$ for that reference. In either neighborhood, denoted by $\mathcal C_N$, the exact terminal determinant gives
$$
 \int_{\mathcal C_N} T_b\,d\mu_\beta
 \le \left(\frac12+\frac{256}{g}\right)^{r/2}
       \int_{\mathcal C_N} p_0\,d\mu_\beta
 \le \left(\frac12+\frac{256}{g}\right)^{r/2} Z_0 .
$$
$\mu_\beta$ is the original compact gauge law before the fermions and $Z_0$ its unrestricted vacuum integral. Every link inside a neighborhood can vary independently. The contribution of its complement is open.
