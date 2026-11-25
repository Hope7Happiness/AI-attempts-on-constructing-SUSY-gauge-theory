# The actual free blocked fermion family has a uniform fine gap and locality

**24 November 2026. Wilson route; zero-mass free reference only.**

This note concerns the actual repeatedly blocked Gaussian, not a Wilson
matrix reinserted after every scale. The parent work stream supplied the
real-momentum gap argument below. The source work stream checked that
argument and established a uniform complex-momentum neighborhood, which
supplies locality of the actual family and of its next conditional inverse.

These are free fermion estimates. They establish neither a uniform gauge
Gaussian for the retained thin-link blocking nor the interacting C11 or
C14 acceptance condition.

## 1. Exact family, with all aliases retained

At identity gauge links and zero bare mass, write the original full Wilson
symbol as

\[
 D_W(p)=W(p)+i\sum_{\mu=0}^3\gamma_\mu\sin p_\mu,
 \qquad W(p)=\sum_{\mu=0}^3(1-\cos p_\mu).
 \tag{1}
\]

The original four spinors and three adjoint colors are retained; the color
factor in (1) is the identity. The Euclidean gamma matrices are Hermitian
and satisfy the existing Clifford relations. The norm on the real momentum
vector is Euclidean; the notation `||p||_1` used below means the sum of the
absolute values of its four coordinates, including for complex coordinates.

Set `b=3^j`, with `j>=1`. At this free background the actual product `Q_b`
in stage-30 `wilson/exact_blocking.md`, section 5, is the normalized box
average. Its coefficient at each of the `b^4` original sites is `b^(-2)`.
The exact contact covariance is `c_b=(1-b^(-1))/2`. The blocked Dirac matrix
`D_b` therefore has covariance

\[
 G_b(p)=D_b(p)^{-1}
       =c_b+\frac1b\sum_{\ell}w_b(p,\ell)
              D_W\!\left(\frac{p+2\pi\ell}{b}\right)^{-1}.
 \tag{2}
\]

Here every coordinate of `ell` ranges over the `b` integers from
`-(b-1)/2` to `(b-1)/2`. The complete set of `b^4` aliases appears. Define
the centered one-dimensional averaging factor by

\[
 q_b(z,\ell)=\frac1b
     \sum_{s=-(b-1)/2}^{(b-1)/2}
                      e^{i(z+2\pi\ell)s/b},
 \qquad
 w_b(p,\ell)=\prod_{\mu=0}^3q_b(p_\mu,\ell_\mu)^2.
 \tag{3}
\]

Centering the box changes only a common root convention for the free
average and does not change the covariance in (2). For real momenta these
weights are nonnegative, and their sum is one. The last identity continues
holomorphically to complex momenta. Equation (2) is first used away from
physical zero modes. The formula in section 4 extends `D_b` through them
without taking an inverse of a physical zero mode.

The agreement with the actual repeated step can also be checked before
inverting any matrix. For one coordinate, `ell=-1,0,1` and every integer
`r` in the centered `b`-alias list give the exact identity

\[
 q_{3b}(p,\ell+3r)
   =q_3(p,\ell)\,
             q_b\!\left(\frac{p+2\pi\ell}{3},r\right).
 \tag{3a}
\]

Indeed the two centered box coordinates combine as `bu+s`, which runs
once through all `3b` centered coordinates. The four-coordinate product
and `c_(3b)=1/3+c_b/3` recover (2) exactly at the next scale. Thus (2)
is a closed formula for the actual iterated free family.

## 2. Uniform real-momentum coercivity and the next fine gap

Put `w_mu=1-cos(p_mu)` only within the following identity. Direct use of
`sin(p_mu)^2=2w_mu-w_mu^2` gives

\[
 W(p)^2+\sum_\mu\sin^2p_\mu
   =2W(p)+2\sum_{\mu<\nu}w_\mu w_\nu
   \ge2W(p)\ge\frac4{\pi^2}|p|^2
 \tag{4}
\]

on the centered real Brillouin zone. The full normal Wilson matrix thus
satisfies

\[
 \|D_W(p)^{-1}\|\le\frac{\pi}{2|p|},
 \qquad
 0\le\operatorname{Re}D_W(p)^{-1}\le\frac12.
 \tag{5}
\]

Every fine alias in (2) has norm at least `|p|/b`. Keeping all its weights
and using `c_b>=1/3` gives

\[
 \frac13\le c_b\le\operatorname{Re}G_b(p)\le\frac12,
 \qquad
 \|G_b(p)\|\le\frac12+\frac{\pi}{2|p|}
              \le\frac{3\pi}{2|p|}.
 \tag{6}
\]

The final inequality uses `|p|<=2pi` in four dimensions. Since
`Re D_b=D_b^dagger(Re G_b)D_b`,

\[
 \boxed{\displaystyle
 \operatorname{Re}D_b(p)
  \ge\frac{4|p|^2}{27\pi^2}
  \ge\frac4{27\pi^2}\sum_\mu4\sin^2(p_\mu/2),
 \qquad \|D_b(p)\|\le3.}
 \tag{7}
\]

The zero-momentum value is supplied by continuity below. The covariant
cell inequality already proved in stage-30
`wilson/fine/gap_and_locality.md`, equation (4), is

\[
 \|\psi\|^2\le648\sum_\mu
       \|(T_\mu-1)\psi\|^2+\|Q_3\psi\|^2.
 \tag{8}
\]

Here `T_mu` is the original unitary covariant one-step shift and `Q_3`
is the actual next scale-three average, now on the current lattice. Applying
(7)--(8) to the full next conditional matrix gives

\[
 \begin{aligned}
 \operatorname{Re}\langle\psi,
           (D_b+Q_3^\dagger Q_3)\psi\rangle
  &\ge\frac1{4374\pi^2}\|\psi\|^2,\\
 \boxed{\displaystyle
 \|(D_b+Q_3^\dagger Q_3)^{-1}\|
  \le4374\pi^2.}
 \end{aligned}
 \tag{9}
\]

This bound is independent of `b` and volume. Flat compact holonomies give
unitary twists of the same momentum calculation and the same covariant
cell inequality. Antiperiodic time signs are retained. No physical gluino
mass gap is asserted.

## 3. Uniform bounds on complex alias weights

For a complex momentum `p+i eta` with real `p,eta`, finite discrete Fourier
orthogonality in (3) gives exactly

\[
 \sum_\ell|q_b(p_\mu+i\eta_\mu,\ell)|^2
  =\frac1b\sum_s e^{-2\eta_\mu s/b}
  \le e^{|\eta_\mu|}.
 \tag{10}
\]

The derivative inserts `is/b`, whose modulus is at most `1/2`. The same
identity and Cauchy--Schwarz therefore give

\[
 \boxed{\displaystyle
 \sum_\ell|w_b(p+i\eta,\ell)|\le e^{\|\eta\|_1},
 \qquad
 \sum_\ell|\partial_{p_\mu}w_b(p+i\eta,\ell)|
       \le e^{\|\eta\|_1}.}
 \tag{11}
\]

There is no multiplicity loss from the `b^4` aliases. These estimates are
valid for the entire finite sums, not only for a selected low mode.

For later use, the derivative of (1) in one coordinate obeys

\[
 \left\|\frac{\partial D_W}{\partial p_\mu}(z)\right\|
  =\|\sin z_\mu+i\gamma_\mu\cos z_\mu\|
  \le e^{|\operatorname{Im}z_\mu|}.
 \tag{12}
\]

To check this, diagonalize the Hermitian matrix `gamma_mu`: its two
eigenvalues give `sin z_mu +/- i cos z_mu`, whose absolute values are
`exp(+/- Im z_mu)`. This is a matrix-norm calculation on all spinors.

## 4. Removing the physical pole near zero momentum

For complex `p` satisfying `||p||_1<=1/8`, each nonzero alias has real
fine momentum norm at least `(2pi-1/8)/b`. Equations (5) and (12), with a
Neumann estimate for its imaginary shift, imply

\[
 \left\|D_W\!\left(\frac{p+2\pi\ell}{b}\right)^{-1}\right\|
  \le\frac{\pi b}{2\pi-1/8}\le b,
 \qquad \ell\ne0.
 \tag{13}
\]

For completeness, the product of the unshifted inverse bound and the
change of its matrix is at most

\[
 \frac{\pi b}{2(2\pi-1/8)}\,
 \frac{\|\operatorname{Im}p\|_1
          e^{\|\operatorname{Im}p\|_1/b}}b
 \le\frac{3\pi}{46(2\pi-1/8)}<\frac12.
 \tag{14}
\]

Let `E_b(p)` mean the contact `c_b` plus the complete sum in (2) over
the nonzero aliases. It is holomorphic here, and (11), (13) give
`||E_b||<=1/2+exp(1/8)<2`. Define the matrix
`A_b(p)=b D_W(p/b)`. Equation (12) and a line integral from zero show

\[
 \|A_b(p)\|\le\|p\|_1 e^{\|\operatorname{Im}p\|_1/b}
       \le\frac3{23},
 \qquad
 |w_b(p,0)-1|\le e^{\|p\|_1}-1\le\frac17.
 \tag{15}
\]

The second inequality follows directly from the centered exponential sum
in (3), whose centered coordinate has modulus at most `1/2`. We used
`exp(x)<=1/(1-x)` for `0<=x<1` only to obtain explicit rational bounds.

Now factor the **exact** covariance (2), initially where `A_b` is
invertible:

\[
 G_b=E_b+w_b(p,0)A_b^{-1},
 \qquad
 D_b=\bigl[w_b(p,0)+A_bE_b\bigr]^{-1}A_b.
 \tag{16}
\]

Every nonzero alias remains in `E_b`. The bracket differs from the identity
by at most

\[
 \frac17+\frac6{23}=\frac{65}{161}<\frac12.
 \tag{17}
\]

Thus the second formula of (16) is holomorphic on this whole neighborhood,
including every complex zero of `A_b`, and has norm at most `6/23<1`.
At `p=0` it gives `D_b(0)=0`. This extends the actual blocked Gaussian; it
does not delete the physical kernel or define a physical inverse there.

## 5. A uniform holomorphic tube away from the physical pole

Suppose the real part satisfies `||p||_1>=1/16`. Its Euclidean norm is
at least `1/32`. Every fine real alias then has norm at least `1/(32b)`,
so its original inverse norm is at most `16pi b` by (5).

Set

\[
 \delta=\frac1{2^{18}\pi^2}.
 \tag{18}
\]

If `||eta||_1<=delta`, the imaginary perturbation in the fine Wilson
matrix has norm at most `2||eta||_1/b`. The inverse Neumann estimate
therefore gives a bound `32pi b` for every complex fine inverse. All
Wilson derivatives there have norm at most two. Differentiating the full
finite sum (2), using (11), yields

\[
 \begin{aligned}
 \|\partial_{p_\mu}G_b(p+i\eta)\|
 &\le64\pi+4096\pi^2\\
 &\le8192\pi^2.
 \end{aligned}
 \tag{19}
\]

An imaginary line integral now gives

\[
 \|G_b(p+i\eta)-G_b(p)\|
       \le\delta\,8192\pi^2=\frac1{32}.
 \tag{20}
\]

Since `Re G_b(p)>=1/3`, the complex matrix in (20) has least singular
value at least `29/96`. Its inverse is holomorphic and bounded by
`96/29<4`.

If instead `||p||_1<1/16`, the same tube lies in the neighborhood of
section 4 because `delta<1/16`. The two formulas agree on their common
domain. Relabeling the complete alias list gives period `2pi` in each
real coordinate, including at the edges of the chosen Brillouin zone.
We have consequently proved the uniform statement

\[
 \boxed{\displaystyle
 D_b(z)\text{ is holomorphic for }
           \|\operatorname{Im}z\|_1<\delta,
 \qquad \|D_b(z)\|<4.}
 \tag{21}
\]

## 6. Locality of the actual Dirac family and its next fine inverse

Define `sigma=delta/8=1/(2^21 pi^2)`. Shifting each Fourier contour by
`+/- i sigma` stays strictly inside (21). If `D_b(x-y)` denotes a full
spinor-color block of the infinite-lattice kernel, then

\[
 \boxed{\displaystyle
 \|D_b(x-y)\|\le4e^{-\sigma|x-y|_1}.}
 \tag{22}
\]

Periodizing this kernel with the original unitary boundary twists supplies
the finite-volume kernel. The associated weighted row and column sums
are bounded by the same sums over the infinite lattice. For example,
Cauchy's formula also gives every momentum derivative explicitly:

\[
 \|\partial^\alpha D_b(p)\|
       \le4\,\alpha!\,\sigma^{-|\alpha|}.
 \tag{23}
\]

Here `alpha` lists the four nonnegative derivative orders, `|alpha|` is
their sum, and `alpha!` is the product of their factorials.

We now combine (22) with the actual gap (9). Put

\[
 q=e^{-\sigma/2},\qquad
 M=\frac{32q(1+q)^3}{(1-q)^5}+16,
 \qquad
 \theta=\min\!\left\{\frac\sigma2,
                      \frac1{8748\pi^2M}\right\}.
 \tag{24}
\]

Let `h` be any real function with `|h(x)-h(y)|<=|x-y|_1`. On a torus
use the periodic distance; on the infinite lattice use bounded truncations
and then take their limit. Conjugating the full next conditional matrix
by multiplication with `exp(theta h)` changes its Dirac part in operator
norm by at most

\[
 \begin{aligned}
 4\sum_{r\in\mathbb Z^4}e^{-\sigma|r|_1}
                        (e^{\theta|r|_1}-1)
 &\le4\theta\sum_r|r|_1e^{-\sigma|r|_1/2}\\
 &=\theta\frac{32q(1+q)^3}{(1-q)^5}.
 \end{aligned}
 \tag{25}
\]

The matrix `Q_3^dagger Q_3` has row and column absolute block sum one
and range at most eight fine steps in this metric. Its conjugation change
is at most `exp(8theta)-1<=16theta`. Equations (24)--(25) therefore bound
the whole change by `1/(8748pi^2)`, half the gap in (9). Resolvent
inversion on the full original field space proves

\[
 \boxed{\displaystyle
 \left\|\bigl[(D_b+Q_3^\dagger Q_3)^{-1}\bigr](x,y)\right\|
       \le8748\pi^2e^{-\theta|x-y|_1}.}
 \tag{26}
\]

All constants are explicit, positive, independent of `b` and independent
of volume. They are deliberately conservative. A useful complete weighted
row and column sum follows directly:

\[
 \sup_x\sum_y e^{\theta|x-y|_1/2}
       \left\|\bigl[(D_b+Q_3^\dagger Q_3)^{-1}\bigr](x,y)\right\|
 \le8748\pi^2
    \left(\frac{1+e^{-\theta/2}}{1-e^{-\theta/2}}\right)^4.
 \tag{27}
\]

The same bound holds with rows and columns interchanged. This is the
free-fermion covariance input needed by a local next-step estimate; it
uses the actual iterated Gaussian and preserves the full source space.

## 7. Limits of the result

The original mass is exactly zero in this note. Relevant mass perturbations
must be controlled at their current scale; a fixed original nonzero mass
cannot be treated as the same dimensionless mass after arbitrarily many
steps. The estimate also does not supply analytic gauge vertices for the
entire interacting blocked density. Those vertices must be carried by its
actual interaction norm and localization estimates.

Most importantly, a uniform free **fermion** covariance does not imply a
uniform free **gauge** covariance for the same thin-link blocking. The latter
retains sums of an increasing number of fine edge variables. Its separate
normalization and covariance must be checked before any C11 completion.
Nor does (26) bound the physical massless inverse or the full gauge-averaged
source functional required by C14.
