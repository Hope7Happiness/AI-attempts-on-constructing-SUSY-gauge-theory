# Independent review of the compact reconstruction and loop reference

**Reviewer task:** `stage35_hierarchical_sources`, 24 November 2026.
**Reviewed proofs:** `compact/staircase_reconstruction.md` and
`compact/loop_reference_realization.md`, with their stated free-family input
`gauge/averaged_free_locality.md`.

## Verdict

**Pass at the stated reference and coordinate scope.** The first note gives
an exact compact refinement and full relative coordinates. The second gives
a concrete gauge-invariant reference with the actual repeated free Hessian
and exact initial Wilson action. Neither note claims the stationary mean,
the curved conditional Hessian gap, or the complete C11 integration theorem.
Those remain separate proofs. No score change follows from this review.

## 1. Reconstruction, seams and complete variables

The refinement has identity internal edges and the original coarse link on
each of the 27 corresponding boundary crossings. A length-three translated
line crosses exactly one such boundary for every longitudinal offset. Both
root connectors use internal edges. Therefore each of the 81 complete paths
is its original coarse link as a noncommuting word. This argument also covers
a coarse period of one: the boundary edge is then its actual holonomy.

A fine plaquette with no crossing has four identity factors. With exactly
one crossing, the two boundary factors are the same coarse link and its
inverse in their original order. With two crossings, its four factors are
exactly the coarse plaquette word. There are nine choices of the other two
offset coordinates. Hence both identities are exact:

\[
 P(X,\mu,r;E(\bar U))=\bar U(X,\mu),\qquad
 S_W(E(\bar U))=9S_W(\bar U).
\]

In particular, the supremum plaquette distance is unchanged, and ordered
coarse winding loops have their complete fine lifts. This says nothing
about assigning new integer topological labels to arbitrary rough fields.

The link count is

\[
 4\cdot81=324,
 \qquad 4\cdot27=108\text{ boundary links},
 \qquad 324-108=216\text{ internal links},
\]

with 80 forest links, leaving all 244 independent nonforest links. The
recursive forest Haar change has unit Jacobian; those forest variables
remain compact orbit variables. The full adjoint color rotation has
determinant one, giving unit oriented Majorana Berezin Jacobian. At fixed
retained field, left multiplication by its compact refinement preserves
each nonforest Haar measure. Integrating the retained field afterward by
Fubini introduces no additional determinant.

The principal relative-coordinate ball represents the entire compact group
up to its identified zero-measure boundary. A specified smaller product
ball is consequently an actual partial integral, with a specified compact
complement. This does not rely on equating different cutoffs from different
flat-center charts.

## 2. Exact normalized kernel at the reconstructed background

All 81 zero-field path values coincide. Haar invariance therefore makes
the normalized kernel value exactly the identity-background value. In a
relative-link expansion the fixed compact factors conjugate the fluctuation
generators. Each of the three Pauli generators retains operator norm one
half, so the absolute matrix coefficient majorant remains unchanged. This
argument concerns the matrix coefficient norm; it does not assume an
unproved invariance of a scalar canonical exterior coefficient norm.

The path length remains at most nineteen, or twenty with the output link.
The exact denominator and all Taylor coefficients are therefore covered by
the existing normalization proof, with the same bound

\[
 324000\,s^3/g^2+5400s^2.
\]

The derivative entering the extracted quadratic term is the actual
transported path derivative at this background. Replacing it by its flat
value would need a new estimate and is not done here. The nonzero linear
force from the curved gauge action is also explicitly left for the
stationary-mean construction.

## 3. Exact two-form factorization and complex locality

Writing the displayed free kinetic denominator as in the proof, substitution
of its proposed two-form multiplier gives the diagonal entry

\[
 \frac{F_\mu^{-1}
       \sum_{\nu\ne\mu}F_\nu^{-1}d_{-,\nu}d_{+,\nu}}
      {\sum_\rho d_{-,\rho}F_\rho^{-1}d_{+,\rho}},
\]

and off-diagonal entry

\[
 -\frac{F_\mu^{-1}F_\nu^{-1}d_{+,\mu}d_{-,\nu}}
       {\sum_\rho d_{-,\rho}F_\rho^{-1}d_{+,\rho}}.
\]

These are precisely the complete free kinetic entries. All aliases occur
inside the original multipliers. The real bounds give the stated interval
`alpha/361 <= K <= 19/alpha^2` by bounding the two numerator factors and
the denominator separately.

Near zero, both numerator factors contain one factor `A_b`; these cancel
the denominator's exact `A_b^2`, leaving `r_mu r_nu/T`. Its modulus is at
most eight. The away-from-zero estimate is
`(32/alpha)^2 (38/delta_0^2) = 38912/(alpha^2 delta_0^2)`.
The existing analytic expressions agree on overlaps, so the claimed common
strip and exponentially summable coefficients follow. Evenness and reality
of the full free multipliers give real symmetric displacement coefficients.

## 4. Full compact action and exact initial membership

Each plaquette difference transforms at its own basepoint, and the complete
connecting path transports between those basepoints. Every trace is gauge
invariant and real. Reverse paths and the symmetric displacement kernel
give a selfadjoint coupling. Every integer displacement remains in the
finite-volume action; retaining its path before reducing endpoints modulo
the torus preserves all holonomy factors.

At a flat field, both plaquette differences vanish. The quadratic term
therefore receives only their two linear variations; transport derivatives
cannot contribute at that degree. The Pauli trace gives exactly
one half of the full free kinetic quadratic form. The added plaquette
correction begins in degree four.

For a compact SU(2) plaquette with normalized trace `w`, the exact quaternion
identity gives

\[
 \frac14\operatorname{Tr}[-i(W-W^\dagger)]^2=2(1-w^2),
\]

and hence

\[
 2(1-w^2)+2(1-w)^2=4(1-w).
\]

Since `K_0` is identically one in momentum space, only its zero-displacement
coefficient remains. Thus the reference at depth zero is the complete
original Wilson action, not only an action with the same Hessian.
In complex relative-link coordinates, the real daggers must be understood
as their holomorphic inverse-word continuations. This is also the convention
used by the explicit Wilson-word coefficient estimate.

## 5. Rooted sums and analytic bounds

Expanding the two plaquette differences gives four complete closed words.
Each normalized-trace coefficient has magnitude `|K(z)|/2`, length at most
`2|z|_1+8`, and connected support. A fixed site lies in at most that many
translations of one such support, including on a small periodic lattice.
The orientation and signed-word factor is `6*4/2=12`, as stated.

Applying `q d/dq` to the exact four-dimensional geometric sum gives

\[
 \sum_z(2|z|_1+8)q^{|z|_1}
 =\frac{16q(1+q)^3}{(1-q)^5}
       +8\left(\frac{1+q}{1-q}\right)^4.
\]

The correction is exactly `3-4w(W)+w(W^2)`. Its coefficient magnitudes
sum to eight; its support has at most four sites even though `W^2` is an
eight-edge word. This verifies the distinct support and analytic-length
counts in the two displayed correction bounds. The exponential-series
inequality for every length moment and the coefficient majorant for each
word prove the stated common analytic domain. No volume factor is hidden
in these rooted estimates.

## 6. Finite verification and remaining scope

I read the complete free-word checker and executed its `check_period`
function without rewriting its certificate. All paths and plaquettes
passed for coarse periods one, two and three: respectively 324, 5184 and
26244 path checks, and 486, 7776 and 39366 plaquette checks. This checks those
finite word identities only. The general-period, analytic and measure
claims are justified by the proofs reviewed above.

At positive depth the compact loop action is a specified reference; the
entire actual blocked residual remains in the interaction. Positivity of
its Hessian on curved backgrounds does not follow from its positive flat
Fourier multiplier. Neither a stationary mean nor a complete source
integration theorem is inferred. Those distinctions preserve the unchanged
C11 acceptance conditions.
