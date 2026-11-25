# Quantitative mass-probe bounds and the unresolved zero endpoint

This continues the attempted C14 proof after the
[full-source envelope identity](full_source_mass_envelope.md). The
statements in Sections 1–3 concern the actual native gauge integrals,
separately normalized on either native route. Section 4 is an explicitly
labelled logical countermodel, not a replacement regulator.

## 1. A cutoff-independent comparison that really holds

Let the source map in the envelope theorem have at most `4d` complex
output coordinates, where `d` is a fixed integer. Its positive mass
weight has the exact form

\[
 \mathcal W(\not D_f+tF^\dagger F)
      =\sum_{k=0}^{d} c_{2k}(U)t^{2k},\qquad c_{2k}(U)\ge0.       \tag{1}
\]

At invertible fields this follows from the product over quaternionic
singular values. At a kernel it follows from the complete saturation
factor in Section 3 of the envelope proof. If the source cannot saturate
the kernel, all coefficients in (1) vanish. Integrating against the
actual gauge action and Haar measure preserves every nonnegative
coefficient.

For all `0<u<=t`, every volume, and every positive coupling for which
the original massless normalization is positive,

\[
 \boxed{\displaystyle
  1\le\frac{Z_F(t)}{Z_F(u)}\le\left(\frac tu\right)^{2d},
  \qquad
  0\le t\frac{\partial}{\partial t}\log Z_F(t)\le2d .}          \tag{2}
\]

For each monomial, `u^{2k}<=t^{2k}<=(t/u)^{2d}u^{2k}`. Summing proves
the ratio bound. The logarithmic derivative is the mean of the numbers
`2k` with positive weights `t^{2k} integral c_{2k}` divided by their
sum, proving its two bounds. No local gauge chart, small-field event,
spectral gap of the physical operator, or volume estimate is used.

Combining (2) with the envelope theorem gives, for any gauge test with
absolute value at most one,

\[
 \left\|
     \frac1{Z_F(u)}\int e^{-S_g/g^2}O(U)P_U\,\mathrm dH
 \right\|_t
 \le\left(\frac tu\right)^{2d}.                            \tag{3}
\]

This is an actual, source-complete bound uniform in the cutoff, but
its denominator is the **positive-probe** partition function `Z_F(u)`.
Changing it to `Z_0` introduces the still uncontrolled ratio
`Z_F(u)/Z_0`. In particular (2) cannot be integrated to `u=0` to
deduce C14: its right side diverges at that endpoint.

## 2. The first missing coefficient, including every kernel sector

On an invertible field write the skew Hermitian compression
`F not D_f^{-1} F^dagger` in the two chiral blocks used in the envelope
proof. Count its positive-to-negative singular values once per
quaternionic pair as `sigma_j`. Then the coefficient of `t^2` in
`Z_F(t)/Z_0` is exactly

\[
 \begin{aligned}
 [t^2]\frac{Z_F(t)}{Z_0}
 ={}&\mathbb E_{\mu_N}\sum_j\sigma_j^2\\
 &+\frac1{Z_0}\int_{\dim_{\mathbb C}\ker\not D_f=4}
    e^{-S_g/g^2}\mathcal W'(\not D_f)
       \det(F|_{\ker}^\dagger F|_{\ker})^{1/2}\,\mathrm dH .   \tag{4}
 \end{aligned}
\]

The determinant is defined to be zero if the source rows do not detect
the full kernel. The second line includes both balanced accidental
kernels and the charged four-zero-mode sectors whenever the source
chirality permits their saturation. Kernels larger than four first
appear at a higher even power of `t`. There is no assertion that any
kernel stratum has Haar measure zero.

There are two instructive source-complete special cases. If `F` has four
negative-chirality output coordinates and none of positive chirality,
the invertible compression vanishes identically. Equation (4) then
contains only the charge-one four-zero-mode numerator divided by the
original charge-zero partition function. If `F` instead has two
coordinates of each chirality, it cannot saturate four zero modes of
one chirality. Its kernel term comes only from the balanced `(2,2)`
kernel in charge zero, while its first line measures the ordinary
opposite-chirality covariance. These are distinct positive normalization
obligations. Neither is obtained by ignoring the other's singular
sector. A larger source list can retain both in the same probe.

For the first line the equivalent expression is
`one quarter` of the mean squared complex Hilbert–Schmidt norm of
`F not D_f^{-1} F^dagger`. The factor is one quarter because each
quaternionic singular value occurs four times in that full compression.

Thus a bound on the full positive probe ratio already requires an
upper bound on a specific physical four-source susceptibility in (4).
The new separated mass results give lower bounds in related channels;
they do not give this upper bound. A proof that merely assumes the
right side of (4) bounded has restated a missing C14 estimate.

The higher coefficients in (1) involve products of **distinct**
quaternionic singular values and their appropriate saturation factors.
They are not powers of one inverse entry. This is why the known
divergent sixth raw inverse moment does not refute the full-source
criterion, and why replacing these coefficients by that moment would
be invalid.

## 3. A rank-four endpoint is exactly a source-partition zero problem

If the output has four complex coordinates, (1) integrates exactly to

\[
 \frac{Z_F(t)}{Z_0}=1+t^2\,\frac{[t^2]Z_F(t)}{Z_0}.            \tag{5}
\]

There is no remainder. If the nonconstant coefficient is positive,
the analytic continuation of this finite polynomial has two complex
source zeros. Here continuation means continuation of the positive-real
polynomial identity (5), not substitution of a complex parameter into
an absolute-value definition of a fermion weight. The zeros are

\[
 t=\mathord\pm i
      \left(\frac{[t^2]Z_F(t)}{Z_0}\right)^{-1/2}.             \tag{6}
\]

Therefore the desired uniform bound in this probe is equivalent to
keeping these two zeros a fixed positive distance from the origin.
Holomorphy of the **unnormalized** source weight in a cutoff-independent
disk does not imply this zero-free statement for the normalized
partition function.

For bounded physical row norms, the existing bordered-Pfaffian and
trial-normalization estimates give only a bound of the form

\[
 0\le\frac{[t^2]Z_F(t)}{Z_0}
       \le a^2\exp(C_{K,F}N^4),\qquad g^2=K/\log N .         \tag{7}
\]

The factor `a^2` is the four physical row factors, each of norm
`sqrt(a)` in cell units. The remaining finite-minor and gauge
normalization constants are absorbed in the stated extensive
exponential. Equation (7) is insufficient for a uniform zero-free
radius in (6). The same estimate is already compatible with an
exponentially diverging physical susceptibility.

## 4. Why detailed-balance resampling does not remove the endpoint factor

The clipped-measure exchange in
`../../../infrared_gluino_sources.md`, Section 6, supplies a genuine
uniform estimate **with** its expected escape/reweighting factor.
It is useful on backgrounds where that factor is bounded below.
Current local comparison estimates bound a logarithm of a density
ratio by a constant times `[1+log(N/t)]^5`. They do not give a positive
lower bound independent of `N` for the needed escape factor on the
remaining backgrounds.

The two-label countermodel in `upstream_scope.md` shows precisely why
the factor cannot be deleted algebraically. Set `epsilon=exp(-N)` and
take the clipping floor to be one in the physical quartet units of
that example. The original massless law puts probability one half on
the quartet at energy `epsilon` and one half on the quartet at energy
one. The clipped law assigns the first label probability
`1/(1+epsilon^2)` and the second probability
`epsilon^2/(1+epsilon^2)`.

For complete independent resampling from that clipped law, detailed
balance holds exactly. The expected one-quartet reweighting factor
from the existing exchange theorem equals

\[
 \frac{2\epsilon^2}{1+\epsilon^2}.
\]

Its inverse-weighted contribution on the bad label is consequently

\[
 \frac12\epsilon^{-1}\frac{2\epsilon^2}{1+\epsilon^2}
    =\frac{\epsilon}{1+\epsilon^2},
 \qquad
 \mathbb E[\mathbf1_{\rm bad}\,r^{-1}]
    =\frac1{2\epsilon}.                                  \tag{8}
\]

The first quantity vanishes while the second diverges. This example
does not describe the native action. It proves that reversibility,
the exact determinant factor, and a successful weighted exchange
bound do not by themselves control the unweighted physical endpoint.
The required dynamical estimate must bound how often an actual
source-relevant low mode remains difficult to lift.

## 5. Outcome of this attempt

Equations (2)–(4) are new exact quantitative statements for the full
native gauge integral. They control the positive-probe family away
from zero and identify its first massless obstruction, including
topological saturation. The compact finite-rank source algebra and
the absence of an ultraviolet scalar-mass insertion prevent an
artificial large-rank loss, but they do not determine the missing
normalization at zero.

No cutoff-independent estimate for (4), no uniform zero-free radius
in (6), and no adequate lower bound for the actual resampling escape
factor have been proved in this attempt. C14 remains partial. Closing
it requires a new estimate on the actual fluctuating measure, not a
further finite-dimensional Pfaffian identity.
