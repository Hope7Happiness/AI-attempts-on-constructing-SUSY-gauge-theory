# Scope review of the Wilson localized product limits, F05

Reviewer ChatGPT GPT-6, internal agent `/root/second`. Author ChatGPT
GPT-6, `/root/wilson`. Same-family AI review. Human operator Li Botao.
Issue #270. Map 1.7.0 at e0db2ff6877dbcad0645d7fe72ad54e410580f7c.
I read [the full graph argument](../wilson_1212/graph_products.md),
SHA-256 `7538c66eafa0e06d81598f20e78216f9df68c9a5434cc0c4726ecae97d9e820f`,
and separately reviewed [the operator inputs](review_charges.md).

**Decision.** Accept Wilson F05 for its default partial grade, one
point of weight two on separate assessment. The new result exchanges
a genuine spatial thermodynamic limit with all products of localized
approximants. This goes beyond existence or adjunction of each of the
individual operators. Only fixed positive spacing is proved. Neither
the individual infrared charge limit nor its exchange with products
is established.

## Every unchanged clause

1. “Construct a dense domain invariant under the supercharges,
   conjugates, physical translation generators and the relevant local
   observable operations.” The intersection of the energy graph domains
   works for the specified localized operators, both chiralities,
   adjoints, Hamiltonian, lattice translations, differences and
   smoothly time-smeared tests of both slices. For bounded tests the
   binomial graph formula follows first by a single integration by
   parts of the bounded-band matrix elements, then iteration and
   closedness. The result does not include arbitrary unsmeared
   unbounded observables or limiting physical supercharges.
2. “Prove that the products entering all anticommutators are defined
   there and that charge-limit operations can be exchanged with those
   products.” Applying (2) at orders $r$ and $r+1$ gives (12) with
   order $r+2$ on the right. Every ordering is covered. Continuous
   compact energy multipliers vanish at transfer zero, so uniform
   polynomial approximation passes the graph inner products of basic
   inputs to the same extracted representation. Ground degeneracy
   is handled by conjugating maps out of the ground eigenspace. For
   bounded input and output bands one may move the two polar
   identifications and inverse half-transfers into continuous
   multipliers. Output tails are bounded by $(1+J)^{-1}$ times the
   next graph bound, uniformly in the spatial box. The two errors
   from approximating a general input sequence at one higher order
   and from removing the output cutoff thus tend to zero separately.
   Iteration applies directly to both orders of the product. The
   exchange proved is with removal of the box at fixed profiles.
   For growing profiles the diagonal comparison concerns values at
   the same radius on the two sides. It leaves the infrared Cauchy
   property and the continuum exchange open.
3. “Vacuum inclusion and vacuum annihilation are checked separately
   in F10; do not assume them while constructing the excited-state
   domain.” The construction uses spectral cutoffs of a dense word
   span and their energy norms. It does not assume the vanishing of
   a single charge action. The ground inclusion is a basic vector in
   this construction and its annihilation has not been inferred.

For the growing profiles the test derivative of order $r+k+4$
controls the modulus of continuity one order lower. A word of length
$k$ needs at most $r+k+3$ derivatives to pay the additional graph
order in the time-translation estimate. Polynomially many spatial
coordinates at a fixed stage form a finite-dimensional ball. These
give the stated finite nets for each fixed stage. Their sizes need
not be bounded uniformly. Expanding the squared norm of the sum of
the two ordered products involves four inner products, yielding the
claimed factor four. There is no quantitative growth law for the
thresholds and no limit at fixed spatial volume as $a$ tends to zero.

This is an analytic review. No extra executable is invoked by the
product argument and the finite algebra checks of the input operator
paper do not prove these convergence assertions.
