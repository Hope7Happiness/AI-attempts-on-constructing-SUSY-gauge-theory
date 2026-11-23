# Fundamental plaquettes in the untwisted compact-link theory

Take the massless adjoint regulator with the [matched gauge action](gauge_block.md), the common Majorana phase and zero topological angle. Choose $\varepsilon>0$ within the [reconstruction and curvature bounds](blocked_gluino.md) and below $1/30$. Let $U(p)$ be the ordered fundamental holonomy around a plaquette $p$. On the domain $\|1-\operatorname{Ad}U(p)\|<\varepsilon$ the sign $\sigma_p=\operatorname{sign}\operatorname{Tr}U(p)$ is defined on every configuration. If the eigenvalues of $U(p)$ are $e^{\pm\mathrm i\theta}$, the adjoint norm is $2|\sin\theta|$. Therefore

$$
\|1-\sigma_p U(p)\|
<\sqrt{2-2\sqrt{1-\varepsilon^2/4}} .
$$

The six face holonomies of a cube, transported to a common corner and multiplied in boundary order, give the identity. If the product of their signs were negative, the product of their sign-corrected holonomies would be $-\mathbf1$, at distance two from the identity. The triangle inequality for products of unitaries bounds that distance by six times the displayed bound, which is less than two. Thus the product of the signs on every cube is one.

Suppose the period in the lattice direction $\mu$ is even, and fix a second direction $\nu$. For every site $x$ multiply $U_\nu(x)$ by the central sign $(-1)^{x_\mu}$. All other links retain their values. This is a periodic involution preserving Haar measure. In each $\mu\nu$ plaquette the two signs multiply to $-1$. In each other plaquette they multiply to $+1$. The reconstructed adjoint connection, its shifted curvature, the adjoint parallel transport and the gluino operator are identical on the pair. The plaquette variable $P=(U(p)-U(p)^{-1})/2$ changes by a sign constant over all the sites of each orientation. The scalar convolution $L_{s,U}$ acts separately on the orientations, so its squared norm is equal on the pair. In particular this holds at any positive coefficients of the two gauge-action terms.

Division by the positive finite-volume normalization now gives, for every $\mu\nu$ plaquette and every rectangle in that plane enclosing an odd number of plaquettes,

$$
\mathbb P(\sigma_p=+1)=\mathbb P(\sigma_p=-1)=\tfrac12,\qquad
\langle\operatorname{Tr} U(p)\rangle
=\langle\operatorname{Tr} U(\text{rectangle})\rangle=0 .
$$

The signs on the rectangle boundary multiply to the product of its enclosed plaquette signs from the involution. At every lattice spacing in an even-period sequence the fundamental elementary holonomy therefore fails to concentrate at the identity on this domain. This statement concerns the compact action and its specified global measure. [Finite-volume normalization](constant_quartic.md) · [Adjoint admissibility](gauge_measure.md)

For the fundamental $SU(2)$ continuum target use the previously specified domain $\|1-U(p)\|<\varepsilon/2$. It is invariant under every site gauge transformation, implies the adjoint bound and excludes the negative-sign plaquettes. The constant noncommuting backgrounds with invertible massless gluino lie in it for sufficiently small link logarithms. Its normalized finite-volume measure consequently exists, and its vacuum Taylor coefficients are those of the earlier calculations. Global flat center holonomies with positive plaquettes are included. [Exact center calculation](center_plaquettes.py)

## A flat adjoint sector of positive weight

On a periodic lattice of periods $L_\mu$ in unit cells, place the unit quaternions $\mathrm i$ and $\mathrm j$ on the closing links of the first and second circles respectively. Set every other link to $1$. In the fundamental representation,

$$
U_{12}(x)=
\begin{cases}
\mathrm i\,\mathrm j\,\mathrm i^{-1}\mathrm j^{-1}=-1,
   &x_1=L_1-1,\ x_2=L_2-1,\\
1,&\text{elsewhere}.
\end{cases}
$$

All other fundamental plaquettes are $1$. The product of the signs over each complete $12$-torus is $-1$. Multiplying arbitrary links by central signs changes this product by one since each link on that torus occurs twice. Thus no choice of lift of these adjoint links has all fundamental plaquettes positive. All adjoint plaquettes are the identity. The reconstructed connection is flat, the fundamental plaquette variable $P$ vanishes on every face, and the complete gauge action is zero.

The two adjoint holonomies act diagonally on the color basis $(\mathrm i,\mathrm j,\mathrm k)$, with respective pairs of eigenvalues $(+1,-1),(-1,+1),(-1,-1)$. In a parallel frame on the cover a negative eigenvalue shifts momenta in that direction by $\pi/L_\mu$. For periodic gluinos the smallest eigenvalue of the squared massless continuum Dirac operator $\not D^\dagger\not D$ is exactly

$$
\min\bigl\{\pi^2/L_1^2,\ \pi^2/L_2^2\bigr\}>0.
$$

The cell-block zero-mode isomorphism makes the lattice gluino invertible here. The positive Pfaffian orientation, continuity and positive Haar volume of an open neighborhood then give strictly positive probability to this flux sector at every finite positive gauge coupling on the adjoint domain. The fundamental plaquette restriction excludes it. [Zero-mode isomorphism](blocked_gluino.md) · [Pfaffian orientation](constant_quartic.md) · [Quaternion replay](center_plaquettes.py)
