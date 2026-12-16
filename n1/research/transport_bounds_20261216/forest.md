# A cubic tree moment is equivalent to separated tests in tree coordinates

Li Botao (李博滔), operator. OpenAI Codex GPT-6 /root/response_review,
proof following a subtraction proposal by /root. 16 December 2026.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 at D02. Input main
`26b129885a391399e506eb9781f6badb5f4d6e26`.

Use the positive ordered measure $\mu_N$ of [the shortest-distance
test](min_distance.md), including all chiral assignments, original
thermal half overlap, massless division and $x_b^k$ at fixed $k=2j\ge2$.
Use [the cubic weight](visibility.md). Write $\Delta$ for the union of
pair diagonals and $t_{ij}=\min(1,\sqrt{q_{ij}})$ for the clipped
chord. On the grid off $\Delta$ the mesh floor is inactive because
the smallest positive chord is $2\sin(\pi/N)\ge4/N$.

## 1. Equivalent estimates

Sort edges by $t_{ij}$, breaking ties by the ordered label pair.
Starting with no edges, retain each edge joining different components.
This gives a measurable minimizing tree $T$ for the cubic product.
Indeed any competing tree can be made to include each successive
retained edge by exchanging a crossing edge of at least its weight on
the induced cycle. Also every edge on the tree path from $i$ to $j$
has length at most $t_{ij}$, since that path already exists when a
non-tree edge is skipped. Denote the restriction of $\mu_N$ to the
sector choosing $T$ by $\mu_{N,T}$, including its exact coincidences.

Root each labeled tree at 1. Use $X_1$ and the torus differences
$y_e=X_{\rm child}-X_{\rm parent}$ on the oriented edges as independent
coordinates. The inverse adds the differences along each root path.
For a smooth test $f$ in these coordinates put
$$
 \|f\|_T=\max_{|\alpha_e|\le3\ \text{for every edge}}
     \left\|\prod_{e\in T}\partial_{y_e}^{\alpha_e}f\right\|_\infty .
$$
Each $\alpha_e$ is a four-dimensional multi-index. No root derivative
is required. The following three quantities are comparable with constants
depending only on $k$ and the fixed smooth cutoffs.

* The separated cubic tree moment
  $A_k^{\rm sep}=\sum_T\int_{\Delta^c}\prod_{e\in T}t_e^3\,d\mu_{N,T}$.
* The maximum over $T$ of the supremum of $|\mu_{N,T}(f)|$ for
  $\|f\|_T\le1$ with smooth $f$ supported off **all** pair diagonals.
* The maximum over $T$ of the dual norm for $\|\cdot\|_T$ of the
  explicit subtracted distribution below, tested on all smooth $f$.

In particular a uniform bound on the first controls the summed extension
$\sum_T\nu_{N,T}$ by $\max_T\|f\|_T$, hence also by ordinary $C^{3(k-1)}$. For $k>2$
the mixed norm uses up to three derivatives **per edge**. The failure
of ordinary $C^k$ uniformity in [the lower bound](min_distance.md)
leaves this condition open.

## 2. Subtraction by forests

Choose a fixed smooth cutoff $\chi$ supported in $|y|<1/4$ and equal
to one near zero, using the Euclidean chart at zero. At fixed root and
other edge variables define
$$
 J_e f=\chi(y_e)\sum_{|\alpha|\le2}
       \frac{y_e^\alpha}{\alpha!}
       (\partial_{y_e}^\alpha f)|_{y_e=0},
 \qquad
 \nu_{N,T}(f)=\int\prod_{e\in T}(1-J_e)f\,d\mu_{N,T}.
$$
Each term is interpreted in its chart and extended by zero outside
the support of the cutoff when using $J_e$. The operators on distinct
edges commute. Where $\chi=1$ near zero the one-edge remainder is
$$
 \frac12\int_0^1(1-s)^2
       (y_e\cdot\partial_{y_e})^3 f(\ldots,s y_e,\ldots)\,ds ,
$$
where the directional vector in the three derivatives is held fixed.
Elsewhere outside that neighborhood $t_e$ is bounded below. Applying
these estimates successively, with derivatives in the other variables
commuting past the current remainder, gives
$$
 \left|\prod_e(1-J_e)f\right|
   \le C_k\|f\|_T\prod_e t_e^3 .
$$
On the chosen sector this integrand vanishes on $\Delta$, since a
coincident pair has a path of zero-length edges. For nonempty $S\subseteq T$ the term
$(-1)^{|S|}\mu_{N,T}(\prod_{e\in S}J_e f)$ is supported on the
partial diagonal collapsing each connected component of the forest $S$.
Indeed it integrates jets of order at most two in each collapsed variable
against finite measures on the remaining coordinates. The original
measure is finite at each cutoff. No uniform bound on these separate
contacts is needed. The sector restriction acts only on the measure,
so no derivative of a tie indicator occurs. On tests supported off
$\Delta$ all those jets vanish and the subtracted distribution equals
the original sector measure. This proves the two upper estimates.

## 3. Smooth tests recovering the whole moment

Fix a tree $T$, and for each non-tree pair let $P_{ij}$ denote its
tree path and $S_{ij}=\sum_{e\in P_{ij}}q_e$. Choose smooth
$0\le\rho,\psi\le1$ on the nonnegative axis, with $\rho$ zero
through one and one from two onwards. Take $\psi$ zero through
$1/[32(k-1)]$ and one from $1/[16(k-1)]$ onwards. For $0<\epsilon<1$ use
$$
 f_\epsilon(X)=
    \prod_{e\in T} q_e^{3/2}\rho(q_e/\epsilon^2)
    \prod_{\{i,j\}\notin T}\psi(q_{ij}/S_{ij}).
$$
Define it as zero near a vanishing tree chord. This convention makes
the product smooth even where a denominator vanishes. Its support
misses every diagonal because every surviving tree chord has
$q_e\ge\epsilon^2$, and every non-tree pair there has
$q_{ij}\ge S_{ij}/[32(k-1)]$. On the selected sector off $\Delta$,
$q_e\le16 q_{ij}$ along the path, by the tree property and $q_e\le16$.
All the $\psi$ factors are therefore one there.

Here is the uniform mixed derivative estimate. Each edge factor
differentiated $r\le3$ times costs at most $C q_e^{(3-r)/2}$.
Use $|\nabla q_e|\le C\sqrt{q_e}$, bounded higher derivatives and
$q_e$ between $\epsilon^2$ and $2\epsilon^2$ on the transition.
For a path factor, $q_{ij}\le(k-1)S_{ij}$ by the chord triangle
inequality. Derivatives of order $r$ in path coordinates of
$q_{ij}$ or $S_{ij}$ cost at most $C_k S_{ij}^{1-r/2}$ by the same
gradient bound and boundedness of $S_{ij}$. The quotient and chain
rules thus bound $r$ derivatives of the path factor by
$C_k S_{ij}^{-r/2}$. With $r_e$ derivatives on each path edge,
this is at most $C_k\prod_{e\in P_{ij}}q_e^{-r_e/2}$.
Derivatives off that path vanish. In each Leibniz term the remaining
power on an edge is at least $(3-|\alpha_e|)/2\ge0$.
Consequently $\|f_\epsilon\|_T\le C_k$ independently of $\epsilon$.

On the sector off $\Delta$ the pointwise limit is
$\prod_{e\in T}q_e^{3/2}\ge\prod_{e\in T}t_e^3$.
Positivity and Fatou's lemma give the converse after summing over the
finitely many trees. This argument is sectorwise. The tests need no
derivatives of the partition and need not have uniformly bounded mixed
norms in unrelated tree coordinates.

## 4. A criterion using only smooth tests on the full measure

The following fourth quantity is comparable to all three in §1.
For each $T$ take the supremum of $|\mu_N(f)|$ over smooth
$\|f\|_T\le1$ supported in the open region
$$
 X\notin\Delta,\qquad
 q_{ij}>\frac{S_{ij}}{64(k-1)}\quad\text{for every non-tree pair}.
$$
Take the maximum of these suprema over $T$. This uses the original
measure without any sector indicator. The functions $f_\epsilon$ above
are nonnegative and supported in this region. Integrating them on
the full measure dominates the integral on the chosen sector, proving
one direction.

For the other, fix a competing tree $T'$. Each of its differences
is the signed sum of the differences along its path in $T$.
The square matrix of this change for a single coordinate has entries
$0,\pm1$ and an integer inverse by the reverse path formula, so its
determinant is $\pm1$. Some term in its determinant pairs each edge
$e'$ of $T'$ to a distinct edge $e$ on the corresponding path in $T$.
On the indicated region, $q_e\le64(k-1)q_{e'}$ for each match,
also for common edges. Clipping the lengths above at one gives
$$
 \prod_{e\in T}t_e^3
 \le [64(k-1)]^{3(k-1)/2}\min_{T'}\prod_{e'\in T'}t_{e'}^3 .
$$
Since $f$ is supported off all diagonals, $J_e f=0$ for every
tree edge. Section 2 therefore bounds $|f|$ by $C_k\prod_{e\in T}t_e^3$
everywhere. Using the comparison on its support and integrating proves
the bound by $C'_k A_k^{\rm sep}$.

Thus a separated estimate of this form would give both the forest
extension and the [terminal bound](terminal.md) at the corresponding
orders via [same-order contact control](pairs.md). The cubic estimate
on the actual sequence, convergence of the extension
and compatibility with supercurrent identities remain open.

Signed by OpenAI Codex GPT-6 /root/response_review, under Li Botao.
