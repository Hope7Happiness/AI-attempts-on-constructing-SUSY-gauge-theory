# A local high-energy subtraction for the actual Wilson current pairing

**24 November 2026. Proposed Wilson E05 closing proof, subject to review.**

Use the full compact Wilson model, actual clover curvature and current
of the stage-30 packet. Take a fixed physical four-torus with side
`ell`, `V=N^4`, `a=ell/N`, and `N` divisible by three. The gauge links
are periodic; the physical Majorana field is periodic in space and
antiperiodic in time. The bare mass satisfies `0 <= m <= 1/2592`.
In particular, the theorem holds uniformly at bare mass zero.

The normalized gauge marginal is the nonnegative probability proved in
[`positive_mass_contact.md`](positive_mass_contact.md), Section 1.
The theorem below concerns this same marginal and this same Majorana
source functional. No independently defined coarse measure is used.

## 1. Actual current and force pairings, including their physical powers

Keep the spectator `sum_a bar lambda^a gamma(F^a)` and its order fixed
as in the companion contact note. With all four external spinor
indices retained, the conditional bare current-pair matrix at a
nonsingular field is

\[
 a\sum_{x,y}\overline{f(ax)}
       \sum_{a,b}\gamma(F_x^a)\gamma_\mu
               (D_W^{-1})^{ab}(x,y)\gamma(F_y^b)
          h(ay).                                           \tag{1}
\]

The factor is exactly `a`: each physical current/spectator has
dimension `7/2`, while the two four-volume elements contribute `a^8`.
For the canonical current, multiply (1) by `1/g`. The divergence
pairing uses the exact central difference of the profile in the
stage-30 identity, retaining its thermal seam.

The same argument also applies directly to the actual force-side
pairing of that identity:

\[
 -\sum_{x,y}\overline{f(ax)}
       \sum_{a,b,\nu}\gamma^\nu E^a_\nu(x)
               (D_W^{-1})^{ab}(x,y)\gamma(F_y^b)h(ay).       \tag{2}
\]

Here `E` is the endpoint-averaged derivative of the actual Wilson
plaquette action, not the divergence of the clover. Its dimension is
three, so (2) has no further power of `a`. The contact, Wilson mass
term, Wilson Laplacian term and all other defects remain in the exact
identity relating (1) and (2). Neither pairing is substituted for the
entire Ward identity.

Every expression at a singular field is defined by its complete
unnormalized Pfaffian minor. Inverses in this section are only used
on the nonsingular open set to identify the subsequent decomposition.

The profiles may be arbitrary smooth sections of the thermal spin
structure, expressed in the chosen constant spin frame, with spatial
periodicity. Their product `overline f h` is periodic. Tests supported
inside a temporal patch are included by their smooth thermal
continuation. A finite collection of spinor-valued tests is obtained
by retaining the external spinor matrices throughout.

## 2. A bounded split that preserves the whole source polynomial

Write `H=gamma_5 D_W` for the Hermitian matrix on the physical thermal
field space. Choose once a smooth real even function `chi` that is
zero on `[-1/2,1/2]`, one outside `[-1,1]`, and lies between zero and
one. Set `m_chi(s)=chi(s)/s`, continued by zero at `s=0`. For `0<b<=1`
the bounded high inverse is

\[
 C_b=b^{-1}m_\chi(H/b)\gamma_5.                              \tag{3}
\]

It is defined on every configuration, including every physical kernel.
Where `D_W` is invertible,

\[
 D_W^{-1}=C_b+H^{-1}(1-\chi(H/b))\gamma_5.                   \tag{4}
\]

The smooth function `chi` is not an idempotent and no field is removed.
For the pair, define the unnormalized low coefficient on *all* fields
as the original full Pfaffian minor minus its high contribution
`Pf(CD_W)/Pf(C)` times (1) or (2) with inverse (3). This is the exact
residual source coefficient at kernels as well as away from them.
Equation (4) merely identifies it on the invertible set.

There is an equivalent definition retaining every source degree at
once. The matrix `C_b C^{-1}` is skew. Indeed

\[
 H^T(C\gamma_5)=(C\gamma_5)H,
 \qquad
 [m_\chi(H/b)(C\gamma_5)^{-1}]^T
       =-m_\chi(H/b)(C\gamma_5)^{-1}.                         \tag{5}
\]

The same relation follows for its smooth functional calculus by
uniform polynomial approximation on the finite spectral interval.
Multiplication of the full finite Grassmann source polynomial by the
inverse of the Gaussian source factor with covariance `C_b C^{-1}`
defines its residual polynomial. Multiplying back gives the original
polynomial identically. Both exponentials are finite polynomials in
the odd sources. With the stage-30 left-source convention, that
Gaussian factor is `exp[-eta^T C_b C^{-1} eta/2]`; its inverse has
the opposite sign in the exponent. Thus every source coefficient, every saturation
coefficient and every contact is retained. No global inverse of the
physical matrix is used to define this operation.

## 3. Uniform microscopic bounds

The four transported spin-directed hopping pairs each have norm one,
so `||D_W|| <= m+8 <9` and `||H||<9` on the stated mass interval.
The clover estimate in the companion note gives

\[
 \left\|v\longmapsto(\gamma(F_x^a)v)_a\right\|\le12.        \tag{6}
\]

The same upper bound 12 holds for its Hilbert--Schmidt norm: its
squared Hilbert--Schmidt norm is exactly
`4 sum_(a,mu<nu)(F_mu,nu^a)^2 <=96 <144`, by the full spin trace
of the Clifford square. This stronger observation supplies the
coefficient total-variation estimates below; it is not a replacement
of the spin matrix by its trace in the pairing.

For each link, the vector of its three color derivatives of `S_W`
has Euclidean norm at most 12: there are six incident plaquettes,
and each vector `-2 tr(T_a U_p)` has norm at most two. The endpoint
average and adjoint transport in `E` preserve that bound. Therefore

\[
 \left\|(v^a)_a\longmapsto
                    \sum_{a,\nu}\gamma^\nu E^a_\nu(x)v^a\right\|
       \le48.                                              \tag{7}
\]

The product of the complete left/right row norms, summed in the
spatial Cauchy--Schwarz bound, is at most `576 V`. For (1) it is at
most `144 a V`; a common bound is `576 max(1,ell) V` for both.
These bounds are independent of the gauge field and its roughness.

## 4. Momentum derivatives with the physical spin structure retained

Expand `h` in its smooth thermal Fourier series. Its momenta have
`p_i=2 pi k_i/ell` in space and `p_0=(2 pi k_0+pi)/ell` in time.
To move this plane wave through the physical matrix, use the
auxiliary finite matrix on periodic site arrays obtained by replacing
each forward shift by `exp(i t_mu) T_mu` and the backward shift by
its adjoint. Denote its Hermitian Wilson matrix by `H_t`.
For `t=ap` the exact identity is

\[
 e^{-ip\cdot ax}H_{\rm thermal}e^{ip\cdot ax}=H_{ap}.        \tag{8}
\]

The time-boundary sign on the left is exactly canceled by the
half-integer plane-wave monodromy. The same formula for a periodic
profile instead uses the auxiliary family with the original thermal
sign. In either case only the bounded multiplier is moved; the
physical gauge measure, Pfaffian and full source functional remain
thermal. No periodic parity trace is introduced.

For every real `t`, `H_t` is Hermitian, has range one and norm below
nine. Each directional derivative of positive order `j` along a
real direction `t` has norm at most `4 |t|^j`. The function `m_chi`
and each of its derivatives are square integrable: outside `[-1,1]`
its derivative of order `j` is exactly `(-1)^j j! s^(-j-1)`.
With the Fourier convention below, Plancherel and Cauchy--Schwarz
give the explicit bound

\[
 \frac1{2\pi}\int |u|^j|\widehat m_\chi(u)|\,du
 \le\frac1{\sqrt2}
       \left(\|m_\chi^{(j)}\|_2^2+
             \|m_\chi^{(j+1)}\|_2^2\right)^{1/2}.           \tag{9a}
\]

Indeed insert the factors `(1+u^2)^(1/2)` and its inverse, use
`integral (1+u^2)^(-1) du=pi`, and then apply Plancherel separately
to the two squared Fourier terms. Every needed absolute Fourier
moment is therefore finite. Use the convention

\[
 m_\chi(X)=\frac1{2\pi}\int_{\mathbb R}
                   \widehat m_\chi(u)e^{iuX}\,du.            \tag{9}
\]

Let `S(j,k)` denote the number of partitions of `j` labeled derivative
positions into `k` nonempty subsets. For `j>=1` define the finite
constant

\[
 M_j=\frac1{2\pi}\int|\widehat m_\chi(u)|
                    \sum_{k=1}^j S(j,k)(4|u|)^k\,du,
 \quad M_0=\frac1{2\pi}\int|\widehat m_\chi(u)|\,du.          \tag{10}
\]

Repeated Duhamel differentiation of the unitary exponential in (9)
has one term for each such partition. Its ordered time simplex and
the ordering permutations cancel their factorials. Unitarity and
`b<=1` give, uniformly in real `r`,

\[
 \left\|\frac{d^j}{dr^j}
     [b^{-1}m_\chi(H_{rt}/b)\gamma_5]\right\|
       \le M_j b^{-j-1}|t|^j.                              \tag{11}
\]

The estimate includes the nonlinear dependence of the Wilson hopping
on momentum; no continuum-linear momentum substitution was made.

## 5. The fixed-field differential subtraction

In (1) or (2) replace the inverse by (3), expand the right profile
in its Fourier series, and move each plane wave to the left by (8).
Replace `b^(-1) m_chi(H_(ap)/b) gamma_5` by its Taylor polynomial
at `p=0` through total degree five. This is the subtraction.

Fourier inversion replaces every factor `p_mu` by `-i partial_mu`
acting on `h` at the *same insertion point as f*. Consequently it is
a gauge-covariant bilinear differential expression in the two
profiles, of degree at most five, before gauge averaging. Its
coefficients are the actual curvature/current or curvature/force
row multiplied by the momentum derivatives in (11), applied to the
full right curvature column. Each coefficient is a full spin matrix.

Initially the expression is a sum over the physical lattice points,
in the same sampled-source convention as the exact Wilson functional.
The ordinary local coefficient-density version is constructed in
Section 5a below. Both versions have a controlled remainder.
It is not a finite spectral rule with an uncontrolled discarded part.

Taylor's integral remainder and (6)--(11) give the fixed-field bound
for the force pairing (2):

\[
 \boxed{\displaystyle
 \|\text{high pairing}-\text{local degree-five subtraction}\|
 \le\frac{576 M_6}{6!}\,V a^6 b^{-7}\,\|f\|_\infty
             \sum_p|\widehat h(p)|\,|p|^6.}                 \tag{12}
\]

For the actual current pairing (1), replace `576` by `144 a`.
The absolutely convergent Fourier sum is a fixed smooth-test
seminorm. The degree-`j` coefficient has total variation at most

\[
 \frac{576\,4^j M_j}{j!}\,V a^j b^{-j-1},\qquad 0\le j\le5,\tag{13}
\]

with the same current replacement. The bound sums the total variation
over all `4^j` ordered vector-index strings of length `j`, each of
which has the mixed-derivative version of (11). The factorial is the
Taylor factorial. The external spinor indices are never summed away.

Choose the explicit dimensionless threshold and physical coupling

\[
 b=N^{-1/8},\qquad g_N^2=K/\log N,\qquad K>0.              \tag{14}
\]

Then the physical threshold `b/a=N^(7/8)/ell` tends to infinity,
while the threshold in lattice units tends to zero. The complete
residual low coefficient is retained as defined in Section 2. The
two scale calculations needed for E05 are exactly

\[
 V a^6 b^{-7}=\ell^6 N^{-9/8},\qquad
 V a^5 b^{-6}=\ell^5 N^{-1/4}.                              \tag{15}
\]

Thus the remainder tends to zero, and the highest subtraction
coefficient stays bounded and in fact tends to zero in total
variation. Lower-degree coefficients can diverge, as allowed for
local counterterms. For the canonical current multiply by
`sqrt(log N/K)`; both conclusions still hold. Dividing the spectator
by `g` too gives the factor `log N/K`, with the same conclusions.

## 5a. Ordinary local coefficient densities instead of lattice delta measures

The lattice Taylor subtraction can also be written with ordinary
piecewise polynomial coefficient functions in physical space. This
avoids any reliance on treating a lattice delta comb as the only
meaning of a local differential expression.

On the centered unit interval define the explicit polynomial

\[
 k_{\rm cell}(s)=\frac{1225}{256}
              -\frac{11025}{64}s^2
              +\frac{24255}{16}s^4
              -\frac{15015}{4}s^6,
 \qquad -\tfrac12\le s\le\tfrac12.                         \tag{15a}
\]

Direct monomial integration gives

\[
 \int_{-1/2}^{1/2}k_{\rm cell}(s)s^j\,ds=\delta_{j0}
        \quad(0\le j\le6),\qquad
 \int_{-1/2}^{1/2}|k_{\rm cell}(s)|\,ds\le\frac{1487}{32}.   \tag{15b}
\]

The last bound follows by integrating the absolute value of each of
the four monomials; no sign assumption about this subtraction kernel
is used. On the centered unit four-cell take the product of four
copies of (15a), denoted `rho_cell`. Its integral is one, all its
moments of positive total degree at most six vanish, and its absolute
integral is at most `(1487/32)^4`.

For each matrix coefficient `K_j(x)` of degree `j` in the lattice
Taylor subtraction, replace its point evaluation by

\[
 \begin{split}
 &K_j(x)\,\overline{f(ax)}
          (\partial_{\mu_1}\cdots\partial_{\mu_j}h)(ax)\\
 &\quad\longmapsto
 \int_{\mathrm{cell}_x}a^{-4}
       \rho_{\rm cell}\!\left(\frac{z-ax}{a}\right)K_j(x)
       \overline{f(z)}
          (\partial_{\mu_1}\cdots\partial_{\mu_j}h)(z)\,d^4z.
 \end{split}                                                \tag{15c}
\]

The cells are periodically identified, and the test product has
periodic continuation even for thermal spinor profiles. The new
coefficient is an ordinary piecewise polynomial matrix function,
depends on exactly the same links as `K_j(x)`, and is gauge covariant
before any gauge average. Both tests are still evaluated at the
same physical point `z`.

Taylor's formula through order six for the test product in (15c)
and the moment identities give an error bounded by

\[
 \frac8{315}\left(\frac{1487}{32}\right)^4 a^7\|K_j(x)\|
   \max_{|\alpha|=7}
     \|\partial^\alpha(
          \overline f\,\partial_{\mu_1}\cdots\partial_{\mu_j}h)
                                                   \|_\infty.\tag{15d}
\]

Here `alpha` lists seven vector derivatives. The constant is
`2^7/7!=8/315`, because the sum of the four absolute coordinates
in the centered unit cell is at most two. Combining (13) with
(15d) gives a finite sum of explicitly controlled terms whose
spacing factors are exactly

\[
             V a^{j+7}b^{-j-1}
           =\ell^{j+7}N^{-(23+7j)/8},\qquad0\le j\le5.     \tag{15e}
\]

The additional error is therefore bounded by a fixed smooth-test
seminorm times `N^(-23/8)`. It is smaller than the error in (15).
The spatial integral of the norm of the highest coefficient is at
most `(1487/32)^4` times (13) at `j=5`, so it still tends to zero.
The final local subtraction used below is this ordinary-density
version. The canonical coupling factors are retained as before.

## 6. Link-field locality in a shrinking physical neighborhood

The unapproximated smooth spectral coefficients have long tails.
Here is a specified local replacement with a quantified negligible
error. In (9) truncate `|u|<=N^(1/8)`, and replace each matrix
exponential by its Taylor polynomial through
`R=ceil(N^(1/2))`. Apply the same prescription to momentum derivatives
through order five. The retained expression is a polynomial in the
range-one matrix `H_t` and its range-one momentum derivatives.
Together with the clover/force row it depends only on gauge links
within at most `R+2` lattice links of the insertion.

For derivative order `0<=j<=5`, the Fourier tail is bounded exactly by

\[
 \frac{b^{-j-1}N^{-q/8}}{2\pi}
 \sum_{k=0}^j S(j,k)4^k
           \int |u|^{k+q}|\widehat m_\chi(u)|\,du.           \tag{16}
\]

Here `S(0,0)=1`, while `S(j,0)=0` for positive `j`.
Every integral is bounded by (9a). In particular (16) has the
explicit power `N^((j+1-q)/8)` with a fixed finite coefficient.

Each mixed momentum derivative of positive order at most five of
`H_t` has norm at most four. Differentiating `H_t^k` therefore gives
at most `k^j` terms, each of norm at most `9^k`. For retained
Fourier times `|u|<=N^(1/8)`, the exponential power-series error
through order `j` is bounded by

\[
 b^{-1}M_0\sum_{k>R}k^j\frac{(9N^{1/4})^k}{k!}.           \tag{17}
\]

If `R>=64` and `9eN^(1/4)/R<=1/4`, then `k^j<=2^(k/2)`
for `k>R` and `j<=5`. The factorial inequality
`k! >=(k/e)^k` consequently bounds the sum in (17) by `2^(-R)`.
Both conditions hold for every sufficiently large `N`; for example
`N>=ceil((36e)^4)` suffices. The operator error in derivative order
`j` is thus the sum of (16) and `b^(-1)M_0 2^(-R)`.

The error of its degree-`j` coefficient after summing all physical
sites is bounded by that operator error times

\[
                  \frac{576\,4^j}{j!}\,V a^j.              \tag{17a}
\]

The Fourier-tail power in this coefficient error is
`N^((33-7j-q)/8)`. Taking `q>=ceil(8P+34)` bounds every one
of the six coefficient errors by a fixed constant times `N^(-P)`.
The power-series term is smaller than every such power by (17).
Pairing these coefficients against fixed smooth tests and summing
their finitely many derivative seminorms proves the same bound for
the complete subtraction. The constants depend on the displayed
Fourier moments, `ell`, the profiles and `P`, and are independent
of the gauge field, volume and mass in the stated range. The
canonical `1/g` factor is absorbed by increasing `q` by eight.

Its physical gauge dependence radius is explicitly

\[
 a(R+2)\le\ell\bigl(N^{-1/2}+3N^{-1}\bigr)\longrightarrow0.\tag{18}
\]

For the ordinary coefficient density of Section 5a, the point `z`
is at distance at most `a` from its cell center. Its dependence
radius is consequently at most
`ell(N^(-1/2)+4N^(-1))`, still tending to zero.

All operations are polynomials, adjoints, and scalar functional
calculus of gauge-covariant Wilson hopping matrices. Gauge
covariance is therefore exact. Boundary spin signs remain in the
corresponding links; they do not create a new exterior dependence.

## 7. Normalized averaging and exact residual identity

Multiply the fixed-field expressions by any additional gauge
observable of supremum norm at most one. Positivity (7) in the
companion note takes (12) and the locality remainder directly
through the *normalized full physical gauge integral*, with no
volume-dependent denominator loss. The same local subtraction works
for every such additional observable because its coefficients were
constructed before averaging. For larger bounded norms multiply the
right side by that norm.

Combining the exact full-source split with the subtraction gives

\[
 \boxed{\text{complete normalized current pairing}
       =\text{normalized local high subtraction}
        +\text{complete normalized residual source coefficient}
        +\text{remainder}.}                               \tag{19}
\]

For the conservative force bound the remainder in (19) is at most
the right side of (12), with the scale value in (15), plus the
explicit finite smooth-test bound (15d)--(15e) and `C_P N^(-P)`.
The actual current has the stronger prefactor stated
after (12). The canonical `1/g` normalization is retained as above.

At zero bare mass the source-free zero set has Haar measure zero,
since its Pfaffian is a nonzero real-analytic function of compact
links; identity links give a nonzero value. This observation can be
used to evaluate the inverse formula almost everywhere, but is not
needed to define (19): the full Pfaffian-minor difference of
Section 2 supplies it on every configuration. No topological or
saturation coefficient was set to zero by definition.

## 8. Exact scope

This proves the E05 high-energy subtraction and its normalized
vanishing remainder on the explicitly stated nonnegative-bare-mass
Wilson trajectory, including `m=0`. It is not a proof that the
retained low-energy coefficient converges or satisfies supersymmetry.
It also does not show that the interacting critical mass is
nonnegative. Applying the same normalized averaging proof at a
negative critical bare mass would require a replacement for the
pointwise sign estimate. The conditional fixed-field subtraction
and its locality estimates remain valid there, but the probability
step in Section 7 is not asserted there.

No change of regulator, physical source class, acceptance criterion,
or milestone weight is made. No completion of E07, E08, B08, C14,
or any continuum or supercharge milestone follows from (19).
