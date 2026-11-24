# Dirac spectral weight of a gluino averaged at fixed physical spacing

On the periodic $N^4$ torus with $N\in3\mathbb N$, let $\mu_N$ be the original exactly massless $SU(2)$ gauge probability at $g^2=K/\log N$, with $K>0$ fixed. Use the fine cell Dirac operator $\not D_f$, its radial site average $B$ and its site Schur complement $D_{\rm in}$. Compose the rooted three-to-one spinor averages to obtain $Q$ at scale ratio $b=3^j$ dividing $N$. The final spinor space has dimension $12V_b$, where $V_b=(N/b)^4$ counts the final sites. All norms below use the original positive spin-color metrics. The Hilbert–Schmidt norm obeys $\|M\|_{\rm HS}^2=\operatorname{Tr}(M^\dagger M)$. [Original averaging maps](physical_gluino_block.md#5-iterating-the-sector-ward-identity-at-arbitrary-physical-resolutions)

**Theorem.** Uniformly in $b$ and all sufficiently large $N$,

$$
\frac{1}{12V_b}\mathbb E_{\mu_N}\!\left[
 \operatorname{Tr}(\mathbf1-QBB^\dagger Q^\dagger)
 +\|\not D_f B^\dagger Q^\dagger\|_{\rm HS}^2
 +\|D_{\rm in}Q^\dagger\|_{\rm HS}^2\right]
\le C_K\big[b^{-1}+(g^2)^{1/4}\big].
$$

Each term inside the expectation is nonnegative. In particular fix the final physical lattice and let $t=(\log N)^{-1/16}$ be a fine site singular-value threshold. The fraction of the full fine spinor space spanned by the singular values $0<s<t$ has mean at most $C_K(\log N)^{-1/4}$. The fraction of the squared norm of the final test rows omitted by the same projection, averaged over an orthonormal final basis, has mean at most $C_K(\log N)^{-1/8}$. The massless fine operator is invertible $\mu_N$-almost surely.

## 1. Transport along the common part of two rooted paths

For a final spinor $w$, $v=Q^\dagger w$ has at fine site $i$ the value $b^{-2}$ times the adjoint transport of $w$ from its final root to $i$. At scale $L=3^k$ a coordinate-order path takes at most two steps of length $L/3$ per axis from the parent to the child root. Each such step is the straight ordered product of the underlying fine links. Thus the suffix from an $L$-root down to any of its fine sites is a monotone fine path of length at most $4(L-1)$. Two sites in the same $L$-cube share the entire route to that root.

Let $\rho_i(y)$ be the nonnegative smooth weight supported on $i+[-13/8,13/8]^4$, of integral one, with the fine translates summing to one. In the covering coordinates write $\mathcal P_{y\leftarrow i}$ for the smooth radial transport into the adjoint fiber of the reconstructed connection. The adjoint average is

$$
(B^\dagger v)(y)=
\sum_{\substack{i\\\mathrm{fine\ sites}}}\rho_i(y)\mathcal P_{y\leftarrow i}v_i .
$$

All sums use periodic lifts of the weights and segments. Two active centers $i,k$ have coordinate displacement at most three per axis. For each such pair choose a coordinate path of bounded length from $i$ to $k$. The difference between its original adjoint link transport and $\mathcal P_{k\leftarrow y}\mathcal P_{y\leftarrow i}$ has norm at most a constant times the sum of $\|1-U(p)\|$ over a fixed box of fine fundamental plaquettes $p$. Indeed, put a tree gauge on a contractible box containing the short path, both segments and their reconstruction neighborhoods. Each remaining box link differs from identity by at most a finite sum of plaquette deviations, using a filling of its tree loop. For small deviations the two transports agree at identity and have bounded local first derivatives in the links, by Craig's contour, vertex frame and transport formulas. For a deviation above a fixed chart threshold the norm difference is at most two. The same argument bounds the local supremum of the reconstructed curvature by a constant times the indicated sum. The number of plaquettes in this short-path comparison is independent of $N,b,y$. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Local transport comparison](projected_gluino_fluctuations.md#2-comparing-two-fine-connections-without-identifying-their-bundles) · [Original radial weights](flat_background_block.md#2-a-covariant-background-family)

When both sites descend from the same $L$-root, the remaining lattice comparison is a closed loop of length at most $8(L-1)+12$. The two long paths above that root cancel. The lifted loop has zero displacement and can be filled by at most $CL^2$ plaquettes, counted with multiplicity. To see this, interchange adjacent steps in different axes until the word is ordered by axis. Each interchange contributes a conjugated oriented plaquette. The resulting four one-axis words cancel by backtracking. Unitarity bounds the loop deviation by the sum of the elementary deviations. The adjoint image has norm deviation at most a fixed multiple of the fundamental one.

Every specified fine plaquette has $\mathbb E_{\mu_N}\|1-U(p)\|^2\le C_K g^2$ by the matched-action bound and translation invariance. The triangle inequality in $L^2(\mu_N)$ therefore bounds the mean squared difference of the two transports from the common root to $y$ by $C_K\min(1,L^4g^2)$. Correlations between plaquettes are allowed in this argument. [Plaquette bound in the exactly massless law](sector_normalization.md#5-the-remaining-relative-normalization)

For a fixed fine displacement of at most three per axis, the fraction of fine centers for which the two sites lie in different $L$-cubes is at most $12/L$ by counting the sites within the displacement of each grid face. One can count in the covering grid, treating a crossed periodic seam as a face. It follows that the fraction whose *first* common cube has side $L\ge3$ is at most $36/L$, since they were in different cubes at side $L/3$. The fraction without a common cube through side $b$ is at most $12/b$. For these last pairs use only unitarity. The cases with identical centers have zero transport difference. Summing over the finitely many allowed displacements gives a normalized squared error bounded by a constant times

$$
b^{-1}+
\sum_{\substack{1\le k\le j\\\mathrm{rooted\ scales}}}
 3^{-k}\min(1,3^{4k}g^2)
\le C\big[b^{-1}+(g^2)^{1/4}\big].
$$

For $3^k\le(g^2)^{-1/4}$ sum $g^2\,3^{3k}$. Above this scale sum $3^{-k}$. Both are geometric sums with the displayed bound.

## 2. The norm and first derivative of the physical tests

At a fixed $y$ let $z_i=\mathcal P_{y\leftarrow i}v_i$. The partition of unity, the unit integrals and $QQ^\dagger=\mathbf1$ give the exact loss of squared norm

$$
\|w\|^2-\|B^\dagger Q^\dagger w\|^2
=\tfrac12\int
\sum_{\substack{i,k\\\mathrm{overlapping\ fine\ sites}}}
\rho_i(y)\rho_k(y)\|z_i-z_k\|^2\,\mathrm d^4y .
$$

Take the trace by inserting each unit vector of an orthonormal final spinor basis. For sites descending from the same $L$-root, the common upper transport is unitary on the root fiber and drops out of this trace. The two lower transports have the squared error just estimated, multiplied by at most $12 b^{-4}$. For sites from different final cells the trace of the squared difference is bounded by $48 b^{-4}$, also if a common physical root appears in two covering copies. Each overlap has bounded integration volume, and $N^4 b^{-4}=V_b$. The sum of §1 thus gives the first term of the theorem.

For the derivative use the connection on the reconstructed fiber. The terms in which the derivative hits a weight can be written

$$
\sum_{\substack{i\\\mathrm{fine\ sites}}}(\mathrm d\rho_i)z_i
=\sum_{\substack{i,k\\\mathrm{overlapping\ fine\ sites}}}
       (\mathrm d\rho_i)\rho_k(z_i-z_k),
$$

since the sum of the weight derivatives is zero. Bounded overlaps and bounded derivatives control the squared norm by a constant times the unweighted sum of $\|z_i-z_k\|^2$ over these pairs. The same counting argument applies after integrating $y$. For the terms where the derivative hits $\mathcal P_{y\leftarrow i}$, the endpoint covariant derivative of radial transport is bounded by a constant times the supremum of the curvature along the fixed-length segment. This follows by differentiating parallel transport on the family of segments with common initial point, or from the radial-gauge curvature formula. The local comparison of §1 gives expected squared norm at most $C_Kg^2$ for each transport derivative. Taking the trace and integrating the finite overlaps costs at most $C_K(12V_b)g^2$. Clifford contraction bounds the squared Dirac norm by four times the squared covariant gradient norm. This proves the bound for the second term.

Finally $D_{\rm in}B=2BL^{-1}\not D_f$ on the domain of $\not D_f$, by the Schur formula. Split $Q^\dagger=BB^\dagger Q^\dagger+(\mathbf1-BB^\dagger)Q^\dagger$. In the first term use the Dirac bound, $\|B\|\le1$ and the volume-uniform gap of $L$. In the second use $\|D_{\rm in}\|\le2$ and $0\le(\mathbf1-BB^\dagger)^2\le\mathbf1-BB^\dagger$. Taking squared Hilbert–Schmidt norms proves the last term of the theorem. [Gap and site Schur complement](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino)

## 3. Spectral fraction and error in the massless two-point function

For $0<t\le1$ let $P$ select the fine site singular values $0<s<t$. On the invertible fields the spectral theorem gives

$$
\frac{\mathbb E_{\mu_N}\operatorname{Tr}[Q(\mathbf1-P)Q^\dagger]}{12V_b}
\le C_K\,\frac{b^{-1}+(g^2)^{1/4}}{t^2}.
$$

The analogous inequality for continuum energies in **fine units** uses $\not D_f B^\dagger Q^\dagger$ from §2. The occupation in the site formula can be large on a subspace of small dimension relative to the input. Indeed $D_{\rm in}^{-1}-\tfrac12=B\not D_f^{-1}B^\dagger$, a contraction on both sides of the compact continuum inverse. The min–max bound therefore places the $k$th decreasing singular value of the left side below the $k$th of $\not D_f^{-1}$ for each $k$. Every $s<t$ gives a singular value of the left side above $\sqrt{t^{-2}-1/4}$. The full continuum count below $t/\sqrt{1-t^2/4}$ equals twice its positive-chirality count on invertible fields. The covariant counting bound and $\mathbb E_{\mu_N} S_g\le C_KN^4g^2$ give

$$
\frac{\mathbb E_{\mu_N}\operatorname{rank}_{\mathbb C}P}{12N^4}
\le C_K\big[N^{-4}+t^4+g^2\big].
$$

This proves both fractions stated in the theorem. At fixed $V_b$ the mean operator-norm loss for the tested subspace is also bounded by its mean trace. [Covariant counting bound](chiral_spectral_count.md)

The omitted part of the **original massless two-point matrix** at final links is the conditional mean of $b^{-1}Q(D_{\rm in}^{-1}-\tfrac12)(\mathbf1-P)Q^\dagger$. Multiplying the contact-subtracted inverse by $\mathrm i$ makes it Hermitian. Its high-band absolute value is bounded by $t^{-1}(\mathbf1-P)$, so the norm after compression is bounded by $t^{-1}\operatorname{Tr}[Q(\mathbf1-P)Q^\dagger]$ before the factor $1/b$. The preceding bound yields, also for any gauge insertion $|O|\le1$,

$$
\left\|\mathbb E_{\mu_N}
  \big[O\,b^{-1}Q(D_{\rm in}^{-1}-\tfrac12)(\mathbf1-P)Q^\dagger\big]\right\|
\le \frac{C_K(12V_b)}{b\,t^3}\big[b^{-1}+(g^2)^{1/4}\big].
$$

The same bound holds for the mean norm after conditioning on the final links. For $t=(\log N)^{-1/16}$ and fixed final lattice this is at most $C_{K,V_b}/[b(\log N)^{1/16}]$. The quartet suppression estimate also allows the lower end of the window to be cut. In particular, restricting to

$$
N^{-N^4}/b\le s<(\log N)^{-1/16}
$$

in the exact massless two-point formula gives total absolute error at most

$$
\frac{C_{K,V_b}}{b(\log N)^{1/16}}
+\frac{N^{-N^4}e^{C_KN^4}}{4b^2}.
$$

The window still approaches physical energy zero. Convergence of the integral inside it requires further control of the inverse moment. [Quartet suppression and physical-mass criterion](infrared_gluino_sources.md)
