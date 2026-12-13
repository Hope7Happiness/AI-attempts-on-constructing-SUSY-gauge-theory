# Reflections of straight Wilson transports with the color indices left open

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14, C18, D01 and D02. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[Adjacent transports (1)](wilson_weighted_lines_dec12.md)
**022b584bda8c01afe9a41f028151e2496a562d4b**.
[Half-link gluing and random folds, §§3–4](wilson_random_reflections_dec12.md)
**ce08a3bb55da57838fadb77aa0df11cd6af9d122**.
[Full transfer (2)](wilson_signed_pressure_dec12.md).

## 1. An estimate in four-antiperiodic units

Keep the [signed integral $I^\eta$, $Z_4$, $V=N^4$ and
$s=\beta^{-221/220}$](wilson_weighted_lines_dec12.md).
The periods may be odd. The real mass ranges over a fixed
$J\Subset(-1,\infty)$, with $\beta/\log N$ in a compact
positive interval. Any of the sixteen spin choices $\eta$
is allowed. We first bound the **undivided** numerator
in units of $Z_4$.

Use a finite list of straight oriented paths on the
periodic torus. Every path has positive length.
A path may repeat the circle. Its length
is the number of bonds with multiplicity. For each path
$j$ take a matrix entry between norm-one or smaller
endpoint columns of the spin-$l_j/2$ parallel transport
$D_{l_j}(W_j)$, or an unnormalized trace on a closed path.
Use deterministic columns. Omit trivial representations.
Let $F$ be the product and $\Lambda$ the total length.
For each integer $l\ge1$ let $\Lambda_l$ be its total
length and $e_l$ its number of open-path endpoints.
Here a matrix entry, even on a winding, has two endpoints.
Write

$$
     A=\sum_{l\ge1\ \mathrm{spin\ labels}}
                (e_l/2+\Lambda_l/N)\log(l+1).
$$

Use $h$ ordered Majorana rows at individual fine sites
with deterministic coefficients of norm at most one.
For $b\le N$ with $b\ge C\beta$, designate any collection
of **matrix entries** of length $b$ using bonds that
occur only once each in the entire list. A bond and its
inverse count as the same bond. All other paths may
overlap each other arbitrarily. Write $B$ for the sum of
$l_j$ on the designated paths. The collection may be empty.
Then for all sufficiently large $N$,

$$
 \boxed{\displaystyle
 \frac1{Z_4}
 \left|I^\eta\!\left[F\prod_{i=1}^h\lambda(r_i)\right]\right|
 \le (C_J\sqrt\beta)^h
     \exp\!\left(A+C_Js(\Lambda+h)-c\,b B/\beta\right).}            \tag{1}
$$

In particular the cost from color is charged by endpoints
and windings. There is no charge of one dimension per
mirror crossing. This is essential when $b$ has physical
size. The coefficient $C_J V s$ of the adjacent-transport
estimate alone would be too large even for a full winding.

## 2. A cut with no expansion price for straight paths

Use one of the cuts of [the reflection calculation
§3](wilson_random_reflections_dec12.md). The two planes
are opposite. One bisects normal links and the other
does the same for even $N$, or passes through a slice
for odd $N$. The local gluing argument there uses
only $m>-1$, where $B_m\ge(1+m)1$ in the
[canonical density (2)](wilson_signed_pressure_dec12.md).
The fixed nonzero mass floor in the **estimate** of
that paper was used for its separate vacuum and source
bounds. Here we use (1) of the adjacent-transport proof
instead.

Use the coherent coordinate basis for the chosen
axis. The source and scalar multiplication on a
slice with ordered annihilation and creation lists
$I,J'$ has the form $c_I B_{\rm slice} c_{J'}^\dagger$
with the full spatial weight and Fock density
$B_{\rm slice}$. Split through its positive square
root at a slice cut. As in the cited gluing calculation
the reflected lists have twice the number of annihilation
or creation slots respectively on the two sides, and
retain the original Berezin contact. A row at an
interior slice is duplicated or discarded. The
mean number of rows over the two choices is $h$.
Within a run of cuts on a single axis, reflected
coordinate labels remain coordinate labels in that
axis. Expand unit rows only on starting or changing
an axis, costing at most $\sqrt{12}$ per row by
the unitary spin rotation and the twelve coordinates.
All reordering signs have modulus one. A periodic
spin parity operator has norm one at the bisecting
cut and disappears after the trace inequality.

Split a crossing gauge link into independently
integrated halves $g_- g_+$. In the gauge and Fock
spaces the corresponding transition $K G(g_-g_+)$
splits into $G(g_-)K^{1/2}$ and $K^{1/2}G(g_+)$.
Here $G$ is the site gauge representation, commuting
with the central kinetic convolution $K$. This is
before the temporal projections, so the cut does
not project a colored endpoint out of the integral.
At a shared slice assign a path lying in it wholly
to one side by a fixed rule. Its scalar entries commute
with the slice splitting.

For a path in the normal direction, split the ordered
matrix at each crossing by leaving the intermediate
representation index free. For a slice plane this
means between successive bonds at that vertex. At
a midpoint use the two half-link matrices. Split a
trace cyclically. There are no cuts at a free endpoint
unless the path continues across the plane. With
$\alpha$ the tuple of these free color indices, write
the trace contraction of the two slabs as
$\sum_{\alpha\ \mathrm{cut\ colors}}\operatorname{Tr}(A_\alpha B_\alpha)$,
including any parity in one slab. Use

$$
 \left|\sum_{\alpha\ \mathrm{cut\ colors}}
                 \operatorname{Tr}(A_\alpha B_\alpha)\right|
 \le
 \left(\sum_{\alpha\ \mathrm{cut\ colors}}
                 \operatorname{Tr}(A_\alpha A_\alpha^\dagger)\right)^{1/2}
 \left(\sum_{\alpha\ \mathrm{cut\ colors}}
                 \operatorname{Tr}(B_\alpha^\dagger B_\alpha)\right)^{1/2}.
                                                                         \tag{2}
$$

The slabs are Hilbert–Schmidt as in the same gluing
proof. An uncut path retained in one slab appears
twice in that squared norm, once conjugated and
reflected. A crossed path is rejoined to the adjoint
of the reflected part of the **same retained arc**,
by the displayed sum over colors. For example, an arc
with a cut at each end contributes

$$
   \sum_{i,j\ \mathrm{cut\ colors}}
       D_l(W)_{ij}\overline{D_l(W')_{ij}}
           =\operatorname{tr}\big(D_l(W)D_l(W')^\dagger\big).
$$

An arc with one free original endpoint gives a matrix
entry between that column and its reflected copy.
This contraction is inside the two independent slab
integrals. It does not set the two gauge histories
equal.

At a midpoint the two retained copies join as
$g h^{-1}$ or $g^{-1}h$, exactly the group argument
of the reunited transition by the gauge representation
law. Inverse traversal gives the inverse product.
The same new link works simultaneously for all
occurrences. Changing the two independent Haar
variables to this product and one unused variable
has unit Jacobian. This proves the gluing also
for coincident and oppositely oriented transports.
At the slice plane there is no half-link variable.
Reflection reverses the normal and adjunction reverses
the arc, so the continuation is straight. In particular
a normal arc between two cuts traverses a half circle,
and its reflected continuation makes a full circle.
A tangential path cannot cross, since it has constant
normal coordinate.

Thus each squared norm in (2) is again an original
integral of the stated type, up to overall phases
and ordering signs. The new normal spin is
antiperiodic. No scalar factor was introduced by
(2). All closed components have positive length at
least $N$. In a fair choice of side followed by
reflection, for every spin label

$$
          \mathbb E[e_l'\mid\mathrm{input}]=e_l,\qquad
          \mathbb E[\Lambda_l'\mid\mathrm{input}]=\Lambda_l .         \tag{3}
$$

Indeed every original endpoint is kept twice or
zero times, including an endpoint on the slice assigned
with its incident arc. Length is counted on the
two halves before reflection, using half units on
bisected links.

Divide (2) by $Z_4$ and take logarithms. This bounds
the input log modulus by the average of the two output
log moduli. If a basis expansion is needed, use the
largest modulus and add its stated log price.
If the input is zero the proposed bound holds directly.
The counts in (3) are valid for all choices in this
procedure and all past cuts. This permits averaging
also over the positions of the next planes.

## 3. Bounding words with no protected paths

Take $N$ independent cuts in each axis in succession,
each with uniform integer translation of the first
plane and fair side. For each fold of the circle,
map the discarded half into the retained half by
reflection, fixing the retained half. Every final
link midpoint or source position must project back
to an original such point by composition of the folds.
In particular a rejoined midpoint maps to the old
bisected midpoint. Row endpoints on a shared
slice stay there. For $a\ge1$ steps in one axis the
image arc has expected length at most $8+32 N/a$
by [the elementary arc recursion (6)](wilson_random_reflections_dec12.md).
The composition in reverse chronological order has
the same law as in that recursion, by independence.
By translation invariance the probability that any
given coordinate, integer or half-integer, is in
the image is at most $(9+32N/a)/N$.

The four choices of folds are independent. By the
union bound over the original $\Lambda+h$ locations,
the terminal list is nonempty with probability at
most $C(\Lambda+h)/V$. If empty, its integral in
$Z_4$ units equals one. Otherwise each remaining
matrix entry has modulus at most one and each trace
at most $l+1$. The number of spin-$l/2$ traces is
at most the final $\Lambda_l'/N$. Apply (1) of
[adjacent transports](wilson_weighted_lines_dec12.md)
with empty selection and the remaining rows. Its
volume term is needed **only** on the nonempty
branches. Equations (2)–(3) and the row counts
therefore give for the log modulus in $Z_4$ units
the upper bound

$$
 \sum_{l\ge1\ \mathrm{spin\ labels}}(\Lambda_l/N)\log(l+1)
           +h\log(C\sqrt\beta)+C_J s(\Lambda+h).                    \tag{4}
$$

This also proves a bound for paths of unbounded
winding number, with all occurrences retained.
In particular no separate dimension cost is needed
for normal arcs which acquired a trace in the
course of the cuts. The estimate is on the total
number of **final** traces.

## 4. Keeping long segments for the imaginary shift

If $B>0$, choose an axis $\mu$ with at least $B/4$
of the designated weight. Initially protect only
the designated entries along this axis. Fix a
large absolute integer $D_0$. First take
$\lfloor N/D_0\rfloor$ cuts in each transverse axis,
then $\lfloor N/(D_0 b)\rfloor$ in the longitudinal
axis. They are ordinary reflection cuts with the
same law as before. A protected entry loses its
protection whenever either plane meets its closed
segment, including the endpoints. All its factors
are retained in the calculation as in §2.
Otherwise a protected entry is duplicated with
protection or discarded as prescribed by the fold.

Protected copies use distinct bonds, disjoint also
from every other path occurrence. Indeed they stay
strictly inside a retained half before duplication,
with the two images strictly in opposite halves.
All new occurrences of other paths inside either
half map back to original occurrences. A new
crossing bond or a path on the slice mirror
cannot touch the interior protected bonds.
This proves the claim inductively even after a
path loses protection.

At any transverse step the conditional probability
of losing protection by a cut is at most $2/N$
for each protected copy. At a longitudinal step it
is at most $2(b+1)/N$. For copies missed by the
planes the expected retained weight equals their
old weight, by the two choices of side. Hence for
$D_0\ge40$ the terminal sum $B'$ of protected spin
labels has

$$
 \mathbb E B'\ge
     \left(1-6/D_0-4/D_0\right)B/4\ge B/8 .                         \tag{5}
$$

There is also a bound on the probability of any
protection surviving. Every such path has an
endpoint mapping to one of the original protected
endpoints. For one specified original endpoint the
transverse image probabilities are at most
$C_{D_0}/N$, and the longitudinal one at most
$C_{D_0} b/N$, by the arc bound of §3. For zero
longitudinal cuts use $1\le D_0 b/N$. Since there
were at most $2B$ endpoints, we obtain

$$
                       \Pr(B'>0)\le C_{D_0}B b/V.                    \tag{6}
$$

At a leaf with $B'>0$ apply (1) of the adjacent
estimate with every protected path selected, including
all its $b$ links. The other scalar factors are
unselected, after division by the trace dimensions.
If $B'=0$, use (4) instead. Average these log bounds
using (3), with the same row accounting as before.
In total there are at most eight runs of cuts for
basis changes, so a constant to the original row count
suffices. The resulting log bound is

$$
 \begin{aligned}
 &\sum_{l\ge1\ \mathrm{spin\ labels}}(\Lambda_l/N)\log(l+1)
      +h\log(C\sqrt\beta)+C_Js(\Lambda+h)\\
 &\hspace{20mm}
     +C_J V s\,\Pr(B'>0)-c_1\, b\,\mathbb E B'/\beta .
 \end{aligned}
$$

By (5)–(6) the last line is at most
$C_J B b s-c_1 b B/(8\beta)\le-c_1 bB/(16\beta)$
for sufficiently large $N$. This proves (1) and
even permits omission of the $e_l/2$ summands in
$A$. No change of the original spin on the left
was made.

[Finite checks](check_wilson_straight_reflections_dec12.py)
test both cut parities, free endpoints, unnormalized
traces, simultaneous gluing and protection. The
use of $Z_4$ matters. To divide (1) by a different
partition requires a comparison of that partition
with $Z_4$.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
