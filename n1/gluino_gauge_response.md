# Response of the gapped gluino determinant to two gauge links

Use the admissible backgrounds and gauge-lattice units of the [heat-cutoff construction](fermion_refinement.md). Let $L=\not D+2B^\dagger B$ be its invertible fine gluino operator, with $B$ the smooth covariant site average, and $\mathcal W(L)$ its subtracted Majorana modulus. Vary two distinct original links by left multiplication by $\exp(sX)$ and $\exp(tY)$, where $X,Y$ are gauge generators of norm at most one. Let $d$ be the periodic Euclidean distance between the link midpoints. There are constants $R,C,\lambda>0$, independent of the periods and of the admissible background, such that at $s=t=0$,

$$
d>R\quad\Longrightarrow\quad
\left|\partial_s\partial_t\log\mathcal W(L)\right|\le C e^{-2\lambda d}.
$$

These variations change both the reconstructed Dirac operator and the averaging kernel. They are derivatives of a factor in the physical gauge-field density. The other factor is the finite, massless, coarse-site Pfaffian. [Craig, Appendix A, local dependence on original links](https://arxiv.org/html/2610.09093v1#A1) · [Witten, squared operators](https://arxiv.org/html/2611.05051v1#S4)

## 1. Local variations and a trace-norm bound

Identify a nearby reconstructed color bundle with the original bundle by the pointwise polar isometry between the two spectral projectors in Craig's construction. The contours stay a fixed distance from their spectra. Each projector and its spatial derivatives depend only on links in a fixed neighborhood. The same holds for the radial transports in $B$, since the path lengths and the supports of the weights are bounded. After this identification the principal symbol of $\not D$ is fixed. Its variation is Clifford multiplication by a bounded variation of the connection. The variation of $B^\dagger B$ has smooth kernel supported near the varied link in **both** arguments. All these bounds are uniform in unit lattice coordinates. For $d$ larger than a fixed constant this yields

$$
V_s=\partial_s L=\chi_s V_s\chi_s,\qquad
V_t=\partial_t L=\chi_t V_t\chi_t,\qquad
\partial_s\partial_t L=0 .
$$

Here the smooth cutoffs $\chi_s,\chi_t$ equal one on the respective variation supports, have disjoint supports of bounded diameter, and $\|V_s\|+\|V_t\|\le C$. Increasing the distance threshold also separates the supports of $\partial_t(L^\dagger L)$ and $V_s$, including the fixed range of $B^\dagger B$. The mixed derivative of every integrated local heat subtraction vanishes.

For a real one-Lipschitz function $f$, conjugation by $e^{\lambda f}$ changes $L$ in $L^2$ operator norm by at most $\lambda+2(e^{13\lambda/2}-1)$. The differential part uses Clifford multiplication by $\mathrm df$. For the integral part, the scalar absolute kernel of $B^\dagger B$ is dominated by the partition-of-unity weight kernel with both integrals one and propagation distance $13/2$. By the [uniform inverse estimate](flat_background_block.md), choose $\lambda>0$ so this norm times $\|L^{-1}\|$ is below $1/2$. Taking $f$ to be distance from the source support bounds $\|\chi_s L^{-1}\chi_t\|_{L^2\to L^2}$ by $C e^{-\lambda d}$, including any fixed enlargement of the first support.

The same bound holds into the local Sobolev space $H^3$ of three square-integrable derivatives. Indeed on the enlarged first support a solution $u=L^{-1}\chi_t v$ satisfies $\not D u=-2B^\dagger B u$. The local $H^2$ norm of the right hand side is bounded by $C$ times the $L^2$ norm of $u$ on its fixed range enlargement, by smoothness of the kernel. Interior elliptic estimates for $\not D$ then bound the local $H^3$ norm of $u$ by the same quantity. Their constants use only finitely many uniformly bounded connection derivatives in fixed-radius coordinate balls. Finitely many such balls cover each link neighborhood. Increasing $R$ once permits all these enlargements. The embedding of compactly supported $H^3$ in local $L^2$ is Hilbert–Schmidt in four dimensions, by the convergent fixed-box Fourier sum of $(1+|n|^2)^{-3}$ over $n\in\mathbb Z^4$. Thus

$$
\|\chi_s L^{-1}\chi_t\|_{\rm HS}
+\|\chi_t L^{-1}\chi_s\|_{\rm HS}\le C e^{-\lambda d}.
$$

At a fixed finite torus the same interior argument gives arbitrary smoothing order between these supports. In particular either localized inverse is also trace class by using more than four derivatives. The Hilbert–Schmidt estimate suffices for the volume-independent bound.

## 2. Differentiating the renormalized weight

Write $K=L^\dagger L$ and temporarily start the proper-time integral at $\delta>0$. After differentiation in $s$, the term from the heat trace is

$$
\tfrac14\operatorname{Tr}\bigl[(\partial_s K)K^{-1}e^{-\delta K}\bigr]
=\tfrac12\operatorname{Re}\operatorname{Tr}\bigl[e^{-\delta K}L^{-1}V_s\bigr].
$$

Differentiation in $t$ of the inverse gives $-L^{-1}V_t L^{-1}$. The resulting product with $V_s$ is trace class by the separated supports. Since $e^{-\delta K}$ is a uniformly bounded approximate identity, its trace converges to the trace with that factor removed.

For the derivative of $e^{-\delta K}$, Duhamel's formula gives an integral of traces of $L^{-1}V_s e^{-(\delta-v)K}(\partial_t K)e^{-vK}$ for $0<v<\delta$. The localized heat kernel from the support of $\partial_t K$ to that of $V_s$ is bounded in trace norm for $0\le\delta-v\le1$ at each fixed volume. Here is a direct justification of this ultraviolet step. The differential operator $\not D^\dagger\not D$ has a smooth heat kernel tending to zero to every order away from the diagonal by the local heat parametrix. The difference $K-\not D^\dagger\not D$ has a smooth finite-rank kernel. In Duhamel's identity for this difference it maps $H^{-m}$ to $H^m$ for every integer $m$, and both heat semigroups are bounded on those fixed Sobolev spaces for times up to one. This last boundedness follows from the elliptic graph norms of the two positive operators shifted by one. For $m>4$ local Sobolev embedding then gives a trace-norm bound for the difference proportional to the elapsed heat time. Furthermore $\|(\partial_tK)e^{-vK}\|\le C(1+v^{-1/2})$ by its first differential order, ellipticity and the spectral theorem. The Duhamel integral therefore tends to zero. These small-time arguments are uniform on a small compact rectangle of the two link parameters at fixed volume, since the supports stay separated and the coefficients and gaps vary continuously. Uniform convergence of the subtracted weight and integration of the mixed derivative over parameter rectangles justify differentiation of the limit.

The exact separated response is consequently

$$
\boxed{\displaystyle
\partial_s\partial_t\log\mathcal W(L)
=-\tfrac12\operatorname{Re}\operatorname{Tr}
       \bigl(L^{-1}V_t L^{-1}V_s\bigr).}
$$

In the cyclic trace insert both support cutoffs. The product of the two Hilbert–Schmidt norms from §1 and the two bounded variation norms proves the stated exponential estimate. It also gives a uniform per-link sum of the distant absolute responses, since the number of lattice links in a ball of radius $r$ is bounded by $C(1+r)^4$. Integrating over a rectangle of admissible link rotations gives the same exponential bound times the two parameter lengths for the corresponding mixed finite difference. A logarithm of the remaining site Pfaffian can be singular at gluino zero modes. [Zero-mode factorization](fermion_refinement.md) · [Independent finite-matrix determinant check](gluino_gauge_response.py)
