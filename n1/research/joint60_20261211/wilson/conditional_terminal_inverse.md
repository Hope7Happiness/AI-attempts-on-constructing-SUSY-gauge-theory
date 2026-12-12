# Exact first-step Wilson calibration at a fixed terminal spacing

Human operator: Li Botao. Authors: ChatGPT GPT-6 Astra Pro,
`/root/majorana` (classical geometry) and `/root` (complete endpoint
and quantitative inverse). Date: 11 December 2026, Asia/Shanghai.
Input main: `30547abd7e244914dc7db866fa854e93794b83bb`.
Route `wilson_majorana`; frozen criterion C16; related issue #134.
The complete marked integration input is
[uniform_even_coupling_remainder.md](uniform_even_coupling_remainder.md).
The complete assembly and the endpoint/inverse in this note are
covered by the separate internal analytic review in
`../reviews/wilson_complete_coupling_review.md`. No milestone changes here.

The unchanged criterion asks for a relevant/marginal recursion fixed
by physical renormalization data, a nonperturbative remainder inside
the admitted domain, and a relation of tuned bare parameters to those
data. The result below fixes one scalar datum after one actual block.
The terminal spacing is fixed first. Reentry, remaining parameter
conditions, repeated ultraviolet steps and integrated continuum
observables remain separate obligations.

## 1. The original soft classical response

Choose a compatible coarse thermal torus with all periods at least
nine and fix its physical spacing. The fine spacing is one third
of this fixed number. At identity coarse links vary one oriented
link along the original generator `T=-i sigma_3/2`; its trace is
`2 cos(t/2)` and `-2 Tr(T^2)=1`. All other coarse links stay identity.
This external coefficient test leaves all fine and retained variables
in their original integrals.

The classical action is precisely

\[
S_W+4\sum_{\bar e}(a-f),\qquad
S_W=\sum_{p\ {\rm fine}}2(2-\operatorname{Tr}U_p).
\tag{1}
\]

Its actual stationary center is `U_*|_(g=0)` from the preceding
supplier. At `t=0` that center is the identity. The derivative of
the stationary equation identifies its second response with the
minimum, over the complete infinitesimal fine field in the original
forest convention, of

\[
\|\operatorname{curl}A\|^2+\|\bar A-B_3A\|^2.
\tag{2}
\]

These normalizations follow directly from the original Wilson action
and the soft kernel. Indeed `2(2-Tr exp(thT))=4(1-cos(th/2))`
has second derivative `h^2`, and the source identity
`(f-a)_(degree 2)=-|bar A-B_3A|^2/8` gives the second term of (2).
The positive full fine Hessian makes this the actual stationary
response; no fine field is removed in taking the minimum.

The exact `B_3` is equation (6) of
`stage35_followup_20261124/gauge/averaged_compact_block.md`.
Around a coarse plaquette the two root-path differences cancel.
Its curl is the average of the 81 translated three-by-three fine
plaquette surfaces. In each of the two plane directions the
multiplicities of an individual fine face are `1,2,3,2,1`.
The other two directions give nine independent translated planes.
Thus the exact squared row norm is

\[
\frac{9(1^2+2^2+3^2+2^2+1^2)^2}{81^2}
=\frac{361}{729}.
\tag{3}
\]

The periods ensure these local fine faces are not identified. Choose
one coarse plaquette incident on the varied link. Its coarse curl
is `T` or `-T`, with squared norm one. The mismatch curl has four
edge coefficients, so its squared row norm is four. Consequently

\[
\begin{aligned}
1&\le\left(\frac{19}{27}\|\operatorname{curl}A\|
                 +2\|\bar A-B_3A\|\right)^2\\
 &\le\frac{3277}{729}
       [\|\operatorname{curl}A\|^2+\|\bar A-B_3A\|^2].
\end{aligned}\tag{4}
\]

The trial field `A=0` has value one. Therefore, in the full original
normalization,

\[
\boxed{\frac{729}{3277}\le
\left.\partial_t^2
[S_W+4\sum_{\bar e}(a-f)](U_*|_{g=0};\bar U(t))\right|_0
\le1.}
\tag{5}
\]

This is the soft averaged Wilson block. No hard-fiber response or
coordinate count is substituted for it.

## 2. The complete conditional response and its endpoint

Take the second derivative in this same link coordinate of the
negative logarithm of the scalar body of the complete conditional
first-step density. The entire retained and original-source
polynomial remains the output. Selecting this scalar reading for a
renormalization condition does not discard the other coefficients.
Equivalently it is the coefficient obtained by the oriented top
Grassmann insertion in every retained Majorana variable. Its
normalization by the original physical partition does not alter
the reading, since that partition is independent of the external
coarse-link coordinate. The gauge marginal without that insertion
is a different coefficient and is not being substituted.

Use the exact reference in equation (9) of the coupling theorem.
Its 732-dimensional Gaussian factor, four kernels per coarse cell,
normalization `3^(-6 V_c)`, and coordinate Haar constants have no
link-test derivative. The scalar orbit integral equals one. Every
other endpoint factor contributes. The complete reading is

\[
\begin{aligned}
&\frac1{g^2}\left.\partial_t^2
 [S_W+4\sum_{\bar e}(a-f)](U_*|_{g=0};\bar U(t))\right|_0\\
&+\left.\partial_t^2\left\{
 \frac12\log\det(H_u|_{g=0})
 -\sum_e\log J(u_{*,e}|_{g=0})
 -\frac32\sum_{\bar e}\log a(U_*|_{g=0})
 -\log\frac{\operatorname{Pf}(CL|_{U_*|_{g=0}})}{\operatorname{Pf}C}
 \right\}\right|_0\\
&-\left.\partial_t^2\{
 \log(\mathrm{complete\ gas})(\bar U(t);g)
 -\log(\mathrm{complete\ gas})(\bar U(t);0)\}\right|_0.
\end{aligned}
\tag{6}
\]

The middle line of (6) is the endpoint number used below. All its
arguments follow the actual classical stationary curve. Its
derivatives are completely specified by

\[
\begin{aligned}
&\frac12\operatorname{Tr}\left[
 (H_u|_{g=0})^{-1}\partial_t^2(H_u|_{g=0})
 -(H_u|_{g=0})^{-1}\partial_t(H_u|_{g=0})
  (H_u|_{g=0})^{-1}\partial_t(H_u|_{g=0})\right]\\
&-\sum_e\left[\frac{\partial_t^2J}{J}
                    -\frac{(\partial_tJ)^2}{J^2}\right]
 -\frac32\sum_{\bar e}\left[\frac{\partial_t^2a}{a}
                    -\frac{(\partial_ta)^2}{a^2}\right]\\
&-\frac12\operatorname{Tr}\left[
 L^{-1}\partial_t^2L
 -L^{-1}(\partial_tL)L^{-1}(\partial_tL)\right],
\end{aligned}
\tag{7}
\]

evaluated at `t=0` on that same curve. Every trace includes all
original coordinates. The factor one half in the last line is
the full Majorana Pfaffian logarithm. No physical massless inverse
is used: `L=D_W+Q^dagger Q` is the original uniformly lifted matrix.

Here is one explicit, volume-independent absolute bound for the
middle line. Retain the existing constants `L_g,C_J,C_comp,L_f,a`
of `complete_reference_budget.md`, Sections 3--4, with their
stationary-series inputs taken at the classical limit. The label
`g` in `L_g` means the source's gauge-Hessian budget; all of those
budget selections are fixed before the coupling is varied.
The unadorned `a` in the exponential budgets below is that source's
support exponent; `a(U_*|_(g=0))` remains the path-average determinant.

The additional scalar has the original full local estimate
`||a-1|| <= 2(30s)^2 <= 1/128` at `s<=1/480` before stationary
substitution. Its logarithm norm is at most `1/127`. There are
four kernel anchors per coarse cell, at most 81 possible cell
anchors for a fine root, and a complete collar of at most 6561
fine sites. Thus the original composition theorem gives

\[
\left\|\frac32\sum_{\bar e}\log a(U_*|_{g=0})\right\|_{
 \mathrm{fine\ root},4\beta}
\le\frac{486}{127}C_{\rm comp}e^{26244a}.
\tag{8}
\]

The same positive radius reductions as the reference-budget source
are allowed. Its fine-to-coarse root conversion costs 81. Two
derivatives cost `2! rho^(-2)`, and the tested link has two endpoint
roots. Therefore the absolute endpoint response is at most

\[
\frac{324}{\rho^2}
\left[\frac12L_g+C_J+\frac12C_{\rm comp}L_f
                  +\frac{486}{127}C_{\rm comp}e^{26244a}\right].
\tag{9}
\]

All constants in (9) are fixed finite inputs. In particular no
unknown extensive determinant is called an endpoint constant.

## 3. Full remainder price and a strict inverse

The uniform coupling theorem uses a fine-rooted final norm.
Its two-coupling-derivative bound is `sigma/r_g^2`, its first
derivative bound is `sigma |g|/r_g^2`, and its difference from
zero is bounded by `sigma g^2/(2r_g^2)`. The fine-to-coarse cost
81 must also be paid for these terms. Consequently the last line
of (6) and its coupling derivative have bounds

\[
\frac{162\sigma g^2}{\rho^2r_g^2},\qquad
\frac{324\sigma|g|}{\rho^2r_g^2},
\tag{10}
\]

respectively. These are complete compact-gas estimates, including
the rough part and the entire original source algebra. They are
not unmarked upper bounds differentiated after the fact.

Shrink the already admitted positive `g_0` so that

\[
g_0\le\frac14,\qquad
g_0^4\le\frac{9\rho^2r_g^2}{13108\sigma}.
\tag{11}
\]

Using `3277*324=1061748` and `729/1061748=9/13108`, equations
(5), (10) and (11) give the actual coupling slope

\[
\partial_g(\text{reading (6)})
\le-\frac{1458}{3277g^3}
       +\frac{324\sigma g}{\rho^2r_g^2}
\le-\frac{729}{3277g^3}<0.
\tag{12}
\]

The reading tends to positive infinity as `g` tends to zero.
At `g=g_0` its value is no greater than the bound (9) plus
`3/(2g_0^2)`. Hence every prescribed real response strictly above
that threshold has exactly one solution in `(0,g_0]`.
The terminal physical spacing and this response are fixed before
choosing the input coupling.

## 4. Exact interval and nonperturbative inverse error

Subtract the endpoint number, the middle line of (6), from the
prescribed response. The result is positive. Equations (5), (10)
and (11) imply that its value lies between one half and three
halves of the exact classical response divided by `g^2`.
Using the extremal bounds in (5) yields

\[
\frac{729}{6554[\text{prescribed response}-\text{endpoint in (6)}]}
\le g^2\le
\frac{3}{2[\text{prescribed response}-\text{endpoint in (6)}]}.
\tag{13}
\]

Before replacing the classical response by its extrema, the upper
bound is three halves of that exact response divided by the same
positive difference. Substitute this sharper upper bound into the
remainder in (10). Dividing the exact equation (6) by the classical
response gives

\[
\left|
 \frac1{g^2}
 -\frac{\text{prescribed response}-\text{endpoint in (6)}}
 {\left.\partial_t^2[S_W+4\sum_{\bar e}(a-f)]
       (U_*|_{g=0};\bar U(t))\right|_0}
\right|
\le\frac{243\sigma}
 {\rho^2r_g^2[\text{prescribed response}-\text{endpoint in (6)}]}.
\tag{14}
\]

Indeed the factor is exactly `162*3/2=243`; the classical response
cancels in this bound. Multiplying the equation instead by `g^2`
and dividing by the positive difference yields

\[
\left|
 g^2-
 \frac{\left.\partial_t^2[S_W+4\sum_{\bar e}(a-f)]
             (U_*|_{g=0};\bar U(t))\right|_0}
 {\text{prescribed response}-\text{endpoint in (6)}}
\right|
\le\frac{729\sigma}
 {2\rho^2r_g^2[\text{prescribed response}-\text{endpoint in (6)}]^3}.
\tag{15}
\]

Here the factor is `162*9/4=729/2`, and the square of the
classical response is at most one. Both errors use the actual
complete output and its complete stationary endpoint.

## 5. Scope and retained obligations

Substitution of this calibrated `g` into the exact first-step
identity keeps the original compact Wilson law, all 244 independent
links per cell, all 80 forest-orbit variables, all twelve retained
Majorana coordinates per cell, all original source rows, contacts,
and saturated coefficients. The mass remains the explicitly fixed
bare value zero. It is not asserted to be the interacting critical
Wilson mass. No wavefunction or second marginal condition has been
tuned by selecting the one scalar response.

The estimates and the common response threshold are independent of
box size. The inverse at this point is selected in each admitted
finite terminal box. A common volume limit for that Wilson inverse
is not proved here. The original physical coarse integration,
simultaneous mass and wavefunction conditions, complete output
reentry and arbitrarily many ultraviolet steps remain open.

This is a partial C16 supplier using the separately reviewed complete
Wilson coupling theorem in (10). It is not completion of C16 or a
constructed continuum supersymmetric theory. Scientific acceptance
and any resulting default-partial credit require a separate assessment.
The criterion, weight and score are unchanged by this research file.
