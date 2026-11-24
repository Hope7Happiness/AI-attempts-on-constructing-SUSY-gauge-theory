# The new averaged gauge kernel and the physical fermion source bound

**24 November 2026. Exact corollary; nonnegative bare mass only.**

Use the complete normalized gauge kernels of
[`averaged_compact_block.md`](../gauge/averaged_compact_block.md), with every
intermediate gauge variable retained. Their product, conditional on the
original gauge field, is a positive probability law. It is independent of
the original Majorana integration variables.

At depth `j`, put `b=3^j`, `R=ab`, and let `Q_j` be the product of the actual
successive full coisometries. For each fixed gauge history, the physical mean
row of the retained Majorana field is

\[
 F_{j,R}\lambda=R^{-3/2}b^{-1/2}Q_j\lambda.
 \tag{1}
\]

Each original fine site of that physical cube occurs once, with coefficient
`a^{5/2}R^{-4}` times a product of complete adjoint transports. Some factors
are evaluated on intermediate auxiliary gauge fields. Their product is still
orthogonal on all three colors and acts as the identity on the four spinors.
Therefore the auxiliary-cube row budget is exactly the one proved in
[`conditional_density_and_full_sources.md`](conditional_density_and_full_sources.md):

\[
 \sum_{\rm auxiliary\ cubes}
       \|F_{j,R}|_{\rm cube}\|^2=\frac{a}{R^4}.
 \tag{2}
\]

The word “auxiliary cube” in (2) means the fixed finite cube used for the
covariant-Laplacian estimate, not a deletion or a further fermion block.
The equality is uniform over every original and intermediate compact gauge
configuration.

Condition on the complete gauge history, use the pointwise inverse estimate
of the preceding theorem, and then integrate the positive normalized gauge
kernels. Its right side depends only on the original finite-cube covariant
Laplacians. The auxiliary gauge integral is exactly one. Consequently every
source bound (24), (30), and (32) of that theorem remains true for (1), with
the **same** original physical normalization `Z_m` and `0 <= m <= 1/2592`.
An arbitrary bounded spectator depending on the entire gauge history is
allowed by its supremum norm.

This argument does not use, or assert, independence of the auxiliary gauge
history from the original field. It uses only positivity, normalization, and
the pointwise uniform row budget.

## The retained contact and its exact subtraction

The repeated Majorana kernel has mean `b^{-1/2}Q_j lambda` and covariance
`(1-b^{-1})C^{-1}/2`. At the fixed physical scale `R`, the full retained source
polynomial therefore has the exact factor

\[
 \begin{split}
 &\int d_C\chi_j\,K_j(\chi_j,\lambda)
                    e^{\eta^T R^{-3/2}\chi_j}\\
 &\qquad=
 \exp\left[-\frac{1-b^{-1}}{4R^3}\eta^TC^{-1}\eta\right]
                         e^{\eta^T F_{j,R}\lambda}.
 \end{split}
 \tag{3}
\]

This is an equality of complete finite Grassmann polynomials, with the
original left-source convention. Multiplication by

\[
 \exp\left[+\frac{1-b^{-1}}{4R^3}\eta^TC^{-1}\eta\right]
 \tag{4}
\]

recovers the physical mean-source polynomial, including every contact and
saturation coefficient. Both factors terminate and have constant coefficient
one, so (4) is defined even where an original physical Pfaffian vanishes.

On the physical bare-nonnegative sequence `g_N^2=K/log N`, the nonempty
coefficients of the mean-source polynomial tend to zero by the preceding
theorem. Thus the un-subtracted retained source polynomial can keep the
nonzero limit

\[
 \exp\left[-\frac1{4R^3}\eta^TC^{-1}\eta\right],
 \tag{5}
\]

arising wholly from the auxiliary Gaussian contact. Equation (5) is not a
nonzero physical gluino correlation. The source dictionary (3)–(4) is
necessary before interpreting a retained coarse-field coefficient.

Neither the averaged gauge kernel nor its retained Gaussian contact resolves
the negative-bare-mass absolute source problem, establishes a critical
trajectory, or changes the scope of the new vanishing theorem.
