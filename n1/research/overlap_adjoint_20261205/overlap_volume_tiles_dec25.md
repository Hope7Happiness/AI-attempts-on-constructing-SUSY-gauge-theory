# Joint readings on separated cells of the thermal torus

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the integrated estimate (1)](overlap_volume_haar_dec25.md)
at **522a07d6a0bcbb36940f7943e592b25eba60f647**,
[switch (1)–(4)](overlap_volume_switch_dec25.md)
and [the two buffers](overlap_gram_buffer_dec25.md).
We need simultaneous insertions at arbitrary separations.
Enclosing them in the smallest lifted rectangle could
cost its entire volume.

## 1. The array

Work in cell units of level $j<N$ with
$n=n_j=n_0 d L^j$ sites per direction. In each
direction choose intervals of $b_\mu$ consecutive sites
with a common offset and $M_\mu=n/b_\mu$ an even
integer. Use link-plane boundaries. On each rectangular
tile $v$ take one gauge-invariant centered polynomial
$F_v$ of definite parity, with every read at least
the fixed margin $B$ of buffer §1 inside its tile.
A whole ordered product in a tile is allowed, with
arbitrary bounded Borel scalar coefficients and
level-$j$ rows on that tile. Its weight $c_v$ is
the sum over the displayed products of the products
of coefficient and row suprema, with Euclidean norms
on the rows. Ignore the trivial case of a zero weight.
An unmarked tile carries the unit of weight one.
Write $I$ for the marked tiles. All products in
the array use the common histories. Signs of
interchanges of the odd factors are retained.

For a list of coordinate directions write $m$ with
those subscripts for the number of distinct projections
of $I$ onto that list of tile indices. For example
$m_4$ counts the occupied time intervals and $m_{41}$
counts the occupied pairs of time and first spatial
intervals. Put $M=M_4M_1M_2M_3$ and
$P=C_{L,h}V_j+w_0V_0$ from Haar (1). Then
$$
 \boxed{\displaystyle
 \left|\widetilde E_0\left(
       \prod_{\substack{v\in I\\\mathrm{tile\ order}}}F_v\right)\right|
 \le \left(\prod_{v\in I}c_v\right)
   \exp\left\{\frac{|I|}{M}(P-D)
       +\frac{m_4}{M_4}D_0
       +\frac{m_{41}}{M_4M_1}D_1
       +\frac{m_{412}}{M_4M_1M_2}D_2\right\}.}                     \tag{1}
$$
Here $D_r=\log(\widetilde Z_{r+1}/\widetilde Z_r)$
and $D$ is their sum. Formula (1) includes transfers
of a whole spatial slice before further spatial
separation. In particular no projection count on
the right has to count the intervening empty tiles.

## 2. Reflection in one direction

Divide by all $c_v$ first. Assign to a marked tile
its original label and carry this label unchanged
when reflecting its polynomial. All copies retain
weight at most one. In a direction with $m$ intervals
($m$ even), regard each transverse slab of tiles as
one symbol, specified by its ordered transverse
list of labels, including blanks. Reflection in
any interval boundary duplicates one of the two
half lists in reverse order. The symbol on a copy
records the same original labels, regardless of
the transformed rows or order on that copy.
Different original slabs may be distinguished by
their initial position, including blank slabs if
desired. A new symbol is never required within the
one-direction procedure.

In an antiperiodic direction the absolute reading
is at most the geometric mean of the absolute readings
of the two reflected arrays. Indeed put all negative
half factors first, using graded interchange.
Pull them back by the inverse reflection, which
conjugates their coefficients. This gives $(\Theta F)G$
up to an overall phase of modulus one. A permutation
sign is common since each tile has definite parity.
Use switch (1) on the same character. The two new
arrays have the required support and their weights
are unchanged. On a periodic axis the same bound
uses the next character on **both** arrays and
the additional multiplier $e^{D_r}$. This change
is necessary only for the first reflection.
All statements apply after any previous reflection:
each copied tile remains a singlet, and buffer §2
uses the joint draws of all reads on the same half.

For completeness, choose a deterministic cut on
each nonconstant circular list just before a
longest run of identical symbols. Take either half
and its mirror with equal probability. If the run
has length at most $m/2$, choosing the half starting
with that run produces a run at least twice as long
across the cut. If its length is larger, that choice
gives a constant list. Thus in each block of
$1+\lceil\log_2 m\rceil$ trials the probability
of reaching a constant list is bounded below by
$2^{-1-\lceil\log_2 m\rceil}$ until it happens.
Stop at a constant list. When the axis was periodic,
take one mandatory switch with any cut even if
already constant, then use this rule. An array
with no marks at all can instead be evaluated as
one and stopped without a switch.

At any cut, the mean count of each symbol on the
two duplicated lists equals its old count. Counts
are bounded by $m$, so their expectations pass
to the stopping time. The probability of the
final symbol is its initial count divided by $m$.
Apply the geometric-mean inequalities successively,
or take logarithms for a nonzero starting reading.
All reached readings are then nonzero. At fixed
volume their logarithms after normalization by the
weights are bounded **above** by $P$ using Haar (1)
and the unit row bound on each entire product.
This upper bound suffices: stop also at trial $l$,
use the bound on paths still unresolved there
and let $l$ increase. Equivalently apply Fatou's
lemma to $P$ minus the logarithms. For a zero
starting reading the desired upper bound holds
directly. No assumption of a positive lower
bound for arbitrary arrays is needed.

## 3. Iteration

Start with time. After the first procedure all
time intervals copy the same initial transverse
list, with its reflected orientations. Its chance
to contain marks is $m_4/M_4$. Only then pay the
first switch. Continue in direction 1. Conditional
on the time list, the resulting list picks each
of its transverse slices with the frequency just
proved. Therefore the probability of any mark
remaining is now $m_{41}/(M_4 M_1)$. Use this
probability for the second switch. Likewise
$m_{412}/(M_4 M_1 M_2)$ pays the third switch.
These counts only track original tile labels.
For instance a reflection perpendicular to
direction 1 leaves the time interval index
unchanged even if the spin matrix on the time
copies changes.

After direction 3 the probability of a fully
marked array is $|I|/M$, and all other arrays
are empty. A fully marked array uses the third
character. Against its own vacuum the integrated
bound of Haar (1) costs $e^{P-D}$ since every
row product is bounded by one. The order of
the $M$ copies is immaterial to this bound
by the exterior Gram inequality. This proves
(1) by iterating the one-direction logarithmic
inequality. The auxiliary probability law on
different supports was used to justify reflection.
No product measure for the interacting array has
been used.

When $b_\mu=b$ for all axes and $k=|I|$, (1) implies
$$
 \left|\widetilde E_0\left(
     \prod_{\substack{v\in I\\\mathrm{tile\ order}}} F_v\right)\right|
   \le \left(\prod_{v\in I}c_v\right)
       \exp\left\{k b^4(C_{L,h}+w_0L^{-4j})
                              + k b D/n_j\right\}.                 \tag{2}
$$
Use $m_4,m_{41},m_{412}\le k$ and $b/n_j\le1$.
In particular all three seam costs are bounded
at $n_j\ge V_0$ with $b$ fixed. The comparison
error of [division (4)](overlap_gram_division_dec25.md)
is still applied to the original list alone.
It is not raised to the number of copies.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
