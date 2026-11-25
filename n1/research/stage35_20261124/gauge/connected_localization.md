# An exact finite-support expansion of the Wilson fine inverse

**24 November 2026. Deterministic C11 input; not a gauge-integration theorem.**

Use the full fine matrix `L = D_W + Q^dagger Q` and the mass interval
`|m| <= 1/2592` of the stage-30 fine packet. A cell has all `3^4`
fine sites and all twelve spin/color entries per site. This note never
uses an inverse of the physical massless matrix `D_W`.

The only gauge assumptions are that all original links are in `SU(2)`
and that `Q` is the actual within-cell forest average. Set `M=2592`,
the already proved bound for the fine inverse. Distances below count
whole three-to-one cells. Operators on spin/color fibers are kept whole.

## 1. Restrictions to unions of complete cells

For a union of complete cells, impose zero exterior values on the fine
spinor and keep every spinor inside. Call the resulting finite matrix
`L_Omega`. This is a Dirichlet boundary condition in a local inverse
used to represent the original full inverse; it does not change the
physical integration or discard its exterior spinors.

Zero extension, followed by the original cell inequality, gives

\[
 \operatorname{Re}\langle\psi,L_\Omega\psi\rangle
 \ge M^{-1}\|\psi\|^2,
 \qquad \|L_\Omega^{-1}\|\le M.                 \tag{1}
\]

Every averaging path stays in one included complete cell. No boundary
link is needed to define `L_Omega`: a crossing hopping has a zero
exterior endpoint, and the diagonal Wilson term is unchanged.
Consequently this inverse is a smooth function of precisely the links
inside the declared union. The same statement holds for its adjoint.

## 2. A local approximate inverse with an exactly controlled error

Choose the fixed integer

\[
                 R=25\,000\,000M=64\,800\,000\,000.       \tag{2}
\]

This deliberately conservative value is independent of volume, coupling
and physical spacing. Consider periodic cell periods divisible by `R`
and at least `4R`; this is a declared cofinal sequence of finite boxes.
No change of the local action or of the physical source class is made.

On the one-dimensional grid with centers `Rn`, use the functions

\[
 h_n(x)=\cos\frac{\pi(x-Rn)}{2R}\quad (|x-Rn|\le R),
 \qquad h_n(x)=0\quad (|x-Rn|>R).
\]

On each interval between consecutive centers the two squares sum to
one. Products in the four coordinate directions, still denoted by
`h_n`, therefore obey

\[
 \sum_n h_n^2=1,\qquad 0\le h_n\le1,
 \quad |h_n(x+\widehat\mu)-h_n(x)|\le 2/R.              \tag{3}
\]

They are scalar on a whole cell, so they commute with the complete
within-cell `Q^dagger Q`. Let `Omega_n` consist of the complete cells
at coordinate distance at most `R+2` from its center. Extend the local
inverse `G_n=L_{Omega_n}^{-1}` by zero outside for this formula only.
Define the sum of local inverses with their two scalar weights by

\[
 S=\sum_n h_nG_nh_n,
 \qquad E=\sum_n[L,h_n]G_nh_n.                          \tag{4}
\]

The margin in `Omega_n` and the range-one intercell hopping imply the
exact full-matrix identity

\[
                         LS=1+E.                       \tag{5}
\]

The original hopping has eight directed neighbors of norm at most one.
The Schur row and column estimate and (3) give

\[
 \|[L,h_n]\|\le16/R,
 \quad \|[L,h_n]G_nh_n\|\le16M/R.                     \tag{6}
\]

The support of each summand in (4) fits inside the cells within
coordinate distance `R+3` of its center, including every gauge link
on which that summand depends.

## 3. Absolute summation by reference boxes

Partition the cell lattice into disjoint reference cubes of side `R`.
For an operator written as a sum of local terms, take the maximum of
its two block Schur sums: fix an output reference cube and sum the
operator norms of each local term between it and all input reference
cubes, and also perform the transposed input/output sum. Keeping the
local terms separate is essential; this is stronger than the norm of
their sum after cancellations.

Each local term in (4) meets at most `5^4=625` reference cubes.
For a fixed reference cube, at most `625` centers can contribute.
Thus (1), (6), and the triangle inequality prove

\[
 \|E\|_{\rm block,absolute}
 \le625^2\frac{16M}{R}=\frac14,
 \qquad
 \|S\|_{\rm block,absolute}\le625^2M.                  \tag{7}
\]

The block Schur sum is submultiplicative: insert the intermediate
reference cube in a matrix product, use the operator product bound,
and sum its label. This proof also applies term by term before any
overlapping supports are regrouped.

Equations (5)–(7) therefore give an absolutely convergent identity for
the *original full* fine inverse:

\[
                  L^{-1}=\sum_{j=0}^{\infty}S(-E)^j.     \tag{8}
\]

Every nonzero term is a chain of overlapping support boxes. A product
of two disjoint matrix supports is zero. Its gauge dependence is
exactly contained in the connected union of those boxes. Unlike a
truncation of a globally gauge-dependent kernel, no outside-link
dependence is hidden in a coefficient.

## 4. An exponential weight in support cardinality

Each box above contains at most

\[
                      K=81(2R+7)^4                     \tag{9}
\]

fine sites. For the purpose of this estimate a site's support includes
its adjacent link coefficients. Use the positive support weight

\[
                   \exp\!\left[\frac{\log2}{K}|X|\right]. \tag{10}
\]

A term of `S(-E)^j` uses at most
`j+1` boxes, so its weight is at most `2^(j+1)`. The absolute weighted
block Schur sums consequently satisfy

\[
 \sum_{j\ge0}
     \|S(-E)^j\|_{\rm block,absolute,weighted}
 \le2\cdot625^2M\sum_{j\ge0}(1/2)^j
 =4\cdot625^2M.                                        \tag{11}
\]

Thus this is a genuine cardinality-weighted local representation,
with fixed constants and the full spinor/color operator. Its radius
and weight are poor quantitative choices, but neither depends on the
cutoff or lattice volume. One can replace (2) by any independently
proved sharper block estimate.

The entire expansion is compatible with the Majorana relation: the
sum is the original `L^{-1}`. Individual local terms need not be
assigned artificial physical Pfaffian signs. Original source rows can
be placed at either end of (8), with their full support and row norms
retained. Multiplication by the actual finite-range averages likewise
gives a support expansion of the exact Schur matrix and mixed source
mean. No low-energy source sector is omitted.

## 5. Why this is still below C11 and C12

The theorem resolves one specific support problem: a tail of size
`exp(-c r)` on a ball of radius `r` does not control the weight
`exp(a r^4)`. Formula (8) pays instead for a connected sequence of
fixed-size boxes, whose cardinality grows linearly with its length.

It is a deterministic matrix expansion. It does not establish any
factorization of the actual gauge probability, a zero-free local
partition function under complex perturbations, or an estimate on
large-field contours relative to their exterior configuration. Those
are additional requirements of a connected gauge cluster expansion.

In particular, applying (11) and the exterior product inequality
alone still yields an extensive bound when every gauge block is
integrated. C11 needs a small rooted connected activity bound after
that integration. C12 needs the same bound on the full compact
complement, including all source coefficients. Neither milestone is
declared complete here.
