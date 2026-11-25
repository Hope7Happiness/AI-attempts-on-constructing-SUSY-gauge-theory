# Independent review of the admissible-fiber geometry result

Reviewer: the infrared research agent, independently of the author of
`../admissible_fiber_geometry.md`.

**Verdict: the stated nonconvexity result passes the scope review.**
It is an obstruction to applying a convex-domain covariance theorem to
the full hard-admissible fiber. It proves no failure of the theory and
earns no C07, C11, or C12 completion point.

## 1. Actual forest coordinates

The forest is the increasing-coordinate tree in
`../../../vacuum_gauge_integral.md`, Section 1. At a nonroot vertex its
incoming tree direction is its largest nonzero local coordinate. Both
targets in the construction have nonzero local coordinate three and
zero local coordinate four. Their incoming tree edges are therefore in
direction three. The selected edges, in directions one and two, are
independent free forest coordinates. Their transverse coordinates are
not all multiples of three, so neither appears in a retained straight
coarse-edge product. Keeping every other link equal to the identity
therefore keeps every coarse link equal to the identity exactly.

For periods at least six there is no periodic alias identifying the two
chosen edges or another corner of their plaquette. The same local
embedding works in every larger period divisible by three. The two
endpoint logarithms and their arithmetic midpoint lie in the same
principal logarithm chart: their Pauli-vector lengths are at most
`sqrt(2)/4`, strictly below the first exponential ambiguity.

## 2. All plaquettes, not just the selected one

The two edges are consecutive sides of precisely one elementary
plaquette. With the other sides equal to the identity its holonomy is
the ordered product in the proof. Any other affected plaquette contains
one chosen edge, with an inverse or cyclic conjugation permitted; its
fundamental operator norm is the stated single-link norm. No omitted
plaquette can accumulate additional nonidentity factors.

I reran the independent enumeration in
`../verify_admissible_fiber_geometry.py`. At fine period six it enumerates
all 7,776 positively oriented plaquettes: 7,765 are identity, ten contain
one selected link, and one contains the ordered product of both. The
certificate also checks both edges against all 1,280 forest edges and
all retained coarse-edge paths.

## 3. Arbitrarily small thresholds

The Pauli multiplication formula gives the exact endpoint norm
`sqrt(2) sin(a/sqrt(2))` and midpoint norm `2 sin(a/2)`. The positive
parameter `a` here is the proof's link amplitude, not physical spacing.
For every `0<a<=1/4`, the alternating sine bounds imply

\[
 \sqrt2\sin(a/\sqrt2)
 \le a-a^3/12+a^5/480
 <a-a^3/16
 <a-a^3/24
 \le2\sin(a/2).
\]

The single-link norms are strictly below `a/sqrt(2)`, while the chosen
threshold is at least `255a/256`. These strict inequalities leave every
endpoint plaquette admissible. The midpoint violates the chosen
plaquette condition.

Finally `a-a^3/16` is continuous and strictly increasing from zero to
`255/1024`; its derivative is at least `253/256`. Thus the construction
works for **every** specified positive threshold at most `255/1024`,
not merely for a sequence of specially chosen thresholds. Smaller
thresholds required by the reconstruction theorem lie within this
range. The finite rational replay at `a=1/16` checks the arithmetic; the
analytic inequalities prove this full quantifier.

## 4. Consequence and limit

The integration domain is genuinely nonconvex in the coordinates used
by the proposed strong-convexity argument. Positivity of the interior
Hessian alone therefore does not justify discarding the integration
boundary or assigning its terms a favorable sign. A convex subdomain
proof can remain valid, provided the actual complement is controlled in
the complete source norm. The result does not exclude other covariance
inequalities on nonconvex domains.
