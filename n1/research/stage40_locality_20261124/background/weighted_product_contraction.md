# Exact weighted Mayer contraction for a non-idempotent product good measure

**24 November 2026. Human operator: Li Botao. AI author: ChatGPT,
GPT-6 Astra Pro, background-locality agent.**
The coordinating agent proposed allocating good-weight powers rather
than substituting soft weights into hard indicators. The operator-
extraction agent independently supplied the safe half-power allocation
and will review this proof. This is an **abstract product-reference
lemma**, not an assertion that the actual correlated Wilson Gaussian
has already been put in this form.

Task: Issue 27, Wilson–Majorana C12/C13 interface. Input proof packet:
`87d00813a98f6242ccf32d16198f39d3de8b7e2f`.
It continues the analytic local weights in
[analytic_soft_partition.md](analytic_soft_partition.md), whose
equation (19) explains why the old hard-label identity cannot be reused.

## 1. The exact product integral

For each cell let `d mu_x` be a probability measure, let
`0 < G_x <= 1` almost everywhere, and define its exact local integrals

\[
 Z_x(t)=\int G_x^t\,d\mu_x,\qquad
 d\nu_x=\frac{G_x}{Z_x(1)}\,d\mu_x.
 \tag{1}
\]

Assume `Z_x(1)>0`. The complete even coefficient algebra, its retained
radius two, and every positive original-source radius are the ones in
the published
[connected-logarithm theorem](../../stage40_followup_20261124/extraction/one_copy_connected_logarithm.md).
Commuting marks use their complete coefficient norm. Products are
commutative in this even algebra and its norm is submultiplicative.
The probability measures `d mu_x` and good weights `G_x` are independent
of every formal mark whose coefficients are included in that norm.
They may depend on fixed real background parameters; uniformity in such
parameters means an actual pointwise supremum of the bounds below.
This theorem does not differentiate a parameter-dependent reference
measure while treating it as a fixed probability contraction.

Each interaction label `A` has a connected finite declared cell support.
There are at most `M` short labels incident to any cell, where `M` is a
fixed positive integer. Distinct labels may have the same support; the
bound counts labels, not just supports. The original Mayer factor is

\[
                         w_A=e^{V_A}-1.
 \tag{2}
\]

It is **not** multiplied by a good weight and then substituted for (2).
Its complete weighted norm is

\[
 m_A=\operatorname*{ess\,sup}
          \left(\|w_A\|_{2,\rho}
                     \prod_{x\in A}G_x^{1/(2M)}\right).
 \tag{3}
\]

All source coefficients remain in (3). Any source-free infinite values
on a measure-zero set may be omitted in the essential supremum; no
division by a vanishing physical source coefficient is used.

The exact product-reference partition is

\[
 \begin{split}
 \int\prod_xG_x\,d\mu_x\prod_Ae^{V_A}
  &=\left(\prod_xZ_x(1)\right)\Xi,\\
 \Xi&=\int\prod_xd\nu_x\prod_A(1+w_A).
 \end{split}                                                   \tag{4}
\]

Every factor in (4) is original. No idempotence is assumed.
The scalar product `prod Z_x(1)` is retained exactly.

## 2. Integrated product bound with the unused half-weight

Choose any finite set of distinct short labels. For a cell in their
union let `d_x` be the number of selected incident labels. Then
`0 <= d_x <= M`. Multiplying (3) and integrating (1) gives

\[
 \begin{split}
 \left\|\int\prod_xd\nu_x\prod_{A\ \mathrm{selected}}w_A\right\|
 &\le\left(\prod_{A\ \mathrm{selected}}m_A\right)
   \prod_{x\in\cup A}
    \frac{\int G_x^{1-d_x/(2M)}\,d\mu_x}{Z_x(1)}\\
 &\le\left(\prod_{A\ \mathrm{selected}}m_A\right)
   \prod_{x\in\cup A}\frac{Z_x(1/2)}{Z_x(1)}.
 \end{split}                                                   \tag{5}
\]

The second line follows because `1-d_x/(2M) >= 1/2` and `0<G_x<=1`.
Thus at least one half of each good weight is left in its own cell
integral. No factor has been counted as independent under the original
correlated physical law: independence here is exactly the product
assumption in (1).

Suppose, uniformly in all cell parameters,

\[
                       \frac{Z_x(1/2)}{Z_x(1)}\le e^\nu.
 \tag{6}
\]

Because `|union A| <= sum_A |A|`, (5) is bounded by

\[
                   \prod_{A\ \mathrm{selected}}e^{\nu|A|}m_A.
 \tag{7}
\]

An additional arbitrarily large family of **globally bounded** long
labels may be included. Give such a label the ordinary supremum norm,
with no good-weight allocation. Those factors add no incidence to
`d_x`. Apply (7) with `e^{nu|A|}` also assigned to their norms; this is a
conservative common bound. The finite-incidence hypothesis is required
only for labels using the weighted norm (3).

## 3. Exact connected grouping and a complete logarithm bound

Expanding the finite product in (4) and joining selected labels whose
supports intersect produces connected overlap components. The normalized
product measure factors over disjoint component supports. Consequently
the integral has the exact hard-core polymer representation obtained by
summing these **unmodified** component integrals.

Their norms are bounded by (7). Thus the two tree inductions in the
published connected-logarithm theorem apply with the effective elementary
weight `e^(nu |A|) m_A`. In particular, if

\[
 \boxed{\quad
 \sup_x\sum_{A\ni x}e^{(3b+\nu)|A|}m_A\le\frac b4,
                         \qquad b>0,
 \quad}                                                       \tag{8}
\]

then the exact logarithm in (4) has a connected representation with

\[
 \boxed{\quad
 \sup_x\sum_{P\ni x}e^{b|P|}
                      \|(\log\Xi)_P\|_{2,\rho}\le\frac b4.
 \quad}                                                       \tag{9}
\]

The scalar constant, every generated even fermion degree, and every
source/contact coefficient are present. The full logarithm of the first
line of (4) additionally contains the exact singleton sum
`sum_x log Z_x(1)`. If the reference has fixed real background arguments,
their entire support must be included wherever the corresponding cell
is integrated. This supplies real supported coefficient functions, with
their actual supremum norm. An extension to coarse Taylor coefficients
of the reference itself additionally requires a separate analytic
measure-valued coefficient bound and an inverse-normalizer bound.
Putting those arguments into the support or into (8) does not establish
that extension: derivatives of `d nu_x` would also enter (5).

For completeness, the first induction sums overlap trees with root
weight `e^(2b |A|) e^(nu |A|)m_A`; each child may be rooted at at most
`|A|` cells of the parent. Its bound by
`e^(3b |A|)e^(nu |A|)m_A` follows from (8). The second induction on the
polymer logarithm uses the same one-exponent reserve. These are exactly
the hypotheses and weights of the cited theorem, not a new cumulant
assumption inferred from pair correlations.

## 4. An explicit 732-dimensional Gaussian normalization

For the genuine product standard Gaussian on each complete cell, take
the radial good weight

\[
 G_x(\phi_x)=\exp[-(|\phi_x|^2/r^2)^k],
 \qquad \phi_x\in\mathbb R^{732},\quad k\in\mathbb N.
 \tag{10}
\]

This is an abstract auxiliary example. It is not silently identified
with the physical chordal weight after a nonlocal Gaussian change.
Its exact scalar integral is

\[
 Z_x(t)=\frac1{2^{366}365!}
       \int_0^\infty s^{365}e^{-s/2-t(s/r^2)^k}\,ds.
 \tag{11}
\]

Since `1-e^(-y) <= y` for `y>=0`, the complete Gaussian moment gives

\[
 \begin{split}
 1-Z_x(1)
 &\le\frac{\mathbb E|\phi_x|^{2k}}{r^{2k}}\\
 &=\frac{2^k\,366\cdot367\cdots(365+k)}{r^{2k}}\\
 &\le\left[\frac{2(365+k)}{r^2}\right]^k.
 \end{split}                                                   \tag{12}
\]

Choose `k>=366` and `r^2>=8k`. Then the last bracket is at most one
half, and

\[
 Z_x(1)\ge1-2^{-k},\qquad
 \frac{Z_x(1/2)}{Z_x(1)}\le\frac1{1-2^{-k}}.
 \tag{13}
\]

For the useful choice `nu=b/16`, take any integer satisfying

\[
 \boxed{\quad
 k\ge\max\left\{366,
    \left\lceil\frac{\log[1/(1-e^{-b/16})]}{\log2}\right\rceil
                       \right\},\qquad r^2\ge8k.
 \quad}                                                       \tag{14}
\]

Then the exact local normalization satisfies (6) and

\[
 Z_x(1)\ge e^{-b/16},\qquad
                    |\log Z_x(1)|\le b/16.
 \tag{15}
\]

This proves the small local normalization cost requested for the
connected bound. It is uniform in the number of cells.

## 5. Weighted factors can be small although unweighted factors are unbounded

Here is a quantitative sufficient condition inside the abstract setting.
Suppose the complete even interaction coefficient norm obeys

\[
 \|V_A(\phi)\|_{2,\rho}
       \le\varepsilon\sum_{x\in A}|\phi_x|^p,
                   \qquad 0<p<2k,
 \tag{16}
\]

on its full real domain. The submultiplicative coefficient algebra gives
`||exp(V_A)-1|| <= ||V_A|| exp(||V_A||)`.
For `t>=0`, the two elementary maxima used to allocate (10) are

\[
 \begin{split}
 \sup_{t\ge0}t^p e^{-t^{2k}/(4Mr^{2k})}
 &=r^p\left(\frac{2Mp}{ek}\right)^{p/(2k)},\\
 \sup_{t\ge0}\left[\varepsilon t^p-
                   \frac{t^{2k}}{4Mr^{2k}}\right]
 &=\left(1-\frac p{2k}\right)
    \varepsilon^{2k/(2k-p)}
           \left(\frac{2Mp}{k}r^{2k}\right)^{p/(2k-p)}.
 \end{split}                                                   \tag{17}
\]

Each equality follows by differentiating the one-variable function;
the maximizing nonzero power is respectively
`t^(2k)=(2Mp/k) r^(2k)` and
`t^(2k-p)=(2Mp/k) epsilon r^(2k)`.
Splitting the allocated exponent `1/(2M)` into two halves now proves

\[
 \begin{split}
 m_A\le{}&\varepsilon |A|r^p
                 \left(\frac{2Mp}{ek}\right)^{p/(2k)}\\
 &\times\exp\left[
 |A|\left(1-\frac p{2k}\right)
    \varepsilon^{2k/(2k-p)}
          \left(\frac{2Mp}{k}r^{2k}\right)^{p/(2k-p)}
            \right].
 \end{split}                                                   \tag{18}
\]

Thus fixed-degree polynomial remainders admit an exact small weighted
Mayer estimate on a positive interaction interval. If a scalar constant
is included in (16), keep its exact exponential; the analogous bound
has the additional factor `exp(epsilon |A|)` and the elementary term
one in the first maximum. Equation (16) must be verified globally for
an actual application; a local Taylor remainder bound alone is not
that verification.

## 6. What remains for the physical compact construction

Two distinctions prevent this lemma from being called C12 or C13.

First, the original local Gaussian has the correlated Hessian `H_0`.
After the finite polynomial change its Gaussian is a product, but the
physical chordal good factor generally depends on several transformed
cells and the original compact hard domain moves with the background.
Neither representation has yet been shown to satisfy every product
hypothesis in (1)–(4), with all exact cross-cell compensators retained.

Second, a soft bad label cannot be treated as just one more weak factor
under (1). Writing `B_x=1-G_x`, its exact density relative to the good
measure contains `B_x/G_x`. Even after the allocation in (3),

\[
 \frac{B_x}{G_x}G_x^{1/(2M)}
             =(1-G_x)G_x^{-(1-1/(2M))}
                         \longrightarrow\infty
                 \quad\hbox{as }G_x\downarrow0.
 \tag{19}
\]

Bad regions therefore still require their own complete integrated
strong-block measures, a stability estimate, and an exact joining
identity with the weak good factors. The analytic soft-weight tail in
the companion note is a useful input to that task, not a replacement
for it.

The proved result is (4)–(9), with explicit normalization (11)–(15) and
the useful weighted estimate (18), at their stated product-reference
scope. All scalar and source factors are exact. No score change is
claimed from this abstract interface alone.
