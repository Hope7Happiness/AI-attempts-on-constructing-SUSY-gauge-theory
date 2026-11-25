# Independent review of the complete product-measure cluster theorem

**24 November 2026. Verdict: the theorem and its stated complete-coefficient
scope pass.**

Reviewed proof:
[product_measure_cluster.md](../kernel_normalization/product_measure_cluster.md).
The primary combinatorial source was also opened and checked:
Fernandez--Procacci,
[arXiv:math-ph/0605041](https://arxiv.org/pdf/math-ph/0605041),
Propositions 5, 7 and 8, particularly equations (4.3), (4.4), (4.22) and
(4.29). The application uses their hard-core graph identity after taking
scalar absolute coefficient norms. It does not assume positivity of
Grassmann coefficients.

## 1. Exact grouping into overlapping supports

The coefficient algebra is the even part of the full exterior algebra,
tensored with the declared convergent Taylor algebra. It is commutative
and its absolute coefficient norm is submultiplicative. These are the
properties required by the product expansion.

For each original support, the exponential is kept exactly:

\[
 w_Y=e^{W_Y}-1,
 \qquad \|w_Y\|\le e^{1/16}\|W_Y\|<2\|W_Y\|.
\]

The identity `prod_Y(1+w_Y)` selects distinct original interaction labels.
Splitting a selected family into its intersection-connected components
gives disjoint support unions. Product integration factorizes between
those disjoint unions. This proves the stated hard-core polymer identity,
without dividing by any interacting or field-dependent scalar integral.

For the first tree sum, the weight

\[
 b_Y=e^{2a|Y|}\|w_Y\|
\]

satisfies

\[
 \sup_x\sum_{Y\ni x}b_Ye^{a|Y|}
 \le2\sup_x\sum_{Y\ni x}e^{4a|Y|}\|W_Y\|
 =2\epsilon.
\]

The unused exponent is a reserve. At a fixed root label, a connected
distinct family has at least one spanning tree. Allowing repeated child
labels increases the positive majorant. The exponential tree recursion
has a comparison function because

\[
 \sum_{Y':Y'\cap Y\ne\varnothing}b_{Y'}e^{a|Y'|}
 \le2\epsilon|Y|
 \le\frac a8|Y|<a|Y|.
\]

Selecting a root label containing a fixed site only overcounts. The
factorials for unordered children give the usual labelled-tree
exponential generating function; no additional factorial or volume
factor is missing. Hence the complete polymer activity norm satisfies

\[
 \sup_x\sum_{\gamma\ni x}e^{2a|\gamma|}\|z_\gamma\|
 \le2\epsilon.
\]

## 2. The full logarithm and its branch

The finite hard-core Ursell coefficient is the sum of `(-1)^(number of
edges)` over connected incompatibility graphs. The primary Penrose
identity partitions those graphs by spanning trees. With hard-core edge
factors zero or minus one, its absolute value is bounded by the sum over
the compatible spanning trees of the incompatibility graph. Repeated
polymer labels are self-incompatible, as required in the logarithm.

Set `rho_gamma=exp(a |gamma|)||z_gamma||`. The same monotone tree
recursion applies a second time, since

\[
 \sum_{\gamma':\gamma'\cap\gamma\ne\varnothing}
       \rho_{\gamma'}e^{a|\gamma'|}
 \le2\epsilon|\gamma|<a|\gamma|.
\]

Distinguishing a polymer containing the requested root changes the
logarithm factor `1/n!` into an upper bound with `1/(n-1)!`.
The resulting pinned tree bound is precisely

\[
 \boxed{\sup_x\sum_{X\ni x}e^{a|X|}\|L_X\|\le2\epsilon.}
\]

The support assigned to each term is the connected union of its complete
polymer supports, including background variables and source endpoints.
The proof includes exterior degree zero. Scalar terms have nonempty
anchor supports, so the statement really controls their local logarithm
and does not discard the vacuum coefficient.

The absolutely convergent series fixes the logarithm branch by its value
zero at vanishing interaction. Its exponential equals the original
finite-volume integral. The same bound permits the limit from finite
interaction lists to their absolutely summable support representation.
All constants are independent of the number of lattice sites and the step.

## 3. Gaussian balls and exact scalar factors

The application uses a genuinely normalized positive measure on each
three-component ball. Its exact probability is

\[
 p_R=(2\pi)^{-3/2}\int_{|\phi|\le R}e^{-|\phi|^2/2}d^3\phi
 =\operatorname{erf}(R/\sqrt2)
       -\sqrt{2/\pi}R e^{-R^2/2}>0.
\]

For all `N_f` complete nonforest links, the unnormalized Gaussian
integral contributes exactly

\[
 (2\pi)^{3N_f/2}p_R^{N_f}.
\]

This scalar is separate from the normalized product expectation and
remains in the assembled output. The complete coordinate determinant,
Haar Jacobian, classical action and Majorana Pfaffian also remain.
No infinite-radius limit or physical-source normalization is substituted
for any of these factors.

The final application includes the eighty independent nonroot forest
Haar variables per cell in this same product measure. Their measures are
positive and normalized, so every step of the reviewed proof is unchanged.
The root frame is fixed; there is no added root-group average. Supports
include every forest variable used by a term. The orbit-dependent central
source cross and contact polynomials are included in the interaction with
the assembly's explicit positive source-radius bound. Consequently the
proved logarithm is the logarithm after the required forest integration,
not merely a bound before an uncontrolled mixture of source factors.

The lemma proves the bounded connected remainder after the full Gaussian
change of coordinates. Its application still requires the actual
interaction bound, complete source norms and connected dependence of
that change of coordinates. Those interfaces are audited in
[curved_operator_independent_review.md](curved_operator_independent_review.md).
