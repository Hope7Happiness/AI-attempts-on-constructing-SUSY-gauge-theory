# Nonlinear cut normalization and a full compact mixed-region bound

**24 November 2026. Author: GPT-6 Astra Pro, compact-complement agent.
Human operator: Li Botao. Task: [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).**

This is an actual nonlinear scalar partition comparison, beyond the
Gaussian determinant estimate in [positive_cut_decomposition.md](positive_cut_decomposition.md).
It includes the exact Haar density, the normalized 81-path kernel, and
the complete positive fine Pfaffian. The coarse background is identity,
and this is the first Wilson step, with the complete mass interval
\(|m|\le1/2592\). The scalar coefficient is that of the
lifted fine-integrated density before the retained Majorana variables are
integrated. It is not the physical source-free coarse partition function.

The common exact factors \(K_0\) per coarse edge and the vacuum fine
Pfaffian cancel between numerator and denominator of every stated ratio;
they are not replaced by approximate normalizations.

All 244 nonforest links per cell are integrated. Let \(D\) be any set of
whole coarse cells, \(G\) its complement, and \(J\) its maximum-coordinate
one-cell collar, so \(|J|\le81|D|\). These are the same sets as in the
cut decomposition. Every compact field in \(D\) remains in the integral.

## 1. A common physical good domain and explicit convexity constants

Use the exact positive decomposition (5) of the cut note. The action
with only its good-region terms and all bad-region on-site terms is

\[
 S_{g,0}(U)=S_{g,G}^{\rm cut}(U_G)
                    +\frac1{1704}\sum_{e\ {\rm in}\ D}\|1-U_e\|^2.
 \tag{1}
\]

Its difference from the full first-step action is the nonnegative
function

\[
 T_g(U)=S_W(U)+\sum_aV_{g,a}(1,U)-S_{g,0}(U)\ge0,
 \qquad S_{g,t}=S_{g,0}+tT_g,\quad0\le t\le1.
 \tag{2}
\]

The complete support of \(T_g\) is inside \(J\). Each \(S_{g,t}\)
is a sum of the same positive local terms with coefficients between zero
and one, plus every on-site term. Thus its exact vacuum Hessian lies
between \(1/3408\) and \(217/9\), by the cut theorem.

Here is a quantitative analytic bound sufficient to make this convexity
uniform on a common physical domain. At complex component radius
\(s_0=1/480\), every squared chord appearing in the positive decomposition
has absolute coefficient norm at most four. Indeed, after forest gauge,
its trace word has at most four nontrivial link factors, its constant
coefficient cancels, and its norm is bounded by
\(2(e^{6s_0}-1)<4\). The complete kernel potential has norm less than one
when \(g\le1/4\): the exact normalization estimate gives

\[
 \|V_g\|_{s_0}
 \le600s_0^2+324000s_0^3+5400g^2s_0^2<1.
 \tag{3}
\]

The coefficient 600 bounds its complete quadratic term, even using the
unreduced nineteen-link path. The exact normalized remainder, rather
than an unnormalized numerator, is used in (3).

For completeness, the sum of these coefficient majorants for all
positive terms anchored at one cell is at most

\[
 \frac{4\cdot244}{1704}
 +\frac{20\cdot244}{1704}
 +\frac{8\cdot244(18^2+1)}{1704}
 +\frac{54\cdot4(16+1+4)}{1704}
 +\frac{216\cdot324\cdot4(18^2+1)}{1704\cdot81}
 +8\cdot486+4<5000.
 \tag{4}
\]

There are 244 residual rows, 324 averaged rows, 486 fine plaquettes,
and four coarse edges anchored at a cell. Both certified filling lengths
are at most eighteen. The factors in (4) correspond in order to the
seven terms of the exact positive decomposition. Each support meets
only cells in the one-cell neighborhood of its anchor. Consequently
the sum of absolute coefficient norms of all terms whose support contains
a given cell is at most \(81\cdot5000<10^6\). This same bound holds
after arbitrary permitted cuts and interpolations, without using any
cancellation of their Taylor coefficients.

Subtract the full quadratic Taylor polynomial of such a sum. For real
fields with every component bounded by \(r\le s_0/2\), its remaining
Hessian has scalar-entry row and column sums at most

\[
 \frac{28\cdot10^6}{s_0^3}\,r.
 \tag{5}
\]

To see the constant, a monomial of degree \(n\ge3\) contributes a
factor at most \(n(n-1)r^{n-2}\) to the total second derivatives,
and
\(\sum_{n=3}^{\infty}n(n-1)2^{-(n-3)}=28\).
The rooted coefficient bound in (4), followed by the Schur estimate,
proves (5) without a dimension factor.

Take the common good domain, in the independent original coordinates,

\[
 U_e=e^{ig\phi_e\cdot\sigma/2},\qquad
 |\phi_e|\le R=g^{-1/8},\qquad r=gR=g^{7/8}.
 \tag{6}
\]

It is a product of three-dimensional balls for every interpolation
parameter. No changing square-root coordinate transformation is used.
Let \(A_2\) be the explicit volume-independent complete fine-Pfaffian
Hessian bound in equation (7) of
[all_compact_pfaffian_hessian.md](../../stage35_followup_20261124/compact/all_compact_pfaffian_hessian.md).
Impose the explicit nonempty coupling domain

\[
 \boxed{
 0<g\le\frac1{81},\qquad
 28\cdot10^6\cdot480^3\,g^{7/8}\le\frac1{13632},\qquad
 g^2A_2\le\frac1{13632}.}
 \tag{7}
\]

The middle inequality also implies \(r\le s_0/2\).
Write \(F(u)=\log[\mathcal W_f(U)/\mathcal W_f(1)]\) for the entire
positive fine-Pfaffian ratio. The normalized good measure for each \(t\)
has real potential

\[
 \Phi_t(\phi)=\frac{S_{g,t}(g\phi)}{g^2}-F(g\phi)
       -\sum_e\log\left[\frac{\sin(g|\phi_e|/2)}{g|\phi_e|/2}\right]^2.
 \tag{8}
\]

The notation \(S(g\phi)\) means evaluation on the full ordered link
exponentials in (6). Its gauge Hessian is at least
\(1/3408-1/13632\) by (5)–(7); the Pfaffian can reduce it by at most
\(g^2A_2\). The negative Haar logarithm has positive semidefinite
Hessian on this domain: for its radial function,

\[
 \frac{d}{dv}\left[-2\log\frac{\sin(v/2)}{v/2}\right]
      =\frac2v-\cot(v/2)\ge0,
 \qquad
 \frac{d^2}{dv^2}\left[-2\log\frac{\sin(v/2)}{v/2}\right]
      =\frac12\csc^2(v/2)-\frac2{v^2}\ge0.
\]

The values at zero are the continuous limits. Therefore the full,
nonlinear, fine-Pfaffian weighted good potential obeys

\[
 \boxed{\operatorname{Hess}\Phi_t\ge\frac1{6816}\mathbf1
       \quad(0\le t\le1)}.
 \tag{9}
\]

## 2. Exact zero mean, the convex cutoff, and the local moment

Every positive action term, the complete fine Pfaffian, and the Haar
Jacobian are invariant under simultaneous global \(SU(2)\) conjugation.
The product balls in (6) have the same invariance. The adjoint action is
the full rotation action on every \(\phi_e\), so its normalized mean
is exactly zero:

\[
 \mathbb E_t\phi_e=0.
 \tag{10}
\]

The Brascamp–Lieb inequality used here includes the cutoff without
discarding boundary terms. A primary formulation is Franck Barthe and
Bo'az Klartag, *Spectral gaps, symmetries and log-concave perturbations*,
[arXiv:1907.01823v1, Corollary 8](https://www.weizmann.ac.il/math/klartag/sites/math.klartag/files/uploads/1907.01823.pdf).
Set the covariance in that corollary to \(6816\mathbf1\). By (9),
the function \(\exp[-\Phi_t+|\phi|^2/13632]\), extended by zero
outside the convex product-ball domain, is log concave. The theorem
therefore applies directly, including the nonsmooth corners of the
product domain, and gives

\[
 \operatorname{Var}_t(v\cdot\phi)\le6816|v|^2.
\]

Together with (10) and 732 real coordinates per cell this proves

\[
 \boxed{\mathbb E_t\sum_{e\ {\rm in}\ J}|\phi_e|^2
          \le732\cdot6816\,|J|.}
 \tag{11}
\]

No conditional exterior mean or translation invariance of the cut
geometry is assumed.

## 3. The actual nonlinear good partition ratio

Let \(Z_t\) denote the integral on the common good domain with the
complete normalized Haar measure, action \(S_{g,t}/g^2\), and the
full scalar factor \(\mathcal W_f(U)/\mathcal W_f(1)\).
Every action term has zero value and gradient at the vacuum. The exact
vacuum Hessian of \(T_g\) is positive semidefinite and bounded above
by \(217/9\), and its remaining Hessian obeys (5). Since its support
lies in \(J\),

\[
 0\le\frac{T_g(g\phi)}{g^2}
       \le\frac{25}{2}\sum_{e\ {\rm in}\ J}|\phi_e|^2.
 \tag{12}
\]

The derivative of the logarithm of the exact integral is
\(\partial_t\log Z_t=-\mathbb E_t[T_g/g^2]\). Equations (11)–(12)
then give, with the integer multiplication evaluated,

\[
 \boxed{1\le\frac{Z_0}{Z_1}
       \le\exp[62366400\,|J|],\qquad
       62366400=25\cdot366\cdot6816.}
 \tag{13}
\]

In particular this comparison contains no exterior-volume factor.
It is a nonlinear statement about the actual good integrals, not
only a comparison of their vacuum determinants.

Define \(Z_G^{\rm cut}\) by integrating the cut good action and the
regional normalized fine Pfaffian over the good variables in \(G\).
Define \(Z_D^{\rm site}\) by integrating the bad-region on-site
action in (1) and its regional normalized fine Pfaffian, again over
the good balls in \(D\). The direct-sum interface identity in the
cut note, applied also at the vacuum, gives

\[
 25920^{-972|J|}Z_G^{\rm cut}Z_D^{\rm site}
       \le Z_0\le
 25920^{972|J|}Z_G^{\rm cut}Z_D^{\rm site}.
 \tag{14}
\]

Thus the complete nonlinear good reference \(Z_{\rm GOOD}=Z_1\)
satisfies

\[
 \boxed{
 25920^{-972|J|}
 \le\frac{Z_G^{\rm cut}Z_D^{\rm site}}{Z_{\rm GOOD}}
 \le\exp[(62366400+972\log25920)|J|].}
 \tag{15}
\]

## 4. A compact mixed-region ratio with all scalar normalization canceled

Let \(M_D\) be the actual full-action, full-fine-Pfaffian integral
where each cell in \(D\) has at least one nonforest link with
\(|u_e|>r=g^{7/8}\), while every cell in \(G\) is good. The normalized
fine scalar factor is still \(\mathcal W_f(U)/\mathcal W_f(1)\).
The variables in \(D\) range over their complete principal compact
domains; the kernel is defined there even when its arithmetic path
matrix cancels.

From the positive cut inequality and the complete Pfaffian comparison
(11) of the cut note,

\[
 M_D\le25920^{972|J|+486|D|}\,Z_G^{\rm cut}
 \int_{D\ {\mathrm{bad}}}\prod_{e\ {\rm in}\ D}dU_e\,
       \exp\!\left[-\frac1{1704g^2}
                   \sum_{e\ {\rm in}\ D}\|1-U_e\|^2\right].
 \tag{16}
\]

The lower bound for \(Z_D^{\rm site}\) is also explicit. Its
complete regional fine logarithm obeys the same \(A_2\) Hessian
bound and has zero value and gradient at identity. This follows
from the same derivative proof: the regional Dirichlet operator
retains the gap, locality, derivative ranks and color identity.
Integrate each \(\phi_e\) over the cube \([-1,1]^3\). It lies in
the good ball because \(g\le1/81\). On these cubes
\(\|1-U_e\|^2\le g^2|\phi_e|^2/4\), the Haar Jacobian is at
least \(4/\pi^2\), and the combined on-site plus adverse Pfaffian
exponent is at most
\((1/6816+g^2A_2/2)|\phi_e|^2\le5|\phi_e|^2/27264\).
Consequently

\[
 Z_D^{\rm site}\ge
 \left[\frac{2g^3}{\pi^4}e^{-5/9088}\right]^{244|D|}.
 \tag{17}
\]

For the numerator in (16), compact chord coercivity gives
\(\|1-U_e\|^2\ge|u_e|^2/\pi^2\). On its actual bad domain,
\(\sum_{e\ {\rm in}\ D}|u_e|^2\ge |D|r^2\). Split the
confinement exponent into two equal halves and integrate the remaining
Gaussian over all of \(\mathbb R^3\) for each link. Its exact value is

\[
 \frac1{16\pi^2}\int_{\mathbb R^3}
            e^{-|u|^2/(3408\pi^2g^2)}d^3u
       =852\sqrt{213}\,\pi^{5/2}g^3.
\]

The integral in (16) is therefore at most

\[
 \left[852\sqrt{213}\,\pi^{5/2}g^3\right]^{244|D|}
       \exp\!\left[-\frac{|D|g^{-1/4}}{3408\pi^2}\right].
 \tag{18}
\]

There is no witness union factor: the sum of the squared radii on the
whole bad domain already costs at least one \(r^2\) per bad cell.
Combine (15)–(18). The powers \(g^{732|D|}\) cancel exactly. With
the entire local cost written out, the result is

\[
 \boxed{\displaystyle
 \frac{M_D}{Z_{\rm GOOD}}\le
 \exp\left\{|D|\left[
 -\frac{g^{-1/4}}{3408\pi^2}
 +5051678400+157950\log25920
 +244\log\left(426\sqrt{213}\,\pi^{13/2}e^{5/9088}\right)
 \right]\right\}.}
 \tag{19}
\]

Here \(5051678400=81\cdot62366400\) and
\(157950=81\cdot1944+486\). Every constant is independent of
the torus, the size or shape of \(D\), and its complement.
Equation (19) is a full compact mixed-region estimate relative to
the same nonlinear good reference; it has no arbitrary-exterior
conditional supremum and no assumed Gaussian normalization.

The complete scalar lifted partition is exactly
\(Z_{\rm GOOD}+\sum_{D\ne\varnothing}M_D\). If \(p(g)\)
denotes the displayed exponential in (19) with \(|D|=1\), its
free-energy difference per cell obeys

\[
 0\le\frac1{\text{number of cells}}
        \log\frac{Z_{\rm full}}{Z_{\rm GOOD}}
      \le\log(1+p(g)).
 \tag{20}
\]

The explicit function \(p(g)\) tends to zero as \(g\) decreases to
zero. Conditions (7) alone need not make it smaller than one. For
any fixed support exponent \(a>0\), the additional sufficient choice

\[
 g\le\left[3408\pi^2\left(
 5051678400+157950\log25920
 +244\log\left(426\sqrt{213}\,\pi^{13/2}e^{5/9088}\right)
 +a+\log12800\right)\right]^{-4}
 \tag{21}
\]

gives \(6400e^ap(g)\le1/2\). It is a further explicit coupling
restriction, not a consequence of a small-volume calculation.

Equation (20) follows from the exact disjoint good/bad partition and
\(\sum_Dp^{|D|}=(1+p)^{\text{number of cells}}\), with no
connectedness assertion. The bounded positive scalar factors and
the complete retained/source relative Gaussian estimates of the
cut theorem are available for a subsequent all-source expansion.

## 5. The exact remaining connected quantity

Equation (19) supplies the scalar mixed-region relative normalization
needed before constructing activities. It does not identify the
ratio for a union of far separated bad components with a product.
For example, for disjoint bad regions \(D_1,D_2\), the first missing
connected difference is

\[
 \frac{M_{D_1\cup D_2}}{Z_{\rm GOOD}}
 -\frac{M_{D_1}M_{D_2}}{Z_{\rm GOOD}^2}.
 \tag{22}
\]

The magnitude bound from (19) alone is at most
\(2p(g)^{|D_1|+|D_2|}\); it does not decrease with their separation.
Its analogues of all orders, in the complete retained and original
source coefficient norm, require a support-preserving connected
integration of the exact boundary insertions. The deterministic
boundary logarithm and its inverse-support series are provided in
[connected_boundary_insertion.md](../extraction/connected_boundary_insertion.md).
They do not by themselves bound the normalized gauge expectation
of their products. In particular real source-row bounds alone do
not replace analytic marked coefficient bounds.

The present theorem also does not compare curved shifted good
regions or propagate the all-compact fine gap to later interacting
outputs. These limitations are part of the theorem statement.
C12 remains partial; no acceptance item or score is changed.
