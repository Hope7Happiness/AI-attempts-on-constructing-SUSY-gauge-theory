# Singular values of the observed massless subspace and local Majorana saturation

Issue #305, C14/C18, input main `245d5cc73d3298447a1b54c5d444532614e69335`. Li Botao, operator. OpenAI Codex, derivation. Use the [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64) on the original admitted thermal torus. Let $P$ be the orthogonal site projection of the [buffered comparison](buffered_holonomy_massive_comparison.md). The actual field $U$ and reference $V$ agree in common frames on its $\rho N$ neighborhood. Only $V$ satisfies the count $\#\{s_j(D(V))\le t\}\le A(1+Nt)^4$ for $0<t\le1$. Here singular values in counts include multiplicities. Write $E_U$ for the orthogonal projection onto $|D(U)|\le K/N$, $K\ge0$.

For each integer $n\ge1$ there is a space of observed reference modes, the same for every admitted exterior of $U$, of dimension at most $C_{\rho,A}(1+K+n)^4$. If $\Pi$ projects orthogonally onto this space then
$$
 \|(1-\Pi)P E_U\|\le C_\rho e^{-c_\rho n}.                                      \tag{1}
$$
Consequently the singular values in *decreasing* order of the observed projection satisfy
$$
 s_j(P E_U)\le C e^{-c j^{1/4}}\quad\text{for }j\ge C(1+K)^4.                    \tag{2}
$$
All constants are independent of $N$, the exterior multiplicity and the number of observed sites.

### Comparison of the actual polynomial filters

For a field $U$ use the existing unitary $1-2D(U)$. Write $h_m$ for the [symmetric Laurent average](local_polynomial_physical_source_filter.md) over powers from $-m$ to $m$ with equal weights $1/(2m+1)$. If $s=|1-e^{i\theta}|/2$ is a massless singular value, then
$$
 |1-h_m(e^{i\theta})|\le 2ms,\qquad
 |h_m(e^{i\theta})|\le\min\{1,1/[(2m+1)s]\}\quad(s>0).                        \tag{3}
$$
The first inequality follows by telescoping each power against unity, the second from the finite geometric series.

For some fixed sufficiently small $\delta>0$ depending on the buffer and the admitted kernel, all integer powers $|k|\le\delta N$ obey
$$
 \|P[(1-2D(U))^k-(1-2D(V))^k]\|\le C e^{-c_\rho N}.                          \tag{4}
$$
Indeed let $F$ project onto the $\rho N/2$ neighborhood of $P$. The [Wilson sign contour identity](buffered_holonomy_massive_comparison.md) gives $\|F(D(U)-D(V))\|+\|F(D(U)^*-D(V)^*)\|\le C e^{-c_0N}$ since the two Wilson stencils differ only outside the common buffer. The [uniform weighted kernel row and column bounds](marked_locality.md) give
$\|P(1-2D(U))^{\pm l}(1-F)\|\le C_0^l C e^{-c_0N}$ for $l\ge0$, by conjugation with a fixed small exponential distance weight. Telescope the difference of the powers, inserting $F+(1-F)$ just before each unitary difference. Both unweighted unitaries have norm one. The $|k|$ terms each cost at most $C(1+C_0^{|k|})e^{-c_0N}$. Decrease $\delta$ to give (4), with $c_\rho$ fixed, for example $c_0/2$ after decreasing the initial exponent. The coefficients of $h_m^n$ are nonnegative and sum to one. Thus (4) holds for $h_m^n$ whenever $mn\le\delta N$.

Take $m=\lfloor\delta N/(1+K+n)\rfloor$ with $\delta\le1/8$. If $m=0$, take the whole observed space, of dimension at most $12N^4\le12\delta^{-4}(1+K+n)^4$. Otherwise take as the comparison space the image under $P$ of the reference band $s\le8/(2m+1)$. Its dimension has the asserted bound by the reference count, since $2m+1\ge\delta N/(1+K+n)$. If the threshold exceeds one the count at one suffices. On $E_U$, (3) gives $h_m\ge1-2\delta\ge1/2$. Its inverse to power $n$ on that subspace costs at most $2^n$. On the complementary reference band $|h_m^n|\le8^{-n}$. Factor $PE_U$ through its actual filter and inverse on $E_U$. Replace the left filter after $P$ by the reference filter using (4), and discard the reference low image by $1-\Pi$. The error is at most
$$
 2^n(C e^{-c_\rho N}+8^{-n}).
$$
Since $n\le\delta N$ when $m\ge1$, a further decrease of $\delta$ gives (1). For $j\ge C(1+K)^4$ choose $n=\lfloor c'j^{1/4}\rfloor$ with $c'$ small and $C$ large enough that the comparison dimension is strictly smaller than $j$. The variational characterization of singular values gives (2).

### Exact massless source coefficient

Take an arbitrary positive Hermitian local source $0\le X=PXP\le1$ compatible with the original charge matrix $C$, namely $X^T C=CX$. Now take $K=0$, so $E_U$ projects onto the exact kernel, and denote its complex dimension by $d$. It is even by Majorana skew symmetry. Write $p_{\rm red}$ for the product of the square roots of all strictly positive singular values of $D(U)$, including their multiplicities (empty product one). In the original Pfaffian polynomial,
$$
 \frac{|[t^{d/2}]\operatorname{Pf}(C(D(U)+tX))|}{p_{\rm red}}
 =\det\!\left(E_U X E_U\big|_{\ker D(U)}\right)^{1/2}
 \le \prod_{\substack{1\le j\le d\\\mathrm{singular\ values}}} s_j(P E_U)
 \le C e^{-c d^{5/4}}.                                                        \tag{5}
$$
Here $[t^{d/2}]$ selects the indicated coefficient and the original charge matrix has determinant of modulus one. In an orthonormal kernel/complement splitting the normal $D(U)$ vanishes on the first summand and is invertible on the second. Factoring $t$ from each of the $d$ kernel rows gives zero coefficients of the determinant below degree $d$, and the coefficient of degree $d$ is the product of the compressed source determinant and the invertible block determinant. The Pfaffian squares to this determinant times $\det C$. This proves the equality also when the coefficient vanishes. The compression lies between zero and $E_U P E_U$; the latter has eigenvalues $s_j(P E_U)^2$ on the kernel, padded by zeros. The eigenvalue order gives the first inequality, and (2) summed in the logarithm gives the last, increasing $C$ for bounded $d$. The estimate concerns the local filling of a kernel relative to its undivided nonzero-mode product. The gauge integral of that product relative to the vacuum still requires control.
