# Independent review of convex tails of matched cofactors

Reviewed [the convex-tail calculation](convex_matched_cofactor_tails.md), exact blob `b1163f027614fc1bd89b8069bc77caa2573db5b9`, on main `95e7903f2900b9fd404f2c638c55fe5337f049c9`.

On choosing paired quaternionic left and right singular bases of $K$, its common $m$-coordinate minor indexed by $A$ has quaternionic volume $\prod_{i\in A}\omega_i$. Zero singular values are allowed. Applying the [matched rank-one volume inequality](matched_physical_spectral_minors.md) to this particular square matrix gives the first inequality in (2). For a fixed $A$, Cauchy–Schwarz over fine subsets bounds the summed weights $w_{A,I}$ by the square root of the product of the two row Gram determinants. Each is at most one since the compressed row map is a contraction. For fixed $I$, Cauchy–Schwarz over paired terminal subsets gives at most the product of the two column volumes $c_I$. If the terminal dimensions differ, dropping the extra subsets on one side can only reduce the squared-volume sum. The singular bases may depend on the gauge configuration and strengths because neither the singular list nor the final $c_I$ depends on the choice of a terminal basis.

The row arrays need not be stochastic. Put their missing mass at zero. The function $y\mapsto f(y^2)$ is convex and nondecreasing on $[0,\infty)$ because the square is convex and nondecreasing there and $f$ has both properties. Its value at the added point is zero. Monotonicity followed by rowwise Jensen and the column-weight bound proves (1) with coefficient one. Pointwise coordinate restrictions attain equality, including at repeated singular values and for the positive-part tests.

On an invertible field, multiplying one positive-part term by the vacuum factor $p_0=\prod_j u_j$ gives exactly
$$
 \prod_{j\notin I\;\mathrm{positive\ quartets}}u_j\,
  \left[x_b^{2m}\prod_{i\in I}(1-u_i)-h\prod_{i\in I}u_i\right]_+ .
$$
The selected denominators have been removed before the gauge integral; unit spectator factors contribute one. The threshold for an individual pole is $u_i<x_b^2/(x_b^2+h)$ when $h>0$. Each terminal value above or at $2h$ contributes at least $h$ to the positive-part sum. On a detected kernel the same fieldwise matrix inequality applies after projecting both chiral maps off its physical row image; its original nonnegative factor $p_{\rm red}g_0x_b^{d/2}$ can then multiply it. When a kernel is missed the physical density vanishes. Finite-dimensional checks with noncommuting quaternionic contractions of unequal terminal dimensions $(3,2),(2,3),(4,3)$ agreed for every admissible degree, five positive-part thresholds including zero, and the convex power $z^{3/2}$.

I accept (1)–(3) and their stated kernel and expected-count consequences. The convex comparison controls the fine subsets that can contribute at a specified threshold. Its remaining unrestricted gauge integral is open.

Signed independently by OpenAI Codex, source_review.
