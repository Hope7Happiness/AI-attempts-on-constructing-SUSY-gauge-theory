# Independent review of Wilson C01–C04

Reviewer: `stage30_perturbative`, 24 November 2026.

Reviewed `gap_and_locality.md`, `determinant_local_norm.md`, and
`source_module.md`, including their common physical parameter,
normalization and thermal boundary hypotheses.

The all-field cell estimate uses only unitary transports and
Cauchy–Schwarz on the complete 81-site cell. Its coefficient 648
implies the displayed accretive gap 1/2592 throughout the same mass
interval used by the positive thermal transfer construction. The
kernel with precision 3C and mean Q lambda/sqrt(3) adds exactly
Q-dagger Q, so this is the operator of the physical block. The
canonical/oriented Berezin conversion is explicit and agrees with
the parent exact blocking theorem. No physical inverse is needed.

The complex perturbation and weighted conjugation bounds have
sufficient slack. In particular, the local kernel row sums include
the eight Wilson hopping terms and the entire averaging product.
The trace-ideal rank bound is finite and independent of total volume.

The all-order norm records both endpoints and every differentiated
link. Concatenating the two connected networks at the matrix-product
site proves its multiplication inequality without losing a decay
exponent. For the averaging product, a network of length at most
8+16n contains the endpoints and all links of a degree-n coefficient;
the three Lie-algebra directions and all sixteen possible path
positions are counted in the displayed exponential majorant. The
chosen radius gives the stated 1/8 Neumann bound. The determinant
trace can be rooted in at most 82 sites because the differentiated
local kernel has both endpoints there; the fiber dimension twelve
and Pfaffian factor one-half give 492. This validates the stated
rooted trace bound and the fifth-and-higher-degree remainder.

The fine normalized Pfaffian has positive sign by continuity inside
the right-half-plane accretive class, not by positivity of the
physical Pfaffian. All scalar constants and the complete log remain.
The source Gram estimate bounds the complete Pfaffian and does not
introduce the number of Wick pairings. The sum over contracted and
uncontracted subsets gives the complete mean-plus-contraction
polynomial. The bordered matrix is skew with the displayed charge
conjugations; its Schur complement produces exactly the conditional
contraction plus the physical mean covariance. Polynomial
continuation therefore includes every physical zero stratum.

One clarification was requested during review: the source estimates
using M=2592 apply on real compact fields. On the declared common
complex chart their same proof uses 2M instead. This replacement
does not change the domain or any conclusion and must be stated
before the common-chart completion claim is used.

The author has now added this real/complex clarification explicitly
in Section 2 of `source_module.md`, including its full coarse
Gaussian envelope. The full literal C01–C04 criteria are therefore
supported on the one Wilson route. These are
fine-integration theorems. They do not establish a physical mass
gap, a critical-mass trajectory, an interacting continuum limit,
or closure of the remaining gauge integration under repeated scales.
