# The matched gauge force on sampled connections

On the fixed flat periodic four-torus of side $\ell$, take a smooth family of $SU(2)$ connections $A_s=A+s v$ on one bundle, for $s$ in a compact interval. Here $v$ is a smooth adjoint one-form. Sample the backward parallel transports on the oriented edges of spacing $a=\ell/N$, using vertex frames fixed in $s$, and call the resulting links $U(A_s)$. For all sufficiently large $N$ these links are strictly admissible. With the [original based-plaquette action](gauge_block.md) and its Pauli metric,
$$
\left|S_g[U(A_s)]-\tfrac12\|F_{A_s}\|_{L^2}^2\right|
+
\left|\frac{\mathrm d}{\mathrm ds} S_g[U(A_s)]
      -\langle v,\mathrm d_{A_s}^* F_{A_s}\rangle_{L^2}\right|
\le C_{A,v,\ell}\,a^2 .
$$
Here $F_{A_s}$ is curvature, the Euclidean two-form norm sums each coordinate plane once, and $\mathrm d_{A_s}^*$ is the adjoint of the covariant exterior derivative. The subscript $g$ in $S_g$ denotes the unit-coupling gauge action. At $g^2=K/\log N$, $K>0$ fixed, division of this bound by the bare coupling squared costs $\log N/K$.

## 1. Curvature and parameter derivative in one cell

In a fixed-size box of *cell* coordinates $y$ centered at a lattice vertex $x$, take the physical radial frame of $A_s$ from $ax$. Its value at $ax$ is fixed in $s$. For $\mu,\nu=1,\ldots,4$ in the flat orthonormal coordinate frame, the coefficient of the pullback connection in this frame is
$$
a^2\int_0^1 u\, y^\nu(F_{A_s})_{\nu\mu}(ax+au y)\,\mathrm du .
$$
The curvature in the integrand is expressed in that radial frame. It and its $s$ derivative differ from their values at the center by at most $Ca$. Integrating along any unit edge based at $i$ in these centered coordinates shows that its backward link logarithm differs from $a^2 i^\nu(F_{A_s})_{\nu\mu}(ax)/2$ by at most $Ca^3$, also after one $s$ derivative. The integral of the displacement parallel to the edge vanishes against the antisymmetric pair. Products and the logarithm on the fixed edge cost at most $Ca^4$ beyond the linear term, by their convergent series near the identity.

In the adjoint realization use Craig's smooth reconstruction $\nabla^0$. In the flat polar frame its differential on the above affine edge array gives constant curvature in the entire cell and zero first and second covariant curvature derivatives. The reconstruction, the spatial derivatives in question and their first two link derivatives are bounded smooth functions in these fixed local variables. Taylor's formula gives in cell units
$$
\begin{aligned}
\left|F_{\nabla^0}-a^2 F_{A_s}(ax)\right|&\le Ca^3,\\
|\nabla^0 F_{\nabla^0}|+|(\nabla^0)^2 F_{\nabla^0}|&\le Ca^3 .
\end{aligned}
$$
The derivative in $s$ of each difference or tensor on the left satisfies the same bound. Indeed the edge data and their derivatives have size $Ca^2$, and the differentiated quadratic remainder is bounded by their product. The based skew plaquette $P(x)=(U(p)-U(p)^{-1})/2$ has the same leading cell curvature and derivative as $F_{\nabla^0}$. Its linearization is the plaquette curl. [Affine reproduction and projector calculation, §2](plaquette_coercivity.md) · [Craig, Appendix A.2](https://arxiv.org/html/2610.09093v1#A1.SS2)

For comparisons across cells use the isometry from the true adjoint bundle onto Craig's bundle,
$$
\Phi_s=\Pi W(W^\dagger\Pi W)^{-1/2},\qquad
W_i=\phi_i\,\mathcal P^{A_s}_{ai\leftarrow x_{\rm phys}} .
$$
Here $\phi_i$ are the smooth cell weights, $\mathcal P$ is straight parallel transport from the physical point $x_{\rm phys}$ to the vertex, and $\Pi$ is the separated spectral projector of Craig's weighted path matrix. Relative to the zero-link frame with rows $\phi_i\mathbf1$, both $\Phi_s$ and the flat polar comparison of the preceding Taylor expansion differ by at most $Ca^2$ in the physical radial coordinates, also after an $s$ derivative. This follows by the bounded contour resolvent, smooth Gram inverse square root, and the $Ca^2$ edge and short-transport bounds. Thus the change of color frame costs at most $Ca^4$ on the leading curvature. Covariant derivatives of curvature transform tensorially. Replacing the value of $F_{A_s}$ at the center by its value elsewhere in that cell costs at most $Ca^3$ in cell units.

In this isometry the connection itself agrees to one higher order. On the affine array in the radial frame, transport from $y$ to $i$ has linear part $a^2 i^\nu y^\mu(F_{A_s})_{\nu\mu}(ax)/2$. Integrating the affine potential along that straight segment gives this sign for transport from the physical fiber to the vertex. Thus the variation of $W$ has row $\phi_i a^2 i^\nu y^\mu(F_{A_s})_{\nu\mu}(ax)/2$. Its compression to the zero-link frame is zero by the weighted mean $\sum_{\substack{i\\\text{active vertices}}}\phi_i^2 i^\nu=y^\nu$ and antisymmetry. The projector differential on the zero-link frame has exactly this same row, by the coordinate-path average in [the affine calculation, §2](plaquette_coercivity.md). Multiplying $\Pi W$ retains this row once, and its Gram normalization has zero linear term. In $\Phi_s^\dagger\mathrm d_y\Phi_s$ the terms from differentiating $\phi_i$ then cancel because the row perturbation is skew times $\phi_i$. Differentiating $y^\mu$ leaves precisely $a^2 y^\nu(F_{A_s})_{\nu\mu}(ax)/2$ as the connection coefficient. This is the linear term of the true radial potential throughout the cell.

The error in this affine calculation, after any fixed number of cell-coordinate derivatives and zero or one $s$ derivative, is bounded by $C_j a^3$. For $W$ this follows by differentiating its finite straight segment equation and the smooth physical radial formula in §1. For $\Pi$ and the Gram normalization it follows by differentiating the fixed weights and uniformly separated matrix resolvents in the same finite box. Each discarded quadratic term and its parameter derivative costs at most $C_j a^4$. Returning to a physical frame fixed in $s$ differentiates the change of radial frame on a bounded cell box by at most $Ca$ in $s$, with uniformly bounded cell-coordinate derivatives. In physical units this gives
$$
\|\Phi_s^*\nabla^0-\nabla_{A_s}\|_\infty+
\|\partial_s(\Phi_s^*\nabla^0-\nabla_{A_s})\|_\infty\le Ca^2 .
$$
One more physical spatial derivative of either difference costs a factor $1/a$. The absolute variation of the full connection $\Phi_s^*\nabla^0$ is bounded by $Ca$ in cell units since the physical variation of $A_s$ is $v$. These estimates hold on the full torus, including nontrivial bundles. [Global sampling isometry, §3](charge_one_background.md)

## 2. The two covariant convolutions

For one positive or negative unit covariant site shift $T$, the preceding plaquette expansion at adjacent sites and bounded physical covariant derivative of $F_{A_s}$ give
$$
\|(T-\mathbf1)P\|_\infty+
\|\partial_s[(T-\mathbf1)P]\|_\infty\le Ca^3.
$$
Transport between the sites uses the original sampled edge. Its derivative costs at most $a\|v\|_\infty$ by variation of the transport equation. For an ordered shift of $n$ steps, telescope the difference into unitary prefixes times $T-\mathbf1$. Differentiating a prefix costs at most $Can$. Hence its difference applied to $P$ is bounded, with one parameter derivative, by $Ca^3(n+a n^2)$. The scalar convolution $L_s$ of the project has sum of coefficients $L_s(0)=0$ and all absolute polynomial moments finite. Its label $s$ denotes the scalar kernel. Summing the path estimates in its link covariantization gives
$$
\|L_{s,U}P\|_\infty+\|\partial_s(L_{s,U}P)\|_\infty\le Ca^3 .
$$

For the continuum part put $X=\mathrm d_{\nabla^0}^*F_{\nabla^0}$ and use the same pullback isometry. Both $X$ and $\nabla^0 X$, together with their parameter derivatives, are bounded by $Ca^3$ in cell units. The shift of the connection is $Y=K_{\nabla^0}X$, the project convolution with straight transport. A segment of displacement $z$ has parameter derivative of its transport bounded by $Ca|z|$ from the last estimate of §1. Translating both endpoints covariantly in one coordinate inserts $F_{\nabla^0}$ contracted with $z$ along the segment, between unitary transports. Differentiating this insertion in $s$ either differentiates $F_{\nabla^0}$, bounded with its derivative by $Ca^2$, or one of the two subsegment transports. Its derivative norm is at most $C(a^2|z|+a^3|z|^2)$. The derivative acting on the transported source gives $\nabla^0 X$ and its parameter derivative. Consequently
$$
\|Y\|_\infty+\|\partial_sY\|_\infty+
\|\nabla^0Y\|_\infty+\|\partial_s(\nabla^0Y)\|_\infty\le Ca^3 .
$$
These bounds use the finite integral of $(1+|z|^2)|K(z)|$ over the universal cover, so they include winding segments. From the curvature formula for $\nabla'=\nabla^0-Y$, the difference $F_{\nabla'}-F_{\nabla^0}$ and its parameter derivative have norm at most $Ca^3$ in each cell. [Shift and exponential kernel](gauge_block.md) · [Endpoint transport derivative, §6](charge_one_background.md)

## 3. Integration

In physical units write $\alpha=\Phi_s^*\nabla'-\nabla_{A_s}$ for the shifted connection difference. Sections 1 and 2 give $\|\alpha\|_\infty\le Ca^2$ and $\|F_{\Phi_s^*\nabla'}-F_{A_s}\|_\infty\le Ca$, with the same estimates for their parameter derivatives. Using matrix-valued exterior products and integrating by parts on the closed physical torus gives the exact difference
$$
\begin{aligned}
\tfrac12\|F_{\Phi_s^*\nabla'}\|_2^2-\tfrac12\|F_{A_s}\|_2^2
={}&\langle\mathrm d_{A_s}^*F_{A_s},\alpha\rangle
 +\langle F_{A_s},\alpha\wedge\alpha\rangle
 +\tfrac12\|F_{\Phi_s^*\nabla'}-F_{A_s}\|_2^2 .
\end{aligned}
$$
The three terms and their derivatives are bounded by $Ca^2,Ca^4,Ca^2$, respectively. The squared plaquette-convolution term and its derivative are bounded by $Ca^6$ per site, hence by $C\ell^4a^2$ in the sum. Finally $\partial_s F_{A_s}=\mathrm d_{A_s}v$ and $(\mathrm d_{A_s}^*F_{A_s})_\nu=-\nabla_{A_s}^{\mu}(F_{A_s})_{\mu\nu}$. This identifies the classical gauge force entering the [separated supercurrent equation](supercurrent_channels.md) on sampled families. In the massless gauge integral the [probability that every plaquette lies at this curvature scale](plaquette_distribution.md) has logarithm divided by $N^4\log N$ tending to $-18$.
