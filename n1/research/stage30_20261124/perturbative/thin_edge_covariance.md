# An exact free constraint on repeated physical edge blocking

The actual physical gauge block uses ordered products along thin
edges. Its linearization is therefore a line sum, not a cell
average. This distinction gives an explicit constraint on any
proposed scale-independent domain for the iterated gauge action.
It does not alter the universal one-loop logarithm at a **fixed**
blocking factor.

## 1. Full Gaussian covariance after a line-sum block

Use the original native free gauge Hessian \(H_g(k)\), which is
also the four-corner free Hessian. Its real Fourier symbol is
bounded and its only zero at nonzero momentum is the gauge line.
Let \(M=\sup_k\|H_g(k)\|<\infty\); exponential summability in
`../../../gauge_block.md` proves finiteness.

Let \(b=3^j\), with \(j\) a nonnegative integer, divide the fine
periods. Linearizing the exact ordered product gives, for all
fine link fluctuations,

\[
 A^{(b)}_\mu(X)
   =\sum_{r=0}^{b-1}A_\mu(bX+r\hat\mu).           \tag{15}
\]

With Fourier bases normalized by the square root of the number
of sites, a coarse momentum \(p\) has fine aliases
\(k=(p+2\pi n)/b\), where each component of \(n\) runs through
\(0,\ldots,b-1\). Equation (15) gives the exact coefficient

\[
 A^{(b)}_\mu(p)
 =b^{-2}\sum_n
 \left(\sum_{r=0}^{b-1}e^{\mathrm i r k_\mu}\right)
 A_\mu(k).                                         \tag{16}
\]

Every fine alias is integrated in the following covariance; none
is deleted from the regulator.

Choose a nonzero coarse momentum along the first axis and the
second transverse gauge component:
\(p=(p_1,0,0,0)\), \(p_1\ne0\), \(\mu=2\). The line sum in
(16) vanishes unless \(n_2=0\), when it equals \(b\). On those
aliases the second basis vector is orthogonal to the fine gauge
line, since its second lattice derivative is zero. Its covariance
is consequently independent of the longitudinal gauge fixing.
With the squared coupling divided out, it is exactly

\[
 \left\langle |A^{(b)}_2(p)|^2\right\rangle/g^2
 =\frac1{b^2}\sum_{n_1,n_3,n_4=0}^{b-1}
 \left\langle e_2,
 H_g\!\left(\frac{p_1+2\pi n_1}{b},0,
              \frac{2\pi n_3}{b},\frac{2\pi n_4}{b}\right)^{-1}
 e_2\right\rangle .                                \tag{17}
\]

The inverse in (17) is taken on the transverse space on which
it is positive. This is a computational inverse of the gauge
quadratic form, not a modification of the physical gauge field.

Every summand in (17) is at least \(1/M\). There are exactly
\(b^3\) summands. Hence

\[
 \boxed{\left\langle |A^{(b)}_2(p)|^2\right\rangle/g^2
           \ge \frac bM.}                          \tag{18}
\]

This lower bound holds on finite tori with the stated allowed
coarse momentum. For example choose an even number of coarse
sites along the first axis and set \(p_1=\pi\); the same momentum
is available for arbitrarily large \(b=3^j\).

## 2. Exact finite example

For the Wilson free Hessian, at the selected aliases the inverse
entry is

\[
 \left[4\sin^2(k_1/2)+4\sin^2(k_3/2)
                      +4\sin^2(k_4/2)\right]^{-1}.
\]

At \(p_1=\pi\) and \(b=1\) the covariance divided by \(g^2\)
is \(1/4\). At \(b=3\), the first-axis denominator contributions
are \(1,4,1\); each other axis contributes \(0,3,3\). Thus

\[
\begin{aligned}
 \left\langle|A^{(3)}_2(\pi,0,0,0)|^2\right\rangle/g^2
 &=\frac19\left[
 2\left(1+\frac44+\frac47\right)
 +\frac14+\frac47+\frac4{10}\right]\\
 &=\frac{99}{140}.                                  \tag{19}
\end{aligned}
\]

This example is an exact arithmetic illustration of (16)–(18).
The native theorem (18) uses the native Hessian itself and does
not replace that Hessian by Wilson's.

## 3. What this does and does not obstruct

For each **fixed** \(b\), all the nonzero aliases in (17) are
analytic near \(p=0\). The zero alias has the same gauge pole as
the original free theory: the line sum contributes \(b^2\), its
fine covariance contributes \(b^2/p_1^2\), and the Fourier
normalization contributes \(b^{-4}\). Their product is
\(1/p_1^2\). The remaining analytic part changes higher-derivative
terms in the inverse covariance. Therefore (18) does not change
the gauge residue or refute the universal one-loop logarithm at
fixed blocking factor.

It does show that, with the fixed physical normalization (15),
the repeated retained gauge covariance cannot stay uniformly
bounded at fixed nonzero coarse momentum. Any proof of a
uniform block domain must carry this growing analytic noise
explicitly or justify a renormalized gauge-observable comparison.
Replacing the line sum by the stationary cell average would
define a different gauge block. A choice of a new equivalent
observable description requires its own exact comparison; it
cannot be silently substituted here.

Equation (18) concerns the full Gaussian theory and does not
prove divergence of an interacting gauge-invariant physical
correlation. It does not exclude a continuum theory. It identifies
a concrete reference-domain condition that an iteration proof
must satisfy before its constants can be called uniform.
