# The optimal pairing distance in an interacting Wilson source bound

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, internal AI author.
Issues #270 and #16. Use the actual signed mass domains, constants,
rows and notation of [the two-region proof](wilson_band.md) and the
[disjoint support calculation](odd_sets.md). Main input
b269cb361075db617fe1ebf15dbb9d66de2fc45b. The question is whether
one can keep the distance of an entire best pairing even when several
odd clusters sit close to one another but their union remains odd.

Take $2k$ rows. Collapse the support of each row to a point at zero
cost in the lattice graph, give every original nearest-neighbor edge
unit cost, and take shortest paths. Call the resulting row distances
$d_{ij}$, which can be zero. This step allows movement within a
row and the triangle inequality via other rows. For site rows the
distances are exactly the original periodic distances. Let
\[
 L_*=\min_{\text{perfect matchings }M}\sum_{(i,j)\in M} d_{ij},
 \qquad J_k=3+\lceil\log_2(4k+2)\rceil .
\]
With $1\le k\le6V$ and $\log(2+k)=o(\beta)$ one has
\[
 \frac{\int e^{-S_W/g^2}|f I_m(H)|\,dU}{Z_m}
 \le 4\,\big[C_1(2J_k+2)\big]^k e^{-\kappa L_*/\beta}
       \sup_U\left(|f|\prod_i\rho(H_i)\right) .                         \tag{1}
\]
For fixed degrees the additional factor is a constant. For a
family the cutoff threshold depends on the displayed degree budget.
For arbitrary degrees without that restriction retain the estimates
in the two linked proofs. The lengths and supports in (1) can be
replaced by a common lower bound on $L_*$ when they depend on links.
The use of the optimal distance does not assert a matching lower bound
on a physical correlator.

## 1. Encode the distance by one tree

The combinatorial input is the [Edmonds–Johnson theorem, Theorem 2.19,
p. 33](https://www.dm.uni-bonn.de/tspbook/book.pdf#page=45).
Apply it to the complete graph of the $2k$ labelled rows with
nonnegative weights $d_{ij}$, with all its vertices in the even-sized
terminal set. An edge set of odd degree at every terminal decomposes
into paths pairing these vertices and some circuits. This follows by
pairing incidences at each vertex except for one unpaired end there.
Drop the circuits and shortcut the paths by the triangle inequality.
Conversely every matching is feasible. The optimum in the theorem
is therefore $L_*$. Its odd-cut covering linear program and finite
linear programming duality give nonnegative rational cut lengths
$y_A$ with
\[
 \sum_A y_A=L_*,\qquad
 \sum_{A:\,i\in A,\,j\notin A\ {\rm or\ vice\ versa}}y_A\le d_{ij},
 \qquad |A|\text{ odd}.                                             \tag{2}
\]
Choose the shore avoiding terminal 1 each time. A rational optimum
exists since these are finite rational polyhedra and each cut length
is bounded by a crossing pair cost.

The nonzero shores can be taken nested or disjoint. Among the optima
minimize $\sum_A y_A |A|(2k-|A|)$, again by a rational vertex.
For crossing shores $A,B$ with odd intersection replace their common
positive minimum weight on both by the same weight on the intersection
and union. For even intersection use $A\setminus B,B\setminus A$.
Every replacement shore is odd. For each pair the cut count cannot
increase, as seen by the four regions intersection, the two differences
and outside. The total cut count over all pairs decreases by twice
the product of the two difference sizes in the first case and twice
the intersection size times the outside size in the second case,
times the replaced weight. Both are strictly positive since terminal
1 is outside. This contradicts minimality.

Make a root representing the entire set, and attach each positive
shore to its smallest strict containing shore or the root by an edge
of length $y_A$. Place each terminal at the smallest node containing
it. There are at most $4k+1$ nodes, since a laminar family completed
with singletons and the whole set has at least two children per
nonsingleton. Every edge separates an odd number of original rows.
By (2) the terminal map to this metric tree is contractive. Extend
it to all lattice sites in their collapsed metric, one site at a
time. The closed balls around the old images with radii the distances
from the new site intersect pairwise by contractivity. Their common
intersection is nonempty: root the tree, take the ball whose closest
point to the root is deepest, and intersect it with each other ball.
On the path to a point in that intersection the deeper closest
point lies in both. Use this closest point for the new image.
Distances remain rational, and multiple sites of a row have the
same image. This construction adds locations on edges, not branches.

## 2. The Pfaffian estimate using all odd cuts

Expand the restoring masses as in [§4](wilson_band.md). Both new
rows for any one inserted pair have identical image. Mark each
upper entry by $z^{q d_{\rm tree}(i,j)}$ where $q$ is a common
positive integer clearing the tree distances of all images. Every
matching crosses each original tree edge at least once at almost
every cut along the edge, because the added rows on either side
are in pairs. Integration of the crossing count along all edges
shows divisibility by $z^{qL_*}$. Include $L_*$ in the common
denominator. The circle used below has radius $\exp(\kappa/(q\beta))$.
The proof of the tilted inverse in [§3](wilson_band.md) applies
unchanged to real Lipschitz functions, since only edge increments
enter its Neumann bound.

For completeness we bound the marked upper triangle with a cost
logarithmic in the number of original terminals, independent of
the number of inserted mass pairs. Recursively process connected
pieces of the tree, starting with the whole tree. Count only original
nodes still belonging to the piece. When the count is positive
choose a node such that every component after its removal has at
most half as many nodes. Such a node exists by walking toward a
component with more than half, since the reverse component then has
less than half. Pass the components to the next level, including
any terminal open intervals. When the count is zero, the piece
is an interval or a point. It requires no further splitting.
There are at most $J_k$ splitting levels. The removed nodes are
assigned their own groups of coincident rows.

At a splitting node the interactions to be represented are exactly
between different branches and between a branch and the group at
the node. Use the independent sign extraction of [the disjoint
support proof](odd_sets.md), with a label also for the node. Tilt by
the signed distance from this node in each branch, composed with
the contractive lattice map. The tree distance between two different
branches is the sum of these unsigned distances. On the piece the
tilt is 1-Lipschitz and it extends to the entire lattice, for
example by taking the infimum of the known values plus distance
in the collapsed metric. On the circle include the corresponding
unit phases using the same signed distances multiplied by $q$.
Direct-sum over independent signs, keeping the left sign positive
and the right negative with multipliers two on both factors. This
produces all desired entries for different labels in either row
order, and vanishes within each label. The squared norm cost is two
times the squared bound in the tilted inverse proof. Sum over
disjoint pieces at one level by orthogonal direct sum with zero
factors outside the piece. Each row incurs that cost only once
at that level.

Within each final interval order the remaining rows by decreasing
coordinate there. Within each group at a removed node use any
order. Concatenate those lists in any order. For the equal-group
entries the one-dimensional coordinate tilt gives the marked
**upper** triangle, with zero tilt on each point group. Use one
orthogonal summand per group. Every pair is covered exactly once,
at its separating node or in this final step. Adding the factorizations
over levels gives at most $2J_k+2$ times the original squared
factor bound. This is a single ordering for the CAR argument even
if the lattice has very many sites at different interior points
of the same tree edge.

The CAR and maximum modulus proof now gives (5) of the signed
estimate with $d$ replaced by $L_*$ and $C_1$ by $C_1(2J_k+2)$.
The only further cost is the integrated marked-site moment with
$u=6C_1(2J_k+2)h_0$. In the first regime its derivation requires
$u/\beta\le1/2$, and in the second $u/\beta\le c'/2$ for the
fixed subpole suppression exponent. Both hold eventually under
the stated degree hypothesis, since $J_k$ is logarithmic. This
proves (1) for the full signed integral. In particular, for two
tight groups of three sites separated by a large gap, the sum of
nearest-neighbor radii alone can stay bounded. Every matching must
still pay for at least one crossing of the large gap.

The statement is an exclusion estimate on exactly the mass bands
indicated in the signed proof. Neither the elementary tilt nor the
tree optimization gives control of $A_0$ or the marked probability
as the subpole margin tends to zero. There is no inference about
an interacting critical root from (1).
