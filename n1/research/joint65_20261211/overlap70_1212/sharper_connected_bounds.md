# Sharper full second-Majorana connected estimates

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, internal agent
`/root/overlap_closure`. Date: 12 December 2026, Asia/Shanghai.
Workstream: Issue #305, with the existing C15/C18 interface to #134.
Research main: `c1b58a6cf1d92f5b176565be6fc568571f6b93ce`.
Proof input: PR #435 at `9b2faaf4835d8e80af18b9ccff9b619441ff99c7`.
The unchanged physical fields, normalization, Gaussian reference, complete
mixed/contact terms and source radii are those of
`second_connected_and_local_dependencies.md`, Sections 1–1.3, and
`second_marked_reweighting_and_dependency_algebra.md`, Sections 1–2.
This continuation changes their numerical majorants, not their physical scope.
It requires a distinct review before research acceptance.

## 1. The exact tree count

Keep the input notation `epsilon`, `J`, and the translated rooted norm `E`.
The input translation estimate is `E <= 2 epsilon`. The Gram estimate and
every contraction sign remain those of the original complete Gaussian.
For `n >= 2`, the exact labeled-tree incidence sum is

\[
\sum_{\mathcal T}\prod_v k_v!
=(n-2)!\binom{3n-3}{n-2}.
\]

There are `n` choices for a root in a translated interaction support and
`n-1` choices for a root in a connecting covariance path. Their separate
row and path costs are bounded by the same original `J`. Division by the
logarithm factorial `n!` therefore gives the complete positive majorant

\[
E+\sum_{n=2}^{\infty}
 \frac{2n-1}{n(n-1)}\binom{3n-3}{n-2}J^{n-1}E^n .             \tag{1}
\]

The path-root contribution is essential. For two vertices its coefficient
is `1/2`, in addition to the vertex-root coefficient `1`; discarding that
contribution would give the incorrect coefficient `1` instead of `3/2`.
Scalar coefficients have the same interaction support and are included.

To sum (1), let `t` be the dimensionless planted-tree sum. A planted vertex
with `k` children has degree `k+1`, so its factorial divided by the child
permutation factorial is `(k+1)!/k! = k+1`. Consequently its exact formal
recursion and the two root contributions are

\[
t=JE\sum_{k=0}^{\infty}(k+1)t^k=\frac{JE}{(1-t)^2},
\]
\[
\text{vertex-root sum}=\frac{E}{1-t},\qquad
\text{edge-root sum}=\frac{t^2}{2J}.
\]

The factor `1/2` forgets the orientation of the distinguished edge. It is
already present in the labeled `1/n!` formula. Combining the two terms,

\[
\boxed{\displaystyle
E+\sum_{n=2}^{\infty}
 \frac{2n-1}{n(n-1)}\binom{3n-3}{n-2}J^{n-1}E^n
=\frac{t-t^2/2}{J},\qquad JE=t(1-t)^2 .}                    \tag{2}
\]

For `0 <= JE < 4/27`, take the least nonnegative root, which lies in
`0 <= t < 1/3`. Iterating the displayed planted recursion from zero is
increasing and bounded by this root. Thus it sums all positive trees.
The derivative of `t(1-t)^2` is `(1-t)(1-3t)`, so this is precisely the
branch with a positive derivative. No physical configuration or source
coefficient is selected by this auxiliary tree enumeration.

The complete rooted series obeys

\[
\frac{(t-t^2/2)/J}{E}
=\frac{1-t/2}{(1-t)^2}\le\frac{15}{8},
\]

because the derivative of the middle expression is
`(3-t)/(2(1-t)^3)`, positive on this interval. Therefore the full actual
conditional Gaussian logarithm has the stronger sufficient estimate

\[
\boxed{\displaystyle
27J\epsilon<2
\quad\Longrightarrow\quad
\|W\|\le\frac{15}{4}\epsilon .}                            \tag{3}
\]

Absolute convergence on a parameter disk strictly larger than one follows
from the strict inequality. As in the input proof, exponentiating the
convergent connected series recovers the exact finite Berezin integral
and fixes its nonzero scalar branch. The inherited scalar and Gaussian
mixed/contact terms are still added separately, exactly as prescribed.

Under the input paper's original assumption
`16 J epsilon <= 1/2`, one has `JE <= 1/16`. The exact comparison

\[
\frac1{16}=\frac{108}{1728}
<\frac{121}{1728}=\frac1{12}\left(1-\frac1{12}\right)^2
\]

implies `t < 1/12`; hence an even smaller constant is valid there:

\[
\boxed{\displaystyle
\|W\|\le\frac{276}{121}\epsilon .}                          \tag{4}
\]

This follows from `(1-1/24)/(1-1/12)^2 = 138/121` and `E <= 2 epsilon`.

## 2. Every prescribed finite real jet

Keep the exact fixed-reference Gaussian identity from the marked input:

\[
W(z)=\log E_0e^{P+I_0}-\log E_0e^P .
\]

The difference cancels all trees having only `P` vertices. With
`E=2(epsilon+p)` and `E_I=2 epsilon`, the ordered telescoping identity
bounds an `n`-vertex term by `n E_I E^(n-1)` times its unchanged tree
coefficient. This argument does not require the distinguished interaction
to contain the root; every vertex and path-root choice is already in (1).
Differentiating the positive majorant (2) with respect to `E` gives exactly

\[
\frac{d}{dE}\frac{t-t^2/2}{J}
=\frac{(1-t)/J}{(1-t)(1-3t)/J}
=\frac1{1-3t}.
\]

At the original marked smallness `16 J(epsilon+p) <= 1/2`, the same
`JE <= 1/16` comparison gives `t < 1/12`. Thus every retained Grassmann
degree, every original source degree and all real marks through the
prescribed order are bounded together by

\[
\boxed{\displaystyle
\|W\|_{\le k,\rho,a}\le\frac{4}{3}E_I
=\frac{8}{3}\epsilon .}                                   \tag{5}
\]

The original factorial-normalized derivative extraction consequently gives
`(8 epsilon/3) n! rho^(-n)` for each summed-root order `n <= k`, or the
corresponding factorial product for a specified multiindex. The original
positive-mark radius selection and enlarged retained radius still apply.
No analyticity of the smooth collar has been assumed.

## 3. Scope and acceptance

Equations (3)–(5) strengthen the fixed intrinsic-background integration
supplier for the actual overlap second lifted covariance. The Wilson
application retains its separate hypothesis on the complete hard-law
small interaction input. The argument never replaces the gauge-integrated
quadratic by a microscopic free matrix and never changes the physical
source coefficients to obtain smallness.

These estimates do not produce the missing full quantum finite-dependency
representation, local compact-complement suppression, physically normalized
critical source ratios, or an arbitrarily deep common trajectory. In the
unchanged ledger, C14 and C15 therefore remain partial. B03 and B07 also
retain their independent joint reflected-form obligation. No canonical
credit or nondefault grade is requested.

## 4. Exact replay

`check_connected_constants.py` independently enumerates all labeled trees
through eight vertices by Prüfer words and checks both root counts. A
separate exact formal recursion checks the planted sum, (2), its derivative,
and the displayed rational bounds through order 24. The test also rejects
omitting the path-root contribution. These finite checks support the
combinatorics; the convergence argument is the analytic proof above.

