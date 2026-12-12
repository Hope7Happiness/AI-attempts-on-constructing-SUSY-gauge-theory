# Two coupling derivatives of the complete first Wilson block

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
internal AI agent `/root/majorana`. Date: 11 December 2026,
Asia/Shanghai. Input main: `30547abd7e244914dc7db866fa854e93794b83bb`.
Route: `wilson_majorana`. Related issues #134 and #140. This is a
separate first-step supplier, not completion of either issue.

Sections 1–6 prove the first-step complete even coupling estimate
(25), with constants independent of the admitted volume. The scalar
normalizer and rough-coefficient repairs are separately attributed
and reviewed in the linked files. The present full assembly requires
its own signed analytic review. This author note changes no milestone.

The input is the original compact Wilson action and full adjoint
Wilson–Majorana field at fixed bare mass zero, with the exact normalized
factor-three averaged gauge and Majorana kernels. There are 244
independent links, 732 real gauge coordinates and 80 forest-orbit Haar
variables per coarse cell. Every source and compact rough field is kept.

Coupling derivatives keep the bare mass, original source rows and
their raw radii fixed. The final norm in (25) is explicitly the
original **fine-vertex-rooted** complete support norm at exponent
`sigma/2`, including all coarse Taylor and exterior coefficients.
Passing to a coarse-cell root costs at most 81, as in
`complete_reference_budget.md`, Section 6. A two-mark derivative on
one coarse link therefore costs at most `324/rho^2` from this norm:
81 for the root conversion, two endpoint roots, and `2! rho^(-2)`.

## 1. The exact normalized kernel and the classical center

Use the source notation of
`stage35_followup_20261124/kernel_normalization/exact_normalization.md`:
`M` is the average of all 81 original transports, `a=sqrt(det M)`,
`f=Tr(bar U^(-1)M)/2`, and `t=4/g^2`. The new scalar supplier
[su2_kernel_coupling_derivatives.md](su2_kernel_coupling_derivatives.md)
proves on the original disk

\[
\begin{aligned}
K_{3,1,g}={}&\frac{e^{4/g^2}}{Z(4/g^2)}
e^{-4(a-f)/g^2}a^{3/2}\\
&\times\exp[-\log(1+\varepsilon(4a/g^2))
                 +\log(1+\varepsilon(4/g^2))].
\end{aligned}\tag{1}
\]

The coupling-independent classical action is exactly

\[
S_W+4\sum_{\bar e}(a-f),\qquad
S_W=\sum_{p\ {\rm fine}}2(2-\operatorname{Tr}U_p).
\tag{2}
\]

In the old stationary notation it is `mathcal S_0|_(g=0)`.
Consequently the center used here is `u_*|_(g=0)`, not the old
finite-coupling stationary point. Its limiting Hessian and inverse
satisfy the same uniform bounds

\[
H_u|_{g=0}\ge(4M_g)^{-1}\mathbf1,
\qquad\|(H_u|_{g=0})^{-1}\|_{\rm weighted}\le2B.
\tag{3}
\]

Indeed the scalar coefficient estimates give uniform local convergence
of the full original dimensionless action to (2). The strict contraction
and weighted inverse estimates of `curved_stationary_mean.md`, equations
(3)–(9), pass to the local limit. For the stronger **complete connected
supports**, use `stage40_connected_20261124/compact/all_depth_stationary_mean.md`
at the same main pin, blob `a61cdece1bd80c217f6f532f1fdc7458f3509e22`.
Its equations (11)–(16) construct the connected inverse, including
absolute constants, and (17)–(23) give the full rooted contraction
with Lipschitz constant at most one quarter. At step zero the scalar
supplier makes the action, force and Hessian converge in these same
coefficient norms. The inverse difference is exactly
`H_E(g)^(-1)[H_E(0)-H_E(g)]H_E(0)^(-1)`; the two root placements
are bounded by the source's row/root product rule. The contraction
differences are therefore at most four thirds of their uniform
input differences, and tend to zero. This proves convergence of the
complete stationary series, with every connected support retained.
Pointwise exponential inverse decay alone is not used for this step.
It does not yet prove the differentiated compact integral.

All of `a^(3/2)` and the last exponential in (1) remain in the
fluctuation law. They include their constant, linear, quadratic and
higher coordinate terms. In particular the new center does not make
their force vanish. The normalizer supplier establishes a twice
continuously differentiable even extension of the difference
`log(1+epsilon(4a/g^2))` minus `log(1+epsilon(4/g^2))`, whose
endpoint second derivative is exactly

\[
-\frac3{16}(a^{-1}-1).
\tag{4}
\]

The residual exponent in (1) is its negative, and has second
derivative `+3(a^(-1)-1)/16` at zero.

The split is not used at a rough zero of `det M`. On the complete
real compact fiber, `0<=a<=1`, `f<=a`, and

\[
\log Z(t)-\log Z(ta)
=\int_{ta}^t Z'(s)/Z(s)\,ds\le t(1-a),
\tag{5}
\]

because `Z'/Z` is a mean in `[-1,1]`. Hence the full original kernel
obeys the exact pointwise inequality

\[
0<K_{3,1,g}\frac{Z(4/g^2)}{e^{4/g^2}}
\le e^{-4(a-f)/g^2}.
\tag{6}
\]

It holds also at `M=0`. Rough denominator derivatives are taken in
the original Haar integral and not in a square-root expression.

## 2. Exact full source factors

The physical first-step identity is

\[
3^{-6V_c}\frac{\operatorname{Pf}(CL)}{\operatorname{Pf}C}
\exp\left[-\frac12\chi^TC(3-3QL^{-1}Q^\dagger)\chi
 +\sqrt3\,\eta^TFL^{-1}Q^\dagger\chi
 -\frac12\eta^TFL^{-1}C^{-1}F^T\eta\right],
\quad L=D_W+Q^\dagger Q.
\tag{7}
\]

It is `averaged_compact_block.md`, equation (4). The original
`gap_and_locality.md` proves `||L^(-1)||<=2592` on every compact
configuration at the fixed mass zero. Its complex chart, complete
inverse atoms and source coefficients retain the thermal seam and
every original spinor. Differentiating uses the exact full inverse:

\[
\begin{aligned}
\partial_gL^{-1}&=-L^{-1}(\partial_gL)L^{-1},\\
\partial_g^2L^{-1}
 &=2L^{-1}(\partial_gL)L^{-1}(\partial_gL)L^{-1}
 -L^{-1}(\partial_g^2L)L^{-1}.
\end{aligned}\tag{8}
\]

No physical massless inverse or degree restriction occurs. A fixed
finite physical source word has the required finite link derivative
budgets. Arbitrary nonsmooth source rows are not assigned them.

The zero-coupling stationary expression, with the complete marked
endpoint established in Section 6, is the following complete
reference multiplied by
`exp[log(complete gas)(g)-log(complete gas)(0)]`:

\[
\begin{aligned}
&\left[\frac{e^{4/g^2}}{Z(4/g^2)}\right]^{4V_c}
\frac{|g|^{732V_c}(2\pi)^{366V_c}}{(16\pi^2)^{244V_c}}
3^{-6V_c}
e^{-[S_W+4\sum_{\bar e}(a-f)]_{u_*|_{g=0}}/g^2}\\
&\quad\times
\frac{\prod_eJ(u_{*,e}|_{g=0})
      \prod_{\bar e}a(u_*|_{g=0})^{3/2}}
     {\sqrt{\det(H_u|_{g=0})}}
\frac{\operatorname{Pf}(CL|_{u_*|_{g=0}})}{\operatorname{Pf}C}\\
&\quad\times\int\prod_{\omega=1}^{80V_c}dH(\omega)
\exp\left[-\frac12\chi^TC(3-3QGQ^\dagger)\chi
 +\sqrt3\eta^TF_\omega GQ^\dagger\chi
 -\frac12\eta^TF_\omega GC^{-1}F_\omega^T\eta\right]_{u_*|_{g=0}}.
\end{aligned}\tag{9}
\]

Here `J` is the exact old Haar Jacobian
`[sin(|u|/2)/(|u|/2)]^2`. The powers are those of the original
732-dimensional conditional integration, not the overlap fiber.
The orbit integral is one only in the scalar body. General source
rows require the full displayed integral. The reference-budget
identity `H_v=B_v^T H_u B_v` and Haar invariance account for its
single determinant and single Haar factor; Gaussian-ball probabilities
are not inserted again.

## 3. Direct marked local calculations

For a centered local classical atom, use the existing Taylor remainder
notation `R`. Its full value and first derivative at the center are
subtracted; the sum of all first derivatives vanishes for (2).
For its fixed displacement `v` the exact identities are

\[
\begin{aligned}
R(gv)/g^2&=\int_0^1(1-t)D^2R(tgv)[v,v],dt,\\
\partial_g[R(gv)/g^2]
 &=\int_0^1t(1-t)D^3R(tgv)[v,v,v],dt,\\
\partial_g^2[R(gv)/g^2]
 &=\int_0^1t^2(1-t)D^4R(tgv)[v,v,v,v],dt.
\end{aligned}\tag{10}
\]

Thus the first derivative has the actual tensor envelope
`M_3|v|^3/6`; the second derivative of its exponential has both terms

\[
M_3^2|v|^6/36+M_4|v|^4/12.
\tag{11}
\]

The tensor coefficients are bounded by the source's complete local
analytic norm and fine-slot Cauchy derivatives through order four.
No remainder of higher coordinate degree is omitted in (10).
The fine Taylor function in (10) uses the actual multiplicative
argument `(U_*|_(g=0)) exp(i g phi dot sigma/2)`, as in the source
guarded map. The undifferentiated gas subtracts the complete quadratic
form `v^T(H_v|_(g=0))v/2` from that sum, because (9) already integrates
this form. It has zero coupling derivative, so (10)–(11) remain the
exact derivative formulas. In the local staircase implementation,
subtract its staircase quadratic instead and retain the whole Hessian
difference as a quadratic activity. At zero coupling the complete
Gaussian recombines into the same determinant (9), using only
`H_v=B_v^T H_u B_v` and the exact Haar identity to convert charts.
The two exact
splits are alternatives and are not added to each other.

At fixed link arguments the extra scalar residual in (1) and its
two coupling derivatives have the complete coefficient bounds

\[
\frac{256}{31}g^2x^2,\qquad
\frac{1792}{31}|g|x^2,\qquad
\frac{28928}{31}x^2.
\tag{12}
\]

Their further link derivatives follow by the reserved Cauchy radius.
The actual endpoint continuity follows from equation (13) of the
scalar supplier. The `a^(3/2)` and Haar factors have their ordinary
complete local derivatives. Differentiating (7) uses (8), with every
source contraction and both product orders retained.

On the original rough compact integral the scalar supplier gives

\[
|\partial_g\log K_{3,1,g}|\le16/|g|^3,\qquad
|\partial_g^2\log K_{3,1,g}|
\le48/g^4+64/g^6.
\tag{13}
\]

The square of the first logarithmic derivative is retained when
differentiating the kernel itself. All these are derivatives of the
actual integrand, not derivatives of an old upper bound.

## 4. Exact labelled limiting matching and the smooth partition

Use the original guarded map with its displacement equal to the full
stationary series `u_*|_(g=0)`. Keep every denominator guard: if a
denominator meets a genuinely rough variable, the whole denominator
stays on the original real compact cycle. Use the original labels
`s_i,P_i,T_i,Q_i` of `all_depth_guarded_action_matching.md`, main
blob `8f32c9255fc776bf007c4073af1d63a7a9aa94d2`, equations (2)–(5).
Every original kernel retains its label when its dimensionless
potential is taken to zero coupling. The exact limiting identity is

\[
\begin{aligned}
&[S_W+4\sum(a-f)](z,F)-[S_W+4\sum(a-f)](z,u_*|_{g=0})\\
&\hspace{20mm}=S_{E,0}(v)+\sum_iQ_i(z,v)|_{g=0}.
\end{aligned}\tag{14}
\]

All homogeneous linear subtractions remain. Their complete sum is
zero by the stationary equation for (2). The positive comparison and
weak envelopes must be taken in the same limiting representation;
their strict original margins cannot be replaced by a bare Hessian
bound alone. To verify the complete weak bound, use the original
`Q_i=T_i(z,A,v)-T_i(0,0,v)`. On a fully frozen denominator branch,
every argument has `F_A=F_0=U`. The two denominator logarithms
cancel exactly before any limit or fine derivative; the limiting
`a(U)` cancels as well. The stationary value and linear endpoint
subtractions lie in the small analytic chart. On the other branch
the full norm has `||a-1||<1/8`, giving uniform analytic convergence.
Thus the source's independent doubled-slot kernel budget 128 passes
to this labelled difference. Its complete near/far argument gives

\[
|Q_i|_{\rm env}\le\theta D_0M_i\sum_{e\in W_i}|v_e|^2,
\qquad
\frac{4e^{1/8}\theta D_0\mathcal M_Q}{\kappa_Q}
 \left(1+\frac{2R_A^0}{r_{\rm sub}}\right)
\tag{14a}
\]

for the individual energy envelope and its full rooted activity
sum, respectively. These are exactly source equations (7)–(13),
including absolute stationary constants and remote roots. The
strong positive-cut inequalities pass pointwise to their original
finite nonnegative atoms. They are used only as envelopes, never
differentiated at a nonsmooth zero of the path average.

At the first step the Wilson plaquettes and 81-path
kernel have finite fine footprints. A fixed length containing those
footprints, the original finite guard neighborhoods, and the finite
Gaussian comparison is sufficient. Stationary coefficient supports
and the entire Gaussian covariance remainder remain in the rooted
norms. They are not additional physical compact coordinates. This
first-step specialization does not differentiate the all-depth
integer `L(g)`.

Equation (14) by itself is not the physical density. On every good
footprint, keep the complete additional logarithmic factor

\[
\frac32[\log a((U_*|_{g=0})e^{ig\phi\cdot\sigma/2})
                 -\log a(U_*|_{g=0})]
-\log(1+\varepsilon(4a/g^2))
+\log(1+\varepsilon(4/g^2)).
\tag{15}
\]

Its force, quadratic term and all higher terms remain. The first
difference has a good norm bounded by the original complete local
tensor constant times the fixed angle `r`; (12) bounds the residual
by a constant times `g^2`. Reducing `r` and then `g_0` allocates
these extra good factors a primitive budget. Central Pfaffian and
source variations use this same center and the full identities
(7)–(8), not the old finite-coupling central values.

On rough footprints keep each original smooth kernel as one entire
differentiated primitive. The separately reviewed
[guarded_rough_kernel_coefficients.md](guarded_rough_kernel_coefficients.md)
proves the complete coarse restoration costs `8192/5145<2` on its
analytic branch and `(8/7)^(3/2)<2` on its frozen branch. This uses
exact cancellation of the coarse numerator before taking the norm.
It is a coefficient bound, not just a real scalar bound. Charge
two only to touched kernels: a collar of `n` bad cells meets at most
`4 v_col n` kernels, adding at most `4 v_col log(2) n` to its
exponential cost. Stationary-slot root attachments are paid by the
same doubled-slot composition factor in (14a). Coupling and
fine-link derivatives act on the original Haar integral, including
the full nonrough neighboring arguments. The bounded-cumulant
formula in the scalar supplier gives a finite word price, negative
powers of `g`, and at most two additional Gaussian coordinates.
One must not differentiate the square-root domination at `M=0`.

For the contour use precisely the three-times differentiable guard
of the preceding repair, with derivative bounds
`35/(16 tau)`, `105/(4 tau^2)`, `210/tau^3`. Impose its doubled
Jacobian budget by shrinking the absolute stationary constant and
coarse radius together. The support and value conditions used in
(14a) are unchanged. Two derivatives of the full Jacobian then use
at most its third coordinate derivative.

For the auxiliary partition use that same degree-seven function
evaluated at `2 tau/3+4 tau |v_e|^2/(3r^2)`. It equals one at
`|v_e|<=r/2`, zero at `|v_e|>=r`, and lies in `[0,1]`. Its first
three coordinate derivative norms are bounded, respectively, by

\[
\frac{35}{6r},\qquad\frac{385}{2r^2},\qquad
\frac{40880}{9r^3}.
\tag{15a}
\]

These follow by the ordinary chain rule, using
`||D b||<=8 tau/(3r)`, `||D^2 b||<=8 tau/(3r^2)` and `D^3 b=0`
on the transition interval. Take their product over a cell's 244 free links and expand
that factor plus its complement. Their sum is exactly one before
integrating any physical field. A good term has the old domain
`|v_e|<=r`; a rough term contains an actual link at `|v_e|>=r/2`.

The first derivative of this product is bounded by
`35/(6r)` times the sum of the 244 displacement norms. Its second
derivative has diagonal coefficient `385/(2r^2)` and ordered
off-diagonal coefficient `(35/(6r))^2`. Thus its complete finite
coefficient sums cost at most `244*35/(6r)` and
`244*385/(2r^2)+244*243*(35/(6r))^2`.

For good Mayer corrections use the product of the same radial
function with `r` replaced by `2r`. It equals one on the physical
good support and vanishes by `2r`; impose `2r` inside the original
analytic good angle. The first two extension derivative budgets
are given by (15a) with `r` replaced by `2r`, summed over the actual
finite footprint. Differentiate the product of this cutoff and the
complete original Mayer correction, retaining both cross terms.
Use the same extension
for every coefficient. Outside the original good support, the
expanded terms cancel pointwise as in `auxiliary_gaussian_extensions.md`,
Section 4. Physical rough variables retain the full compact cycle.

Apply the same smooth extension to every auxiliary Gaussian factor
whose old envelope assumes a principal-domain argument, not only
good Mayer corrections. For each `Q_i` correction, bounded rough
restoration, guarded source/Jacobian atom and any other such factor,
multiply at the correction or factor level by the `r -> 2r` cutoff
on its actual nonrough integrated footprint. Physical rough variables
and dummy Gaussian coordinates are not extra cutoff arguments. The
first-step tail is zero. This replaces all sharp auxiliary principal-
domain indicators of `auxiliary_gaussian_extensions.md`, Sections 2–3.
For a rough kernel this extension multiplies its combined original-
kernel primitive before marking; it does not license separate
derivatives of the square-root envelope and restoration.

Every extension equals one on the unexpanded physical support. Keep
the same extensions for all coefficients, original tags, and every
term of the Gaussian-test expansion. That expansion then cancels
outside its physical support pointwise, together with its first two
coupling derivatives. Extension derivatives have the finite prices
(15a), with `r` replaced by `2r`, on their actual footprints. The
old energy bounds hold on the larger `2r` chart and vanish outside
it. All product-rule cross terms are included in the marked budgets.

A differentiated `Q_i` without a physical rough variable in its
actual footprint has the centered Taylor identity (10) without
negative coupling powers. If its footprint has a physical rough
argument, differentiate the original smooth labelled expression
first and assign its inverse powers to that actual rough component
using (19). A remote coarse attachment is not an extra rough
integration variable.

Differentiate the smooth partition factors directly. Their first
and second coupling derivatives are coordinate derivatives contracted
with one and two copies of `phi`. Their support is the actual shell
`r/2<=|g phi|<=r`, so they retain its rare charge. No discontinuous
moving boundary or logarithm of a vanishing cutoff is differentiated.
This is an exact auxiliary partition of the same measure.

The original labelled expansion uses only three properties of these
partition weights: the cell identity that their sum is one, the
bound by one, and the declared good/rough supports. Their products
remain local to the same 732 coordinates per cell. An original
positive good atom is still excluded exactly when its footprint
meets the labelled physical bad set. Its rough restoration contains
the complete original kernel before any coupling derivative. The
same fixed collars join any bad cells touching that kernel, so that
label occurs once. The Gaussian test is now the cell weight minus
one; its absolute value is at most one, it vanishes when every
`|g phi_e|<=r/2`, and it retains its original cell support and rank.
No additional positive matrix is introduced by a bounded multiplier.
Thus the original simultaneous strong cuts and weak sums hold with
their original matrices, the lowered threshold, and the displayed
fixed restoration cost. The smooth derivatives add the finite
polynomials already specified, whose common precision is paid in
Section 5. These verifications provide the labelled primitive
interface used in Section 6.

## 5. The joint Gaussian price and direct primitive derivative budgets

Use the actual constants `p,delta_0,eta` of
`uniform_interacting_compact_component.md`, equations (10), (11)
and (16), with its `all_depth_finite_covariance_core.md` specialized
to the first step. Its strong precision is `delta_0`; the full weak
sum obeys `p sum W_i<=delta_0/16`. Thus the remaining `phi` precision
is at least `15 delta_0/16`. Joint square completion costs four,
giving precision `15 delta_0/64`. Since `8p eta/delta_0<=1/24`,
the active-density perturbation costs at most `delta_0/192`, a
fraction `1/45` of that joint precision. Consequently its marginal
covariance is at most

\[
\frac{45}{44}\frac{16}{15\delta_0}
=\frac{12}{11\delta_0}<\frac2{\delta_0}.
\tag{15b}
\]

This is one common original constant system, including every weak
factor. Choose
`0<lambda<=min{1,delta_0/(16p)}`, with the original Hölder exponent
`p`. A complete term with at most two coupling marks has extra
Gaussian degree at most six by (10)–(11). Combine repeated powers
at each marked site before taking a moment. The exponential series
gives

\[
\prod_{e\in D}|\phi_e|^{n_e}
\le6!\left(1+\frac8\lambda\right)^6
\exp\left[\frac\lambda8\sum_{e\in D}|\phi_e|^2\right],
\qquad\sum_e n_e\le6.
\tag{16}
\]

Inside the activity's `L^p` norm, the normalized joint determinant
price is bounded by

\[
\left(1-\frac{p\lambda}{2\delta_0}\right)^{-3|D|/(2p)}
\le(1-1/32)^{-3|D|/(2p)}<2^{|D|}.
\tag{17}
\]

One exponential is used even when the two cubic factors share every
coordinate. The remaining precision exceeds half the old margin.
Assign the common price `4^6 6! (1+8/lambda)^6` to each marked
primitive; their product dominates the one joint price for a complete
term. Every rough envelope is weakened, including unmarked ones,
because a marked factor may depend on its coordinates. No total-
volume determinant or independent moment for an overlapping factor
is introduced.

After reducing the threshold to `r/2` and keeping half the remaining
precision, conservative original physical rough and auxiliary
Gaussian-test exponents are

\[
e^{-h r^2/(16\pi^2g^2)},\qquad
e^{-\delta_0r^2/(128pg^2)}.
\tag{18}
\]

The original Haar constants, ranks, source caps, collars and scalar
normalizers remain. For a positive rare exponent `b`, the exact
exponential-series inequality

\[
|g|^{-2j}e^{-b/g^2}
\le j!(2/b)^j e^{-b/(2g^2)},\qquad j\ge0,
\tag{19}
\]

pays negative powers from the actual differentiated rough kernels,
action and relative normalization. For a component of `n` original
bad cells, two marks have a fixed incidence constant times `(n+1)^2`
locations. Choose `g_0` so the remaining full fixed-collar animal
weight is at most `1/4` per cell. Root and mark sums then use

\[
\sum_{n\ge1}n4^{-n}=4/9,\qquad
\sum_{n\ge1}n^24^{-n}=20/27,\qquad
\sum_{n\ge1}n^34^{-n}=44/27.
\tag{20}
\]

A twice-marked inverse network of length `ell` gains at most
`(ell+1)^2` positions. Its original fixed ratio `q_N<1` gives

\[
\sum_{\ell\ge0}(\ell+1)q_N^\ell=(1-q_N)^{-2},\qquad
\sum_{\ell\ge0}(\ell+1)^2q_N^\ell=(1+q_N)/(1-q_N)^3.
\tag{21}
\]

Use the existing two-mark notation `N_1,N_2` for positive rooted
primitive derivative budgets, evaluated on Wilson primitives. They
are constructed before the quantum logarithm: differentiate each
actual primitive once or twice, retain all coefficients, distribute
the product-rule locations, apply (10)–(13), (16)–(21), and sum the
original support weights and attachment paths. Convert roots by
summing all 81 fine sites and 324 oriented-link slots of a coarse
cell, with its 244 free links and 80 orbit variables. The complete
central mean, Pfaffian and source changes are included.
These converted positive sums are conservative upper bounds for
the fine-rooted marked input required by the Gaussian theorem.

All local derivative and guard norms are finite input constants;
(20)–(21) sum the two infinite labelled families. The bare interaction
is zero. Section 4 establishes their common labelled primitive
representation and complete simultaneous envelopes, so these
`N_1,N_2` are finite, volume-independent input bounds. They are not
assumptions about derivatives of the unknown integrated output.

## 6. The complete connected conclusion and its first-step scope

Use the same selection order as the original component theorem.
Require each of its nine unmarked primitive families to have target
`epsilon_P/32`, and the two additional good scalar families in
(15) to have that same target. The sum is at most
`11 epsilon_P/32<epsilon_P/2`. The original explicit angle and
coarse/source-radius inequalities enforce their smaller targets;
use `2r` in their good-field budgets to cover the smooth extensions.
The new local logarithm difference is bounded by its actual finite
first fine-derivative tensor budget times `2r`, and the residual
by (12). Their targets are obtained by one further reduction of
`r` and `g_0`. The corrected contour budget is the explicit doubled
bound in the rough-kernel repair. The full fixed-collar rare budget
includes its additional `4 v_col log(2)` exponent and the weakened
charges (18); reducing `g_0` enforces its target. Every choice is
positive, volume independent and made before the coupling varies.
With this established complete primitive interface, set

\[
r_g=\min\{1,\epsilon_{\rm P}/[64(1+N_1+N_2)]\}.
\tag{22}
\]

Two commuting square-zero coefficient marks of radius `r_g`, with
their product retained, encode the two ordinary coupling derivatives.
The mixed coefficient is the second derivative without a factor
one half. The full primitive norm is at most

\[
\epsilon_{\rm P}/2+2r_gN_1+r_g^2N_2
\le35\epsilon_{\rm P}/64<\epsilon_{\rm P}.
\tag{23}
\]

The original overlap, complete Majorana forest and second overlap
majorants are respectively

\[
\frac{v}{1-v/(16a)},\qquad
\frac{A_fv}{1-8B_fv},\qquad
\frac{v}{1-2v/a}.
\tag{24}
\]

They retain all physical exclusions and full supports. After actual
compact and orbit Haar integration, the finite-collar Gaussian
theorem gives logarithm norm `sigma/2` in the enlarged coefficient
algebra. Its mixed coefficient gives `sigma/(2r_g^2)`; a factor-two
margin yields

\[
\begin{aligned}
\|\partial_g^2\log(\mathrm{complete\ gas})(g)\|
&\le\sigma/r_g^2,\\
\|\partial_g\log(\mathrm{complete\ gas})(g)\|
&\le\sigma|g|/r_g^2,\\
\|\log(\mathrm{complete\ gas})(g)-\log(\mathrm{complete\ gas})(0)\|
&\le\sigma g^2/(2r_g^2).
\end{aligned}\tag{25}
\]

For the endpoint, good marked terms converge by the local identities
and their common Gaussian moments. Rough derivatives vanish by (19).
Uniform absolute convergence of the same marked primitive family
then gives continuous derivatives of the connected logarithm. The
exact change `phi -> -phi`, with the even auxiliary partition, gives
evenness and first derivative zero at zero. Integrating the first
bound twice yields the other two. The complete zero-coupling
Gaussian recombines into (9), including its whole source-orbit factor.

The limiting-center guarded matching, complete restoration factors,
and all smooth auxiliary extensions have been verified in the same
primitive representation in Sections 4–5. Equation (25) therefore
holds for the actual full first block, including its rough part,
on the original fixed coarse domain and fixed positive source radii.
Every mass and source definition is held fixed during these real
coupling derivatives. The result does not establish repeated
ultraviolet recursion, mass tuning, output reentry or a continuum
current bound. The companion terminal calibration may use this
first-step remainder only at that explicit scope.

No Lean declaration or build is claimed. The associated
`check_marked_assembly_arithmetic.py` verifies 18 exact scalar
identities, including the guard, 244-link incidence, common Gaussian
precision and fine-root conversion. Its receipt is
`marked_assembly_arithmetic_check.json`. These finite checks do not
replace the analytic compact assembly or its independent review.
