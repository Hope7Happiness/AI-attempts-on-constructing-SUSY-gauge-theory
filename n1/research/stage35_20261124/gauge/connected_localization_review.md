# Independent review of the connected-support fine-inverse expansion

**24 November 2026. Reviewer:** the current/contact research agent.

**Decision:** the deterministic statement in
[`connected_localization.md`](connected_localization.md) is supported
by its stated full fine-gap input and the displayed estimates. It is
useful new C11 preparation. It does not close C11 or C12, and the
author correctly assigns no such completion.

## 1. Dirichlet blocks do not change the physical field space

The local matrices are restrictions to unions of complete `3^4`
cells. Zero extension puts a local test spinor in the domain of the
existing full inequality. Every averaging path remains in its full
cell. Consequently the same real-part lower bound `1/2592` applies
to each restricted matrix, including the positive boundary terms
from zero extension. The resulting inverse norm is at most 2592.

The local boundary condition is used only to represent the original
full inverse. The exterior physical fields and sources remain in
that inverse and in the complete path integral.

## 2. Partition and the exact identity

On each interval between centers separated by `R`, the two
one-dimensional functions are a cosine and a sine of the same
angle. Their squared sum is one. Tensor products give the complete
four-dimensional partition. A unit cell displacement changes one
factor by at most `pi/(2R)<2/R`, including across a support edge.
The functions commute with `Q^dagger Q` because they are constant
on each complete cell.

The local domain has a margin of two cells around the support of
each weight. Its range-one Wilson hopping therefore gives
`h_n L G_n h_n = h_n^2` after extension by zero. Summing
`L h_n G_n h_n = h_n L G_n h_n + [L,h_n]G_n h_n`
proves `LS=1+E` exactly. There is no omitted boundary contribution.

The eight directed hopping terms each have norm at most one, while
their scalar commutators cost at most `2/R`. Their sum has norm at
most `16/R`. Multiplication by the local inverse gives `16M/R`.

## 3. Absolute block summation and constants

With reference cubes of side `R`, a box of coordinate radius
`R+3` intersects at most five reference intervals in each
coordinate. Conversely a fixed reference cube can meet the supports
of at most five centers in each coordinate. Thus both factors
`5^4=625` in the absolute block Schur estimate are valid conservative
bounds. In particular

\[
 625^2\,\frac{16M}{25\,000\,000M}
 =\frac{390625\cdot16}{25000000}
 =\frac14.
\]

Inserting the intermediate reference cube proves
submultiplicativity before any cancellation between local terms.
The block Schur bound controls the ordinary operator norm, so the
Neumann expansion exists. Its multiplication order is correct:
`LS=1+E` gives `L^(-1)=S(1+E)^(-1)`, hence the stated
`sum_(j>=0) S(-E)^j`.

## 4. Connected gauge dependence and cardinality weight

Each local inverse depends only on links inside its complete-cell
domain. Each commutator uses only its neighboring hopping links.
The larger radius `R+3` contains both kinds of dependence. A
nonzero product of local matrix terms has overlapping endpoint
supports, hence a chain of intersecting support boxes. Their union
is connected; its gauge dependence has no exterior tail.

A box contains at most `81(2R+7)^4` fine sites, as stated. A product
with `j+1` boxes has cardinality at most `j+1` times that bound,
regardless of overlap. The exponential weight therefore costs at
most `2^(j+1)`. Combining it with `(1/4)^j` gives

\[
 2\cdot625^2M\sum_{j\ge0}2^{-j}
 =4\cdot625^2M.
\]

The declared periodic cell periods, divisible by `R` and at least
`4R`, make the periodic partition and boxes well-defined and form a
cofinal sequence. Their very large fixed size worsens quantitative
constants but does not introduce volume or cutoff dependence.

## 5. Scope retained

The proof supplies an exact deterministic local-support expansion
of the gapped conditional fine inverse, with every spinor/color
entry retained. It does not give a physical massless inverse gap,
local partition-function zero-freeness, uniform conditional gauge
factorization, or a connected small-activity bound after gauge
integration. Those missing estimates are exactly why C11 and C12
remain unclosed. No finite numerical test was needed for this
review; it checks the analytic finite-matrix argument and its scope.
