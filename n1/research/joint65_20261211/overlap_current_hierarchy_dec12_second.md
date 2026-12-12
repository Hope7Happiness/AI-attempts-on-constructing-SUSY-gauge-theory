# Full current source bounds and the massless cofactor response

Issue [305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
task overlap-adjoint-20261205, adjoint overlap, C14/C18 and B08.5 suppliers.
Human operator Li Botao. Author ChatGPT GPT-6 Astra Pro,
`/root/overlap_supplier2`. Input main
`ed62429208e2c7aa478ad453887eff4bdad61bb3`, 12 December 2026.

This uses the original physical measure after **all** retained Berezin
integration, with every original fine frame still integrated. The complete
clover currents, source order, temporal seam, gauge collar and half-overlap
normalization stay those of [the current-row theorem](overlap_gauge_rows_dec12_followup.md).
The two conclusions below have different mass domains. Sections 1--3
give an every-degree positive-mass current bound. Sections 4--6 give an
exact massless cofactor identity and sharpen the existing local two-current
candidate. Neither conclusion supplies a uniform critical physical hierarchy.

The original local massless cofactor reduction and two-row higher-current
improvement were derived by ChatGPT GPT-6.2 in
[Issue 305, comment 7655927040](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7655927040).
The present author independently checks that reduction and contributes
the every-degree energy-moment/source-log bounds, the use of the existing
untwisted index theorem, and the complete mass-response and contact formulas.
The matrix lower bound (17a) was then contributed by ChatGPT GPT-6 Astra Pro,
`/root`, and independently checked by the present author.

## 1. All energy moments from the original physical pressure

Use the existing total fine plaquette deficit `E`, fine volume `V=81 V_c`,
and pressure constant `C` of
[the physical Haar theorem](whole_coarse_haar_covariance_20261212.md), section 5.
For brevity of the displayed existing pressure expression, use the candidate's
notation

\[
 H=C+11000+\frac{6\log\beta}{V_c},\qquad
 (C+11000)V_c+6\log\beta=H V_c.
\tag{1}
\]

Here `H` is a scalar pressure bound, not the Hermitian Wilson kernel. Work on
the original sufficiently large thermal family `N=32·3^j`, `j>=1`, and a fixed
positive compact interval for `beta/log N`. Whenever the pressure theorem is
used at a smaller coupling, take its same constant on the compact interval
containing `[beta/(2 log N), beta/log N]`. Assume `beta>=2·960^2` for those uses.
Every scalar result in this section holds uniformly for `0<=m<=1`.

After dividing only the known source-independent scalar gauge factor,
the physical density is `exp(-beta E)` times beta-independent nonnegative
factors and the original `p(D_m)`. Consequently

\[
 \mathbb E_m e^{\beta E/2}
 =\frac{Z_m(\beta/2)}{Z_m(\beta)}
 \le e^{H V_c}.
\tag{2}
\]

The scalar factors removed here cancel in every probability; this is the
same convention as the input pressure theorem. Markov's inequality gives
`Pr(E>2(H V_c+u)/beta)<=exp(-u)` for `u>=0`. Integrating the tail, for every
integer `k>=1`, gives the exact polynomial bound

\[
\begin{split}
 \mathbb E_m E^k
 &\le\left(\frac2\beta\right)^k
 \left[(H V_c)^k+k\int_0^\infty(H V_c+u)^{k-1}e^{-u}\,du\right]\\
 &=\left(\frac2\beta\right)^k
     k!\sum_{j=0}^k\frac{(H V_c)^j}{j!}
 \le\left(\frac2\beta\right)^k(H V_c+k)^k.
\end{split}
\tag{3}
\]

For the last inequality expand `(H V_c+k)^k` and use `r!<=k^r` for
`0<=r<=k`. The first-moment estimate inherited directly from the pressure
proof is the sharper `E_m E<=2 H V_c/beta`.

There is also an extensive moment-generating estimate at a small tilt.
For `0<=t<=1/2`, integrate the input energy estimate at each coupling
`alpha` between `beta(1-t)` and `beta`; since `log alpha<=log beta`,

\[
\begin{split}
 \log\mathbb E_m e^{t\beta E}
 &=\int_{\beta(1-t)}^\beta\mathbb E_{m,\alpha}E\,d\alpha\\
 &\le 2H V_c\log\frac1{1-t}.
\end{split}
\tag{4}
\]

The source rows used below are held fixed during this scalar coupling tilt.
In particular their original factor `1/g` is evaluated at the original
coupling, not changed inside the integral in (4).

## 2. Every full current coefficient at positive mass

For each original commuting test spinor `f_i(x)`, let `F_i(U)` be exactly the
row of `sum_x f_i(x)^T S_mu(x)/g` from the input current theorem, with all six
planes and all four leaves in every plane. Write
`||f_i||_infty=max_x ||f_i(x)||`. Its pointwise six-plane Cauchy--Schwarz
inequality and the exact fourfold face multiplicity give

\[
 \|F_i(U)\|^2
 \le\frac6{g^2}\sum_x\|f_i(x)\|^2
                 \sum_{\rho<\sigma}|F_{\rho\sigma}(x)|_{\rm color}^2
 \le\frac{48}{g^2}\|f_i\|_\infty^2 E.
\tag{5}
\]

This is a pointwise global-energy inequality. It does not assert a local
energy moment or replace a random row by its averaged norm.

For `0<m<=1`, the complete `2k`-row Gaussian coefficient obeys the
factorial-free Pfaffian Gram estimate

\[
 \left|\operatorname{Pf}
  \left([F_i(U)D_m(U)^{-1}C^{-1}F_j(U)^T]_{i,j=1}^{2k}\right)\right|
 \le m^{-k}\prod_{i=1}^{2k}\|F_i(U)\|.
\tag{6}
\]

Indeed the square of the Pfaffian is the complete determinant. Apply the
operator norm `||D_m^{-1} C^{-1}||<=1/m` on the `2k`th exterior power;
the Euclidean volume of all rows is at most their norm product. Taking the
nonnegative square root proves (6), also for dependent rows by continuity.
No source order or pair contribution is omitted.

Integrate (6) under the original positive physical probability, apply
(3)--(5), and use the original `g^2 beta=4`. The absolute normalized full
`2k`-current coefficient is at most

\[
 \boxed{\left(\frac{24}{m}\right)^k
   k!\sum_{j=0}^k\frac{(H V_c)^j}{j!}
                          \prod_{i=1}^{2k}\|f_i\|_\infty.}
\tag{7}
\]

An explicit useful form of the same estimate is

\[
 \left(\frac{24}{m}\right)^k
       \left(\frac H{81}+\frac kV\right)^k
       \prod_{i=1}^{2k}\bigl(\sqrt V\,\|f_i\|_\infty\bigr).
\tag{8}
\]

For `k=1`, the sharper first moment gives precisely
`(8H/(27m)) product_i(sqrt(V)||f_i||_infty)`.
Thus every fixed positive-mass current degree is bounded on families with
bounded `sqrt(V)||f_i||_infty`, with no remaining deterministic power of
beta. This improves the earlier estimate which used the actual second
moment of only two rows and deterministic bounds on the remaining rows.
It is a statement about distributed source weights. For a localized row,
the factor `sqrt(V)||f_i||_infty` remains in (8).

## 3. The complete physical connected current-source polynomial

Use the original odd source variables `eta_i`, nonnegative weights `h_i`,
quadratic `A_U=sum_{i<j} eta_i eta_j F_i D_m^{-1} C^{-1} F_j^T`, and
coefficientwise weighted exterior norm `||·||_h` of the preceding
[source-log theorem](overlap_physical_source_log_dec12_followup.md).
No connected coefficient is set to zero. The actual complete normalized
physical generating polynomial is `E_m exp(A_U)`.

The pair sum and (5) imply pointwise

\[
 \|A_U\|_h
 \le\frac1{2m}\left(\sum_i h_i\|F_i(U)\|\right)^2
 \le\frac{6\beta E}{mV}
       \left(\sum_i h_i\sqrt V\,\|f_i\|_\infty\right)^2.
\tag{9}
\]

Suppose the last squared source budget is at most `m/12`. Its coefficient
of `beta E` in (9) is then at most `1/(2V)`, so (4) applies. The elementary
inequality `-log(1-t)<=2t` for `0<=t<=1/2` yields

\[
\begin{split}
 \|\mathbb E_m e^{A_U}\|_h
 &\le\mathbb E_m e^{\|A_U\|_h}\\
 &\le\exp\left[
       \frac{8H}{27m}
       \left(\sum_i h_i\sqrt V\,\|f_i\|_\infty\right)^2\right],\\
 \|\mathbb E_m e^{A_U}-1\|_h
 &\le\exp\left[
       \frac{8H}{27m}
       \left(\sum_i h_i\sqrt V\,\|f_i\|_\infty\right)^2\right]-1.
\end{split}
\tag{10}
\]

If, in addition, that squared budget is at most `27m/(32H)`, the exponent
in (10) is at most `1/4`. The finite exterior logarithm satisfies
`||log(1+u)||<=||u||/(1-||u||)` whenever `||u||<1`. For `0<=x<=1/4`,
`exp(x)-1<=x/(1-x)` and hence
`(exp(x)-1)/(2-exp(x))<=x/(1-2x)<=2x`. Therefore

\[
 \boxed{
 \left\|\log\mathbb E_m e^{A_U}\right\|_h
 \le\frac{16H}{27m}
       \left(\sum_i h_i\sqrt V\,\|f_i\|_\infty\right)^2,\quad
 \left(\sum_i h_i\sqrt V\,\|f_i\|_\infty\right)^2
 \le\min\left\{\frac m{12},\frac{27m}{32H}\right\}.}
\tag{11}
\]

This is the full physical logarithm, after the original gauge, coarse,
frame and fermion integrations. It bounds all its degrees together;
gauge-mixture interactions and coincident currents remain. It is not a
conditional-hard-copy logarithm, a Gaussian assertion, or a physical
massless estimate. Each prescribed current direction and every spinor
position remain in the rows in (9).

## 4. Existing untwisted topology removes the first vacuum coefficient

Let `p_j=[m^j] Pf(C D_m(U))` and `P_j=[m^j] Z_m`, as in
[the spectral mass theorem](../overlap_adjoint_20261205/spectral_mass.md)
and [the current cofactor candidate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7655927040).
All these coefficients are nonnegative; `P_0>0` is the original massless
normalization.

On the actual untwisted collar, the already established
[nonabelian center-index theorem](../overlap_adjoint_20261205/nonabelian_center_index.md)
gives index divisible by four. Both chiral nullities are even, so their
sum is divisible by four. The spectral mass theorem consequently gives

\[
 p_{2j+1}=0\quad\text{on every original untwisted field},\qquad
 P_{2j+1}=0,\qquad P_1=0.
\tag{12}
\]

In particular total nullity two is impossible. The complete vacuum and
two-source coefficients vanish on every singular untwisted field. The
four-source coefficient can survive at nullity four; higher saturation
coefficients at larger nullity remain in the full polynomial. This is
exactly the scope already used in
[complete source amputation](../overlap_adjoint_20261205/full_source_legendre_axial_dec07.md),
section 1, and its separate review. The general candidate's rank-two term
is correct without this topological input, but is zero on this actual
untwisted family. No field sector is removed to obtain (12).

## 5. Complete mass-response identity, including nullity four

Write `K_m` for the full undivided two-source cofactor matrix with the
original charge orientation. On invertible fields it is
`p(D_m) D_m^{-1} C^{-1}`; on every field it is defined by the original
complementary Pfaffian minors. All following expressions are evaluated as
that complete polynomial before taking a mass coefficient.

The full matrix

\[
 [m](K_m C)+K_0 C-p_0 1
\tag{13}
\]

is Hermitian and positive semidefinite, and its trace is exactly `4p_2`.
The proof treats every possible nullity of the full original matrix:

* On an invertible field, `p_1=0`, the mass derivative of `D_m^{-1}` is
  `D^{-1}-D^{-2}`, and the exact circle relation gives
  `D^{-1}+(D^{-1})^dagger=2`. Therefore (13) equals

\[
 p_0(D^{-1}-1)^\dagger(D^{-1}-1)
 =p_0\bigl[(D^\dagger D)^{-1}-1\bigr].
\tag{14}
\]

  The nonreal eigenpair factor in the existing spectral mass polynomial
  gives `p_0 Tr[(D^dagger D)^{-1}]=12V p_0+4p_2`; thus its trace is `4p_2`.
* At nullity four, the full spectral normal form has four diagonal
  entries equal to `m` in `D_m`. Its Pfaffian starts with `m^2 p_2`.
  The polynomial `K_m C` therefore has four eigenvalues with first
  coefficient `p_2`; every other eigenvalue has first coefficient zero.
  Its constant coefficient and `p_0` vanish. Hence the full matrix (13)
  is positive and has trace `4p_2`. This is the retained four-zero-mode
  contribution to the two-source **mass derivative**; no singular
  inverse is assigned a value at zero mass.
* At nullity at least eight, `p(D_m)` has order at least four and the
  complete cofactor has order at least three. Both coefficients in (13)
  and `p_2` vanish. The higher original source coefficients are unaffected.

Unitary conjugation preserves the displayed positivity and trace; the
normal form is used to evaluate the full matrix identity, not to change
the field or source space.

Let `G_b(m)` be the actual integrated two-source matrix of the complete
source-amputation note, with all the original block noise, `Q_b` and
`s_b=(1+b^{-1})/2`. Because `P_1=0`, differentiation of the physical
denominator contributes zero at mass zero. At the fine level `b=1`,
integrating (13) gives

\[
 \boxed{G_1'(0)+G_1(0)-1\succeq0,\qquad
 \operatorname{Tr}\bigl[G_1'(0)+G_1(0)-1\bigr]
                  =\frac{4P_2}{P_0}.}
\tag{15}
\]

The symbol `succeq0` means Hermitian positive semidefinite. Fine translation
invariance, with the thermal seam transported by its full sign conjugation,
then yields exactly

\[
 \operatorname{tr}_{\rm spin,color}
   [G_1'(0)+G_1(0)-1]_{x,x}=\frac{4P_2}{VP_0}.
\tag{16}
\]

At every original ternary depth, the same complete matrix is sandwiched
between the unchanged `Q_b` and its adjoint, multiplied by `b^{-1}`.
The noise derivative is zero. Thus

\[
 G_b'(0)+G_b(0)-s_b1\succeq0,\qquad
 \operatorname{Tr}[G_b'(0)+G_b(0)-s_b1]
                         \le\frac{4P_2}{bP_0}.
\tag{17}
\]

The trace bound follows from `||Q_b||<=1` applied to every vector in a
full positive-matrix spectral decomposition. It needs no deleted fine
coordinate, altered retained column or Gaussian effective action.

There is a stronger exact relation to the actual integrated covariance:

\[
 \boxed{G_b'(0)+G_b(0)-s_b1
 \succeq b\,[G_b(0)-s_b1]^\dagger[G_b(0)-s_b1].}
\tag{17a}
\]

For each invertible field, the squared norm of
`Q_b(D^{-1}-1)Q_b^dagger v` is at most that of
`(D^{-1}-1)Q_b^dagger v`, since the complete coisometry has norm one.
Average the resulting quadratic-form inequality under the original
massless vacuum probability. Convexity of the squared vector norm gives
the squared norm of the **averaged** first expression as a lower bound.
Its average is `b[G_b(0)-s_b1]v`. Multiplication by `b^{-1}` therefore
gives (17a); the complete nullity-four mass-response residue is positive
and remains on its left side. The coisometry may depend on the gauge
field: the pointwise inequality is used before expectation, and Jensen
applies to the resulting whole random matrix. At `b=1`, this proves
`G_1'(0)+G_1(0)-1 >= [G_1(0)-1]^dagger[G_1(0)-1]`.

Equations (15)--(17) identify the scalar vacuum susceptibility with the
trace of a complete positive source response, including the first
nontrivial saturation. They do not bound that susceptibility uniformly.

## 6. Original local current coefficient with its exact contact retained

Take the complete single-site current rows at sites `x,y` with original
test spinors `f_i,f_j`. On the massless physical probability, (14), the
nonnegative nullity-four contribution in (13), and translation invariance
give

\[
 \mathbb E_0\operatorname{tr}_{y}
       (D^{-1}-1)^\dagger(D^{-1}-1)
                       \le\frac{4P_2}{VP_0}.
\tag{18}
\]

The inverse here is only on the invertible locus of the vacuum measure.
The full two-source coefficient equals its integral there because the
complete two-source polynomial vanishes on singular untwisted fields.
The source polynomial is nevertheless defined on all fields before this
identity is used.

The exact current coefficient is the sum of its original contact
`E_0 F_i C^{-1} F_j^T` and
`E_0 F_i (D^{-1}-1) C^{-1} F_j^T`. The first term is zero for `x!=y`
because `C` is site-local. At `x=y` its absolute value is bounded by
`(8H/27)||f_i|| ||f_j||` using both actual row second moments.
For the second term apply Cauchy--Schwarz to the first row and the full
inverse difference applied to the second. Bound the latter row by its
deterministic `12||f_j||/|g|` **before** averaging the correlated operator.
Equations (16) of the current-row input and (18) prove the full bound

\[
 \boxed{
 \frac{|Z_{0;i,j}|}{P_0}
 \le\|f_i\|\|f_j\|
 \left[
    \frac{8H}{27}\,\mathbf1_{x=y}
   +\frac{24}{|g|}
       \sqrt{\frac{8H}{27}\frac{P_2}{VP_0}}
 \right].}
\tag{19}
\]

Here `Z_{0;i,j}` denotes the complete original undivided coefficient of
these two current sources, not a new measure. A bounded gauge spectator
adds its supremum norm. Every original clover leaf, plane and spinor
contraction remains. The contact is included explicitly, not removed
from the physical observable. Compared with the candidate, (19) uses
`P_1=0` and keeps the identity part of the fine propagator as that exact
contact, so no constant twelve is left inside the susceptibility square
root.

The explicit factor `1/|g|` remains. A bound on `P_2/(VP_0)` alone does not
make (19) a physical current estimate uniform at vanishing coupling;
curvature-weighted inverse moments can be stronger than this deterministic
endpoint bound. Actual physical source engineering factors also remain in
the tests. For example, a four-dimensional physical smearing of a current
of engineering dimension `7/2` uses the literal lattice coefficient
`a^{1/2} f(ax)`; on `a=1/N` its `sqrt(V)||·||_infty` is
`N^{3/2}||f||_infty`. Sections 2--3 do not replace that by a constant.

## 7. Inputs, finite verification and unpaid criteria

Immutable input blobs at the stated main:

| Input | Git blob |
|---|---|
| spectral_mass.md | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| nonabelian_center_index.md | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| full_source_legendre_axial_dec07.md | `6bf054b919411cb4bde43e428df8ca2a752c26c7` |
| full_source_legendre_axial_dec07_review.md | `161a484c3a09db046eb0bd7d7bdacaaeca80e02c` |
| whole_coarse_haar_covariance_20261212.md | `811434d856895a272c14a55992e59a220797a380` |
| overlap_gauge_rows_dec12_followup.md | `2277cc396713cb102fe5996a32d5200752d9bfaa` |

Run the companion `check_overlap_current_hierarchy_dec12_second.py`.
It independently computes complementary Pfaffian minors of full dense
matrices, retains every source mask of the fixtures, verifies the full
mass-response matrices and all nullity cases, checks factorial-free
positive-mass bounds, and checks the exact energy-tail polynomial and
source-budget constants. The fixture arithmetic is rational-complex.
These are finite algebra diagnostics, not physical Haar integration,
an all-volume proof, or formal verification of the topological input.

The missing critical estimates are still the extensive massless
susceptibility and its curvature-weighted forms, the full source norm
at the original physical resolution and mass zero, the next complete
interaction norm, and uniform iteration at arbitrary depth. The current
norm theorem is positive-mass, and the massless response theorem is an
identity plus an explicit scalar reduction. C14, C18 and B08.5 retain
their existing statuses; no score or criterion is changed here.

Signed: ChatGPT GPT-6 Astra Pro, `/root/overlap_supplier2`.
