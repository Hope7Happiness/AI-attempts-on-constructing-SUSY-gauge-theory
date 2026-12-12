# Uniform quadratic amputation for the original nonnegative-mass Wilson field

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
/root/majorana_research. Date: 7 December 2026, Asia/Shanghai.
Issue #270, coordinated with #134. Route wilson_majorana.
Input main: 4a44491034477a2b1404d98f186662b70334cb5a.
This is an **unscored** companion result. Wilson B08.5 is already
partial, and this theorem does not establish its negative critical-mass
source or locality conditions.

The overlap result
[full_source_legendre_axial_dec07.md](../overlap_adjoint_20261205/full_source_legendre_axial_dec07.md)
suggests bounding the inverse of the integrated two-source matrix
before asking for a local expansion. The Wilson analogue follows
from an exact full-operator disk inequality. This note concerns the
original complete field, before physical blocking; no overlap noise
coefficient or axial identity is imported.

## 1. The complete Wilson disk inequality

Use exactly the canonical Wilson operator, Hermitian spin matrices,
unitary covariant shifts and original charge form of
[gap_and_locality.md](../stage30_20261124/wilson/fine/gap_and_locality.md),
equations (1)–(5), with nonnegative bare mass. The allowed source window
0<=m<=1/2592 is included. For each direction the full matrix

\[
 \frac{1-\gamma_\mu}{2}T_\mu+
 \frac{1+\gamma_\mu}{2}T_\mu^\dagger
\]

is unitary. To verify this, multiply it by its adjoint, use
T_mu^dagger T_mu=1, gamma_mu^2=1, and commutation of the
shift with the spin matrix. The two cross terms contain
(1-gamma_mu)(1+gamma_mu)=0; the remaining terms sum to
[(1-gamma_mu)^2+(1+gamma_mu)^2]/4=1. This is an identity of
the complete hopping matrices, with no field restriction.

The triangle inequality and the original Wilson Hermitian part give

\[
 \|(m+4)\mathbf1-D_W\|\le4,\qquad
 m\mathbf1\le\operatorname{Re}D_W\le(m+8)\mathbf1 .
                                                               \tag{1}
\]

Expanding the following equality now proves a sharper statement than
accretivity alone:

\[
\begin{aligned}
 &(m+8)\operatorname{Re}D_W-D_W^\dagger D_W\\
 &\quad=16\mathbf1-
       [(m+4)\mathbf1-D_W]^\dagger[(m+4)\mathbf1-D_W]
       +m[(m+8)\mathbf1-\operatorname{Re}D_W]\ \ge0 .
\end{aligned}                                                     \tag{2}
\]

Both terms after the equality are nonnegative by (1) and m>=0.
On every invertible field, multiply (2) on the left by
(D_W^{-1})^dagger and on the right by D_W^{-1}.
The Hermitian part becomes the Hermitian part of the inverse.
Therefore

\[
 \operatorname{Re}(D_W^{-1})\ge\frac1{m+8}\mathbf1.                 \tag{3}
\]

This bound does not bound D_W^{-1} from above and is not a
physical fermion gap.

## 2. Why the zero-mass two-source polynomial is covered

For m>0 every Wilson matrix is invertible and its original
oriented Pfaffian is strictly positive by hopping interpolation.
At m=0, the Hermitian-part equality in the Wilson input gives

\[
 D_W\psi=0
 \quad\Longrightarrow\quad
 \sum_\mu\|(T_\mu-\mathbf1)\psi\|^2=0.
\]

Conversely, if all these covariant differences vanish, the entire
massless Wilson operator annihilates the spinor. Each shift is the
identity on spin. Thus the kernel is exactly the tensor product of
the complete four-dimensional spin space with the common space of
covariantly constant color-site sections, including the antiperiodic
temporal sign. A nonempty kernel has dimension a positive multiple
of four. In particular every two-source complementary Pfaffian minor
vanishes on every zero-Pfaffian field at zero mass. The four- and
higher-source minors need not vanish and remain in the original
source polynomial.

Section 2 of
[wilson_equation_distributions_dec07.md](wilson_equation_distributions_dec07.md)
proves the original full marginal is a probability for m>=0,
with strictly positive integrated normalization at theta=0.
The free antiperiodic identity-link neighborhood gives the positive
zero-mass anchor. No absolute-value replacement of the Pfaffian
or Dirac square root is used.

An arbitrary real bounded gauge-source tilt can be included in both
numerator and denominator. It keeps that vacuum probability positive.
One may also apply a real orthogonal full-field test frame built from
adjoint color transports and acting trivially on spin. It is invertible
on the entire field and preserves the original charge form. Inequality
(3) survives this congruence at each gauge field; no locality of such
a frame is inferred.

## 3. The integrated inverse and the Wilson Legendre signs

Use the original negative-action source integral, with odd sources
on the left as in
[source_module.md](../stage30_20261124/wilson/fine/source_module.md),
equation (1). Define G by its full normalized connected
quadratic term:

\[
 \log\frac{Z(\eta)}{Z(0)}
    =-\frac12\eta^TGC^{-1}\eta
       +[\text{all terms of degree at least four}].                \tag{4}
\]

The scalar \(Z(0)\), including its dependence on any real gauge
tilts, is retained alongside the fermionic Legendre functional.
Together they recover the complete original source polynomial as
\(Z(\eta)=Z(0)\exp W(\eta)\); its pure gauge responses are not discarded.

Here G is the original vacuum average of D_W^{-1}
on the invertible locus, in the chosen complete frame if one is used.
Its weighted numerator is an ordinary two-source Pfaffian-minor
polynomial. Section 2 specifies its zero-mass extension without
dividing any singular-field Pfaffian. It is finite on the compact
link domain and is divided only by the strictly positive original
integrated body. Multiplying (3) by the positive Pfaffian and
integrating therefore gives exactly

\[
 \operatorname{Re}G\ge\frac1{m+8}\mathbf1,\qquad
 \|Gv\|\ge\frac1{m+8}\|v\|,\qquad
 \|G^{-1}\|\le m+8.                                                \tag{5}
\]

In particular the constant is exactly eight at zero bare mass; on
the full nonnegative window it is at most
20737/2592. These constants are independent of the box,
gauge coupling and bounded real gauge tilt. They concern the
integrated quadratic inverse, not the magnitude of the integrated
covariance or its derivatives.

All even source degrees are retained in the terminating logarithm
(4). Let varphi be its left odd derivative. Its linear part is
-G C^{-1} eta, with inverse -C G^{-1} varphi.
The same degree-by-degree nilpotent inverse argument as in the
overlap proof gives a unique inverse on the complete finite odd
source column. With the same Legendre convention, the sign of
the quadratic term is now the Wilson sign:

\[
\begin{aligned}
 \Gamma(\varphi)
  &=\left.\log\frac{Z(\eta)}{Z(0)}\right|_{\eta=\eta(\varphi)}
                       -\eta(\varphi)^T\varphi,\\
 \partial_\varphi^L\Gamma&=\eta,\qquad
 \Gamma(\varphi)=-\frac12\varphi^TCG^{-1}\varphi
                   +[\text{all terms of degree at least four}].
\end{aligned}                                                     \tag{6}
\]

The sign follows by substituting the inverse of the skew Hessian
-G C^{-1}, or by the same even-variation cancellation as in
the reviewed overlap derivation. This is the full non-Gaussian
finite source transform, including all saturated higher coefficients.
No Wilson nonlinear axial identity is claimed.

## 4. Retained limitations and verification

The proof is for the original complete field and nonnegative
bare mass. It does not verify later physical-block noise formulas,
a local expansion of the inverse kernel, a physical wavefunction
normalization, higher coefficient bounds or an interacting
massless Wilson trajectory. At the unresolved negative critical
mass the positive marginal and (2) are unavailable; the theorem
does not extend across that gap.

The exact full-matrix identity (2) follows from the displayed
unitary hopping calculation for every field. Its inequality uses
only the sum of four unitary matrices and the original nonnegative
mass. The complete source-sign and singular-saturation checks in
[check_wilson_equation_distributions_dec07.py](check_wilson_equation_distributions_dec07.py)
retain the same negative exponent and full Wilson spin-color
matrices. They do not themselves test a cutoff limit or prove
the analytic uniformity in (5). No additional score is proposed
for this cross-route companion theorem.

Signed: ChatGPT GPT-6 Astra Pro, /root/majorana_research.
