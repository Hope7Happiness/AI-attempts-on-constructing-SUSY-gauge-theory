# Independent review of the exact compact-kernel normalization

**24 November 2026. Reviewer: averaged gauge-family task; author of the
normalization proof: root task.**

Reviewed artifact:
[exact_normalization.md](../kernel_normalization/exact_normalization.md).

## Verdict and accepted scope

The scalar Haar identity, zero-free complex disk, all-degree coefficient
majorant and equation (17) pass this review. They establish a nonlinear
normalization input for the newly defined averaged compact kernel. They do
not alone close C11 or transfer the old conditional Haar norm.

## Calculations checked

The normalized one-coordinate Haar density is
\(2\sqrt{1-v^2}/\pi\). Its even moments give
\[
 \frac2\pi\frac1{(2n)!}\int_{-1}^{1}
       v^{2n}\sqrt{1-v^2}\,dv
 =\frac1{4^n n!(n+1)!}.
\]
Thus the complete denominator series, including its value at a vanishing
path average, has exactly the stated normalization.

After \(v=1-s\), the two error regions jointly cost
\[
 \frac12\int_0^\infty e^{-({\rm Re}\,z)s}s^{3/2}ds
 =\frac{3\sqrt\pi}{8({\rm Re}\,z)^{5/2}}.
\]
Multiplication by \(2|z|^{3/2}/\sqrt\pi\) produces the factor \(3/4\) in
the relative remainder. For \(|a-1|\le1/4\),
\[
 \frac34\frac{|a|^{3/2}}{({\rm Re}\,a)^{5/2}}
 \le(5/3)^{3/2}<3.
\]
Consequently the disk at \(t\ge64\) is genuinely zero-free. The logarithm
is continued from its positive real value, and no compact real positivity
argument is substituted for complex nonvanishing.

For the coefficient majorants, put \(x=30s\le1/16\).
Nineteen path factors and the inverse coarse factor are all retained.
The determinant polarization estimate follows from
\(\det(A,B)=\operatorname{Tr}(\operatorname{adj}(A)B)/2\) and
\(\|\operatorname{adj}A\|=\|A\|\) for a two-by-two matrix.
The degree-at-least-three bound used in the proof is exactly
\[
 \frac{16}{45}x^3+\frac{16}{15}x^3+\frac4{225}x^3
 =\frac{36}{25}x^3<2x^3.
\]
For \(y=\|a-1\|_s\le2x^2\le1/128\), its Cauchy substitution gives
\[
 \frac{16}{t}\frac{y}{1-4y}
 \le\frac{1024}{31t}x^2<\frac{34}{t}x^2.
\]
This checks the all-order nature and the constant in equation (14).

To check the quadratic cancellation directly, call the complete linear
path integrals \(u_r\), and their arithmetic mean \(B_3u\).
The scalar quadratic coefficients are
\[
 f_2=-\frac1{8\cdot81}\sum_r|\bar u-u_r|^2,\qquad
 a_2=-\frac18\left(\frac1{81}\sum_r|u_r|^2-|B_3u|^2\right).
\]
Their difference is exactly \(-|\bar u-B_3u|^2/8\).
Commutators of first-order Pauli matrices have zero trace, so this calculation
does not require commuting the ordered link products.

Finally the two costs are bounded by
\[
 12\kappa x^3/g^2=324000\kappa s^3/g^2,\qquad
 ((9/2)+34/64)x^2<6x^2=5400s^2.
\]
They prove the stated bound with room in both constants.

## Restrictions retained

The analytic domain is the local logarithm chart \(s\le1/480\), with
\(g^2\le\kappa/16\). The denominator identity itself is global on the compact
fiber, but the zero-free analytic estimates are local. The constant
\(e^t/Z(t)\), the lower-degree remainder from \(\log a\), and the complete
denominator all remain present. A connected support norm pays the finite
support factor for each full kernel. No fermion determinant estimate,
interacting trajectory, compact-complement estimate or new scoring closure
is contained in this review.
