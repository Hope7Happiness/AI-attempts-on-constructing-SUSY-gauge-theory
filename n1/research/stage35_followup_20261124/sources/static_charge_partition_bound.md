# A normalized static-charge comparison at nonnegative bare mass

**24 November 2026. Auxiliary thermal theorem; no change of physical measure.**

Use the same complete Wilson–Majorana transfer construction as in
`wilson_source_compatibility.md`, with nonnegative bare mass. The physical
Hilbert space consists of invariant states under the spatial local gauge
group. Consider also the invariant states after adjoining any finite
external representation of that group. This auxiliary representation is
used only to state the comparison; it is not added to the physical action.

Let its dimension be `d`. The transfer acts as the original operator on the
original gauge/fermion variables and as the identity on this finite external
space. The resulting static-charge thermal trace satisfies

\[
 \boxed{0\le Z_{\rm static}\le d\,Z_{\rm physical}.}
 \tag{1}
\]

For `q` adjoint charges at specified spatial positions, including coincident
positions, one may take `d=3^q`. The bound is independent of temporal period,
spacing, spatial volume, coupling, and nonnegative bare mass.

## Proof

Keep the one temporal holonomy at every spatial site after temporal gauge
fixing. For a fixed collection of these holonomies, the twisted kinematic
trace is the complete spatial-gauge integral of the hopping-normalized
Wilson–Majorana Pfaffian. The underlying temporal shifts remain unitary.
Nonnegative bare mass therefore gives a nonnegative Pfaffian at every
background by the same accretivity and orientation proof already established
for the original model. Hence this fixed-holonomy twisted trace is a
nonnegative real function.

Its Haar integral is `Z_physical`. The trace on the invariant space after
adjoining the dual external representation is its Haar integral multiplied
by the conjugate external character. This equality follows by decomposing
the finite-dimensional eigenspaces of the positive trace-class transfer into
local gauge representations, precisely as in the pinned physical transfer
proof. The external character has absolute value at most `d`, since its
representation matrices are unitary. Integration against the nonnegative
fixed-holonomy twisted trace proves the upper bound in (1). Positivity of
the transfer on the auxiliary invariant space proves the lower bound.
The hopping-to-canonical prefactor is the same in numerator and denominator
and cancels exactly.

## Mixed thermal words

There is a useful immediate consequence for a fixed sequence of bounded
intertwiners between such auxiliary charge spaces. Suppose the interval
lengths are positive integers whose sum is the physical temporal period,
and let the external representation dimensions on those intervals be `d_j`.
Rectangular Schatten–Holder, or the same inequality after placing the spaces
in a direct sum, bounds the absolute mixed trace divided by the physical
partition by

\[
 \left(\prod_j\|\text{insertion}_j\|\right)
                      \prod_j d_j^{\,n_j/N_t}.
 \tag{2}
\]

If at most `q` adjoint charges occur on any interval, the last product is
at most `3^q`, regardless of the number or lengths of the intervals.
No equality of the charged and physical traces is assumed.

Equation (2) does not by itself give a uniform bound for coherent sums of a
growing number of spatial branches. Their insertion norms must still be
proved; replacing them by an unverified spatial square-sum estimate would
lose the distinction identified in the earlier hierarchical obstruction.
The new local conditional-density theorem controls those full mean-source
coefficients by a different method at nonnegative mass.

At negative bare mass the fixed-holonomy twisted trace is not proved
pointwise nonnegative by this argument. Positivity of its Haar-averaged
physical trace alone cannot replace that hypothesis. This theorem therefore
does not supply the missing critical-mass normalization.
