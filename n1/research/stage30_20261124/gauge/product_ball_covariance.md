# Exponential covariance on a convex product region of the actual fiber

**24 November 2026. A restricted integration theorem, not a replacement
for the full physical gauge fiber.**

Fix the same small prescribed coarse logarithms as in
[actual_fiber_poincare.md](actual_fiber_poincare.md).
Choose \(r>0\) so the product of free logarithm balls

$$
\Omega_r=\{u:|u_e|<r\text{ for every free link }e\}
\tag{1}
$$

is wholly admissible. For example, take \(b_*\le r\) and
\(4r<\delta\): the bi-invariant triangle inequality for each
four-link product gives its logarithm norm below \(\delta\).
Let \(\mu_r\) be the actual lifted weight \(e^{-V}\) normalized
on (1), including the same Haar and fine heat factors.

## 1. A weighted covariance bound with a verified boundary domain

The full effective potential has
\[
\operatorname{Hess}V\ge\frac{c_0}{4g^2}\mathbf1.
\]
The gauge action and gapped heat response also give constants
\(\alpha,M_{2,\alpha},A_{2,\alpha}>0\), independent of volume,
such that their off-diagonal Hessian blocks obey

$$
\sup_e\sum_f e^{\alpha\operatorname{dist}(e,f)}
\|\partial_e\partial_fV\|
\le \frac{M_{2,\alpha}}{g^2}+A_{2,\alpha}+H_2 .
\tag{2}
$$

The Haar contribution \(H_2\) is block diagonal and does not enter
the following spatial commutator.

Let \(\mathcal A\) be the weighted one-form Laplacian associated
with the scalar Neumann diffusion on (1). Its quadratic form is
the sum of the interior derivative energy, the Hessian of \(V\),
and the boundary second fundamental form. The last is nonnegative
because the domain is a product of Euclidean balls. Thus
\[
\mathcal A\ge c_0/(4g^2).
\]

For a free link \(e_0\), multiply the entire Lie-algebra block
at \(e\) by \(e^{\mu\operatorname{dist}(e,e_0)}\).
Unlike a plaquette-face boundary, a product-ball face has a normal
supported on just one link block. This multiplication preserves
the absolute one-form boundary condition and commutes with its
boundary quadratic form. It also commutes with the interior
scalar differential operator. Only the Hessian matrix changes.

Put
\[
B_\alpha=M_{2,\alpha}+g_*^2A_{2,\alpha},\qquad
0<\mu\le
\min\left\{\alpha/2,\frac{\alpha c_0}{16B_\alpha}\right\}.
\]
The Schur row/column bound and
\[
(e^{\mu d}-1)e^{-\alpha d}
\le\mu d\,e^{-(\alpha-\mu)d}
\le\frac{\mu}{\alpha-\mu}
\]
bound this change by \(c_0/(8g^2)\).
The resolvent identity consequently gives, between its two
link-index blocks,

$$
\|(\mathcal A^{-1})_{ef}\|_{L^2(\mu_r)\to L^2(\mu_r)}
\le\frac{8g^2}{c_0}
e^{-\mu\operatorname{dist}(e,f)}.                         \tag{3}
$$

The Neumann covariance identity now yields, for any smooth
possibly complex scalar gauge functions \(f,h\),

$$
\boxed{
|\operatorname{Cov}_{\mu_r}(f,h)|
\le\frac{8g^2}{c_0}
\sum_{e,f'}e^{-\mu\operatorname{dist}(e,f')}
\|\partial_e f\|_{L^2(\mu_r)}
\|\partial_{f'}h\|_{L^2(\mu_r)} .
}
\tag{4}
$$

For completeness, solve the scalar mean-zero Neumann equation
for \(f-\mathbb Ef\), integrate by parts against \(h\), and
differentiate that equation. Its gradient solves the one-form
equation with right-hand side \(\nabla f\). This proves the
covariance identity used in (4), with the absolute boundary
condition just checked. Product corners can be handled directly
in the quadratic-form domain; their face normals and curvatures
act in the separate link blocks.

## 2. The complete restricted fourth-degree action kernel

Use the exact retained Dirac matrix \(D(u)\) and set
\(\bar D_r=\mathbb E_{\mu_r}D\). The complete quartic coefficient
in the negative logarithm of the retained density is

$$
-\frac18\mathbb E_{\mu_r}
\left[\{\chi^TC(D-\bar D_r)\chi\}^2\right].                 \tag{5}
$$

Its alternating four-row coefficient has the three covariance
pairings with signs \(-,+,-\), including every spin/color/position
entry. The two-ended derivative estimate from the Poincare note,
together with (4), bounds each pairing by

$$
\frac{8g^2M_D^2}{c_0}
\sum_{e,f}
e^{-\beta[\operatorname{dist}(x,e)+\operatorname{dist}(y,e)
 +\operatorname{dist}(z,f)+\operatorname{dist}(w,f)]}
e^{-\mu\operatorname{dist}(e,f)}.
\tag{6}
$$

Take the operator norm of this alternating four-linear form on
the four complete spin/color fibers. For
\[
0<\nu\le\frac12\min\{\beta,\mu\},
\]
multiply it by \(e^{\nu\operatorname{diam}\{x,y,z,w\}}\).
The diameter is bounded by the sum of the five edge lengths
in the connected diagram in (6). Summing its five free lattice
locations successively gives

$$
\boxed{
\sup_x\sum_{y,z,w}
e^{\nu\operatorname{diam}\{x,y,z,w\}}
\|\text{complete quartic kernel at }x,y,z,w\|
\le
\frac{24g^2M_D^2T_\nu^5}{c_0}.
}
\tag{7}
$$

Here \(T_\nu\) is a common infinite-lattice exponential sum
for sites and free-link centers. The factor \(24\) is \(8\)
from (4) times the three antisymmetric pairings.
Equation (7) is a full rooted kernel estimate for this restricted
actual integral. It is not inferred from an axial trace.

The raw fourth-degree density also contains products of the
averaged quadratic coefficients. Those disconnected products
are kept exactly; they are not relabeled as a connected
four-site interaction.

## 3. Why this does not close C07 or C11

The product region (1) is a useful part of the integration domain.
It is not the entire admissible domain. The identity
\[
\mu=(1-p)\mu_r+p\mu_{\mathrm{outside}}
\]
implies, for bounded \(f,h\),
\[
|\operatorname{Cov}_{\mu}(f,h)
-\operatorname{Cov}_{\mu_r}(f,h)|
\le6p\|f\|_\infty\|h\|_\infty.
\tag{8}
\]
At coarse identity, the simultaneous bad-link theorem gives
\[
p\le6(240V_c)e^{-c_0r^2/(48g^2)}.
\tag{9}
\]
This is useful at fixed finite size, but the volume factor and
the absence of distance decay in (8) prevent a uniform rooted
estimate for the complete fiber by this subtraction.

The complete C11 estimate additionally concerns all connected
Grassmann degrees and their source norm after integration,
with a reference family stable under the actual repeated block.
Neither (7) nor a global product-region probability supplies
those statements.
