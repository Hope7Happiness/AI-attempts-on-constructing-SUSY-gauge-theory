# The gluino spectral density in the fluctuating massless measure

Let $n_+(b)$ count the positive-chirality singular values of the reconstructed massless adjoint Dirac operator through $b$, including zeros and complex multiplicities, in lattice units. On the original periodic $N^4$ regulator, through the project periods $N\in3\mathbb N$, put $V=N^4$ and $g^2=K/\log N$ with fixed $K>0$. For any bounded sequence $b>0$ such that $g^2/b^4\to0$,
$$
\left\langle\left|\frac{n_+(b)}{V b^4}-\frac{3}{16\pi^2}\right|\right\rangle_{g,0}
\le C_K\left(\frac{g^2}{b^4}\right)^{1/7}
$$
for sufficiently large $N$. For every $D>0$ the same pointwise bound with constant $C_{K,D}$ holds outside a set of probability at most $e^{-DV}$. The conclusions also hold for the normalized scalar-mass-saturated charge-one measure and for both sector measures of any lattice gluino mass between zero and one. The operator counted always has zero mass. The input from dynamics is the [matched-action exponential moment](sector_mass_matching.md).

## 1. Comparison on cubes of small curvature

Let $F$ be the curvature of Craig's unshifted reconstruction, with coordinates in lattice cells. Partition the torus into cubes of side $L=N/M$, with $M$ a positive integer such that $M\ge8$. Use a concentric ball of radius $2L$ about each cube. These balls embed and have bounded overlap. Call a cube good when $\|F\|_{L^2(\mathrm{ball})}\le\eta$ for a sufficiently small positive number $\eta$. The total fraction of bad cube volume is bounded by
$$
C L^4\|F\|_2^2/(\eta^2 V)\le C L^4 S_g/(\eta^2 V).
$$
The last bound uses local curvature control and plaquette coercivity on the full admissible domain. Uhlenbeck's small-curvature gauge theorem on a four-ball supplies a frame on each good cube with connection one-form of $L^4$ norm at most $C\eta$. Indeed its unit-ball estimate controls the $W^{1,2}$ norm by the $L^2$ curvature norm; the Sobolev embedding into $L^4$ and dilation give the stated scale-independent bound. Local gauges may be chosen separately. [Uhlenbeck, *Connections with $L^p$ bounds on curvature*](https://doi.org/10.1007/BF01947069) · [Reconstruction curvature bound](chiral_spectral_count.md)

Write $u$ for a positive-chirality adjoint spinor on a cube $Q$. By the Weitzenböck formula the quadratic form of the Dirac square on the full torus is the integral of $|\nabla^0u|^2+\langle u,E_+u\rangle$, where $|E_+|\le C|F|$. Use this same integrand on each cube. Restriction to functions vanishing on all cube boundaries gives a lower eigenvalue **count** by the variational principle. Allowing independent $H^1(Q)$ functions gives an upper count. These are Dirichlet and Neumann form comparisons for the second-order operator. On a good cube the scalar Sobolev bound is
$$
\|u\|_{L^4(Q)}\le C(\|\mathrm du\|_{L^2(Q)}+L^{-1}\|u\|_{L^2(Q)}).
$$
Hölder's inequality applied to the connection times $u$ and to $\langle u,E_+u\rangle$ now bounds the difference of the quadratic form from $\|\mathrm du\|_2^2$ by $C\eta(\|\mathrm du\|_2^2+L^{-2}\|u\|_2^2)$. This holds on both form domains.

The free cube eigenvalues are $\pi^2 |j|^2/L^2$, with $j$ in the strictly positive integer orthant for Dirichlet and the nonnegative orthant for Neumann. There are $2\cdot3=6$ spin-color components. For $bL\ge2$ the lower free count uses squared threshold $(b^2-C\eta/L^2)/(1+C\eta)$, the upper free count $(b^2+C\eta/L^2)/(1-C\eta)$. Each differs from
$$
6\,\frac{\pi^2/2}{16}\left(\frac{Lb}{\pi}\right)^4
=\frac{3}{16\pi^2}L^4b^4
$$
by at most $C L^4 b^4[\eta+(Lb)^{-1}]$. Indeed the radial cutoff changes by relative size at most $C\eta$. The unit cubes tiling the orthant then sandwich the integer count between the orthant ball volumes with radii displaced by at most two, the diameter of a unit four-cube.

## 2. Bad cubes and the relative counting error

For an arbitrary cube its Neumann comparison count through squared threshold $b^2$ is bounded by
$$
C\left[1+L^4b^4+\int_Q |F|^2\,\mathrm d^4x\right].
$$
To prove it use the covariant Neumann Laplacian plus $L^{-2}$ on its six spin-color components. Its diagonal heat trace is bounded by $C t^{-2}$ for all $t>0$. Unitary Neumann heat transport is dominated by the scalar Neumann heat kernel, by the form inequality $|\mathrm d|u||\le|\nabla^0u|$ with full $H^1$ domain (equivalently apply scalar Neumann comparison to the regularized norm of a covariant heat solution). The scalar reflected Gaussian on the cube has diagonal at most $C(t^{-1/2}+L^{-1})^4$. Multiplication by $e^{-t/L^2}$ proves the claim. Apply the [heat proof of the eigenvalue counting inequality, §2](chiral_spectral_count.md) with $W=|E_+|+b^2+2L^{-2}$. On the spectral subspace being counted the covariant Neumann Laplacian plus $L^{-2}-W$ has form bounded above by $-L^{-2}\|u\|^2$. The input split at $tW=1/4$ then bounds its dimension by $C\int_Q W^2$. This proves the cube estimate with no restriction on its curvature.

Drop bad cubes from the lower count and include the last bound on each in the upper count. After division by $Vb^4$, both comparisons give on every admissible field
$$
\left|\frac{n_+(b)}{V b^4}-\frac{3}{16\pi^2}\right|
\le C\left[\eta+\frac1{bL}
+\frac{L^4 S_g}{\eta^2 V}\left(1+\frac1{(bL)^4}\right)
+\frac{S_g}{V b^4}\right].
$$
Taking the expectation uses $\langle S_g\rangle\le C_K Vg^2$ in all the stated measures. Choose $\eta=(g^2/b^4)^{1/7}$ and choose $M$ so that $bL$ lies between $(g^2/b^4)^{-1/7}$ and twice that quantity. This is possible for large $N$: the desired cube side grows at most as a constant times $(\log N)^{1/4}$ and $N$ is the period in cells. The bad-volume term in expectation is bounded by $C_K(g^2/b^4)^{1/7}$. The other three terms obey that bound as well. For the probability assertion use
$$
\mathbb P\{S_g>2(C_K+D)Vg^2\}\le e^{-DV}
$$
from $\langle e^{S_g/(2g^2)}\rangle\le e^{C_KV}$. The deterministic comparison applies to every $b$ on this same event of large probability.

## 3. Heat trace in the same measure

For lattice heat times $t\ge1$ with $t^2 g^2\to0$ let $H_+(t)$ be the trace of the heat semigroup of the massless square restricted to positive chirality. Then
$$
\left\langle\left|\frac{t^2}{V}H_+(t)-\frac{6}{(4\pi)^2}\right|\right\rangle
\longrightarrow0.
$$
Indeed set $b=1/\sqrt t$. Integration of the counting function gives
$$
\frac{t^2}{V} H_+(t)
=\int_0^\infty 2r e^{-r^2}\frac{n_+(rb)}{Vb^4}\,\mathrm dr .
$$
At each fixed $r>0$ the integrand count divided by $Vb^4$ converges in mean absolute difference to $3r^4/(16\pi^2)$. Its expectation is bounded by $C[r^4+(Vb^4)^{-1}+g^2/b^4]$ using the full-torus counting bound. Dominated convergence and $\int_0^\infty 2r^5e^{-r^2}\,\mathrm dr=2$ give the coefficient. In physical units the singular-value threshold is $b/a$. Thresholds bounded in physical units have $b$ of order $1/N$ or smaller; the error term $g^2/b^4$ then grows. The shrinking physical window in [massless sector matching](sector_mass_matching.md) still requires information on the lowest modes.
