# Original collar curvature and complete connected one-link sources

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305); task overlap-adjoint-20261205; adjoint overlap C14/C15/C18 supplier. Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root`. Distinct internal AI review is recorded separately. Input main: `46e4833947d6dbacaab3a176084274671ddeb27a`, 12 December 2026 (Asia/Shanghai).

This proves estimates for the original compact gauge weight and an actual conditional integration in its first physical gauge fiber. The whole one-link support, lifted Majorana density, complete fine and retained source polynomial, contacts and thermal seam remain present. It is not a joint gauge-fiber gap or a physical massless normalization theorem.

## 1. Original inputs and metric

Use `f`, `w=f*f`, `W_beta` from [gauge_weight.md](gauge_weight.md); the normalized kernel and increasing-coordinate tree from [uv20_exact_blocking.md](uv20_exact_blocking.md); the full-collar gap and positive orientation from [donor334-first-lift-review.md](donor334-first-lift-review.md); and the complete joint quadratic of [all_source_first_lift_envelope.md](all_source_first_lift_envelope.md), equations(5),(11)–(13). Its complete joint matrix has norm at most159. The centered logarithmic identity is from [actual_fiber_local_mass_connected.md](actual_fiber_local_mass_connected.md). The companion receipt pins each input blob.

The November definitions were also read directly at chiral donor `986dd35e0c0c930b90b0cd5886fb066ff7126be0`: [Operator/Gap.lean](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean), `WilsonFrame.lap`, `diff`, `inc`, `H0`, `H`, `gap`; and [Lattice/Overlap.lean](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean), `WilsonFrame.overlap`, `gw`. Only the full operator and gap are used. The explicit adjoint and temporal-only-seam extension is the existing [complete-operator audit](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md); no restricted field space or donor continuum claim is imported.

SU(2) has the metric of the unit three-sphere. A fundamental Lie-algebra generator of operator norm one gives unit speed. The original radial angle `theta` has fundamental trace `2 cos(theta)`; the Ricci tensor is twice this metric. A generator with an extra factor one half would rescale the constants. The bump is
\[
f(\theta)=\exp\left[-\frac1{1-115200(1-\cos\theta)}\right],
\quad 0\le\theta<2\arcsin(1/480),
\tag{1}
\]
and zero elsewhere. Its convolution is positive exactly for
\[
0\le\theta<4\arcsin(1/480)<1/100.\tag{2}
\]
The strict last bound follows from `sin(1/400)>1/480`, using `sin x>=x-x^3/6`. Positivity follows by placing the integration point near a midpoint of the two centers. Beyond this radius the two open bump balls are disjoint. This is the support of the original weight, not an additional cutoff.

## 2. Exact radial convolution and full-support Hessian

Consider the literal Euclidean radial function `(sin|x|/|x|) f(|x|)` on R^3, continuously extended at zero and zero beyond the bump support. Angular Haar integration, with normalized measure `sin^2 r dr dOmega/(2 pi^2)`, gives
\[
w(\theta)=\frac1{\pi\sin\theta}
\int_0^{2\arcsin(1/480)} f(r)\sin r
\int_{|r-\theta|}^{r+\theta}f(t)\sin t\,dt\,dr.
\tag{3}
\]
Indeed `cos t=cos r cos theta+sin r sin theta cos alpha`. There is no angular wrap for contributing radii. The Euclidean convolution of the displayed radial function with itself has the same double integral with prefactor `2 pi/theta`. Therefore exactly
\[
w(\theta)=\frac{\theta}{2\pi^2\sin\theta}
\left[\left(\frac{\sin|\cdot|}{|\cdot|}f(|\cdot|)\right)
*_{\mathbb R^3}\left(\frac{\sin|\cdot|}{|\cdot|}f(|\cdot|)\right)\right](\theta).
\tag{4}
\]
At zero the identity holds by continuity. A radial expression at `theta` means its value at a Euclidean vector of that length.

The radial and tangential Euclidean Hessian eigenvalues of `-log f(r)` are
\[
\frac{115200\cos r}{[1-115200(1-\cos r)]^2}
+\frac{2(115200)^2\sin^2r}{[1-115200(1-\cos r)]^3},
\quad
\frac{115200\sin r}{r[1-115200(1-\cos r)]^2}.
\tag{5}
\]
Both are at least115200: the positive unsquared denominator is at most `cos r` and at most one, while `sin r/r>=cos r`. The extra potential `-log(sin r/r)` is convex, since its Hessian eigenvalues `csc^2 r-1/r^2` and `(1/r-cot r)/r` are nonnegative. Thus the negative logarithm of the Euclidean function in(4) has Hessian at least115200.

Its convolution has negative logarithm with Hessian at least57600. Here is the exact strong constant. Subtract `57600|x|^2` from the input potential, obtaining a convex function, and use
\[
57600(|y|^2+|x-y|^2)=28800|x|^2+115200|y-x/2|^2.
\tag{6}
\]
After the first factor is removed the integrand is jointly log concave in `x,y`. Its marginal is log concave by [Prékopa1973, Theorem6, printed page342](https://rutcor.rutgers.edu/Prekopa/pdf/SCIENT2.pdf). That theorem includes zero extensions on convex supports.

For a radial potential on the unit three-sphere, the Hessian eigenvalues are its second derivative and its first derivative times `cot theta`. The radial derivative of the negative logarithm of the Euclidean convolution is at least `57600 theta`, by radial symmetry at zero. Equation (4) adds `log(sin theta/theta)` to this Euclidean potential. Its radial and tangential Hessian eigenvalues therefore subtract the following nonnegative corrections:
\[
\csc^2\theta-\theta^{-2},\qquad
(\theta^{-1}-\cot\theta)\cot\theta.\tag{7}
\]
Both lie between zero and one for `theta<1/100`. For the first use `sin theta>=theta(1-theta^2/6)`, giving upper bound `(1/3-theta^2/36)/(1-theta^2/6)^2<1`. For the second use `sin theta-theta cos theta=integral_0^theta t sin t dt<=theta^3/3`, giving upper bound `1/[3(1-theta^2/6)^2]<1`. Also `theta cot theta>=cos theta`, and
\[
57600\cos(4\arcsin(1/480))-1=57597+\frac1{115200}.
\tag{8}
\]
The radial lower bound is57599. Consequently on the entire positive support
\[
\boxed{\operatorname{Hess}_{S^3}[-\log w]\ge57597\,\mathrm{metric}.}
\tag{9}
\]
No boundedness of the logarithmic first derivative at the collar boundary is assumed. The original Wilson factor contributes `Hess[-beta cos theta]=beta cos theta metric`. Each original plaquette factor therefore contributes at least `57597+beta cos(4 arcsin(1/480))`.

## 3. Exact tree coordinates and the actual one-link conditional

Fix any coarse gauge field with positive first-lift fiber mass. In each81-site cell use the original tree to change all80 nonroot site frames, holding the root frame equal to the identity. Successive Haar translations split off80 normalized frame variables with unit Jacobian. They remain integrated. The first two links of each straight coarse edge are tree links; its last link becomes the prescribed coarse link. The original320 fiber variables per cell hence become80 frame variables and240 free fine links.

At fixed frames, `Q` now consists of constant coefficients1/9. Rotate every fine fermion and source row by the same frame. Adjoint transformations are real orthogonal of determinant one; all Berezin variables, signs and row norms are preserved. Original fixed source rows are fixed rows in the remaining free variables. Their frame integral is performed afterwards. The original thermal seam lies outside the cell trees and remains unchanged.

Fix all but one free fine link. Each of its six incident plaquettes is a left/right translate of the link or its inverse, an isometry of the unit sphere. The positive conditional support is the intersection of six geodesic balls of radius `4 arcsin(1/480)`. This intersection is geodesically convex; a positive conditional denominator means it has positive measure. The pure-gauge conditional measure therefore has weighted Ricci curvature at least
\[
2+6[57597+\beta\cos(4\arcsin(1/480))].\tag{10}
\]

For the Poincare conclusion with the exact support, first shrink all six radii by a positive amount. The Neumann integrated Bochner identity has nonnegative boundary curvature on these convex balls; convex smoothing gives the same result at their intersections. It bounds every nonconstant Neumann eigenvalue by(10). Increase the domains to the original intersection and pass to normalized integrals for smooth functions, then to their weighted Sobolev form closure. This retains the boundary. The original weight is smooth and vanishes to all orders there, with no new boundary distribution.

## 4. Full lifted Majorana factor and explicit gap

Use the existing full matrices `L_m=D_m+Q^TQ`, `G_m=L_m^{-1}`, `D_m=m+(1-m)D`, `D=(1+chir sign(H))/2`, for `0<=m<=1`. The full-collar theorem gives `Re L_m>=1/156`, `||G_m||<=156`, and positive oriented `Pf(CL_m)`. In section3 coordinates, `Q` is constant under the free-link variation.

Along a unit-speed one-link geodesic the adjoint generator has singular values2,2,0. Each of the two oriented Wilson hopping blocks has spin factor `(1±gamma_mu)/2` with two unit singular values. Chirality and seam signs preserve the norms. Keeping both complete endpoints, all four spin indices and all three colors gives
\[
\|\partial H\|\le4,\quad\|\partial H\|_1\le16,
\quad\|\partial^2H\|_1\le32.\tag{11}
\]
Here trace norm sums all singular values of the full marked operator. The companion checker uses its complete24-coordinate stencil.

From `H^2>=1/2`, the exact representation and integrals are
\[
\operatorname{sign}H=\frac1\pi\int_0^\infty[(H-it)^{-1}+(H+it)^{-1}]dt,
\tag{12}
\]
\[
\int_0^\infty\frac{dt}{1/2+t^2}=\frac\pi{\sqrt2},\qquad
\int_0^\infty\frac{dt}{(1/2+t^2)^{3/2}}=2.
\]
The marked first and second derivatives are absolutely integrable in trace norm. Differentiating the resolvents and using(11) gives
\[
\|\partial D_m\|\le3,\quad\|\partial D_m\|_1\le12,
\quad\|\partial^2D_m\|_1\le16\sqrt2+256/\pi<128.
\tag{13}
\]
The factor `1-m` improves each bound. Complete Pfaffian differentiation gives
\[
\partial^2\log\operatorname{Pf}(CL_m)
=\tfrac12\operatorname{Tr}[G_m\partial^2D_m-G_m\partial D_mG_m\partial D_m],
\]
\[
|\partial^2\log\operatorname{Pf}(CL_m)|
\le\tfrac12(156\cdot128+156^2\cdot3\cdot12)=448032.
\tag{14}
\]
The same boundary argument as in section3, now for the actual density containing the six gauge factors and `Pf(CL_m)`, proves
\[
\operatorname{Var}(F)\le
\frac{\mathbb E|\nabla F|^2}{6\beta\cos(4\arcsin(1/480))-102448}
\le\frac1{3\beta}\mathbb E|\nabla F|^2,
\qquad\beta\ge2^{16}.
\tag{15}
\]
Indeed `cos(4 arcsin(1/480))>19999/20000` and `(6*19999/20000-3)*65536>102448`. Constants are independent of cutoff, volume, exterior, coarse field and mass in the stated domain.

For all `beta>=0` another bound follows without a second derivative. Equation(13) gives `|partial log Pf(CL_m)|<=936`; the intersection diameter is less than2/100, so its oscillation is less than19. Comparing normalized variances minimized over constants and Dirichlet forms transfers(10) with factor `e^19`. Thus the lifted conditional spectral gap is at least
\[
e^{-19}\{2+6[57597+\beta\cos(4\arcsin(1/480))]\}.
\tag{16}
\]
This comparison is within the actual conditional support, with no interpolation between topological components.

## 5. Complete-source connected bound for the actual integral

The original full quadratic `A_U` is
\[
A_U=\tfrac32\chi^TC'D'_m\chi+\sqrt3\eta^TG_mQ^T\chi
+\tfrac12\eta^TG_mC^{-1}\eta,\qquad D'_m=1-QG_mQ^T.
\tag{17}
\]
Its scalar `3^{-6V_c} Pf(CL_m)` and the original gauge weight define precisely the conditional expectation in(15). The constant `3^{-6V_c}` cancels in this conditional expectation and remains in the full blocked density. No final physical vacuum denominator is substituted.

The complete joint skew matrix in(17) has norm at most159. The accretivity argument and its adjoint give `||G_m Q^T||,||QG_m||<=sqrt(156)`. Since `partial G_m=-G_m(partial D_m)G_m`, the three derivative blocks have norms bounded by
\[
1404,\qquad468\sqrt{468}<10296,\qquad73008
\tag{18}
\]
for the retained, mixed and fine-source blocks. The entire block matrix is bounded by the maximum row sum of its symmetric two-by-two norm bound:
\[
\|\partial(\text{complete joint skew matrix})\|\le83304<2^{17}.
\tag{19}
\]

Use the previously defined constant source rows `F_i` on the full joint space and nonnegative coefficient weights `h_i`. The norm below sums the absolute values of all Grassmann coefficients with these product weights; every source grade is included. Suppose
\[
\sqrt{159}\sum_i h_i\|F_i\|\le\tfrac12.\tag{20}
\]
Then `||A_U||<=159(sum_i h_i||F_i||)^2/2<=1/8`. For each quadratic coefficient, the three orthonormal link derivatives have squared sum at most `3*2^34||F_i||^2||F_j||^2`. Apply(15) coefficient by coefficient, and the scalar L2 triangle inequality before summing their weighted square roots. Since the unordered pair sum is at most half the square of the row sum, this gives
\[
\mathbb E\|A_U-\mathbb E A_U\|^2
\le\frac{2^{32}}\beta\left(\sum_i h_i\|F_i\|\right)^4.
\tag{21}
\]
No source-count or volume factor occurs.

Even Grassmann elements commute. Retain the exact complete identity
\[
\log\mathbb E e^{A_U}=\mathbb E A_U+
\log\mathbb E e^{A_U-\mathbb E A_U}.\tag{22}
\]
The centered element has mean zero and norm at most1/4. The integral form of the exponential remainder, (21), and `e^{1/4}<=4/3` prove
\[
\|\mathbb E e^{A_U-\mathbb E A_U}-1\|
\le\frac{2^{33}}{3\beta}\left(\sum_i h_i\|F_i\|\right)^4
\le\frac{8192}{75843}<\frac18.
\tag{23}
\]
The final bound uses(20) and `beta>=2^16`. The logarithm is the original finite nilpotent expression; its entire coefficient norm is bounded by the scalar logarithm majorant, at most8/7 times(23). Hence
\[
\boxed{\left\|\log\mathbb E e^{A_U}-\mathbb E A_U\right\|
\le\frac{2^{36}}{21\beta}\left(\sum_i h_i\|F_i\|\right)^4.}
\tag{24}
\]
This controls every generated degree at least four after the actual one-link integral. It is not a quartic truncation. It holds at original mass zero because only the lifted `L_m` was inverted. All original fine sources, retained coordinates, mixed and coincident contacts and saturated sectors remain in(17).

For moving source rows the derivative of the whole contracted coefficient must be used. If `B` is the existing full joint skew matrix, the exact formula is
\[
\partial(F_iBF_j^T)=(\partial F_i)BF_j^T+
F_i(\partial B)F_j^T+F_iB(\partial F_j)^T.\tag{25}
\]
Both endpoint derivatives must be paid. The displayed constants in(24) are asserted for the constant rows of the complete microscopic generating polynomial. Equation(25) supplies the extension when the actual row derivative bounds are available; it gives no assertion for arbitrary measurable moving rows.

## 6. Scope and next estimate

The new inputs are the full-support curvature of the exact smooth convolution, the uniform inequality for every free-link conditional of the first physical fiber, and the coupling-dependent complete connected bound(24). Prior small product patches and binary charge-orbit gaps did not establish this continuous full-support statement. Every frame integral is still part of the original measure.

A one-link move sees only its connected conditional support. Its inequality does not prove joint mixing or control the relative weights of disconnected components of the whole fiber. Other link integrations generate additional interactions that require their own estimates. The source budget(20) is a total budget, not a fixed radius per site at arbitrarily large volume. The final retained Berezin integration still requires its original physical normalization. The sector obstruction in [physical_1212/pressure.md](../joint65_20261211/physical_1212/pressure.md) remains applicable.

No C14–C18 or B08.5 completion, grade change or score change is requested. The next missing estimate combines the conditional integrations into a spatially summable, sector-sensitive bound on the complete gauge-fiber integral at the physical massless denominator. The finite checker verifies marked full hopping matrices and exact constants; the analytic arguments above are assessed in the separate internal AI review.
