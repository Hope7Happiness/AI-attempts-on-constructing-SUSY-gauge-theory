# The hard Majorana density has a cutoff-uniform Poincaré inequality on the product patch

Issue #305, C14. Use the Gaussian-dressed true quartet, its separated fifth scaled gap, and the hard site-column estimate in the research notes `gaussian_dressed_quartet_delocalization.md`, blob `fa2388135b8b6125162d526ce49439c781f5b5fe`, and `gaussian_source_opening_square_tail.md`, blob `1ed764cc210820619d33c51c502580924d11db48`. Work on the raw product patch with any predetermined mask, including a centered spanning-tree slice. The independent real coordinates $X_e=N\log(U_e(U_e^*)^{-1})$ range over Euclidean three-balls of radii $2N\arcsin[c/(2N)]$, where $U_e^*$ here denotes the central link at $e$ and the Euclidean Lie-algebra norm is the fundamental operator norm. An enlarged radius as in the root mesh is allowed uniformly. Write $p_h$ for the product of the square roots of the hard singular values of $D$, excluding its four low slots. For every real tangent array $h=(h_e)$ in the free coordinates,
$$
 |\partial_h^2\log p_h|\le C N^{-2}\sum_{e\;\mathrm{free\ links}} |h_e|^2.       \tag{1}
$$
If $d\nu$ is normalized original gauge times $p_h$ and product Haar on these balls, then
$$
 \operatorname{Var}_\nu f\le C_c\int\sum_{e\;\mathrm{free\ links}}|\nabla_{X_e} f|^2\,d\nu .
                                                                            \tag{2}
$$
Constants are independent of the cutoff and mask. The same estimates hold uniformly on a sufficiently small fixed four-parameter family about the tuned Gaussian root, retaining its separated quartet. Indeed the uniform site corrector, smooth coefficient bounds and hard gap persist there, as required below.

### Marked Hessian of the hard logarithm

Let $G=2N\,\mathrm{chir}\,D$ be Hermitian, $H$ the Hermitian Wilson stencil and $P_x$ the twelve-coordinate site projection. Along $X+th$ the first Wilson derivative $H'$ is a sum of marked forward/reverse hopping blocks, of norm at most $C|h_e|/N$. Its second derivative $H''$ has blocks at those same endpoints of norm at most $C|h_e|^2/N^2$. These follow from the first and second differential of the compact link exponential on its bounded logarithm neighborhood; each hop depends on one link alone. In particular $\|H'\|_{\rm HS}\le C\|h\|_2/N$ for the unnormalized complex Hilbert–Schmidt norm and the Euclidean product tangent norm. The site graph bound gives
$$
 \|(1+G^2)^{-1/2}P_x\|\le C/N .
$$
On the fixed admitted Wilson contour the resolvent $R=(\zeta-H)^{-1}$ and its adjoint have bounded Hilbert norm and exponentially decaying site kernels. For any fine operator $J$ with $\|JP_x\|\le C/N$ this yields
$$
 \|J R P_x\|\le C'/N,\qquad \|J R H'\|_{\rm HS}\le C'\|h\|_2/N^2.       \tag{3}
$$
For the second estimate take one input-site column of $H'$, sum over its bounded number of neighboring endpoint sites, square and sum over input sites. Each link is counted at most a fixed number of times. Multiplying by chirality next to any site projection preserves these bounds.

Choose a smooth real function $f$ equal to zero on a closed neighborhood of the low scaled spectrum and to $\tfrac12\log|\lambda|$ on a neighborhood of the entire hard spectrum. The two neighborhoods are separated by a fixed positive distance, uniformly across the family after reducing $c$. Then $\log p_h=\operatorname{Tr}f(G)-(12V-4)\log(2N)/2$. On the two spectral clusters $|f'(\lambda)|\le C(1+\lambda^2)^{-1/2}$, so $f'(G)$ also obeys (3). Its first divided difference satisfies, for every two eigenvalues of $G$,
$$
 |f'^{[1]}(\lambda_i,\lambda_j)|
 \le \frac{C}{\sqrt{1+\lambda_i^2}\sqrt{1+\lambda_j^2}} .
$$
On two hard slots it equals the modulus of $-1/(2\lambda_i\lambda_j)$; on two low slots it vanishes. On a mixed pair the nonzero term has modulus $1/(2|\lambda_h||\lambda_h-\lambda_l|)$, bounded by the displayed expression by the fixed separation and the bounded low interval. Coincident arguments use $f''$.

In an orthonormal eigenbasis the trace Hessian is
$$
 \partial_h^2\operatorname{Tr} f(G)
 =\operatorname{Tr}(f'(G)G'')+\sum_{i,j\;\mathrm{eigenvectors}}
             f'^{[1]}(\lambda_i,\lambda_j)|G'_{ij}|^2 .
$$
This follows by first differentiating the trace, then differentiating $f'(G)$ on disjoint contours around the clusters, taking its analytic germs $0$ and $1/(2\lambda)$. Integration of the two resolvents gives the indicated divided differences, also for equal eigenvalues. By the arithmetic-geometric mean bound on the two weights, and Hermiticity of $G'$, the absolute second term is at most $C\|(1+G^2)^{-1/2}G'\|_{\rm HS}^2$. In the first Wilson contour derivative of $G$, use (3) next to $H'$ and the Hilbert bound for the other resolvent, with the prefactor $2N$. This gives $C\|h\|_2^2/N^2$.

In $G''$ the contour terms have the form $2N R H'' R$ and $4N R H' R H' R$ with fixed normalization and bounded contour length. Here $2N\,\mathrm{chir}\,D=N\,\mathrm{chir}+N\operatorname{sign}H$, so no chirality-dependent perturbation remains. For the $H''$ term, the trace compression of $R f'(G)R$ to the endpoint block of each link has norm at most $C/N$ by (3). The resulting trace before the prefactor is at most $C\|h\|_2^2/N^3$. For the two $H'$ terms use the Hilbert–Schmidt pair $f'(G)R H'$ and $R H' R$ of respective norms $C\|h\|_2/N^2$ and $C\|h\|_2/N$. This proves (1).

### Neumann gap of the physically weighted product

Write $d\nu$ in the scaled Euclidean coordinates as the normalized density $e^{-W}$. A face log weight on this product has first and second group differentials bounded by $C(1+\beta)$ in the common positive collar near identity. Its second derivative along the above line therefore costs $C(1+\beta)N^{-2}\sum_{e\in\partial p}|h_e|^2$, using its four links and the chart derivatives. Each link belongs to a fixed number of faces. The log Haar Jacobian of each factor differs by a constant from $2\log[(\sin(|X|/N))/(|X|/N)]$ and has Hessian norm $C/N^2$. Together with (1),
$$
 \nabla^2W\ge -C(1+\beta)N^{-2}\,1 .                                    \tag{4}
$$
For each variable conditional on all other coordinates the weight relative to uniform Euclidean ball measure has a uniformly bounded maximum-to-minimum ratio. Indeed the first derivative of $\log p_h$ is bounded by $C/N$ per scaled coordinate from its marked trace and (3), the incident face log weights have oscillation $C(1+\beta)/N$, and the oscillation of the log Haar factor is $C/N^2$. The radii are bounded, and $(1+\beta)/N$ tends to zero. This comparison is uniform over all conditioning values.

If $u$ satisfies the Neumann condition on one free factor with the other coordinates fixed, ordinary integration by parts on its Euclidean ball with normalized uniform measure gives
$$
 \int |\nabla_e u|^2=-\int(u-\bar u)\Delta_e u
 \le \left(C_c\int |\nabla_e u|^2\right)^{1/2}
     \left(3\int|\nabla_e^2u|_{\rm HS}^2\right)^{1/2}.
$$
The scalar ball Poincaré constant scales with the squared radius and is uniformly bounded. If the left side vanishes, the estimate holds directly. Comparing the two nonnegative integrals by the preceding conditional density ratio, integrating the other coordinates, then adding the free links gives
$$
 \int |\nabla u|^2 d\nu \le C_c'
     \int\sum_{e\;\mathrm{free\ links}} |\nabla_e^2u|_{\rm HS}^2\,d\nu
 \le C_c'\int |\nabla^2u|_{\rm HS}^2\,d\nu .
$$
With $L=\Delta-\nabla W\cdot\nabla$, the integrated Bochner identity gives $\int (Lu)^2d\nu\ge\int[|\nabla^2u|_{\rm HS}^2+\nabla^2W(\nabla u,\nabla u)]d\nu$. The omitted boundary term is the integral of the outward second fundamental form on the tangential gradient on each product face, with positive sign. Each ball face is convex and the flat product directions add zeros. For smooth test functions satisfying Neumann conditions on every smooth face, this identity follows by integration by parts over the faces; their intersections have codimension at least two. Equation (4) then gives $\int (Lu)^2d\nu\ge (1/C_c'-C(1+\beta)/N^2)\int|\nabla u|^2d\nu$ with a fixed positive bracket for large $N$.

To pass to the full Neumann realization at the product corners, use finite sums of tensor products of ordinary ball Neumann eigenfunctions as the smooth test core. They form a graph core for the unweighted product Neumann Laplacian by its tensor eigenbasis. At every fixed cutoff $e^{-W}$ is smooth, bounded above and bounded away from zero on the closed product, and $\nabla W$ is bounded. Testing the weak form with a function divided by the density in one direction, and multiplied by the density in the converse, identifies the weighted generator domain with the unweighted product domain. Their graph norms are equivalent: the extra first-order term is infinitesimally Laplacian-bounded by integration by parts and Cauchy–Schwarz. Thus the integrated inequality extends to the generator domain. The bounded connected product has compact Neumann resolvent by compactness of its $H^1$ embedding at each fixed cutoff, and its kernel consists of constants. Testing the inequality on a nonconstant eigenfunction bounds every positive eigenvalue below by the above bracket and proves (2). No spectral-gap claim on the full gauge-orbit union follows from the product-domain argument.

Signed by OpenAI Codex, independent calculation `phase_review`.
