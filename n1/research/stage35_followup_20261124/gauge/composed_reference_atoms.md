# Actual connected atoms after the nonlinear stationary mean

**24 November 2026. Verified input for the full conditional inverse,
Pfaffian logarithm and Gaussian square root.**

This note supplies the actual composed-matrix hypotheses required by
section 10 of
[finite_support_inverse_logarithm.md](../sources/finite_support_inverse_logarithm.md).
That conversion is not applied on the basis of endpoint decay alone.
Every support below contains its complete matrix endpoints and every
background variable on which its coefficient depends.

## 1. Ordered constant selection and one support graph

Use fine lattice sites as the common graph vertices, with ordinary nearest-
neighbor edges. A fine matrix edge is anchored at its starting site and
retains its orientation/color label among at most twelve coordinates at
that site. A coarse background edge is embedded at its fine root, together
with the three-step edge path and the actual forest connectors to any
fine occurrence. Thus a fine closed word of length \(L\) has augmented
support length at most \(17L+16\), as proved in the gauge Hessian note.
The support graph and its lattice units remain the same in every application
of the inverse lemma. On a torus the embedded walk is periodized with all
its occurrences; identification of repeated variables can only decrease an
absolute coefficient sum.

First apply that lemma to the actual staircase Hessian \(H_0\), before
solving the mean. Choose a common coarse radius
\[
 \rho_{\rm pre}
  =\min\{s_*/16,(64BJ)^{-1},\sigma_f/384\},
                                                               \tag{1}
\]
where \(B,J\) are the explicit inverse and mixed-derivative bounds from
curved_stationary_mean.md and \(\sigma_f=(2^{21}\pi^2)^{-1}\).
The real gap is \(1/(2M_g)\); the perturbation on (1) is at most
\(1/(64B)\). Since \(B\ge4M_g\), its complex real-part bound is at least
\(1/(4M_g)\). Complete augmented atoms satisfy the inverse lemma with
\[
 c=\frac1{4M_g},\qquad
 \beta=\min\{\sigma_g/1024,\sigma_f/1024\},\qquad
 H=12(2A_2+11000000),
                                                               \tag{2}
\]
where \(\sigma_g\) is the gauge Fourier coefficient exponent. The loop
atoms obey twice their \(A_2\) coefficient bound after the augmented support
conversion. The outer factor twelve converts a bound for one fixed scalar
row into a row sum of complete blocks with at most twelve initial
coordinates, exactly as required by the inverse lemma. The normalized-kernel Hessian has finite support, and the added
11000000 bounds its complete coefficient row sum, including its coarse
analytic dependence, on (1). To check the latter directly, each relative
path derivative at the staircase is transported through at most one
coarse link. The coarse coefficient majorant increases its real row sum
by at most \(e^{6\rho_{\rm pre}}<2\); the full kernel quadratic remainder
costs at most twice 86400\(g^2\). Its finite support weight is less than two.
With \(g\le1/4\), these terms are strictly below the displayed addition.

Make the inverse lemma's explicit selections of length cutoff, fixed power,
support exponent and radius from (1)–(2). Let \(a_{\rm pre}>0\) and
\(s_{\rm pre}>0\) be its resulting support exponent and coefficient radius,
and let \(B_{\rm loc}\) be 144 times the larger of its row and rooted
bounds. The factor 144 retains the complete scalar coordinate matrix.
All are fixed before the coupling is further decreased.

Now enlarge the mean theorem's \(B,F\) to
\(\max(B,B_{\rm loc})\) and \(\max(F,100(1+A_1))\), and make its explicit
selections of \(r_*\) and \(\delta_*\). Define
\[
 \begin{aligned}
 a_0&=\min\{a_{\rm pre}/4,\sigma_g/2048,\sigma_f/2048\},\\
 \rho_0&=\frac12\min\left\{
 s_{\rm pre},\frac{s_*}{16},\frac1{64BJ},
 \frac{r_*}{64BJ},\frac{\delta_*}{100(1+A_2+J)},
 \frac{\sigma_f}{384}\right\}.
 \end{aligned}                                                  \tag{3}
\]
The symbols \(B,F\) in (3) are the enlarged ones. Fix real coarse centers
with plaquette curvature at most \(\delta_*/2\). Use \(\delta_*\) as
the single positive upper bound in the analytic mean theorem, including
when an individual center is flat. Equations (1)–(3) and its force bound
then prove, at radius \(\rho_0\) and exponent \(a_0\),
\[
 \|u_*\|_{\rm anchored,\,a_0}\le r_*/2.
                                                               \tag{4}
\]
The coefficient supports in (4) are actual finite connected unions from
the convergent fixed-point construction. A zero-curvature center does not
shrink this fixed positive domain to zero.
The choice \(a_0\le a_{\rm pre}/4\) also reserves simultaneous endpoint
locality: because a connected support contains both endpoints,
\(e^{a_0|Y|+a_0\operatorname{dist}(x,y)}\le e^{2a_0|Y|}
\le e^{a_{\rm pre}|Y|/2}\). Thus support and endpoint weights used in
the mean theorem are paid from the proved inverse norm, with a further
half exponent still available; no same exponent is spent twice.

## 2. The composed full gauge Hessian

Use its exact identity
\[
 H_* = H_0+
     \int_0^1\mathcal S_j^{(3)}(tu_*;\bar U)[u_*],dt.
                                                               \tag{5}
\]
The third derivative has every fine derivative endpoint in its original
word support. Substituting a coefficient of the mean attaches a finite
connected support at precisely that endpoint. Their union contains both
remaining matrix endpoints and is connected. Absolute coefficient norms
and cardinality weights multiply under this union. The bound (4) lies
strictly inside the proved \(s_*\) domain, so the complete third-derivative
series, rather than a fixed Taylor truncation, can be substituted.

The mixed coarse support conversion costs at most two, and the field-slot
sum is exactly the scalar row sum already bounded by \(B_3\). Equations
(2), (4), (5) therefore give the sufficient complete row and column bound
\[
 \boxed{H_{\rm g,composed}=12(2A_2+11000000+2B_3r_*) .}
                                                               \tag{6}
\]
This is a complete block row bound at support exponent \(a_0\) and radius
\(\rho_0\), not merely a matrix bound at one compact field. The factor
twelve conservatively pays the sum over initial scalar coordinates before
forming a block operator norm. Column bounds follow from the
same symmetric Hessian coefficients. The real mean theorem proves the
full positive gap
\[
 c_{\rm g,real}=\frac1{4M_g}.                                 \tag{7}
\]

Apply the inverse lemma's section 10 to these actual coefficient unions:
assign length \(w=2|Y|\) to each connected union \(Y\), and use
\[
 \beta_{\rm g}=a_0/2,\quad
 H_{\rm g}=H_{\rm g,composed},\quad
 c_{\rm g}=1/(8M_g),\quad
 \rho_{\rm g}=\rho_0
    \min\{1/2,[8M_g H_{\rm g,composed}]^{-1}\}.
                                                               \tag{8}
\]
The spanning-tree walk giving length \(2|Y|\) uses the fixed fine support
graph from section 1. Its size and distance bounds are exactly those
required by the inverse theorem. The radius reduction in (8) bounds the
entire nonconstant matrix change by one half of the real gap. Thus the
actual composed Hessian has the required common complex accretivity.

Sections 2–5 and 9 of that lemma, now with the explicit inputs (8), supply
the full connected coefficient representations of
\[
 H_*^{-1},\qquad H_*^{-1/2},\qquad
 \operatorname{Tr}\Log H_*.
                                                               \tag{9}
\]
For the square root use its one enlarged-\(H\) selection over the whole
resolvent interval, as specified in its equations (36)–(40). This proves
the coefficientwise square-root integral with a common positive radius.
It is not an assumption that an old loop support survives the mean.

## 3. The composed full Majorana matrix

In the actual forest coordinates, \(Q_3\) is constant. Its squared kernel
has row and column block sum one and support contained in its two complete
forest root paths, of total length at most sixteen. The actual conditional
fermion matrix at the mean is
\[
 L_*=D_j^{\rm cov}(E(\bar U)e^{iu_*})+Q_3^\dagger Q_3.
                                                               \tag{10}
\]
All 24 coordinate-order paths, all windings and the original spin sign
remain in the first term.

For a Dirac path of length \(\ell\), its original coefficient is bounded
by \(4e^{-\sigma_f\ell}\). The staircase coarse-coordinate factors have
coefficient majorant at most \(e^{3\rho_0\ell}\), and substitution of (4)
has adjoint majorant at most \(e^{3r_*\ell/2}\).
The augmented support contributes \(e^{a_0(17\ell+16)}\).
The exact selections give
\[
 17a_0+3\rho_0+\frac32r_*
 \le\frac{17\sigma_f}{1024}
       +\frac{\sigma_f}{128}
       +\frac{\sigma_f}{256}
 =\frac{29\sigma_f}{1024}<\frac{\sigma_f}{2}.                  \tag{11}
\]
Here \(r_*\le\rho_f/32\le\sigma_f/384\); using the looser
\(\rho_0\le\sigma_f/384\) only enlarges the estimate. In the support
norm, each mean piece meets its path endpoint, so multiplying its complete
coefficient series creates a connected union. Its norm is already paid by
(4), not by a supposed finite range for the mean.

Consequently a sufficient full scalar row and column coefficient bound
at \((a_0,\rho_0)\) is
\[
 \boxed{H_{\rm f,composed}
 =48e^{16a_0}
       \left(\frac{1+e^{-\sigma_f/2}}{1-e^{-\sigma_f/2}}\right)^4
          +12e^{17a_0}+1.}                                  \tag{12}
\]
The factors twelve convert complete spinor-color blocks to scalar row
sums; the extra one is a harmless diagonal reserve. No canonical matrix
entry or original source coordinate is omitted.

The mean curvature theorem verifies the actual fermion reference domain,
so its real accretivity is \(1/(4M_f)\), with \(M_f=4374\pi^2\).
Apply the same connected-union conversion, now with
\[
 \beta_{\rm f}=a_0/2,\quad
 H_{\rm f}=H_{\rm f,composed},\quad
 c_{\rm f}=1/(8M_f),\quad
 \rho_{\rm f,composed}=\rho_0
    \min\{1/2,[8M_f H_{\rm f,composed}]^{-1}\}.
                                                               \tag{13}
\]
This verifies the complete complex and atom hypotheses for \(L_*\).
The inverse and logarithm theorem supplies its actual connected background
representation, the full oriented Pfaffian logarithm and every retained
mean/source contact. Charge-compatible skewness holds throughout the
analytic domain by the original reversal-symmetric paths.

## 4. Common output constants for the curved operator

Carry out the explicit finite cutoff and power selections of the inverse
theorem separately for (8), including the square-root interval, and for
(13). Let \(a_{\rm g},s_{\rm g}\) and \(a_{\rm f},s_{\rm f}\) denote the
resulting positive exponents and radii. Choose
\[
 0<a\le\frac1{2048}\min\{a_0,a_{\rm g},a_{\rm f},\sigma_f/8\},
 \qquad
 \rho_{\rm out}\le\min\{\rho_0,s_{\rm g},s_{\rm f}\}.
                                                               \tag{14}
\]
Thus the later input weight \(1024a\), covariance weight \(128a\) and
square-root weight \(512a\) all lie strictly inside actual proved support
domains. Their constants do not depend on volume or the step label.

Take \(B_{\rm sqrt}\) to be 144 times the larger of one and the complete
row and rooted bounds in equation (40) of the inverse theorem for (8).
Take \(\Lambda\) to be 144 times the corresponding maximum for the full
fermion inverse bound (23) with (13). Multiplication by the fixed
charge-conjugation matrix preserves block norms; the scalar conversion is
already included. The fixed finite averaging/source maps are then included
by their actual row and rooted coefficients. These explicit finite constants
are precisely the ones used by curved_operator_extension.md and
analytic_majorana_gram.md.

The complete normalizations of (9) and the full Pfaffian scalar logarithm
remain in the output. These lemmas establish the actual reference atoms
and do not assert that an interacting output has small next-scale norm.
