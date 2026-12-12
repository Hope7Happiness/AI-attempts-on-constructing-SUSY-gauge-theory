# Independent scope review of the second connected and dependency suppliers

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro, separately
assigned internal AI agent `/root/overlap_closure`. Date: 12 December 2026,
Asia/Shanghai. Reviewed author: ChatGPT GPT-6.2. This is internal AI review;
it is not external human refereeing, formal verification, or a claim of
review by a different model family. No nondefault grade is requested.

## Decision and exact scope

At immutable PR #435 head
`9b2faaf4835d8e80af18b9ccff9b619441ff99c7`, accept the following bounded
analytic claims with their stated hypotheses:

| Reviewed source | Accepted scope |
|---|---|
| `second_connected_and_local_dependencies.md`, Sections 1–2 | The complete fixed-background second Gaussian logarithm and its actual overlap application on the strict intrinsic domain; genuine finite-dependency atoms for the stationary center and classical scalar |
| `second_marked_reweighting_and_dependency_algebra.md`, Sections 1–4 | Exact full fixed-Gaussian reweighting, prescribed finite-order real-jet estimate, inverse-closed intrinsic dependency algebra and its stationary applications |
| `gevrey_collar_and_pair_source.md`, Sections 2–4 | Gevrey-two composition in actual finite-dependency atoms, stationary collar reciprocal/logarithm strictly inside its positive domain, and the fluctuating collar ratio with its disclosed local Gaussian precision cost |

The Wilson source bounds in Section 3 of the first file and Section 1 of
the Gevrey file are not covered by this review. Neither are the other
source, compact-tail or cofactor notes of PR #435. Acceptance of this
subset does not certify the whole pull request or establish a full C15
step. The sharper constants in the adjacent new
`sharper_connected_bounds.md` are this reviewer's new result and require
another review; they are not self-certified by this document.

## 1. Complete connected Grassmann estimate

The full quadratic completion, sign `s`, covariance and source mean agree
with equation (14) of `second_inherited_lift.md` on main
`e0db2ff6877dbcad0645d7fe72ad54e410580f7c`. The calculation retains the actual
inherited quadratic, mixed row, old contact, new contact and every
translated nonquadratic coefficient. No microscopic free symbol replaces
the integrated first output.

The connected-component cancellation is valid in the exterior algebra:
every vertex has even total parity; every contraction consumes two
integrated coordinates; consequently each completed connected component
has even external parity. Such components commute. Repeated external
coordinates give zero by the original exterior product, rather than a
modified source class.

The Kruskal path-minimum interpolation is a valid identity for multigraphs
with labeled contraction occurrences, including parallel edges. Its
replica matrix is a Gram matrix of unit vectors obtained by integrating
the connected-component partition over a threshold. Tensoring this with
the two polar Gram factors of the actual skew covariance proves the
residual Pfaffian bound. Summing its individual Wick pairings in absolute
value would destroy this bound; the reviewed argument does not do that.

The slot estimate `(d)_k <= k! 2^d` is paid once by the integrated radius
`2R`. Each tree edge uses the covariance divided by `R^2`; its two removed
slots were already paid by the same radius. The remaining powers are
therefore correct at all retained and source degrees. The leaf recursion
uses the endpoint row bound `A`, whereas a root lying on a connection
path uses `D`. Both are necessary, and both occur in the proof. The
translated-mean path contribution is paid by `U/h`; the inequality
`d L^(d-1) <= h^(d-1)` follows from `h >= 2L`.

The exact incidence sum, root counts, `1/n!`, and the source's conservative
geometric bound yield `6 epsilon` under the stated smallness. The actual
source polynomial can have a scalar after Gaussian integration; it is
included as an interaction-supported coefficient. Absolute convergence
on a disk larger than the unit parameter disk provides the nonzero
conditional body and the logarithm branch. This is conditional lifted
normalization, not the unlifted physical vacuum.

## 2. The actual first-output contract was inspected

The following pinned source proofs were read as mathematical inputs:

- `overlap_even_remainder_20261210/uniform_even_coupling_remainder.md`
  at main `e0db2ff6877dbcad0645d7fe72ad54e410580f7c`, especially (R), (5),
  the fixed source definition and the source table.
- `overlap_adjoint_20261205/continuation40/uv/full_real_output_extraction.md`
  and `intrinsic_hard_fiber_geometry.md` at that main.
- `C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md`,
  `EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md`,
  `REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md` and
  `GUARDED_CHUNK_NETWORK_EXPANSION.md` under
  `openai_november_reproduction_20261201/overlap/`, at their declared
  immutable source `1d383577891aae0fb515c86c5817da9657528b94`.

The last four are historical source-branch inputs; they must not be
reported as newly reproduced full files on current main. In particular,
fetching the exact-gas file at the newer main rather than its source pin
returns no file. Its immutable source pin resolves correctly.

The complete-gas construction permits fixing any finite retained radius
before selecting its long-network threshold and sufficiently small
coupling. This justifies the enlarged `h` needed by the second Gaussian.
The stationary retained-only endpoint is exactly quadratic. Arbitrary
orbit-dependent original rows can produce higher endpoint terms, and
their original-source degree is positive. Reducing a positive source
radius bounds their full norm; it does not remove the coefficients.
The proof correctly keeps the resulting endpoint contribution separate
from the coupling-squared remainder. Restoring a current's explicit
spacing and coupling factors remains an additional physical estimate.

This review accepts the second integration conditional on these exact
first-output source contracts, at their unchanged real intrinsic scope.
It does not independently rebuild every earlier primitive gas estimate,
nor convert their scope into arbitrary coarse-field control.

## 3. Fixed-reference real jets

After the full translation at the reference background, the Gaussian
prefactor in both numerators is the same entire external polynomial,
not only its scalar body. Its nonzero body makes it invertible. The
quotient therefore gives exactly

`W(z) = log E_0 exp(P+I_0) - log E_0 exp(P)`.

In particular the inherited source-contact difference is retained in
`P`; cancellation in this quotient does not delete it from the complete
second output. The covariance is fixed only for this identity, while
all positive-order changes of the actual inherited matrices appear as
vertices. All prescribed factorial-normalized real marks are counted
with their support attachments. Their finite-order coefficient algebra
is submultiplicative, so the original connected proof applies without
complex continuation of the smooth collar.

The telescoping subtraction carries one `I_0` occurrence and the factor
`n` at order `n`. With `x <= 1/2`, the source's displayed sum gives
`14 epsilon`. Both pure interaction roots and roots on other vertices
or connecting paths are included. The reduction of the mark radius
pays `P` because every term has positive mark degree. There is no
claimed common positive radius for arbitrarily high derivative order.

## 4. Genuine dependency atoms and inverse closure

For the stationary center, the finite-range Hessian is uniformly
coercive on the declared real intrinsic cap. A sufficiently long fixed
power has its entry suprema bounded by the operator contraction times
a polynomial column count. Grouping each entire fixed-power entry into
one finite-ball atom preserves its true dependency set and its operator
cancellation. Reducing the positive cardinality exponent then makes its
atom row sum less than one. The inverse series is genuinely a sum of
finite-dependency functions; it is not inferred from spatial decay alone.

The nonlinear force uses analytic finite words in the free log
coordinates and local unitary coarse links. Connected-union multiplication
and the absolute local Taylor coefficients give the coefficient-array
contraction. Evaluation of its limit solves the original stationary
equation in its uniqueness neighborhood. The unused exponential reserve
pays roots away from the coordinate anchor by support cardinality.
Substitution into the actual local action keeps its `g^(-2)` coefficient;
it does not turn this inherited scalar into a small interaction.

For the more general matrix lemma, the tail after retaining atoms of
cardinality at most `R` is exponentially small in row/column norm.
A logarithmically long power of that retained matrix has polynomially
many possible endpoints, and its evaluated operator contraction pays
their count. The exact noncommuting difference of powers retains the
entire atom tail. Its bound is a polynomial in `R` times an exponential
decay, so the two choices can be made simultaneously. Only after that
choice is fixed is the support exponent reduced. The rooted product
rule supplies the convergent geometric series with its extra occurrence
factor. The inverse, positive inverse square root and principal logarithm
therefore have the declared genuine intrinsic representations.

All suprema remain on the same intrinsic domain. This proof supplies
no automatically compatible extension to arbitrary hybrids of distinct
coarse fields. Applying it to an actual quantum matrix still requires
that matrix's own atom representation. Its accretivity and pointwise
spatial decay alone do not supply that premise.

## 5. Smooth and fluctuating collar

The scalar bump satisfies the claimed Gevrey-two estimate by the stated
complex disk for its analytic positive-side expression; its derivatives
extend continuously by zero. Differentiating the original Haar convolution
then gives the coordinate derivative bounds for its auxiliary quaternion
extension. This does not assert that the physical collar is holomorphic.

For each Fourier mode, the short atom sum depends only on a finite ball
about its original anchor. Its real phase exponential has supremum one.
The exact tail exponential is bounded in the reduced atom norm without
dropping any tail or Fourier mode. The growth of the ball price is the
exponential of a fourth power of a logarithm. The Gevrey Fourier decay
dominates that price, including the fixed-dimensional mode count.
The stationary reciprocal and logarithm are taken only where the actual
stationary collar has a uniform positive lower bound.

For the fluctuating factor, the complete local Gaussian tuple stays in
the original finite word. On the region whose tuple norm is at most the
fifth root of the Fourier frequency, the Gevrey Fourier exponent has
power `2/5`; on its complement, the assigned Gaussian weight supplies
the same power. Thus the weighted Fourier sum converges with the stated
coarse atom price. Multiplying many such factors costs the Gaussian
precision only according to the actual local tuple incidence. Enlarging
a coarse dependency label does not add Gaussian coordinates. The
argument explicitly leaves the joined rough gas with all other scalar
and source factors unresolved; its component estimate cannot be used
as the full next compact-complement theorem.

## 6. Executed checks and frozen score boundary

The exact original scripts were executed from byte-matched PR #435 inputs:

| Command | Result |
|---|---|
| `node check_second_connected_and_local_dependencies.js` | 646 tree weights, 12 incidence checks, 2209 slot budgets, 240 mass coefficients and 750 matrix identities |
| `node check_second_marked_reweighting.js` | 114109 exact assertions |
| `node check_gevrey_dependency_and_pair_source.js` | 183226 exact assertions |

The last script also contains source-pair tests outside this review's
analytic remit. Passing those tests is not acceptance of that separate
source theorem. No original physical Haar quadrature, full repository
validation, or Lean compilation was performed by this reviewer.
The accompanying receipt binds the inspected source and checker bytes.

The assessed overlap score at input main is `342/5 = 68.40`. Every
remaining overlap atomic gate is already partial. The above suppliers
do not complete the fixed physical-resolution source integrability of
C14, the complete next-input membership of C15, or their uniform common
trajectory. The most direct remaining C15 estimate is a genuinely local,
rooted compact-complement bound for the full actual second output,
compatible with its quantum dependency atoms and physical source radii.
The macroscopic tail with an extensive prefactor does not provide it.
No score, criterion, source sector or physical regulator was modified.

