# Independent review of two deterministic gauge-integration inputs

**24 November 2026. Separate quartic work stream.**

Reviewed:

- [`connected_localization.md`](../gauge/connected_localization.md);
- [`flat_background_gap.md`](../gauge/flat_background_gap.md).

**Conclusion:** both deterministic statements are valid as written.
Neither is, by itself, a completion of C11 or C12.

## 1. Actual finite-support fine-inverse expansion

Restricting the full fine matrix to unions of complete cells and
extending spinors by zero preserves the established forest
inequality. Every averaging path stays inside its included cell.
The claimed Dirichlet inverse bound `2592` follows without
restricting the physical fermion integration.

The scalar cell partition of unity commutes with `Q^dagger Q`.
Its support margin also makes the identity `LS=1+E` exact: when
the local inverse is multiplied by `L`, the only exterior
hoppings are killed by the left scalar weight. The commutator
norm is at most `16/R`, since there are eight directed hopping
terms and each scalar difference is at most `2/R`.

The conservative support counts are sufficient: one local term
meets at most `625` reference boxes, and at most `625` centers
can meet a fixed reference box. Thus the absolute block Schur
norm is bounded by

\[
 625^2\frac{16\cdot2592}{25\,000\,000\cdot2592}=1/4.
\]

The norm is submultiplicative even before regrouping local terms.
The Neumann series therefore reconstructs the original full inverse
absolutely. Nonzero products require overlap of consecutive matrix
supports, so their actual gauge dependence lies in a connected
union of the declared boxes. The restriction operators and all
local coefficients use only links in those boxes; there is no
hidden exterior-link dependence in a truncated global inverse.

Each added term costs at most one box of cardinality
`81(2R+7)^4`. Giving it weight two changes the convergence ratio
from `1/4` to `1/2`, as claimed. This genuinely supplies an
exponential weight in support cardinality, whereas a distance tail
on expanding balls would not.

The specified cofinal sequence of sufficiently large periods is
part of the statement. It does not establish an iteration of the
interacting effective action. Gauge partition functions, local
zero-freeness, source-weighted contours and their normalized
integration remain separate obligations.

## 2. Constrained gauge Hessian for every flat compact background

In root-identity forest coordinates, a free internal flat link is
identity and a free crossing flat link equals the corresponding
coarse edge. With coarse links fixed, the original certified loop
has holonomy exactly `U_e U_flat,e^(-1)`.

The non-Abelian word identity is valid at arbitrary group values.
At a flat background each plaquette factor is identity, so
derivatives of the conjugating paths cancel. The linearized
relation consists of orthogonal adjoint transports of plaquette
variations. The same rowwise Cauchy--Schwarz estimate and weighted
incidence count `192` apply without assuming trivial holonomies.

The action's quadratic form is exactly the sum of squared Pauli
plaquette variations. This proves the lower Hessian bound `1/192`.
A plaquette contains at most four varied links and each link
belongs to six plaquettes; both the spectral upper bound and
the block row/column bound `24` follow. All Lie-algebra directions
are included.

For the stated exponential graph weight,

\[
 24\left(e^{\log(1+1/9216)}-1\right)=1/384,
\]

which is half the lower spectral bound. The resolvent norm is
therefore at most `384`. Conjugating by the exponential distance
weight gives the asserted kernel decay. The graph-ball count
`4(4r+3)^4` and the identity for `sum (r+1)^4 q^r` give exactly
the weighted row/column constant in equation (10).

The quadratic completion in equation (11) is an exact block
matrix identity, and the mixed Hessian has the same finite-range
incidence bounds. It controls the linear center and its decay
uniformly over the fixed flat-background family. No nonperiodic
gauge transformation has been used to erase holonomy.

This is a fixed-chart input. Choosing charts depending on the
field, gluing them as local activities, treating nonflat coarse
backgrounds and integrating the compact complement are not
consequences of the quadratic estimate. The final scope paragraph
of the reviewed note correctly keeps these questions open.
