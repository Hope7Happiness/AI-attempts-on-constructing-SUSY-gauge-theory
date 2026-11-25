# Independent review of the thin-path scale obstruction

**24 November 2026. Reviewed against the actual edge-product block.**

I checked [`thin_path_scale_obstruction.md`](../thin_path_scale_obstruction.md)
independently of its author. The arbitrary-depth calculation is sound.
Its conclusion prevents a uniform-step C11 inference from the first-step
product-ball theorem in this packet.

The normalization is the actual Wilson quadratic
`S_W^(2)=sum_p |curl A|^2/2`. Its full Fourier Hessian has nonzero
eigenvalue `4 sum_mu sin^2(p_mu/2)`, bounded by 16. Adding
`epsilon` to the **complete** finite Hessian gives the positive
operator inequality `(H+epsilon)^(-1)>=(16+epsilon)^(-1)` before
taking any limit. The numerator and denominator of the regulated
Gaussian still contain every field variable.

The derivative of the composed gauge map sums the original fine
links along each length-`b` coarse edge. Its transpose repeats the
coarse current on that entire path. Distinct coarse edges have
disjoint fine edge interiors; meeting at a vertex does not change
the edge counting norm. Hence the norm squared of the lifted
current is exactly `b` times the coarse one. Interior path
divergences cancel. Coarse divergence and the four current periods
vanish precisely as required for a nonsingular gauge-invariant
source coefficient after the regulator is removed.

These facts imply the covariance lower bound `g^2 b ||J||^2/16`.
The oriented boundary of one nondegenerate coarse plaquette has
four unit edge coefficients and zero periods, so its variance is
at least `g^2 b/4`. Inversion on gauge-field classes yields the
kinetic upper bound `16/b`. It is therefore impossible for this
unchanged counting-norm family to retain a positive lower kinetic
constant independent of `b=3^j`.

The scope distinction in the note is essential and correct. This is
an exact free-reference obstruction to a proposed uniform inference.
It is not a claim about the variance of the full compact interacting
SU(2) model after exchanging weak-coupling and refinement limits.
It does not invalidate the first constrained Hessian, the exact
blocking identity, the positive conditional Majorana fine gap, or
the separately established free-fermion all-depth locality.

A different gauge average, a proved running normalization, or another
critical joint domain may handle the loss. None follows from the
present first-step cluster proof, and no completion credit is
justified by assuming one of them.
