# A bound of six for the complete Wilson coarse quadratic matrix

Use the exact block, all compact gauge fields, and the common mass
interval of the stage-30 proof. All operator norms act on the complete
site, four-spinor and three-color spaces. Let

\[
 L(m)=D_W(0)+m+Q^\dagger Q,\qquad
 G(m)=L(m)^{-1},\qquad
 D'(m)=3-3QG(m)Q^\dagger.
 \tag{1}
\]

These are the existing Wilson blocking operators, now with their mass
argument displayed. The following estimates improve the direct bound
`3+3*2592` without asserting a gap of the physical coarse operator.

## 1. Accretivity at zero bare mass

The cell inequality and the Wilson Hermitian part give

\[
 \operatorname{Re}L(0)\ge\frac1{1296},
 \qquad \operatorname{Re}L(0)\ge Q^\dagger Q,
 \qquad \|G(0)\|\le1296.
 \tag{2}
\]

For an invertible matrix,

\[
 \operatorname{Re}G(0)
 =G(0)^\dagger\operatorname{Re}L(0)G(0)
 =G(0)\operatorname{Re}L(0)G(0)^\dagger.
 \tag{3}
\]

The two expressions and (2) imply

\[
 \|QG(0)\|^2\le1296,
 \qquad \|G(0)Q^\dagger\|^2\le1296.
 \tag{4}
\]

Sandwiching the first expression in (3) by `Q` and `Q^dagger`
also gives

\[
 \operatorname{Re}(QG(0)Q^\dagger)
 \ge(QG(0)Q^\dagger)^\dagger(QG(0)Q^\dagger).
 \tag{5}
\]

Expand the squared norm of `1-QG(0)Q^dagger` and use (5). This yields

\[
 \|1-QG(0)Q^\dagger\|\le1,
 \qquad \boxed{\|D'(0)\|\le3.}
 \tag{6}
\]

For nonnegative bare mass, `Re D_W(m) >= 0` and the same contraction
argument gives `||D'(m)|| <= 3` directly.

## 2. The whole positive and negative mass interval

The exact scalar resolvent identity is

\[
 G(m)=G(0)[1+mG(0)]^{-1},
 \qquad
 \|[1+mG(0)]^{-1}\|
 \le\frac1{1-1296|m|}\le2.
 \tag{7}
\]

Therefore, for `|m| <= 1/2592`,

\[
 \boxed{\|QG(m)\|\le72,\qquad
        \|G(m)Q^\dagger\|\le72.}
 \tag{8}
\]

The complete retained difference is bounded by

\[
 \begin{aligned}
 \|Q[G(m)-G(0)]Q^\dagger\|
 &=|m|\,\|QG(m)G(0)Q^\dagger\|\\
 &\le|m|\,72\cdot36\le1.
 \end{aligned}
 \tag{9}
\]

Combining (6) and (9) proves the pointwise result on the entire
compact gauge domain:

\[
 \boxed{\|D'(m)\|\le6,\qquad |m|\le1/2592.}
 \tag{10}
\]

Physical coarse zero modes are permitted throughout. Only the
stabilized fine inverse occurs in (1)–(10).

## 3. Consequences for every retained source coefficient

For complete coarse test rows `v_1,...,v_(2k)`, the coefficient of

\[
 \exp[-\chi^TCD'(m)\chi/2]
 \tag{11}
\]

is the corresponding full skew minor. Since the fixed charge matrix
has norm one, the Pfaffian Gram bound gives

\[
 \boxed{
 |\text{coefficient on }v_1,\ldots,v_{2k}|
 \le6^k\prod_{j=1}^{2k}\|v_j\|.}
 \tag{12}
\]

All degrees are covered. No scalar coefficient is divided out of
this polynomial, and no zero-mode saturation coefficient is omitted.
For an event `E` in the actual positive lifted fiber, it follows that

\[
 \left|\mathbb E_{\rm lift}
      [\mathbf1_E\text{ coefficient}]
 \right|
 \le6^k\prod_j\|v_j\|\,\mathbb P_{\rm lift}(E).
 \tag{13}
\]

The original fine-source conditional mean in the exact blocking
identity is `sqrt(3) F G(m) Q^dagger chi`. Its row operator is bounded
by

\[
 \|\sqrt3 F G(m)Q^\dagger\|\le72\sqrt3\,\|F\|,
 \qquad
 \|F G(m)C^{-1}F^T\|\le2592\,\|F\|^2.
 \tag{14}
\]

The prescribed hopping-field source factors remain inside `F`.
Expansion of the full conditional Gaussian keeps every uncontracted
mean term and every contraction, so (14) improves their constants
without changing the source polynomial.

In the actual root-identity forest coordinates, every transport in
`Q` is identity. Thus `Q` is constant when differentiating a free
fiber link, and

\[
 \partial_eD'(m)=3QG(m)(\partial_eD_W)G(m)Q^\dagger.
 \tag{15}
\]

Equation (15) is a coordinate identity for the unchanged physical
integral. For general unfixed gauge coordinates the derivatives of
`Q` in the original stage-30 formula remain necessary.

These pointwise results supply no separated gauge covariance estimate
and no physical-massless normalized source theorem. They are partial
inputs to C07/C12/C14, not a closure of those milestones.
