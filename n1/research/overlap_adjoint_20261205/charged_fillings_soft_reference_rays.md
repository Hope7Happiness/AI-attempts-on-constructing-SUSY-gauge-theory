# Charged fillings with the full Haar radius about an opened neutral reference

Issue #305, C14. Li Botao, operator. OpenAI Codex, derivation. Keep the fields, fixed ranks, energy cap, hard marked-column bounds, connected masks and original vacuum normalization of the [soft neutral reference theorem](charged_fillings_soft_neutral_reference.md), input blob __0960202c85282e4e2c7467cd7a66d52324f8d250__. Allow its raw one-link opening bound to be any prescribed $0<\gamma_N\le1$ with
$$
 \lim_{N\to\infty}\frac{\log(1/\gamma_N)}{\log N}=0 .
$$
For the union $\mathcal U_N$ of nonzero-index fillings of all qualifying exteriors with at most $M_N=\lfloor\alpha\log N/\log\log N\rfloor$ connected edges,
$$
 \limsup_{N\to\infty}
 \frac{\log\!\big[Z_0^{-1}\int_{\mathcal U_N}T_b\,d\mu_\beta\big]}{\log N}
 \le 4-\frac{36\pi^2}{5K_0}+\frac{3\alpha}{2},
 \qquad \beta=\frac{4\log N}{K_0}.                                     \tag{1}
$$
Thus every fixed inverse power of $\beta$ as an opening slope has the same exponent. At $\beta=3\log N/\pi^2$, (1) is strictly negative for $\alpha<14/15$.

### A holomorphic scalar at fixed exterior

Choose any qualifying reference $U_0$, its $4q$-complex-dimensional soft projection $P$, $Q=1-P$, its hard Pfaffian product $p_h$ and one qualifying raw right-link generator. Put $h=\beta^{-1/2}$ and move the marked link through $\delta=c\min(\gamma_N,h)$ with fixed small $c$ to form the anchor $U_*$. The one-link Taylor and hard Schur argument in the source gives least singular value at least $\gamma_N\delta/2$ for its $P$-Schur complement at large $N$: the errors are at most $s_0/(2N)+C_A\delta^2$. In fact $N\gamma_N\delta\to\infty$, because its logarithm divided by $\log N$ tends to one. The one-link move and all the real paths below preserve the neutral index since the affected plaquettes remain in the strictly positive collar.

For each mask edge choose an arbitrary Lie algebra vector $X_e$ with Euclidean norm at most $h$ in the original metric. For a single complex parameter $z$ set $U_e(z)=(U_*)_e\exp(zX_e)$, leave the exterior fixed, and use analytic inverse transport on reverse edges. The Wilson stencil is holomorphic; its change relative to $U_0$ has operator norm at most $C(\delta+h)$ on $|z|\le4$ by bounded incidence. A fixed gapped contour for $U_0$ stays in the resolvent set with uniformly bounded resolvent. Use that contour for the holomorphic half overlap and write $E(z)=D(z)-D(U_0)$. The [marked contour calculation](charged_fillings_vacuum_units.md) gives on this disk
$$
 \|E(z)\|\le C(\delta+h),\quad
 \|D_h^{-1}E(z)\|\le C_A(\delta+\sqrt M\,h),\quad
 \|D_h^{-1}E(z)\|_1\le C_A(\delta+Mh).                                  \tag{2}
$$
Indeed separate the opening-link change from the displacement at the $M$ edges. The latter stencil has operator norm $Ch$ on both orientations, is supported on their endpoints, and the reference hard marked columns have Hilbert–Schmidt norm at most $A\sqrt M$ on their union. For the trace bound the outgoing resolvent restricted to those endpoints costs another factor $C\sqrt M$. This argument uses only the resolvent bound at the complex endpoint. The constants are uniform over all real choices of the directions, including directions of norm zero.

Since $\sqrt M\,h\to0$ uniformly in the mask, $QD(z)Q$ on the fixed hard space is invertible by a geometric series there throughout the disk. Its inverse times $QE(z)P$ has norm at most $2C_A(\delta+\sqrt M\,h)$. The $4q$-dimensional Schur complement is
$$
 S(z)=P D(U_0)P+PE(z)P-PE(z)Q[QD(z)Q]^{-1}QE(z)P .
$$
It is holomorphic, with norm bounded by a fixed constant using (2). Thus $|\det S(z)|\le K$ for fixed $K\ge1$. Meanwhile $|\det S(0)|\ge(\gamma_N\delta/2)^{4q}$. At real $0\le t\le1$, the exact determinant factorization and the trace-log lower bound on the hard complement give
$$
 p_0(U(t))\ge p_h\,e^{-C_A(\delta+Mh)}|\det S(t)|^{1/2}.                \tag{3}
$$
Indeed the hard determinant relative to its reference is $\det(1+QD_h^{-1}E(t)Q)$, its perturbation norm is below $1/2$, and the absolute value of the trace of its logarithm is at most twice its trace norm. The raw physical square root is nonnegative, including at zeros of $S(t)$.

### A lower bound on a real interval, allowing complex zeros

Suppose $f$ is holomorphic on a neighborhood of $|z|\le3$, bounded by one there, and $|f(0)|\ge u$ for $0<u\le1/2$. Then with absolute $c_1,C_1>0$,
$$
 \int_{1/2}^1 |f(t)|^{1/2}\,dt\ge c_1 u^{C_1}.                         \tag{4}
$$
Take $n=\lceil\log_2(2/u)\rceil$, and nodes $t_j=1/2+j/(2n)$ for $0\le j\le n$. Cauchy interpolation on $|z|=3$ bounds the absolute error at zero of the degree-$n$ node interpolant by $2^{-n-1}$: the integral remainder uses $f(z)/z$ and the product of $(-t_j)/(z-t_j)$, all node factors of modulus at most $1/2$. The Lagrange weights at zero have sum of absolute values at most
$$
 (2n)^n\sum_{\substack{0\le j\le n\\\mathrm{interpolation\ nodes}}}
                 \frac1{j!(n-j)!}
 =\frac{(4n)^n}{n!}\le(4e)^n .
$$
One node therefore has modulus at least $a=(u/2)(4e)^{-n}$. Cauchy's derivative bound on $[1/2,1]$ is at most one. The interval contains a one-sided segment of length $a/2$ on which $|f|\ge a/2$: choose the side of the node with available length at least $1/4$. Its integral proves (4) since $n\le 1+\log_2(2/u)$. The argument neither divides by $f$ at a complex zero nor assumes a lower pointwise bound on the final real interval.

Apply (4) independently on each ray to $f(z)=\det S(z)/K$ and $u=\min(1/2,(\gamma_N\delta/2)^{4q}/K)$. By (3), the radial integral of the genuine vacuum on $1/2\le t\le1$ is at least
$$
 p_h\exp\!\left[-C_{A,q}\{1+\delta+Mh+\log(1/\gamma_N)+\log\beta\}\right].   \tag{5}
$$
The bound holds also when the direction vector has zero length.

### Restoring the full product Haar volume

In exponential coordinates about the anchor put $\mathcal C=\prod_{e}\{X_e:|X_e|\le h\}$ over the $M$ variable edges and use ordinary Euclidean measure $dX$ of dimension $3M$. The product Haar density there is at least $c_2^M dX$, uniformly as $h\downarrow0$. Denote the original fine vacuum density at these endpoints by $p_*(X)$. For each $1/2\le t\le1$, the inclusion $t\mathcal C\subset\mathcal C$ and its exact Jacobian give
$$
 \int_{\mathcal C}p_*(Y)\,dY
 \ge t^{3M}\int_{\mathcal C}p_*(tX)\,dX
 \ge 2^{-3M}\int_{\mathcal C}p_*(tX)\,dX .
$$
Integrating this inequality over that interval and using (5) and Fubini yields the lower bound $(c_3 h^3)^M$ times (5) for the vacuum integral over the cube in product Haar measure. This is the entropy price of the full radius $h$, even when the good portions of real rays differ.

All real endpoints in this cube differ from $U_0$ by at most $C/\sqrt\beta$ per variable edge. The unchanged gauge factors cancel in the conditional ratio. The changing collar factors cost $e^{CM}$ and the Wilson exponent in the cube costs at most $C\sqrt{\beta M\eta}+CM$ relative to $U_0$, with $\eta=(\log\log N)^{-1/2}$ as in the [cellwise inequality](local_index_change_probability.md). For every admitted charged filling the energy increase is at least $9\pi^2/5-2\eta$. The original top numerator at any such filling is at most $p_h\exp(C(M+q+r))$ by the fixed-reference numerator bound, where $r$ is the fixed terminal rank. Dividing by the unrestricted conditional vacuum integral and summing the at most $4N^4 C^M$ located masks thus costs in the log at most
$$
 4\log N-\beta(9\pi^2/5-2\eta)
 +\tfrac32 M_N\log\beta
 +C\sqrt{\beta M_N\eta}
 +C_{A,q,r}\{1+M_N+\log\beta+\log(1/\gamma_N)\}.
$$
The comparison is between raw integrals at each exterior with a witness, before integrating over exteriors against original Haar. In particular no probability is assigned to $U_0$ or $U_*$. Divide by $\log N$ to prove (1). The same result holds for absolute terminal-word integrals by the original top-word domination. The existence frequency of qualifying exteriors and the charged integral on their complement remain open.

Signed by OpenAI Codex, independent calculation __source_review__.
