# Complete second local mass response of the first overlap block

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, task agent
`/root/overlap`. Date: 11 December 2026, Asia/Shanghai. Issue
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Route: adjoint overlap. Input main:
`caf5d4954de9e26069f46a8622224f4e525a65bb`.
Criteria addressed: B08.5, C15, C16; no status or credit change is asserted.

The complete first local mass derivative is available in
`overlap_adjoint_20261205/connected_mass_response_20261211/`.
This continuation calculates the **second derivative of the physical local
mass family**, including its second matrix derivative, the differentiated
Pfaffian score, all source contacts and the two-score connected term. It
proves a volume-independent rooted bound for that derivative and its first
two coupling derivatives on the same conditional first-block domain.
Differentiating the earlier auxiliary exponential of a fixed first score
would not give the result below.

## 1. Physical local mass family and its second derivative

All matrices, charge matrices, fields, original left sources and rows have
the meanings fixed by C04 and the local-spurion source. In particular,

\[
D_m=m+(1-m)^{1/2}D(1-m)^{1/2},\qquad
L_m=D_m+Q^\sharp Q,\qquad G_m=L_m^{-1},
\]
\[
A_{c,m}=3C_c(1-QG_mQ^\sharp),\quad
M_m=\sqrt3G_mQ^\sharp,\quad H_m=G_mC_f^{-1}.
\tag{1}
\]

Here `m` multiplies each complete fine spinor by the scalar `m(x)` at its
site. The square root is the branch equal to one at zero. A dotted mass
below is a scalar multiplication direction; two such directions commute
with one another and with `C_f`, but need not commute with `D` or `G`.
Every derivative in this note is evaluated at local mass zero unless an
argument is displayed. The subscript on a dotted mass distinguishes the
two derivative directions, not physical spinor components.

The exact first and mixed second derivatives are

\[
\begin{aligned}
dD_m[\dot m_1]\big|_0
 &=\dot m_1-\tfrac12(\dot m_1D+D\dot m_1),\\
d^2D_m[\dot m_1,\dot m_2]\big|_0
 &=\tfrac14(\dot m_1D\dot m_2+\dot m_2D\dot m_1
               -\dot m_1\dot m_2D-D\dot m_1\dot m_2).
\end{aligned}
\tag{2}
\]

Indeed the square-root derivatives are `-dot m/2` and
`-dot m_1 dot m_2/4`. Applying the product rule to its two ordered
occurrences gives all four terms in (2). For constant directions the
second line is zero, as required by `D_m=m+(1-m)D`. For independent local
directions it is generally nonzero. No replacement by the linear family
`D+m(1-D)` is made for a varying mass.

To keep the long ordered formulas readable, the expressions `dD_m` and
`d^2D_m` in the next display mean exactly the two expanded derivatives
in (2), with the shown arguments; they introduce no new operator.

\[
\begin{aligned}
dG_m[\dot m_1]\big|_0
 &=-G\,dD_m[\dot m_1]\big|_0\,G,\\
d^2G_m[\dot m_1,\dot m_2]\big|_0
 &=G\,dD_m[\dot m_1]\big|_0\,G\,dD_m[\dot m_2]\big|_0\,G\\
 &\quad+G\,dD_m[\dot m_2]\big|_0\,G\,dD_m[\dot m_1]\big|_0\,G
       -G\,d^2D_m[\dot m_1,\dot m_2]\big|_0\,G,\\
d^2\log\operatorname{Pf}(C_fL_m)[\dot m_1,\dot m_2]\big|_0
 &=\tfrac12\operatorname{Tr}\left[
 G\,d^2D_m[\dot m_1,\dot m_2]\big|_0
 -G\,dD_m[\dot m_1]\big|_0\,G\,dD_m[\dot m_2]\big|_0\right],\\
d^2A_{c,m}[\dot m_1,\dot m_2]\big|_0
 &=-3C_cQ\,d^2G_m[\dot m_1,\dot m_2]\big|_0\,Q^\sharp,\\
d^2M_m[\dot m_1,\dot m_2]\big|_0
 &=\sqrt3\,d^2G_m[\dot m_1,\dot m_2]\big|_0\,Q^\sharp,\\
d^2H_m[\dot m_1,\dot m_2]\big|_0
 &=d^2G_m[\dot m_1,\dot m_2]\big|_0\,C_f^{-1}.
\end{aligned}
\tag{3}
\]

The inverse identities follow by differentiating `L_mG_m=1` twice.
The Pfaffian identity follows by differentiating its first logarithmic
derivative and taking the complete trace. Cyclicity of that trace makes
the last product symmetric in its two marked directions. No commutation
between `G` and `D` is used. The positive lifted orientation at zero
fixes the logarithm. Fine physical zero modes are still present in the
original unlifted matrix.

For directions with supremum norm at most one, the original whole-collar
bounds `||G||<=156`, `||D||<=1` imply the exact finite constants

\[
\begin{aligned}
\|dD_m[\dot m_1]|_0\|&\le2,&
\|d^2D_m[\dot m_1,\dot m_2]|_0\|&\le1,\\
\|dG_m[\dot m_1]|_0\|&\le48672,&
\|d^2G_m[\dot m_1,\dot m_2]|_0\|&\le30395664,\\
\|d^2A_{c,m}[\dot m_1,\dot m_2]|_0\|&\le91186992,&
|d^2\log\operatorname{Pf}(C_fL_m)[\dot m_1,\dot m_2]|_0|
 &\le585000V.
\end{aligned}
\tag{4}
\]

The last two numbers are respectively
`3*(8*156^3+156^2)` and `6V*(156+4*156^2)`.
The explicit volume in the last bound is not a substitute for the rooted
connected estimate below. For constant mass, (3) reduces to
`d^2G_m/dm^2=2G(1-D)G(1-D)G` and
`d^2 log Pf(C_fL_m)/dm^2=-Tr[G(1-D)G(1-D)]/2`.

## 2. Complete scalar, connected and original-source terms

On a hard gauge fiber, the exact density remains

\[
\int_{\mathrm{fiber}}dU_{\mathrm{free}}\,
 \prod_pW_\beta(U_p)\,3^{-6V_c}\operatorname{Pf}(C_fL_m)
 \exp\left[\tfrac12\chi^TA_{c,m}\chi
       +\eta^TFM_m\chi+\tfrac12\eta^TFH_mF^T\eta\right].
\tag{5}
\]

Every source row here is the original mass-independent raw row. If a
different declared row depends on mass, its full first and second
derivatives must be added before the following differentiation. Section 3
does this explicitly for the original doubled-field source dictionary.
The spinor and colour indices stay inside their complete matrices.

For this paragraph only, the label “source exponent” means the full
three-term exponent in (5), and “score” means
`log Pf(C_fL_m)`. A derivative attached to either label differentiates
the complete displayed expression using (2)--(3). Connected brackets
have the original finite partition definition under the normalized
positive lifted fiber law at zero mass. Thus no new random variable or
new physical measure is introduced by these labels.

The mixed second mass derivative of the logarithm of (5), with its
source-free scalar part subtracted, is exactly the following terminating
sum of connected brackets:

\[
\begin{aligned}
&\sum_{j\ge1}\frac1{j!}
 \langle d^2(\text{score})[\dot m_1,\dot m_2];
                 (\text{source exponent})^{;j}\rangle^{\rm conn}\\
&+\sum_{j\ge1}\frac1{j!}
 \langle d(\text{score})[\dot m_1];d(\text{score})[\dot m_2];
                 (\text{source exponent})^{;j}\rangle^{\rm conn}\\
&+\sum_{j\ge0}\frac1{j!}
 \langle d^2(\text{source exponent})[\dot m_1,\dot m_2];
                 (\text{source exponent})^{;j}\rangle^{\rm conn}\\
&+\sum_{j\ge0}\frac1{j!}
 \langle d(\text{source exponent})[\dot m_1];d(\text{score})[\dot m_2];
                 (\text{source exponent})^{;j}\rangle^{\rm conn}\\
&+\sum_{j\ge0}\frac1{j!}
 \langle d(\text{source exponent})[\dot m_2];d(\text{score})[\dot m_1];
                 (\text{source exponent})^{;j}\rangle^{\rm conn}\\
&+\sum_{j\ge0}\frac1{j!}
 \langle d(\text{source exponent})[\dot m_1];
         d(\text{source exponent})[\dot m_2];
                 (\text{source exponent})^{;j}\rangle^{\rm conn}.
\end{aligned}
\tag{6}
\]

Here the semicolon superscript `;j` means `j` separate copies of that
same complete exponent as arguments of the connected bracket, not its
ordinary power. At `j=0` no such argument is present. This convention
only shortens the displayed list; the partition sum retains every
Grassmann coefficient. Its termination follows from the finite total
number of retained and original-source generators.

For the full logarithm add the scalar

\[
\left\langle d^2\log\operatorname{Pf}(C_fL_m)
                [\dot m_1,\dot m_2]\big|_0\right\rangle_{0,\mathrm{fiber}}
+\operatorname{Cov}_{0,\mathrm{fiber}}\left(
 d\log\operatorname{Pf}(C_fL_m)[\dot m_1]\big|_0,
 d\log\operatorname{Pf}(C_fL_m)[\dot m_2]\big|_0\right).
\tag{7}
\]

To verify (6), differentiate the full first connected-response formula:
differentiate each argument, and add its connected bracket with the
new score. This produces respectively the differentiated score, the
two-score bracket, the second source derivative, the two score/source
terms and the two-source-derivative bracket. The source-free terms are
exactly (7). In particular neither the scalar in (7) nor either of the
two-source blocks of (5) can be omitted.

## 3. Second mass contacts in the original doubled-field dictionary

Use `Z_m(U,eta)` from the local-spurion source: the **unnormalized**
complete original fine Berezin source polynomial. All mass derivatives
below are directional derivatives in the two displayed dotted masses,
evaluated at zero. The left derivatives in `eta` are the original left
Grassmann derivatives. The source polynomial obtained by
integrating the auxiliary field is exactly

\[
 e^{-\eta^TC_f^{-1}(1-m)^{-1}\eta/2}
 Z_m\bigl(U,(1-m)^{-1/2}\eta\bigr).
\tag{8}
\]

Its full mixed second derivative is `exp(-eta^TC_f^{-1}eta/2)` times

\[
\begin{aligned}
&d^2Z_m[\dot m_1,\dot m_2]\big|_0
 +\tfrac12(\eta^T\dot m_1\partial_\eta)dZ_m[\dot m_2]\big|_0
 +\tfrac12(\eta^T\dot m_2\partial_\eta)dZ_m[\dot m_1]\big|_0\\
&+\left[\tfrac14(\eta^T\dot m_1\partial_\eta)
                   (\eta^T\dot m_2\partial_\eta)
             +\tfrac12\eta^T\dot m_1\dot m_2\partial_\eta\right]Z_0\\
&-\tfrac12(\eta^TC_f^{-1}\dot m_1\eta)
       \left[dZ_m[\dot m_2]\big|_0+\tfrac12(\eta^T\dot m_2\partial_\eta)Z_0\right]\\
&-\tfrac12(\eta^TC_f^{-1}\dot m_2\eta)
       \left[dZ_m[\dot m_1]\big|_0+\tfrac12(\eta^T\dot m_1\partial_\eta)Z_0\right]\\
&+\left[\tfrac14(\eta^TC_f^{-1}\dot m_1\eta)
                   (\eta^TC_f^{-1}\dot m_2\eta)
                 -\eta^TC_f^{-1}\dot m_1\dot m_2\eta\right]Z_0.
\end{aligned}
\tag{9}
\]

Both derivatives act on the physical `D_m` inside `Z_m`. The extra
single Euler term on the second line follows from differentiating
`-log(1-m)/2` twice. Equivalently the second derivative of the rescaled
row is `3 dot m_1 dot m_2 eta/4`; expanding the product of the two
displayed Euler operators gives this same coefficient. The last line
keeps the second pair contact and the product of first pair contacts.
The Euler operators in (9) act only on the factors written to their
right, not on a preceding pair-contact factor.

Equation (9) follows by differentiating (8) as an exact finite source
polynomial. It includes coinciding marked sites. Substituting
`(1-m)^(1/2)eta` before differentiation and restoring the inverse
contact factor gives exactly the raw polynomial `Z_m(U,eta)`, as in
equation (4) of the local-spurion source. Consequently the same full
second mass response is obtained from either source dictionary,
including vacuum-zero saturated coefficients. There is no division by
`Z_0(U,0)` in this argument.

## 4. Rooted absolute estimates with two local marks

Use exactly the weighted row/column norm and the both-endpoint rooted
network bound `B_s` of the guarded finite-chunk and connected-mass sources.
All occurrences in the following envelopes refer to their already
constructed complete networks. Multiplication by a local mass adds a
mark at an existing endpoint. Two masses at the same site remain two
derivative marks. Thus the sums over all marked sites are part of the
network sum before the supremum over one fixed physical root.

The first derivative network has row/column envelope `1+||D||_s` and
rooted envelope `B_s(1)+B_s(D)`. The second derivative in (2) has
envelopes `||D||_s` and `B_s(D)`: its four ordered terms each have
coefficient of absolute value `1/4`, and every mark remains at an
endpoint of the same original `D` network. In a term with two masses
on one endpoint their positions coincide; there is no extra volume sum.

For the second inverse derivative, the product rule for the actual
finite networks gives the row/column envelope

\[
2\|G\|_s^3(1+\|D\|_s)^2+\|G\|_s^2\|D\|_s
\tag{10}
\]

and the rooted envelope

\[
\begin{aligned}
&6B_s(G)\|G\|_s^2(1+\|D\|_s)^2
 +4\|G\|_s^3(1+\|D\|_s)[B_s(1)+B_s(D)]\\
&\qquad+2B_s(G)\|G\|_s\|D\|_s+\|G\|_s^2B_s(D).
\end{aligned}
\tag{11}
\]

The first two terms count the three inverse positions and two first
mass positions in each of the two ordered length-five products of
(3); the last two terms count the two inverse positions and the
second-mass position in its length-three product. They retain the
full order of the matrices.

Taking the complete trace in the second score of (3) gives the fine-site
rooted envelope

\[
\begin{aligned}
6\bigl[&B_s(G)\|D\|_s+\|G\|_sB_s(D)\\
 &+2B_s(G)\|G\|_s(1+\|D\|_s)^2
 +2\|G\|_s^2(1+\|D\|_s)[B_s(1)+B_s(D)]\bigr].
\end{aligned}
\tag{12}
\]

The coefficient six is one half times the complete twelve-coordinate
spinor/colour trace bound. Converting a fine root to a coarse-cell root
costs the actual 81 fine sites per coarse cell; in (12) this replaces
six by 486 before the fixed whitening and attachment enlargements.
Both local mass marks belong to the same traced network. No separate
supremum over each marked site is summed afterward.

The corresponding source-network estimates multiply (10)--(11) by
the actual two `Q` factors and coefficient three for `A_c`, by the
actual `Q^sharp` and `sqrt(3)` for `M`, and by `C_f^{-1}` for `H`.
The original `F` rows and their real gauge derivatives remain in
those products. The doubled-source contacts in (9) consist of the
same rows and local multiplications, so their rooted envelopes follow
from the same product rule. This requires no new source restriction.

For completeness, these envelopes also control every fixed real coarse
jet through order `k` and two coupling derivatives. There are at most
five concatenated matrix-network factors in a term of (3). Decomposing
their total word length into five nonnegative lengths costs at most
`(n+1)^4`. Two mass marks, `k` coarse marks and two coupling marks cost
at most a fixed constant times `(n+1)^(k+4)` in word-position choices.
One additional root incidence is bounded by a further `(n+1)`.
The geometric tail is therefore bounded, conservatively, by the
finite input prefactors times

\[
[(q_N\,d/dq_N)+1]^{k+10}(1-q_N)^{-1},\qquad 0<q_N<1.
\tag{13}
\]

The `q_N` are the existing fixed chunk ratios, chosen before varying
the volume or coupling. Derivatives of the smooth finite guards,
stationary center and positive finite whitening polynomial use the
existing real-jet vertex and anchored-path bounds. The analytic local
mass tube `sup_x|m(x)|<=1/1248`, `||L_m^{-1}||<=312` justifies the
ordered differentiated formulas on every original physical tuple.
No holomorphic continuation of the actual smooth gauge collar is used.

## 5. Complete conditional Hessian and mixed coupling bounds

Fix the original intrinsic domain `theta(B)<=theta_0/2`, coarse periods
at least nine, `k>=4`, retained radius `h_chi=2`, and the original
source/gauge derivative budgets through order `k+2`. All gauge, Majorana
and source coordinates remain present. The norm is the original
connected coefficient norm with real coarse jets. For this derivative
calculation it also records the Taylor coefficients in all local masses
of total degree at most two, each marked occurrence weighted by `rho`.
This is a calculation of two derivatives of (5), not a replacement of
the physical field algebra or of the local mass family.

The real jets and mass jets use the original factorial-normalized
Taylor coefficients: a repeated second mark carries its factor
`1/2!`, while distinct marks carry `1/(1!1!)`. Their weighted sum norm
is submultiplicative by the ordinary Taylor convolution, exactly as in
section 4 of the real-coarse-jet source. Products are formed before the
degree-two coefficients are read; higher physical coefficients are
neither replaced nor discarded from the original functional.

Construct the first and second mass coefficients of every **actual**
primitive factor before gauge integration, using (2)--(3). In particular
the Pfaffian factor contributes both its second logarithmic derivative
and the product of its first derivatives. The Schur/source exponential
contributes its second exponent derivative and the two first-derivative
products. These are precisely the terms in (6)--(7).

Subtract the corresponding complete stationary expression from the
endpoint comparison, with the mass substituted in every original
`L,G,H,M,A_c` occurrence. Its Haar, collar, Hessian, `g^(720V_c)`,
`exp(486 beta V_c)`, thermal, and `3^(-6V_c)` factors remain. The full
stationary orbit integral is retained, including its source-dependent
mass derivatives. Individual source-bearing mass marks need not vanish
at `g=0`; the difference of the full two endpoint jets does.

Equations (10)--(13), the exact 81-root conversion and the fixed
whitening incidences give a finite rooted primitive envelope for every
additional first- or second-mass term at unit mass weight. Call its
numerical sum “the additional mass envelope” in this paragraph. It
is constructed from these specified input networks and finite
Gaussian/animal sums, not assumed for an integrated output. Choose

\[
0<\rho\le\min\left\{\frac1{2496},\,1,\,
\frac{a}{128(1+\text{additional mass envelope})}\right\}.
\tag{14}
\]

Reduce the existing coarse-mark radius to this value if necessary.
Since each additional term has one or two marked occurrences, (14)
bounds their complete primitive sum by `a/32`. This includes the
quadratic mass coefficient of a primitive exponential; products of
separate primitive factors are still expanded and grouped by their
actual supports. The additional mass envelope includes their complete
second coefficients and the products of first coefficients with all
network attachments, using the same fixed Gaussian precision. It is
not merely the envelope of the second logarithmic exponent. The
original unmarked/coarse-marked budget is at most
`3a/16`, as in the connected-mass source.

The two mass marks add no Gaussian coordinate. Two coupling derivatives
of the complete marked expression add at most two factors of `T_J phi`
in total. Consequently the old Gaussian degree bound `3(k+2)` and its
one shared rough-precision loss apply to the full marked term. All rough
primitives use the weakened tail, including those not carrying a mark,
because the new finite network may enter their rough union. No collar
factor is divided out and no rough event is discarded.

Let `N_1,N_2` keep their existing meanings as the constructed first and
second coupling primitive budgets, now evaluated in this two-mass-jet
norm. Their finiteness follows from (10)--(13) and the original rough
animal sums. With the existing prescription

\[
r_g=\min\{1,a/[128(1+N_1+N_2)]\},
\]

the complete budget satisfies

\[
\frac{3a}{16}+\frac a{32}+2r_gN_1+r_g^2N_2
\le\frac{15a}{64}<\frac a4.
\tag{15}
\]

The connected-tree bound therefore supplies a complete logarithm of
norm at most `a`, and two coupling marks give norm at most `a/r_g^2`.
Mass differentiation does not change the transformation
`g -> -g, phi -> -phi` of the original compact integral. The full
mass-jet comparison is even and twice continuously differentiable
at zero by the same dominated marked estimates. The integral Taylor
formula gives

\[
\begin{aligned}
&\left\|\frac12\sum_{x,y}m(x)m(y)
 \left.\partial_{m(x)}\partial_{m(y)}
  [\log(\mathrm{full\ compact\ density})(g,m)
   -\log(\mathrm{full\ stationary\ density})(g,m)]\right|_0
 \right\|_{\le k,\rho}
 \le\frac{a g^2}{2r_g^2},\\
&\left\|\partial_g\frac12\sum_{x,y}m(x)m(y)
 \left.\partial_{m(x)}\partial_{m(y)}
  [\log(\mathrm{full\ compact\ density})(g,m)
   -\log(\mathrm{full\ stationary\ density})(g,m)]\right|_0
 \right\|_{\le k,\rho}
 \le\frac{a|g|}{r_g^2},\\
&\left\|\partial_g^2\frac12\sum_{x,y}m(x)m(y)
 \left.\partial_{m(x)}\partial_{m(y)}
  [\log(\mathrm{full\ compact\ density})(g,m)
   -\log(\mathrm{full\ stationary\ density})(g,m)]\right|_0
 \right\|_{\le k,\rho}
 \le\frac{a}{r_g^2}.
\end{aligned}
\tag{16}
\]

These three bounds include the scalar coefficient, all retained degrees,
all original-source degrees and every real coarse jet through `k`.
The first-mass counterparts also hold in this same chosen norm.
The stationary mass Hessian is generally nonzero and is restored when
the full compact Hessian is used. No `g^2` bound is assigned to it.

For two distinct retained full indices `Xa,Yb`, let the “quadratic
coefficient” in the next display mean the coefficient of the ordered
word `chi_(Xa) chi_(Yb)` in that logarithmic difference. Equation (16)
gives the concrete absolute double-site estimate

\[
\sum_{x,y}\left|
 \left.\partial_{m(x)}\partial_{m(y)}
       [\mathrm{quadratic\ coefficient}]\right|_0\right|
\le\frac{a g^2}{4\rho^2r_g^2}.
\tag{17}
\]

The factor is `2!/(rho^2 h_chi^2)` times the first right side of
(16), with `h_chi=2`. It includes diagonal pairs of mass marks:
the Taylor coefficient of `m(x)^2` is half its second derivative,
while two different marked sites occur twice in the ordered sum.
The corresponding first and second `g` derivative bounds are
`a|g|/(2 rho^2 r_g^2)` and `a/(2 rho^2 r_g^2)`.
The same coefficient extraction applies to every specified original
source degree with its declared source-radius factors; no physical
source rescaling factor is removed.

## 6. Calibration consequence and the remaining physical estimate

The already proved terminal coupling reading uses two real marks on one
coarse link. Since `k>=4`, its first two local mass derivatives and
mixed coupling derivatives are included in (16), with the same
`2! rho^(-2)` coarse-jet extraction and the source's two-endpoint
root incidence. Thus the scalar calibration and its mass Hessian are
computed from the same complete conditional density, rather than from
an independently chosen gauge determinant.

In the existing notation `beta_0(g,m)` for that conditional output
reading, differentiating a solution with fixed output reading gives
exactly

\[
\begin{aligned}
\frac{dg}{dm}\bigg|_{\beta_0}
 &=-\frac{\partial_m\beta_0}{\partial_g\beta_0},\\
\frac{d^2g}{dm^2}\bigg|_{\beta_0}
 &=-\frac{\partial_m^2\beta_0
       +2(\frac{dg}{dm}|_{\beta_0})\partial_g\partial_m\beta_0
       +(\frac{dg}{dm}|_{\beta_0})^2\partial_g^2\beta_0}
          {\partial_g\beta_0}.
\end{aligned}
\tag{18}
\]

At the massless calibration the source's already proved nonzero
coupling slope justifies these infinitesimal identities. Equation
(16) now bounds the previously missing physical-mass Hessian part
of their conditional quantum remainder. Equation (18) is not an
existence assertion for a simultaneous physical mass/coupling
trajectory on a common mass interval.

The normalization needed for a physical conclusion remains, literally,

\[
Z_m=3^{-6V_c}\int dU_c\int_{\mathrm{fiber}}dU_{\mathrm{free}}
 \prod_pW_\beta(U_p)\operatorname{Pf}(C_fL_m)
 \operatorname{Pf}\bigl(3C_c(1-QG_mQ^\sharp)\bigr).
\tag{19}
\]

With sources restored, replace the last Pfaffian by the full retained
Berezin integral of the exponent in (5). This is the undivided
normalized-kernel identity and holds on empty coarse fibers as well.
The retained Pfaffian and every derivative of it are indispensable.
Neither a lifted fiber scalar nor its probability law equals the
physical vacuum normalization in (19).

The new bounds hold on the declared strict intrinsic coarse domain.
They do not control its full physical complement, integrate the
retained physical fields with an original-vacuum-relative bound,
prove the nonzero Ward-mass transversality, or admit successive
outputs to the next block. B08.5, C15 and C16 remain incomplete.
No new default partial grade is requested for those already-partial
gates. The actual coupled-tuning supplier gained here is the complete
conditional second local mass response, with its true source contacts
and quantitative mixed coupling bounds.

## 7. Immutable inputs and finite verification

`second_local_mass_sources.json` pins the actual repository input blobs.
The November donor is
`yang-mills-group/OpenAI-chiral-20261115` at
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`,
`YM/CF/Lattice/Overlap.lean`, `WilsonFrame.overlap` and `WilsonFrame.gw`.
Its literal half-overlap normalization is retained on the complete
adjoint Majorana field. No restricted-column result is imported.

The accompanying checker evaluates exact rational complete-spinor
identities for (2)--(3), the normalized first-block source polynomial,
the nonzero second local-mass contact, the two-score response and (9).
Its two-site algebra fixture retains 24 fine Majorana coordinates
(two sites, three colours and four spinor coordinates), all 12
retained coordinates and four independent raw-source tags. It
enumerates all 32768 even coefficients in those 16 source generators,
with the six Taylor coefficients `1,t,s,t^2,ts,s^2` for each. Independent
exterior-product identities include the complete top source word.
The fixture has both a physical-vacuum-zero saturated sector and an
invertible sector, a nonzero local second matrix derivative, a zero
constant-direction second matrix derivative, and a nonzero covariance
of the two first scores. Omitting the second matrix, second score or
second pair-contact terms fails separate exact controls. This finite
matrix fixture is not an interacting compact adjoint gauge background.
It distinguishes those finite algebraic checks from the analytic
uniformity argument (10)--(17). It evaluates neither the interacting
compact Haar integral nor a continuum limit. A separately attributed
analytic and scope review is required before this result is used.
