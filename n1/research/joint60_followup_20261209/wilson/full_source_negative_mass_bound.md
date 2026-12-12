# Complete ordinary-source norm at negative Wilson mass

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/wilson_construction`. Date: 9 December 2026, Asia/Shanghai.
Input main: `fc5e916a1e54ce8b706c9bd33968612c6573233f`.
Existing task: `november-majorana-source-pressure-20261201`, Issue 270;
the original full Wilson field, source ordering and thermal denominator
are unchanged. This note is separate from the already reviewed
[local scalar-mass theorem](local_mass_history_bound.md).

## 1. Exact new scope and inherited result

The original complete ordinary-source polynomial now has a pointwise
majorant at **negative uniform bare mass**, for a uniform source radius:

\[
\boxed{\displaystyle
 \|P_m(U)\|_{h^2}
 \le \frac{\operatorname{Pf}
       (C D_W(|m|+h^2;U))}{\operatorname{Pf}(C)},
 \qquad h\ge0 .}
\tag{1}
\]

Here `P_m`, its ordered coefficients `P_{m,I}`, and its exterior Hilbert
norm are exactly those in the prior
`stage35_20261124/sources/full_block_source_probe.md`, equations (1), (5)
and (8). The source row in (1) is the identity on the **entire** original
field: all `12V` original Majorana coordinates and every source subset
are retained. In the inherited radius convention,

\[
 \|P_m(U)\|_{h^2}^{2}
     =\sum_I h^{2|I|}|P_{m,I}(U)|^2 .
\tag{2}
\]

The index `I` labels an ordered subset of the complete source list, as
in that input. Odd coefficients vanish by the original fermion parity;
they are still present as zero terms. The empty coefficient is the
original normalized Pfaffian, and full source saturation has coefficient
of modulus one.

The exterior-norm identity, its nonnegative-mass real-probe majorant,
and its extension through exact kernels are **prior work**: the cited
input already proves them for every compatible full row matrix. They
are not claimed as new here. The new calculation is the uniform
negative-mass comparison in Section 3, its original signed-normalization
bound in Section 4, and the complete-row consequence in Section 5.

The earlier `conditional_density_and_full_sources.md` already controls
every fixed finite compatible source list with arbitrary bounded gauge
histories at nonnegative bare mass. Its negative-mass companion states
the separate sign-normalization and physical inverse-form gaps. This
note supplies an absolute **bare** complete-source budget in the original
signed denominator. Its volume cost remains explicit; it does not by
itself prove a uniform physical-source or critical-trajectory theorem.

## 2. Exact complete exterior identity

The real charge matrix is unitary and skew in the inherited convention,
so `|Pf(C)|=1`. Every coefficient in (2) is, up to its original ordering
sign, the Pfaffian of the complementary principal submatrix of
`C D_W(m)`, divided by `Pf(C)`. This statement follows directly from the
finite Berezin integral and uses no inverse at a singular field.

Unitary congruence of the complete complex skew matrix gives the exact
sum of squared Pfaffian minors. Equivalently, take the inherited identity
in the cited input's equation (8) with its full identity source row and
multiply out the vacuum factor. The result is

\[
\boxed{\displaystyle
 \|P_m(U)\|_{h^2}^{4}
       =\det\!\left(D_W(m)^\dagger D_W(m)+h^4\mathbf1\right).}
\tag{3}
\]

The powers in (3) matter: the sum in (2) is the square root of the
displayed determinant; the norm itself is its fourth root. Each skew
singular value has multiplicity two. The complete exterior Hilbert norm
is invariant under the full unitary change of coordinates, and its
generating product contains every exterior degree. This proves (3)
without removing any spinor, color, source or kernel direction.

One can also first check (3) where the full matrix is invertible using
the cited identity and then pass to all matrices: the left side before
the fourth root and the right side are continuous polynomials in matrix
entries and their complex conjugates. This extension includes the
empty and saturated coefficients at every vacuum-zero field.

## 3. The negative-mass matrix comparison

The original zero-mass operator has nonnegative real part,

\[
 \operatorname{Re}D_W(0)
 =\frac12\sum_{\mu=0}^{3}(T_\mu-1)^\dagger(T_\mu-1)\ge0,
 \qquad D_W(m)=D_W(0)+m\mathbf1.
\tag{4}
\]

For **every real uniform mass** and every `h>=0`, direct multiplication
of these full matrices gives

\[
\begin{aligned}
 &D_W(|m|+h^2)^\dagger D_W(|m|+h^2)
       -D_W(m)^\dagger D_W(m)-h^4\mathbf1\\
 &\qquad=
 2\bigl(|m|+h^2-m\bigr)\operatorname{Re}D_W(0)
       +2|m|h^2\mathbf1\ge0 .
\end{aligned}
\tag{5}
\]

For negative mass the first multiplier is `2(2|m|+h^2)`.
Both matrices compared in (5) are positive semidefinite. Eigenvalue
monotonicity therefore compares their determinants. The mass on the
first line is nonnegative, so its normalized Pfaffian has the inherited
nonnegative orientation. The determinant of `D_W(|m|+h^2)` is that
Pfaffian squared; the determinant of its positive squared modulus
`D_W(|m|+h^2)^dagger D_W(|m|+h^2)` is that Pfaffian to the fourth power.
Taking the fourth root in (3) proves (1), including the limiting case
`m=h=0`.

This derivation specifically uses a uniform scalar mass and a uniform
source radius. Arbitrary site radii at nonnegative mass follow from the
prior positive-probe theorem. The negative-mass proof here does not assert
the same local-profile majorant: the positive congruence for a varying
radius does not preserve the simple scalar commutation in (5).

## 4. Original signed-normalization and complete coefficient sum

For `m>-1`, the original thermal partition is strictly positive. The
already established comparison
`0<=partial_m log Z_m<=6V/(1+m)` therefore gives, using (1),

\[
\boxed{\displaystyle
 \frac1{Z_m}\int dU\,e^{-\beta E(U)}\|P_m(U)\|_{h^2}
 \le \frac{Z_{|m|+h^2}}{Z_m}
 \le\left(\frac{1+|m|+h^2}{1+m}\right)^{6V}.}
\tag{6}
\]

The gauge energy and its normalization are those in the adjacent scalar
source note. The numerator and denominator in (6) are the original
Wilson gauge integrals with one adjoint Majorana field. No absolute
Pfaffian denominator replaces `Z_m`.

On the prescribed negative tube, the adjacent scalar theorem proves

\[
\begin{gathered}
 -\frac1{12V}\le m\le0,\\
 \frac1{Z_m}\int dU\,e^{-\beta E(U)}\|P_m(U)\|_{h^2}
 <3\left(1+\frac{h^2}{1+|m|}\right)^{6V}.
\end{gathered}
\tag{7}
\]

Its proof of the constant three is an exact logarithmic inequality,
valid at every finite volume. At zero source radius, (6) recovers the
absolute-Pfaffian sign budget.

There is also a complete exterior coefficient **sum** bound. Apply
Cauchy–Schwarz to all subsets in the fixed original source basis, using
any positive auxiliary radius `t`:

\[
 \sum_I h^{|I|}|P_{m,I}(U)|
 \le (1+t^2)^{6V}\|P_m(U)\|_{(h/t)^2} .
\tag{8}
\]

The factor is the square root of the complete product
`product_(12V coordinates)(1+t^2)`. Including the zero odd terms
preserves the upper bound. Combining (8) and (6) gives

\[
 \frac1{Z_m}\int dU\,e^{-\beta E(U)}
       \sum_I h^{|I|}|P_{m,I}(U)|
 \le\left[
 \frac{(1+t^2)(1+|m|+h^2/t^2)}{1+m}\right]^{6V}.
\tag{9}
\]

For `h>0`, its minimum is attained at
`t^2=h/sqrt(1+|m|)`. Substitution, with the continuous extension to
`h=0`, proves

\[
\boxed{\displaystyle
 \frac1{Z_m}\int dU\,e^{-\beta E(U)}
       \sum_I h^{|I|}|P_{m,I}(U)|
 \le\left(\frac{1+|m|}{1+m}\right)^{6V}
       \left(1+\frac{h}{\sqrt{1+|m|}}\right)^{12V}.}
\tag{10}
\]

The first factor is less than three on the specified negative tube.
Equations (6) and (10) keep all original coefficients. They bound the
gauge integral of the absolute norm before signed cancellations.
Any bounded measurable function of the entire original gauge history
multiplies the bounds by its supremum norm. No temporal factorization
of that function is needed.

## 5. Every ordered full row coefficient, without a factorial loss

Let `F(U)` be the inherited matrix of source rows acting on the whole
original field, with any bounded dependence on the complete gauge
history. Fix an ordered `2k`-element subset of its source outputs. The
corresponding coefficient is the exact exterior contraction of these
rows with the degree-`2k` cofactor tensor of the **full** polynomial.
Cauchy–Schwarz in the exterior Hilbert space gives

\[
\begin{aligned}
 |P_{m,I}(U;F)|
 &\le\left\|\bigwedge^{2k}F_I(U)\right\|
       \left(\sum_{|J|=2k}|P_{m,J}(U;\mathbf1)|^2\right)^{1/2}\\
 &\le \|F(U)\|^{2k}h^{-2k}\|P_m(U;\mathbf1)\|_{h^2}\\
 &\le \|F(U)\|^{2k}h^{-2k}
       \frac{\operatorname{Pf}
       (C D_W(|m|+h^2;U))}{\operatorname{Pf}(C)},
 \qquad h>0 .
\end{aligned}
\tag{11}
\]

Here `F_I` retains the selected **external** coefficient's original
rows; every physical column and every complementary-Pfaffian
coefficient remains. This is an estimate of each coefficient of the
complete polynomial, not a change of the physical field or source
algebra. The exterior power is only the exact multilinear source
transformation. Its norm is the square root of the rows' Gram
determinant, bounded by the product of their singular values; hence
there is no extra factorial in (11).

The prior conditional-density source note uses the deterministic
whole-row budget `B_F`, obtained by summing its complete cube row
budgets. It gives `||F(U)||^2<=B_F` at every gauge history. With exactly
that existing budget and with `h^2=1/V`, (11) becomes

\[
\boxed{\displaystyle
 |P_{m,I}(U;F)|
 \le B_F^k V^k
       \frac{\operatorname{Pf}
         (C D_W(|m|+1/V;U))}{\operatorname{Pf}(C)}.}
\tag{12}
\]

For any measurable gauge event, integrating (12) over that event
preserves it. Its right side is therefore the corresponding probability
under the **positive shifted original law**, multiplied by the partition
ratio and `B_F^k V^k`. The law is used only to estimate the numerator;
the physical denominator stays `Z_m`. On the original negative tube,

\[
 \frac{Z_{|m|+1/V}}{Z_m}
 <3\left(1+\frac1{V(1+|m|)}\right)^{6V}
 \le3e^6 .
\tag{13}
\]

Equations (12)–(13) are useful on an exceptional gauge set whose
probability has an adequate inverse-volume bound. This note supplies
that exact cofactor step; it does not assume such an exceptional-set
probability or silently infer a physical vanishing theorem from it.

## 6. Novelty, original scope and replay

The nonnegative-mass full-source majorant is credited to
`full_block_source_probe.md`, equations (5), (8)–(11). The same-denominator
partition comparison is credited to
`team_20261124/b08/mass_convexity.md`, equation (4.2). The whole-history
nonnegative-mass source theorem and the source-row budget in (12) are
credited to `conditional_density_and_full_sources.md`, equations
(24), (28)–(32). Its companion `negative_mass_density_boundary.md`
identifies the negative-mass gaps; (5) gives a new full-cofactor
majorant in precisely that mass regime. The complete source-metric
interface and the November donor audit were checked: an integrated
fine-source estimate is not a conditional scalar lower bound, a
renormalized source-radius theorem or the donor's complete density norm.

The bound in (10) grows with the number of fine sites for a fixed
positive microscopic source radius. Original physical gluino and
current normalization, arbitrary nonuniform negative-mass source
profiles, coherent temporal routing, conditional coarse denominators
and a critical mass selection all retain their stated requirements.
No score or milestone change is requested by this bare norm theorem.

`check_full_source_negative_mass.py` enumerates every ordinary-source
cofactor on complete twelve-coordinate original Wilson fixtures,
including a genuine thermal zero-mode configuration. It checks the
determinant fourth-power identity, exact negative-mass majorant,
the retained saturated coefficient, the full exterior source
transformation, the no-factorial row bound and the rational radius
optimization. The fixtures retain four spinors and three colors.
Their finite algebra checks supplement the proof and do not evaluate
a Haar integral or establish continuum uniformity.

```sh
python3 -I -B n1/research/joint60_followup_20261209/wilson/check_full_source_negative_mass.py
```

The source manifest pins the immutable original files and the reviewed
scalar theorem used above. A separately attributed review is required
for the analytic supplier and its later physical application.
