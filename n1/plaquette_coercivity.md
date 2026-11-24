# Coercivity of the matched gauge action on all admissible links

On any periodic hypercubic lattice in four dimensions use the Pauli color metric and the [matched unit-coupling action](gauge_block.md). Let $U(p)$ be the fundamental holonomy of an elementary plaquette $p$. For some fixed $\varepsilon_0,c,C>0$, independently of the periods, every field with $\|1-U(p)\|<\varepsilon/2$ for $0<\varepsilon\le\varepsilon_0$ satisfies

$$
 c\sum_{\substack{p\\\text{elementary plaquettes}}}\|1-U(p)\|^2
 \ \le\ S_g[U]\ \le\
 C\sum_{\substack{p\\\text{elementary plaquettes}}}\|1-U(p)\|^2 .
$$

Here $\|\cdot\|$ on a fundamental matrix is the operator norm. The upper bound was proved by [local curvature and transport estimates](charge_one_background.md). We prove the lower bound without prescribing coarse links or holonomies.

## 1. The covariant scalar kernel controls first differences

For an adjoint site field $v$, let $T_\mu v(x)=\operatorname{Ad}U_\mu(x)\,v(x+\hat\mu)$ denote unitary forward shift in axis $\mu$. These shifts act separately on the six plaquette orientations. Their commutators have norm at most $\varepsilon$ since $\|1-\operatorname{Ad}U(p)\|\le2\|1-U(p)\|$. Inverse shifts have the same adjacent exchange bound. For a smooth periodic scalar multiplier $h(k)$ apply its Fourier coefficients to paths in the shifts, averaging over the coordinate orders for each displacement as in $L_{s,U}$. Denote the resulting operator by $h_U$. Reversing the path order gives $(\bar h)_U=(h_U)^\dagger$. For two such multipliers $h,j$,

$$
 \|(hj)_U-h_U j_U\|\le C_{h,j}\varepsilon .
$$

In fact, for displacements $v,w\in\mathbb Z^4$, sort the concatenated word into the axes of a chosen coordinate-order path of displacement $v+w$, canceling inverse steps in each run. The number of exchanges is at most $(|v|_1+|w|_1)^2$. The same bound holds for every choice entering either average. Sum it against the absolute Fourier coefficients of $h,j$; their second absolute moments are finite. The proof uses the periodic cover and keeps the constants when a word wraps around the torus.

Let $s(k)$ be the scalar nearest-neighbor Laplacian symbol. Write $k_\mu$ for the four momentum components, $\Pi$ for the unit-cell average and $L_s$ for the scalar inverse covariance with contact $1/6$. On the real Brillouin torus,

$$
s(k)=\sum_{\substack{\mu=1,\ldots,4\\\text{lattice axes}}}4\sin^2(k_\mu/2),
\qquad 0\le s(k)\le \tfrac{11}{3}L_s(k).
$$

Indeed $s(k)\le|k+2\pi l|^2$ for every integer image $l$. Parseval for the Fourier coefficients of $e^{\mathrm ik\cdot y}$ on a unit cube gives $\sum_{\substack{l\in\mathbb Z^4\\\text{reciprocal images}}}\Pi(k+2\pi l)^2=1$. Thus $s(k)/L_s(k)\le s(k)/6+1\le11/3$ off the origin; both symbols vanish at the origin. The quadratic Taylor term of each symbol there is $|k|^2$. [Cell covariance and analyticity](gauge_block.md)

The smooth symbol $4L_s-s$ is a sum of finitely many squares of smooth real periodic functions. Away from zero it has a smooth positive square root. Near zero write it as $k^T M(k)k$ by integrating its Hessian on the radial segment from zero with weight $1-t$. Here $M(0)=3\mathbf1$, so $M(k)$ has a smooth positive square root nearby. The four components of $M(k)^{1/2}k$ give the local squares. Glue them to the exterior square root with smooth cutoffs whose squares sum to one (take cosine and sine of a smooth transition from $0$ to $\pi/2$). Applying the product estimate to each square yields

$$
\sum_{\substack{\mu=1,\ldots,4\\\text{lattice axes}}}
 \|(T_\mu-\mathbf1)v\|_2^2
=\langle v,s_Uv\rangle
\le4\|v\|_2\|L_{s,U}v\|_2+C\varepsilon\|v\|_2^2 .
$$

The inner product uses site counting and the Pauli metric. This estimate holds for arbitrary noncommuting admissible links.

## 2. Craig interpolation reproduces infinitesimal constant curvature

For any antisymmetric array $X_{\mu\nu}$ of Pauli color vectors, take on the covering lattice the infinitesimal link logarithm $u_\mu(i)=i^\nu X_{\nu\mu}/2$. Here $i^\nu$ is the coordinate of vertex $i$ and the repeated coordinate is paired with the two-form slot. The plaquette curl equals $X_{\mu\nu}$. Averaging path sums from $i$ to $j$ over the 24 coordinate orders gives $i^\nu j^\mu X_{\nu\mu}/2$. Indeed each distinct pair of coordinate runs precedes the other in half of the orders. The displacement-displacement contribution is symmetric and drops out against $X$. The polar normalization has identity derivative on skew perturbations of the identity.

In Craig's projector construction take the flat column $W_i=\phi_i\mathbf1$ with weights $\rho_i=\phi_i^2$. Their total weight is one and their weighted mean vertex is $y$, by linear reproduction of the cardinal hat convolved with an even unit-integral weight. In the derivative of the normalized spectral frame $\Pi W(W^\dagger\Pi W)^{-1/2}$, the row at $i$ is therefore $\phi_i i^\nu y^\mu X_{\nu\mu}/2$. In detail, the derivative of the weighted transport matrix has blocks $\phi_i\phi_j i^\nu j^\mu X_{\nu\mu}/2$, whose compression to $W$ vanishes by antisymmetry. The derivative of $\Pi$ on $W$ is the complementary component of that matrix times $W$ by the projector contour formula, and the Gram normalization has zero derivative. Differentiating the frame connection in the link perturbation gives

$$
\delta A_\mu(y)=\tfrac12 y^\nu X_{\nu\mu},\qquad
\delta(F_{\nabla^0})_{\mu\nu}(y)=X_{\mu\nu},\qquad
\delta(\nabla^0 F_{\nabla^0})=\delta((\nabla^0)^2F_{\nabla^0})=0 .
$$

In the real adjoint bundle the color vectors act by their adjoint representation, with the stated Pauli metric on their Lie algebra. The derivative of curvature and of its covariant derivatives at a flat zero field is invariant under an infinitesimal change of local frame. The calculation uses only a fixed box to evaluate one cell. [Craig, Eqs. (137)–(154)](https://arxiv.org/html/2610.09093v1#A1) · [Weight moments and projector derivative](constant_quartic.md)

## 3. From plaquettes to the continuum curvature in each cell

Let $P(x)$ denote the six based components $(U(p)-U(p)^{-1})/2$ at site $x$. Extend $P(x)$ over the unit cell centered at $x$ by constant components in Craig's anchor frame $C_x(y)$, and denote this piecewise two-form by $\widetilde P$. Its $L^2$ norm is exactly $\|P\|_2$ in site counting. Derivatives below act on the smooth reconstructed curvature. For brevity write $F=F_{\nabla^0}$. The local estimate is

$$
\|F-\widetilde P\|_2+\|\nabla^0 F\|_2+\|(\nabla^0)^2F\|_2
\le C\left(\varepsilon\|P\|_2+
 \sum_{\substack{\mu=1,\ldots,4\\\text{lattice axes}}}\|(T_\mu-\mathbf1)P\|_2\right).
$$

To prove it, take a fixed covering box about each root $x$ large enough to contain the short paths and weights involved in that cell. Trivialize its vertex fibers by a coordinate tree based at $x$. A tree-gauge link is the holonomy of the loop from the root to its initial point, across the edge and back along the tree. Sort this closed word by elementary plaquette interchanges. It is a product of a bounded number of plaquettes or their inverses, transported back to $x$ by paths of bounded length. All bounds here depend only on the fixed box. Each tree-gauge link has a principal logarithm of norm at most $C\varepsilon$. Its difference from the signed sum of the transported $P$'s is bounded by $C\varepsilon$ times the sum of their norms. This follows by Taylor's formula for the logarithm of a finite product near the identity; replacing a plaquette log by its skew part has the same bound. Every edge, tree or free, is covered by this argument.

Replace each transported plaquette in the linear sum by the corresponding component of $P(x)$. The resulting sums are precisely the tree-gauge link values of the linear field of §2 with $X=P(x)$, because its curl is constant and its integral around each loop is the signed sum on any of these fillings. For each fixed transport word $T$ the $\ell^2$ error in replacing $TP$ by $P$ is at most the word length times the sum of the four first-difference norms. Expand $T-\mathbf1$ as a telescoping sum of unitary prefixes times $T_\mu^{\pm1}-\mathbf1$. This also applies to words ending at another site, with the site shift included.

In these tree coordinates the cell values of $F,\nabla^0F,(\nabla^0)^2F$ in the anchor frame have bounded first and second link derivatives in the local sup-norm chart, uniformly in the spatial point of the cell. Their values at the identity vanish. These facts follow from the finite paths, fixed smooth weights, and uniformly separated contour in Craig's (144)–(153). The Taylor remainder is bounded by $C\varepsilon$ times the sum of nearby plaquette norms. The first derivatives on the model values are $P(x),0,0$ by §2. Integrating on the cell and summing in $\ell^2$ over roots gives the displayed estimate, since each translated finite neighborhood has bounded overlap even after periodization. Site rotations leave the root fiber identification covariant. [Craig, Appendix A.2](https://arxiv.org/html/2610.09093v1#A1.SS2)

## 4. Absorbing the shift in the matched action

The tensor subtracted from $\nabla^0$ is $K_{\nabla^0}\mathrm d_{\nabla^0}^*F$, with $K$ the integrable straight-transport convolution kernel. Its $L^2$ norm is bounded by $C\|\nabla^0 F\|_2$ and its supremum by $C\varepsilon$. Translating both endpoints of the transport inserts one curvature and one displacement into its covariant derivative. Since $\int (1+|z|)|K(z)|\,\mathrm d^4 z<\infty$, expanding the curvature of the shifted connection gives

$$
\|F_{\nabla'}-F\|_2
\le C\big(\|(\nabla^0)^2 F\|_2+\varepsilon\|\nabla^0 F\|_2\big).
$$

This uses the previously established [derivative bound on the covariant convolution](charge_one_background.md). The quadratic term of the shift is bounded by its supremum times its $L^2$ norm. Combining §§1 and 3 with the triangle inequality gives, for a volume-independent constant $C$,

$$
(1-C\varepsilon-C\sqrt{\varepsilon})\|P\|_2
\le\|F_{\nabla'}\|_2+C\sqrt{\|P\|_2\|L_{s,U}P\|_2}.
$$

Choose $\varepsilon_0$ so the prefactor is at least $3/4$, then bound the last term by $\|P\|_2/4+C^2\|L_{s,U}P\|_2$. This controls $\|P\|_2^2$ by $C S_g$. Finally the Pauli norm on colors and the fundamental operator norm give the exact relation
$|P(p)|^2=(4-\|1-U(p)\|^2)\|1-U(p)\|^2$, by the eigenangles $\pm\theta$ of $U(p)$. This proves the lower bound on the entire fundamental-admissible set. [Massless partition and plaquette consequences](sector_normalization.md)
