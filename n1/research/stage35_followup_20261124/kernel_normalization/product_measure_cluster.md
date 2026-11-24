# Complete coefficient integration against a product measure

**24 November 2026.** This is the elementary product-measure input used
after the complete curved Gaussian change of variables. The scalar
normalization, every exterior degree and every declared source mark remain
in the statement. Its application to the physical small-field integral is
made in `../gauge/curved_operator_extension.md`.

## 1. The precise norm and theorem

Use the common support graph specified in that application. Supports are
finite nonempty connected vertex sets. All fluctuation coordinates,
background variables and source endpoints on which a term depends are
included in its declared support. Scalar terms are assigned a nonempty
anchor support. Coefficients belong to the even part of the complete
exterior algebra, tensored with the convergent Taylor algebra for the
retained background variables and source marks. The norm is the absolute
coefficient norm with the declared radii. It is submultiplicative. Even
coefficients commute. Nothing in the proof uses positivity of an exterior
coefficient.

Let the fluctuation probability be a product of positive normalized
single-edge measures. For each connected support `Y`, let `W_Y` be an
even coefficient-valued bounded function of only the fluctuation variables
in `Y`, with the preceding complete coefficient norm and the supremum
over those fluctuation variables. Define

\[
 \epsilon=\sup_x\sum_{Y\ni x}e^{4a|Y|}\|W_Y\|,
 \qquad a>0,
 \qquad
 \epsilon\le\min\{a/16,1/16\}.                       \tag{1}
\]

Then the branch equal to zero at `W=0` of

\[
 \log\int\exp\!\left(\sum_YW_Y\right)\prod_e d\mu_e
       =\sum_{X\ {\mathrm{connected}}}L_X                         \tag{2}
\]

exists, has a complete absolutely convergent connected support
representation, and obeys the volume-independent bound

\[
 \boxed{\displaystyle
   \sup_x\sum_{X\ni x}e^{a|X|}\|L_X\|\le2\epsilon.}
                                                               \tag{3}
\]

The same statement holds at every step with the same constants. Uniformity
here means that the hypotheses (1) are the same at every step; membership
of successive physical outputs in those hypotheses is not asserted.

## 2. Grouping connected overlap families

First take finitely many nonzero interactions. Put

\[
 w_Y=e^{W_Y}-1,\qquad b_Y=e^{2a|Y|}\|w_Y\|.
                                                               \tag{4}
\]

Since `||W_Y|| <= epsilon <= 1/16`, the power series of the exponential
gives `||w_Y|| <= exp(1/16)||W_Y|| < 2||W_Y||`. Consequently

\[
 \sup_x\sum_{Y\ni x}b_Ye^{a|Y|}\le2\epsilon.                 \tag{5}
\]

Expand the finite product `prod_Y(1+w_Y)` exactly. Two interaction
supports are adjacent when they intersect. Split each selected family
into connected components of this intersection graph. The union of a
component is a connected polymer `gamma`. Different components have
disjoint supports. Their product integrals factor because the fluctuation
measure is a product. Define the polymer activity by the complete sum

\[
 z_\gamma=
 \sum_{\substack{\mathcal F\ {\mathrm{finite,nonempty}}\\
                  \mathcal F\ {\mathrm{intersection\text{-}connected}}\\
                  \bigcup_{Y\in\mathcal F}Y=\gamma}}
      \int\prod_{Y\in\mathcal F}w_Y\prod_e d\mu_e .           \tag{6}
\]

Each family in (6) contains distinct interaction labels, as required by
the exact expansion. All coordinates and coefficient supports are retained
in the union. The original integral is exactly the hard-core polymer
partition function with mutually disjoint polymers.

Here is a direct bound on (6). For a fixed root label `Y`, sum all rooted
labelled trees of overlapping interaction supports, allowing repeated
child labels to obtain an upper bound. The exponential generating
function of these trees is obtained by monotone iteration of

\[
 F(Y)=b_Y\exp\!\left(\sum_{Y':Y'\cap Y\ne\varnothing}F(Y')\right).
                                                               \tag{7}
\]

The factorial for the unordered list of children is the exponential
factor in (7). Every connected distinct family has at least one spanning
tree, so it is bounded by this tree sum after choosing a root label.
The comparison `F(Y) <= b_Y exp(a|Y|)` is preserved by the iteration:

\[
 \sum_{Y':Y'\cap Y\ne\varnothing}b_{Y'}e^{a|Y'|}
 \le |Y|\,2\epsilon\le a|Y|.                                \tag{8}
\]

For a polymer containing `x`, distinguish an interaction label containing
`x`; this only overcounts. Also `|gamma| <= sum_{Y in F}|Y|`.
Equations (5)--(8) give

\[
 \boxed{\displaystyle
 \sup_x\sum_{\gamma\ni x}e^{2a|\gamma|}\|z_\gamma\|
       \le2\epsilon.}                                        \tag{9}
\]

Integration has operator norm at most one in all these estimates because
each `mu_e` is positive and normalized. No division by a field-dependent
scalar partition function has been inserted.

## 3. The logarithm, including its vacuum coefficient

Expand the hard-core logarithm in ordered tuples of polymers. Its
connected coefficient is the sum over connected graphs with edge factor
minus one for intersecting polymers and zero otherwise. The Penrose
identity partitions the connected graphs into intervals indexed by
spanning trees. For these hard-core edge factors it implies

\[
 \left|\sum_{G\ {\mathrm{connected}}}\prod_{\{i,j\}\in G}
              (-\mathbf1_{\gamma_i\cap\gamma_j\ne\varnothing})
       \right|
 \le\sum_{T\ {\mathrm{tree}}}\prod_{\{i,j\}\in T}
              \mathbf1_{\gamma_i\cap\gamma_j\ne\varnothing}.
                                                               \tag{10}
\]

This finite combinatorial statement, and the resulting rooted-tree
criterion, are stated and proved in Fernandez and Procacci,
*Cluster expansion for abstract polymer models. New bounds from an old
approach*, [arXiv:math-ph/0605041](https://arxiv.org/pdf/math-ph/0605041),
Propositions 5, 7 and 8. Equation (10) is applied to scalar absolute
coefficient norms; the coefficients themselves remain in the full even
exterior algebra.

For completeness, set `rho_gamma = exp(a|gamma|)||z_gamma||`. Apply the
same rooted-tree iteration as (7) to polymer labels. Its comparison
function is `rho_gamma exp(a|gamma|)`, since (9) gives

\[
 \sum_{\gamma':\gamma'\cap\gamma\ne\varnothing}
       \rho_{\gamma'}e^{a|\gamma'|}
 \le 2\epsilon|\gamma|\le a|\gamma|.                        \tag{11}
\]

Assign each connected logarithm term to the union of its polymer supports.
Distinguishing a polymer that contains the fixed point `x` changes the
logarithm's `1/n!` into an upper bound with `1/(n-1)!`. Equations
(10)--(11) therefore bound its complete rooted norm by

\[
 \sum_{\gamma\ni x}\rho_\gamma e^{a|\gamma|}
       \le2\epsilon,                                         \tag{12}
\]

which proves (3). Empty exterior degree is included throughout. In
particular, a scalar vacuum contribution is not discarded from the
logarithm. Absolute convergence permits every finite-support and Taylor
coefficient sum, the product integration, and the logarithm series to be
interchanged. Passing from finitely many interaction labels to an
absolutely summable family uses these same bounds and gives (2). The
analytic branch is fixed by multiplying all `W_Y` by a complex parameter
near zero and using the convergent series to continue to one; its
exponential equals the exact finite-volume integral.

## 4. The exact Gaussian-ball normalization in the application

After the full change of variables `u=u_*+g H_*^{-1/2} phi`, every
nonforest link has all three real color coordinates, and its declared
fluctuation domain is the Euclidean ball of radius `R=g^(-1/8)`. Put

\[
 p_R=(2\pi)^{-3/2}\int_{|\phi|\le R}
                            e^{-|\phi|^2/2}\,d^3\phi>0,
 \qquad
 d\mu_R(\phi)=
 \frac{\mathbf1_{|\phi|\le R}e^{-|\phi|^2/2}\,d^3\phi}
      {(2\pi)^{3/2}p_R} .                                    \tag{13}
\]

For `N_f` complete nonforest links the unnormalized Gaussian integral is
exactly `(2pi)^(3N_f/2) p_R^(N_f)` times the normalized product integral.
Its scalar factor, the full coordinate Jacobian
`g^(3N_f) det(H_*^(-1/2))`, the Haar Jacobian at the stationary mean,
the classical action there, and the complete Majorana scalar Pfaffian
are all retained separately in the exact assembled formula. Equation (3)
bounds the remaining full logarithm. There is no infinite-radius limit
and no omitted fluctuation coordinate.

The application also retains the exact forest variables. With the frame
at each cell root fixed, there are eighty independent nonroot SU(2) Haar
variables per cell. The simultaneous gauge and Majorana change of
variables makes the reference action, kernel, complete stationary
Hessian, lifted Majorana reference and retained-field-only Gaussian
independent of these forest variables. Their normalized Haar measures
are included in the same product measure as (13). Several independent
variables may share one graph site; this does not change the proof.
Every declared support includes every forest variable used by its term.

For an original gauge-dependent source, its central source Gaussian can
still depend on those forest variables. All of its mixed retained/source
and source/source terms therefore belong to the interaction in (1).
The assembled theorem supplies a positive source-radius choice which
makes their complete connected coefficient norm satisfy its stated
smallness budget. The theorem is then applied once to the joint product
of Gaussian-ball and forest-Haar measures. Thus (3) controls the logarithm
**after** the required forest integration. A supremum over forest
parameters followed by Haar contraction alone would bound the density
norm, but would not prove this connected logarithm statement.

Optional root-frame choices are coordinate or norm parameters in this
statement. No additional root integration is inserted into the physical
blocking identity. All original source coefficients are recovered from
the complete analytic polynomial on the retained positive source radii.

## 5. Scope

This lemma proves the complete local integration estimate once (1) is
verified. It does not estimate the complement of the declared Gaussian
ball image, compare a positive auxiliary partition function with a signed
physical partition function, tune the gluino mass, or prove that the
output is a valid next input. Those are separate ledger obligations.
