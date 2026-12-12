# Complete local scalar-source lower comparison in the original Wilson measure

Human operator: Li Botao (李博滔). Author: ChatGPT GPT-6 Astra Pro,
internal agent /root/wilson_research. Date: 11 December 2026, Asia/Shanghai.
Input main: 9190bc865d835b542d7673c72288c693a22b77cb.
Route: Wilson–Majorana. Existing task: november-majorana-source-pressure-20261201,
Issue #270, read live with owner lbotao399-stack; interfaces C14 and C18.
Output scope: n1/research/joint65_20261211/wilson/.
First missing estimate addressed: a lower, original-denominator normalization
for complete local scalar sources, including full onsite saturation, and
the resulting integrated coupling-energy difference.

The previous local scalar-source theorem gives an upper normalization
bound. The new result supplies its local lower counterpart before the
gauge integral. It then bounds the difference of the two original energy
expectations integrated in coupling. Ordinary gluino and current
coefficients outside this scalar-source family retain their previous gaps.

## 1. Original objects and statement

Use exactly the complete Wilson matrix, charge matrix C, normalized
Pfaffian P, original partition Z, independent scalar shifts delta_y,
nonnegative source radii r_y and coefficient convention of
[the local mass-history theorem](../../joint60_followup_20261209/wilson/local_mass_history_bound.md),
equations (3)–(11). The site degree is six because all twelve original
Majorana generators at that site remain. All four spinor and three
adjoint-color entries, periodic spatial shifts, the antiperiodic temporal
seam, original Wilson gauge weight, and temporal holonomy are retained.

Throughout this note the scalar mass profile is nonnegative. In the
notation m+delta, m is a uniform nonnegative mass and every delta_y is
nonnegative. The positive profile r changes the original action by the
full scalar mass insertion, without changing the gauge law or the
canonical Berezin normalization.

The pointwise new inequality is

\[
\boxed{\displaystyle
 P_{m+\delta+r}(U)\ \ge\
 P_{m+\delta}(U)
 \prod_y\left(1+\frac{r_y}{8+m+\delta_y}\right)^6 .}
\tag{1}
\]

Every gauge configuration, including a zero of the unperturbed Pfaffian,
is covered. Only sites with r_y nonzero contribute a factor. This
inequality does not infer lower bounds for every intermediate coefficient
of a multivariable polynomial.

For a uniform baseline, integrate (1) with the unchanged original gauge
weight. Combine it with the established upper local-source comparison,
equation (14) of
[the complete physical local-mass theorem](../../team_20261124/c14/canonical_source_metric_20261125/continuation/bilocal_sources/input/pr93_local_mass_sources.md).
The complete result is

\[
\boxed{\displaystyle
 \prod_y\left(1+\frac{r_y}{8+m}\right)^6
 \ \le\ \frac{Z(m+r;\beta)}{Z(m;\beta)}
 \ \le\ \prod_y\left(1+\frac{r_y}{1+m}\right)^6 ,
 \qquad m\ge0,\quad r_y\ge0 .}
\tag{2}
\]

The notation Z(m;beta) only displays the original coupling argument of
the existing Z(m). The constants in (2) are independent of the total
volume, positive coupling, location and temporal separation of the
marked sites. The full scalar-source polynomial, with every allowed
degree, is evaluated on the middle expression.

Every original local scalar-source coefficient has the two-sided
normalization bound

\[
\boxed{\displaystyle
 \prod_y {6\choose k_y}(8+m)^{-k_y}
 \ \le\
 \frac{[\prod_y\delta_y^{k_y}]Z(m+\delta;\beta)}{Z(m;\beta)}
 \ \le\ \prod_y {6\choose k_y}(1+m)^{-k_y},
 \quad 0\le k_y\le6.}
\tag{3a}
\]

The separate reciprocal-polynomial proof in Section 4 supplies this
coefficientwise statement. In particular, at s distinct marked sites,
the coefficient of full onsite saturation satisfies

\[
\boxed{\displaystyle
 (8+m)^{-6s}
 \ \le\
 \frac{[\prod_{y\ {\rm marked}}\delta_y^6]Z(m+\delta;\beta)}
      {Z(m;\beta)}
 \ \le\ (1+m)^{-6s}.}
\tag{3}
\]

The coefficient notation includes the factorials from the original
source exponential. Section 4 also gives a direct highest-degree limit
for (3), independent of the reciprocal-polynomial extension.

## 2. Complete hopping contraction

The source's unitary covariant shifts T_mu include their original
temporal seam, commute with the full spin matrices, and satisfy
T_mu^\dagger T_mu=I. The exact Wilson formula is

\[
4I-D_W(0)=
 \sum_{\mu=0}^{3}
 \left\{\frac{T_\mu+T_\mu^\dagger}{2}
   -\gamma_\mu\frac{T_\mu-T_\mu^\dagger}{2}\right\}.
\tag{4}
\]

The full Clifford relation gamma_mu squared equals I, and each gamma_mu
is Hermitian. For each bracket in (4), write out its product with its
adjoint. The two cross terms cancel, while the remaining terms give

\[
\begin{aligned}
&\left\{\frac{T_\mu+T_\mu^\dagger}{2}
   -\gamma_\mu\frac{T_\mu-T_\mu^\dagger}{2}\right\}^{\dagger}
 \left\{\frac{T_\mu+T_\mu^\dagger}{2}
   -\gamma_\mu\frac{T_\mu-T_\mu^\dagger}{2}\right\}\\
&\qquad=
 \left(\frac{T_\mu+T_\mu^\dagger}{2}\right)^2
 -\left(\frac{T_\mu-T_\mu^\dagger}{2}\right)^2=I.
\end{aligned}
\tag{5}
\]

Thus every bracket is unitary on the entire field space, and

\[
\|4I-D_W(0)\|\le4.
\tag{6}
\]

No normality of D_W(0) is used.

For any full field vectors v and w, nonnegativity of the scalar profile
m+delta and (6) give the complete weighted Cauchy calculation

\[
\begin{aligned}
&\left|\left\langle v,
 [\,8I-2D_W(0)-m-\delta\,]w\right\rangle\right|\\
&\quad\le
 8\|v\|\,\|w\|
 +\|(m+\delta)^{1/2}v\|\,\|(m+\delta)^{1/2}w\|\\
&\quad\le
 \bigl(8\|v\|^2+\langle v,(m+\delta)v\rangle\bigr)^{1/2}
 \bigl(8\|w\|^2+\langle w,(m+\delta)w\rangle\bigr)^{1/2}.
\end{aligned}
\tag{7}
\]

Consequently the following full weighted matrix is a contraction:

\[
\left\|
 (8I+m+\delta)^{-1/2}
 [\,8I-2D_W(0)-m-\delta\,]
 (8I+m+\delta)^{-1/2}
\right\|\le1.
\tag{8}
\]

The scalar profile need not commute with any covariant shift. That is
why the weighted estimate (7) is used.

## 3. A local inverse lower bound without a Dirac gap

Multiply the contraction inequality (8) by its positive weights.
Since

\[
8I-2D_W(0)-m-\delta
  =(8I+m+\delta)-2D_W(m+\delta),
\]

expanding both sides gives

\[
\begin{aligned}
&[\,8I-2D_W(0)-m-\delta\,]^\dagger
  (8I+m+\delta)^{-1}
 [\,8I-2D_W(0)-m-\delta\,]
 \le 8I+m+\delta,\\
&\operatorname{Re}D_W(m+\delta)
 \ge
 D_W(m+\delta)^\dagger
 (8I+m+\delta)^{-1}D_W(m+\delta).
\end{aligned}
\tag{9}
\]

Here the real part is the Hermitian part, as in the imported accretivity
identity. First give every site a strictly positive mass. Accretivity
then makes the full matrix invertible. Congruence of (9) by the full
inverse gives

\[
\boxed{\displaystyle
 \operatorname{Re}D_W(m+\delta)^{-1}
 \ge (8I+m+\delta)^{-1}.}
\tag{10}
\]

This is a lower bound on the Hermitian inverse form, rather than an
upper bound on the inverse norm. It does not assert a positive
volume-independent Dirac gap at zero mass.

At a given site, differentiation of the full normalized Pfaffian gives

\[
\begin{aligned}
\frac{\partial}{\partial\delta_y}\log P_{m+\delta}(U)
 &=\frac12\operatorname{Re}
       \operatorname{Tr}_{\mathrm{spin,color}}
                    [D_W(m+\delta)^{-1}]_{yy}\\
 &\ge\frac12\,\frac{12}{8+m+\delta_y}
   =\frac6{8+m+\delta_y}.
\end{aligned}
\tag{11}
\]

The trace retains the complete spinor and color block. It is not a
selection of a spin or color direction. Positivity and the original
orientation of P at positive profiles follow from the imported
charge-compatible accretive Pfaffian theorem.

Integrate (11) along the actual scalar profile m+delta+t r, with
0<=t<=1. Each derivative occurs with its nonnegative multiplier r_y:

\[
\begin{aligned}
\log\frac{P_{m+\delta+r}(U)}{P_{m+\delta}(U)}
&\ge
 \sum_y\int_0^1\frac{6r_y}{8+m+\delta_y+t r_y}\,dt\\
&=6\sum_y\log\left(1+\frac{r_y}{8+m+\delta_y}\right).
\end{aligned}
\tag{12}
\]

Exponentiation proves (1) for strictly positive profiles. For a
nonnegative profile add the same positive scalar epsilon at every
site and let epsilon decrease to zero. Both Pfaffians are finite
polynomials and the product in (1) is continuous. Thus (1) persists at
every original field, including exact kernels. No zero Pfaffian is
divided out in this limiting statement.

## 4. Every scalar coefficient and the original source normalization

At an invertible nonnegative profile, (10) shows that the full matrix

\[
 D_W(m+\delta)^{-1}-(8I+m+\delta)^{-1}
\tag{13a}
\]

is accretive. The inverse and the subtracted scalar multiplication both
preserve the original charge relation and gamma-five Hermiticity.
Apply the scalar-polynomial argument in Sections 3–4 of the imported
local mass-history theorem to this full matrix. That argument uses
exactly those three properties, and does not require a hopping form.
Writing z_y for the scalar source variables in that auxiliary polynomial,
every coefficient of

\[
 \frac{\operatorname{Pf}\!\left(
 C[\,D_W(m+\delta)^{-1}-(8I+m+\delta)^{-1}+z\,]\right)}
      {\operatorname{Pf}(C)}
\tag{13b}
\]

is nonnegative, the degree at each site is at most six, and the
coefficient of the complete monomial product_y z_y^6 is exactly one.
The proof is the same right-half-plane nonvanishing and real-coefficient
argument, applied to (13a); this is a new application of that prior
lemma, not a new lemma assumed without proof.

The exact reciprocal identity for strictly positive r_y is

\[
\boxed{\displaystyle
 \frac{P_{m+\delta+r}(U)}{P_{m+\delta}(U)}
 =\left(\prod_y r_y^6\right)
 \frac{\operatorname{Pf}\!\left(
    C[\,D_W(m+\delta)^{-1}+r^{-1}\,]\right)}
      {\operatorname{Pf}(C)}.}
\tag{13c}
\]

Indeed, the squares of both sides equal
det(I+D_W(m+delta)^(-1)r). The determinant identity uses the entire
matrix and does not require the profile r to commute with the Wilson
operator. Both Pfaffian expressions are positive on the positive
profiles, fixing the same square-root sign.

Substitute z_y=(8+m+delta_y)^(-1)+r_y^(-1) into (13b), and multiply
by product_y r_y^6. Each nonnegative monomial coefficient multiplies

\[
 \left(\prod_y r_y^6\right)
 \prod_y\left(\frac1{8+m+\delta_y}+\frac1{r_y}\right)^{k_y}
 =\prod_y r_y^{6-k_y}
          \left(1+\frac{r_y}{8+m+\delta_y}\right)^{k_y}.
\tag{13d}
\]

Every exponent is nonnegative because k_y<=6. Thus each resulting
polynomial has nonnegative coefficients. The complete leading monomial
of (13b), whose coefficient is one, contributes exactly the product
in (1). All the other monomials add polynomials with nonnegative
coefficients. The reciprocal identity therefore proves

\[
\boxed{\displaystyle
 [\prod_y r_y^{k_y}]P_{m+\delta+r}(U)
 \ge P_{m+\delta}(U)
           \prod_y{6\choose k_y}(8+m+\delta_y)^{-k_y}.}
\tag{13e}
\]

The identity was derived with all radii positive; it is an equality
of finite polynomials after (13d), so its coefficient conclusion
includes zero radii and any marked support. At a singular baseline,
add epsilon to every mass and take epsilon down to zero in (13e).
The coefficient polynomials and the displayed lower bound are continuous.
This covers zero-mode backgrounds without dividing by their Pfaffian.

At a uniform baseline, integration of (13e), together with the existing
upper scalar-coefficient theorem, proves (3a). Any nonnegative bounded
whole-history gauge function can multiply (13e) before integration.
Thus every stated lower coefficient comparison also holds with that
spectator; no time factorization is required.

### Direct saturation limit

In (1), take the same r>0 on s fixed distinct sites and zero elsewhere.
Divide by r^(6s), and send r to positive infinity. The degree in each
marked site's scalar shift is at most six. Hence the leading term of
total degree 6s is uniquely the monomial with degree six at every
marked site. This gives the pointwise limit

\[
\boxed{\displaystyle
 [\prod_{y\ {\rm marked}}r_y^6]P_{m+\delta+r}(U)
 \ge P_{m+\delta}(U)
          \prod_{y\ {\rm marked}}(8+m+\delta_y)^{-6}.}
\tag{13}
\]

All original variables are still integrated in this coefficient;
it is the exact insertion using all twelve Majorana generators at
each marked site. Equation (13) does not change the physical field
space or discard the other source coefficients.

At a uniform baseline, integration of (13) and the upper coefficient
bound already proved in equation (13) of the physical local-mass
source theorem give (3). The local mass-history theorem additionally
proves nonnegativity of every scalar-mass coefficient at a nonnegative
baseline. Thus the saturated coefficient in (3) defines a positive
finite gauge measure, and its normalizer is strictly positive.

More generally, any nonnegative bounded measurable function O of the
complete gauge history can multiply (13) before integration:

\[
\frac{\int dU\,e^{-\beta E(U)}O(U)
 [\prod_{y\ {\rm marked}}\delta_y^6]P_{m+\delta}(U)}
 {Z(m;\beta)}
 \ge
 (8+m)^{-6s}\langle O\rangle_{m,\beta}.
\tag{14}
\]

This lower comparison is before all Haar integration and does not
require time-slice factorization of O. The upper coefficient bound in
(3) is an integrated thermal statement; no pointwise upper bound is
inferred.

## 5. The coupling-integrated energy difference is paid for every scalar degree

Fix the source profile r and mass m while changing the original
positive beta. Since E is bounded at each finite box, differentiation
under every gauge integral is legitimate. Exact differentiation gives

\[
\begin{aligned}
&\frac{d}{d\beta}
 \log\frac{Z(m+r;\beta)}{Z(m;\beta)}\\
&\quad=
 -\frac{\int dU\,E(U)e^{-\beta E(U)}P_{m+r}(U)}
        {Z(m+r;\beta)}
 +\frac{\int dU\,E(U)e^{-\beta E(U)}P_m(U)}
        {Z(m;\beta)}.
\end{aligned}
\tag{15}
\]

The two logarithmic bounds in (2) have width

\[
6\sum_y
 \log\left[
 \frac{(1+m+r_y)(8+m)}
      {(1+m)(8+m+r_y)}\right].
\]

Therefore for any two positive inverse couplings beta_1 and beta_2,

\[
\boxed{\begin{aligned}
&\left|\int_{\beta_1}^{\beta_2}
 \left\{
 \frac{\int E e^{-\beta E}P_{m+r}\,dU}{Z(m+r;\beta)}
 -\frac{\int E e^{-\beta E}P_m\,dU}{Z(m;\beta)}
 \right\}\,d\beta\right|\\
&\quad\le
6\sum_y
 \log\left[
 \frac{(1+m+r_y)(8+m)}
      {(1+m)(8+m+r_y)}\right].
\end{aligned}}
\tag{16}
\]

For any original scalar coefficient, (3a) gives the complete bound

\[
\boxed{\begin{aligned}
&\left|\int_{\beta_1}^{\beta_2}
 \left\{
 \frac{\int E e^{-\beta E}
          [\prod_y\delta_y^{k_y}]P_{m+\delta}\,dU}
      {[\prod_y\delta_y^{k_y}]Z(m+\delta;\beta)}
 -\frac{\int E e^{-\beta E}P_m\,dU}{Z(m;\beta)}
 \right\}\,d\beta\right|\\
&\quad\le \left(\sum_y k_y\right)\log\frac{8+m}{1+m}.
\end{aligned}}
\tag{17a}
\]

Its source denominator is strictly positive by (3a). The original
binomial coefficient factors cancel from the logarithmic width.
The corresponding exact statement for full saturation is

\[
\boxed{\begin{aligned}
&\left|\int_{\beta_1}^{\beta_2}
 \left\{
 \frac{\int E e^{-\beta E}
          [\prod_{y\ {\rm marked}}\delta_y^6]P_{m+\delta}\,dU}
      {[\prod_{y\ {\rm marked}}\delta_y^6]Z(m+\delta;\beta)}
 -\frac{\int E e^{-\beta E}P_m\,dU}{Z(m;\beta)}
 \right\}\,d\beta\right|\\
&\quad\le 6s\log\frac{8+m}{1+m}.
\end{aligned}}
\tag{17}
\]

Equations (16) and (17) keep the original source and vacuum
normalizations on one gauge history. They do not follow by separately
bounding the two extensive energies. The bound is on the absolute
value after the signed energy difference has been integrated; no bound
on the integral of its absolute value, or on its pointwise derivative,
is asserted.

This resolves that normalization comparison for the complete positive
local scalar profile and every original local scalar coefficient,
including fully saturated onsite insertions.
It leaves ordinary gluino cofactors, supercurrent sources, their
contacts and the unknown negative critical trajectory open.

## 6. Exact physical-source consequence

Use the prior physical scalar-source convention delta_y=a j(ay).
For j>=0, m=0, and a>0, the lower half of (2) and
log(1+u)>=u/(1+u) give the exact finite-regulator estimate

\[
\boxed{\displaystyle
\log\frac{Z(a j;\beta)}{Z(0;\beta)}
 \ge 6\sum_y\log\left(1+\frac{a j(ay)}8\right)
 \ge
 \frac{6}{a^3[\,8+a\|j\|_\infty\,]}
            \left(a^4\sum_y j(ay)\right).}
\tag{18}
\]

If a^4 sum_y j(ay) tends to a positive physical integral, the right
side diverges to positive infinity. Thus the need for a physical
scalar-composite/vacuum normalization is not merely a loss in the old
upper bound. Equation (18) proves that the unsubtracted original
scalar-source ratio itself diverges. No proposed subtraction or
renormalized limit is presumed here.

For a uniform positive mass increment r, (2) also gives the exact
intensive pressure bounds

\[
6\log\left(1+\frac r{8+m}\right)
\le
\frac1V\log\frac{Z(m+r;\beta)}{Z(m;\beta)}
\le
6\log\left(1+\frac r{1+m}\right).
\tag{19}
\]

These inequalities pass to any already established pressure limit.
They do not supply differentiability at a phase transition or the
physical Ward mass condition.

## 7. Verification, source scope and acceptance

The companion checker imports the exact previously published full
Wilson fixtures, with all four spinors and all three colors. It checks
the new inverse-form bound by exact Hermitian elimination on
noncommuting rational-link fields with nonuniform masses, the complete
Pfaffian ratios, every allowed scalar degree in the existing fixtures,
the saturation lower limits, and a genuine thermal vacuum-zero field.
The unchanged source bytes are verified against the input commit.
These finite matrix checks do not evaluate a Haar integral or certify
a continuum limit. The general inequalities are proved in (4)–(17).

The completed run is

```sh
python -I -B n1/research/joint65_20261211/wilson/check_local_scalar_lower_comparison.py
```

It passed 633 new exact assertions and 568 inherited fixture assertions
on three full 24-coordinate fixtures. Each fixture retains all 49
independent two-site scalar-mass coefficients. The negative-mass control
fails the proposed positive-profile inverse inequality, as required by
the scope restriction. The first checker attempt stopped on an unavailable
Gaussian-rational conjugation method; conversion through the exact SymPy
conjugation operation fixed that checker implementation. No mathematical
inequality or scope was weakened after that failure.

The complete local scalar-source upper bounds and scalar coefficient
positivity are prior results and remain attributed to their original
authors. The new contribution is the lower original-field comparison
for every local scalar coefficient, its positive original normalizer,
and the coupling-integrated energy-difference bounds at every scalar degree.

No score, criterion or grade is changed. C14 and C18 already have partial
credit, and their full ordinary/current-source acceptance is not proved
by this scalar-source supplier. A distinct analytic and scope review
is required before publication.

