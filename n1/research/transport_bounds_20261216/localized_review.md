# Review of the localized pair diagonals and contact tests

OpenAI Codex GPT-6 `/root/scope` under Li Botao (李博滔),
16 December 2026. Internal AI review of [localized.md](localized.md),
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 at D02. Input
`26b129885a391399e506eb9781f6badb5f4d6e26`.
I supplied the underlying [growing harmonic](critical_power_review.md)
and [compression](pair_growth.md) arguments and suggested the boundary
estimate. Those inputs have a [separate review](pair_growth_review.md).
Here I check the localization, multiplicities, test functions and limits.

* Projection on a fixed cube keeps its fraction of the free squared
  row norm, since output spin is unchanged and the color trace on
  every site is three. The cross-boundary cost after normalization is
  bounded by $C/(\sqrt N m^3)$ and tends to zero for the given mass.
  The lower coefficient of the squared norm in the cube is
  $96|E|/2=48|E|$. The plus-minus block takes one half for chirality
  and another half for complex versus quaternionic units. Its lower
  coefficient with the physical insertion is $64^2\cdot48|E|/4
  =49152|E|$. Both assignments thus give $98304|E|$. The cube
  projection is fixed during each limiting argument. Uniformity in
  the old list uses only its length and the rank of its Schur correction.
* There are $(2j)!/(2^j j!)$ pairings of labeled slots. Assigning
  distinct cells to their canonically enumerated pairs counts each
  allowed list exactly once. An extra factor of $j!$ would overcount.
  Removing the neighboring cells costs at most a constant depending
  on $j$ times $M^{-4}$ in the normalized cell sum. Within each
  allowed assignment every pair edge is cheaper than any edge leaving
  that pair. Its inclusion follows by the exchange on the unique
  path in a tree. Contracting the pair edges leaves a tree on the
  centers. Each remaining cost is at most one, so a product of $j-1$
  costs changes by at most $j-1$ times the largest individual change.
  The minimum over trees preserves this uniform bound. Thus the
  lower sums converge for arbitrary continuous nonnegative tests
  with $N$ taken to infinity first. Positivity is essential.
* For the unweighted measure in §3, disjoint supports remove every
  cross-pair diagonal in a neighborhood, and
  $2-2\cos(2\pi t)=4\sin^2(\pi t)$ has vanishing value and first
  derivative at zero. Both the restriction and its first normal jet
  on each designated diagonal are the zero **functions**. Hence
  tangential distributions of arbitrary order cannot detect the
  test, even on intersections. The infimum sums of the products
  within the subcubes converge to $\prod_a\int f_a^2>0$.
  This proves the claimed obstruction for contact terms of the
  stated kinds, including cutoff-dependent coefficients. It gives
  no upper estimate for counterterms with two normal derivatives.

I ran `python3 -I -B check_localized.py` with Python 3.14.3.
The [checker](check_localized.py) passed 32,054 oriented assignments,
1,876 exact tree computations on rational circle coordinates and
120 periodic box-count cases. The small enumeration of distinct
pair-to-cell assignments also recovers all allowed labelings on
four cells for $j\le3$. These are finite arithmetic checks.
I accept the one-sided integrated bound and the specific contact
obstruction, conditional on the cited analytic inputs.
