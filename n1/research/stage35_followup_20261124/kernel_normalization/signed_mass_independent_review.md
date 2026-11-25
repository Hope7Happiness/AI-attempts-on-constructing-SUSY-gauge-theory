# Independent review of the signed-mass transfer boundary

**Reviewer: root, 24 November 2026.** The reviewer did not author
[signed_mass_transfer_boundary.md](../sources/signed_mass_transfer_boundary.md).
The exact comparisons pass at their stated finite-cutoff scope. They do
not close C14 or determine the interacting critical mass.

## Canonical Fock normalization

The pinned transfer construction has
`B_hopping=2 kappa B_m` and `A_hopping=2 kappa A_can` on all `6 V_s`
coherent modes. Substitution into its three complete Fock factors gives
the canonical expression in the note and the scalar factor
`(2 kappa)^(6 V_s)`. The pairing congruence is independent of mass.
The full occupation-space middle factor is the product of the unoccupied
eigenvalues of `B_m`. Since `B_0` has spectrum in `[1,7]`, at mass
`-delta` each ratio lies in `[1-delta,1]`. There are at most `6 V_s`
such factors. This proves the displayed two-sided operator inequality,
including the empty and fully occupied states.

## Traces and the extensive loss

The transfer and `K^(1/2) v F_m K^(1/2)` are the two products of one
operator and its adjoint. Their nonzero eigenvalues agree. All factors
respect the compact gauge representation, so the statement applies on
the invariant physical space and on each stated external-charge space.
The canonical operator inequality passes to the latter positive product.
The min–max principle bounds each eigenvalue; scalar powers and the
trace-class sum then give the factor `(1-delta)^(6 V_s N_t)`.

This is not an invocation of operator monotonicity for integer powers.
Using the already proved zero-mass charge inequality yields exactly
`d (1-delta)^(-6 V)`. The logarithmic bound used when `delta V` is bounded
is valid for `delta<=1/2`. Conversely its right side is unbounded on the
stated logarithmic window; no corresponding divergence of the actual
partition ratio is inferred.

## The two counterexamples have the claimed scope

For the representation consisting of one singlet and one adjoint, the
invariant thermal trace is one. Tensoring with one external adjoint
leaves exactly one invariant copy from adjoint times adjoint and none
from singlet times adjoint. Its trace is `L^(N_t)`. At `i sigma_3`, the
adjoint eigenvalues are `(-1,-1,1)`, so its character is exactly minus
one. Thus positivity and gauge invariance of a transfer alone cannot
prove the claimed dimension-only bound. This is expressly an abstract
counterexample to an inference, not an asserted Wilson configuration.

For the canonical-operator example, multiplication by the earlier parity
strings yields independent commuting spin-lowering operators on the full
Fock space. In spin `M/2`, their squared singular values are exactly
`k(M-k+1)`. Maximization over integer `k` gives the two formulae in the
note. Smaller total spins have no larger value. For example, at `M=3`
the normalized norm is `2/sqrt(3)>1`, so mere unitarity of operator
coefficients cannot justify a commuting spatial-row estimate. The note
does not assert those parity strings are the physical hierarchical paths.

Finally, the complete exterior norm contains its scalar coefficient.
Integrating that absolute scalar term proves the necessary lower bound
by `Z_abs/Z_m` without any physical inverse or source restriction. This
precisely separates signed thermal correlation bounds from the stronger
full source norm. The local absolute-Pfaffian density lemma leaves this
normalization ratio unproved, as stated.
