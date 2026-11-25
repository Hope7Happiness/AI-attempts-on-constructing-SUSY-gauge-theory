# Independent review of the actual free blocked fermion family

**24 November 2026. Separate quartic work stream.**

Reviewed [free_blocked_fermion_family.md](../sources/free_blocked_fermion_family.md)
as an analytic proof on the complete spinor/color space. The result is
accepted in its stated zero-mass, free or flat-background scope. No C11
or C14 completion follows from this free input.

## 1. The actual family and its real gap

The centered averaging factors compose exactly. In one coordinate the
product in equation (3a) combines the two centered site labels as
\(bu+s\); these labels run once through all \(3b\) sites. The extra
phase from the integer alias is one. The contact recursion is exactly

\[
 \frac13+\frac13\,\frac{1-b^{-1}}2
       =\frac{1-(3b)^{-1}}2.
\]

Thus the displayed covariance is the actual iterated block covariance,
with every alias retained. Centering only changes the common root phase,
which cancels in this covariance.

For real momenta the full Wilson matrix is normal. Its squared singular
value is the scalar in equation (4), and the nonnegative complete alias
weights sum to one. Consequently

\[
 \operatorname{Re}G_b\ge\frac13,\qquad
 \|G_b\|\le\frac{3\pi}{2|p|},\qquad
 \operatorname{Re}D_b\ge\frac{4|p|^2}{27\pi^2}.
\]

Combining the last inequality with the previously proved cell inequality
gives

\[
 \frac{4}{27\pi^2}\,\frac1{648}
       =\frac1{4374\pi^2}.
\]

This is the lower real-part bound for \(D_b+Q_3^\dagger Q_3\). It is a
conditional fine gap, not a gap for the physical massless matrix.
Flat compact holonomies and the thermal spin sign enter as unitary
twists; the covariant cell inequality and the momentum estimate are
unchanged.

## 2. Complex estimates and the physical zero

Discrete Fourier orthogonality gives equation (10) before any inequality.
Inserting the centered coordinate in its derivative costs at most one
half. Cauchy--Schwarz then proves both complete alias sums in equation
(11), without a factor growing with the blocking depth.

Near zero, the nonzero aliases have real norm at least
\((2\pi-1/8)/b\). The stated Neumann product is less than one half. The
nonzero-alias sum is therefore holomorphic and has norm less than two.
The central-alias factorization has the correct matrix order:

\[
 G_b=A_b^{-1}\bigl[w_b+A_bE_b\bigr],\qquad
 D_b=\bigl[w_b+A_bE_b\bigr]^{-1}A_b.
\]

The two terms bounding the bracket's difference from the identity sum to

\[
 \frac17+\frac6{23}=\frac{65}{161}<\frac12.
\]

Hence this formula extends \(D_b\), including at every complex zero of
\(A_b\). At zero it gives \(D_b(0)=0\); it never defines the physical inverse
on its kernel.

Away from zero, the derivative estimates in equation (19) include both
the derivative of the alias weight and the derivative of the fine
inverse. Their bounds are respectively \(64\pi\) and \(4096\pi^2\).
The chosen tube gives

\[
 \frac{8192\pi^2}{2^{18}\pi^2}=\frac1{32},\qquad
 \frac13-\frac1{32}=\frac{29}{96}.
\]

The near and far formulas overlap and agree. Relabeling the entire alias
list gives periodicity. Thus the uniform holomorphic tube and the bound
\(\|D_b\|<4\) are valid.

## 3. The complete locality bound

The four simultaneous Fourier contour shifts use total imaginary
one-norm \(4\sigma=\delta/2\), strictly inside the tube. Cauchy estimates on
the four-coordinate polydisc are also valid. Periodization with the
original unitary twists is bounded by the same infinite-lattice
absolute sums.

The generating sum and its derivative are

\[
 \sum_{r\in\mathbb Z^4}q^{|r|_1}
       =\left(\frac{1+q}{1-q}\right)^4,\qquad
 \sum_{r\in\mathbb Z^4}|r|_1q^{|r|_1}
       =\frac{8q(1+q)^3}{(1-q)^5}.
\]

Multiplication by the kernel bound four produces exactly the first term
in equation (24). The range-eight average contributes at most
\(16\theta\). The complete conjugation perturbation is at most
\(1/(8748\pi^2)\), one half of the fine gap. The inverse and weighted
row/column constants in equations (26)--(27) follow.

All estimates preserve the full field and source space. The original
mass is exactly zero; relevant mass terms and actual gauge-dependent
vertices still require their own scale-dependent control. In particular
this fermion result does not contradict the separate thin-path gauge
covariance obstruction.
