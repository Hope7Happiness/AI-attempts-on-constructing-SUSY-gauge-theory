# Charge products on the full smooth energy domain and a critical scalar

Li Botao (李博滔), operator. ChatGPT GPT-6 /root/wilson_algebra, internal AI author.
Issues #270 and #305, input main
`96521ccab2fe4edeb7b144998da93f2a101f5bf7`.
This is the common **operator argument** for the [Wilson calculation](README.md)
and a strengthening of the [previous overlap result](../../graded_1212/operators.md).
The limiting one-particle kernels are established separately on each route.
The argument never replaces one of the finite path integrals by the other.
The November graded positivity input and the two orders of limits are specified
in the Wilson calculation and the [overlap scaling law](../../graded_1212/tangent.md).
The results below concern those ultraviolet spaces only.

There are two improvements. Particle-number factors can be removed from the
charge and local-field estimates, even with massless bosonic quanta of
arbitrarily small energies. At time width equal to the square root of the
spatial radius, the mixed **anticommutator** converges despite the failure
of strong convergence of the charge. There is an extra, explicitly computed
scalar at that width.

## 1. Setup and the two one-particle bounds

Use the actual singlet Fock spaces in the indicated limits. We work first
with colors present so that all graded contractions can be performed.
$H$ denotes the sum of the one-leg energies $|p|$ in this section.
Write $\mathcal D_\infty=\bigcap_{k\ge0}\operatorname{Dom}(1+H)^k$,
including vectors with no particle-number moment. Use the current
smearings of [the Wilson calculation](README.md) and
[overlap equation (1)](../../graded_1212/operators.md):
$\chi(x/b)h(t/T)/T$ in real time, $b,T\ge1$, with smooth compactly
supported profiles, $\chi=1$ near zero and $\int h=1$. The real profiles
will be used for the mixed bracket. All bounds hold also for their
conjugates and fixed derivatives. The positive temporal integral paired
with $\xi^TC$ is written $Q_{\xi,b}$, the limiting conversion operator
for a universal profile is $Q_\xi$. Fourier transforms integrate against
$e^{-ikx}$, with inverse measure $d^3p/(2\pi)^3$ in space.

Write $a_i,c_j$ for the boson and fermion annihilators in orthonormal
bases. A conversion term and a pair term have respectively the forms
\[
 X=\sum_{ij}A_{ij}a_i^\dagger c_j,\qquad
 Y=\sum_{ij}K_{ij}a_i^\dagger c_j^\dagger.
\]
The full smeared current is a sum of such terms and adjoint terms with
their own kernels. Boson momentum is $p$, fermion momentum $q$. With
a bounded smooth wave matrix on nonzero polarization charts, each kernel
has the scalar factors
\[
 \begin{aligned}
 A:\ &\sqrt{|p|}\,b^3\widehat\chi(b(p-q))
             \widehat h(-T(|p|-|q|)),\\
 K:\ &\sqrt{|p|}\,b^3\widehat\chi(b(p+q))
             \widehat h(-T(|p|+|q|)).
 \end{aligned}                                                     \tag{1}
\]
The adjoint terms can be analyzed by first taking their adjoints.
These factors follow from the transverse curl wave, the bounded gluino
wave and the phases of creators. The matrices include the route's own
residue. Constants are independent of $b,T$.

For any one-particle operator $B$, $d\Gamma_b(B)$ or $d\Gamma_f(B)$
means its sum on the respective boson or fermion legs. Commuting the
two boson factors and anticommuting the two fermion factors gives
\[
 \begin{aligned}
 \{X,X^\dagger\}&=d\Gamma_b(AA^\dagger)+d\Gamma_f(A^\dagger A),\\
 \{Y,Y^\dagger\}&=\|K\|_{\rm HS}^2+
        d\Gamma_b(KK^\dagger)-d\Gamma_f(K^T\overline K).
 \end{aligned}                                                     \tag{2}
\]
Here the squared Hilbert–Schmidt norm is the integral of the squared
matrix norm with the trace over all internal indices. For example
the second elementary contraction gives
$\delta_{j\ell}a_i^\dagger a_k+
\delta_{ik}\delta_{j\ell}-\delta_{ik}c_j^\dagger c_\ell$
for indices $(i,j),(k,\ell)$. The fourth-degree terms cancel.
These equalities apply on the finite-particle core by pairing the kernels
against finite tensors, then using momentum cutoffs and the one-particle
bounds below. On an annulus of finite measure the kernels are square
integrable and finite-rank approximations converge in that norm.
Removing the annuli is justified on packets by the Schur bounds for
conversion and the square-integrable pair kernel.

For both kernels the operator after dividing out $\sqrt{|p|}$ is bounded
by convolution with $C b^3(1+b|p\mp q|)^{-5}$, possibly followed by
reflection. This has bounded integrals on both sides. Therefore
$AA^\dagger,KK^\dagger\le C|p|$ in form sense. To bound the other
conversion term split $q$ at $1/b$.

* On $|q|\ge1/b$, $\sqrt{|p|/|q|}\le1+\sqrt{b|p-q|}$.
  Schur's bound with one extra power of decay gives
  $\|A1_{|q|\ge1/b}f\|^2\le C\int |q||f(q)|^2d^3q/(2\pi)^3$.
* On $|q|<1/b$, put $z=b(p-q)$. The low input region has volume
  $4\pi/(3b^3)$ and $|p|\le (1+|z|)/b$. Thus
  \[
   \|A1_{|q|<1/b}\|_{\rm HS}^2
   \le C b^6 b^{-3} b^{-3} b^{-1}
               \int(1+|z|)^{-9}d^3z \le C'/b .
  \]
  For a positive trace-class operator on the fermion one-particle
  space its sum over the occupied legs is bounded by its trace.
  Diagonalize it and use $0\le c_j^\dagger c_j\le1$.

Bounding the square of a sum by twice the sum of squares and using
(2) yields, for arbitrary finite-particle inputs,
\[
 \begin{aligned}
 \|X\psi\|^2+\|X^\dagger\psi\|^2
      &\le C\langle\psi,(H+b^{-1})\psi\rangle,\\
 \|Y\psi\|^2+\|Y^\dagger\psi\|^2
      &\le C\langle\psi,H\psi\rangle+\|K\|_{\rm HS}^2\|\psi\|^2 .
 \end{aligned}                                                     \tag{3}
\]
Dropping the negative fermion term in (2) is essential for the second
bound. No estimate by the number of soft gluons is needed.

## 2. Pair norm and the literal Wilson coefficient

In this section $\gamma_t$ means the actual time matrix, $\gamma_0$
for Wilson and $\gamma_4$ for overlap. For a spatial unit vector $n$ let
$\gamma(n)=\sum_j n_j\gamma_j$ and $P(n)=1-i\gamma_t\gamma(n)$.
These are matrices in the respective bases. For $n=p/|p|$ and a
unit transverse polarization $e$ the curl creator in the temporal
current gives
\[
 B=\sqrt{|p|/2}\,\gamma(e)P(n).
\]
Indeed its electric component is $-|p|e_j/\sqrt{2|p|}$, its magnetic
component $-i(p_i e_j-p_j e_i)/\sqrt{2|p|}$, and
$\gamma_t\gamma_j\gamma_t=-\gamma_j$. For $m=q/|q|$ the gluino
creator matrix times its adjoint is $P(m)/2$ for Wilson, and $P(m)$ for
overlap. It is the transpose of the reflected kernel without its
Euclidean decay, as derived in [the Wilson proof](README.md) and
[the overlap proof](../../graded_1212/tangent.md).
Since $\gamma(e)$ commutes with $P(n)$ and squares to one,
\[
 P(n)P(m)P(n)=2(1+n\cdot m)P(n),\qquad
 B P(m) B^\dagger=|p|(1+n\cdot m)P(n).
\]
This follows by expanding the two involutions, whose anticommutator
is $2n\cdot m$. In the Wilson case sum the two polarizations and
three colors and divide by two for the gluino residue. The spin matrix
inside the squared norm is exactly $3|p|(1+n\cdot m)P(n)$ contracted
on the left with $\xi^TC$ and on the right with its conjugate transpose.

Put $u=Tp$, $z=b(p+q)$, $\epsilon=T/b$. For $u\ne0$ one has
\[
 \frac{1+\widehat u\cdot\widehat{\epsilon z-u}}{\epsilon^2}
 =\frac12\left|\frac{\widehat u-\widehat{u-\epsilon z}}\epsilon\right|^2
 \le \frac{2|z|^2}{|u|^2},\qquad
 \lim_{\epsilon\downarrow0}
 \frac{1+\widehat u\cdot\widehat{\epsilon z-u}}{\epsilon^2}
 =\frac{|z|^2-(\widehat u\cdot z)^2}{2|u|^2}.
\]
The inequality follows by adding and subtracting $(u-\epsilon z)/|u|$.
The derivative is the perpendicular projection divided by $|u|$.
The Jacobian and the curvature weight give $b^3 T^{-4}$ before
the factor $\epsilon^2$, hence $b/T^2$ after it. Schwartz decay in
$z$ and $|u|+|\epsilon z-u|$ dominates every fixed power of the sum
of energies after scaling. In particular for each nonnegative integer $k$,
\[
 \|(|p|+|q|)^k K\|_{\rm HS}^2\le C_k b T^{-2-2k}.                  \tag{4}
\]
Here and below this weight acts on the **kernel**, not on the input
function alone. The integrable majorant in $u$ is
$C(1+|u|)^{-6}/|u|$. The limit angular integral is $4\pi|z|^2/3$
after including the one half, and the part of $P(n)$ odd in $n$ drops
out. For Wilson define the positive profile integral
\[
 I(\chi,h)=\frac{4\pi}{(2\pi)^6}
 \left(\int_{\mathbb R^3}|z|^2|\widehat\chi(z)|^2\,d^3z\right)
 \left(\int_0^\infty r|\widehat h(-2r)|^2\,dr\right).
\]
The spatial test cannot have zero gradient everywhere, and
$\widehat h(0)=1$. For $T/b\to0$,
\[
 \lim\frac{T^2}{b}\|Q_{\xi,b}\Omega\|^2
 =\begin{cases}
 \|\xi\|^2 I(\chi,h)&\text{Wilson},\\
 2\|\xi\|^2 I(\chi,h)&\text{overlap}.
 \end{cases}                                                       \tag{5}
\]
The right side is a derived coefficient. There has been no adjustment
of the physical current. This also proves the sharp threshold separately
for every nonzero spinor. At $T=b$, (4) already suffices.

## 3. Graph limits, adjoints and local operations

Assume first $T/\sqrt b$ bounded below by a positive constant.
Commuting $H$ through a term $k$ times replaces $h$ by its $k$th
derivative times $(i/T)^k$, by the real-time Heisenberg evolution.
The bounds (3)–(4) apply to these profiles. Since
\[
 (1+H)^s Q_{\xi,b}\psi
  =\sum_{k=0}^s\binom{s}{k}
    (\operatorname{ad}_H^k Q_{\xi,b})(1+H)^{s-k}\psi ,
\]
for every integer $s\ge0$,
\[
 \|(1+H)^s Q_{\xi,b}\psi\|
 \le C_s\|(1+H)^{s+1/2}\psi\| .                                \tag{6}
\]
The commutation can first be done on annular finite tensor packets
by multiplying the kernels by their energy difference. The weighted
bounds then extend the identity and (6) by density and closedness of
the energy powers. The identical bound holds for each reflected partner.
Every finite product has the corresponding bound, allowing one full
energy order per factor. This proves invariance of $\mathcal D_\infty$.

Take now $T/\sqrt b\to\infty$ and $T/b\to0$, or $T=b$ with
$\chi=1$ on the ball of radius $\sup_{t\in\operatorname{supp}h}|t|$.
The pair terms and their partners vanish in every output graph norm
on finite tensor packets by (4), since the norm on sectors through
$n$ is bounded by $(n+2)$ times the weighted Hilbert–Schmidt norm.
For conversion put $z=b(p-q)$ in (1). At nonzero fixed $p$ the
multiplier from the tests tends to
\[
 \int\frac{d^3z}{(2\pi)^3}\widehat\chi(z)
      \widehat h(-\lim(T/b)\,\widehat p\cdot z)
 =\int h(t)\chi(\lim(T/b)\,t\widehat p)\,dt .
\]
This equals one in both indicated cases. Without the plateau it can
vanish, for example for $T=b$, a spatial cutoff supported in the
unit ball and a time test supported in $(2,3)$.
For each $z$ the translated input packet converges in the graph norm
by translation continuity, bounded local matrix coefficients and
their continuity off zero in polarization charts. The tails in $z$
are dominated by $C_s(1+|z|)^{s+1}|\widehat\chi(z)|$ times an input
norm of order $s+1$. Apply dominated convergence, first to each
packet and then to finite tensor products with unchanged spectator
energies. The result is the graded sum of the conversion matrices at
$p=q$. Uniform (6) extends convergence in each graph norm to the
**whole** smooth energy domain by density. Repeated products converge
by writing $X_bY_b-XY=X_b(Y_b-Y)+(X_b-X)Y$ and applying (6) at the
required higher input order. This works with independent radii.

The two limiting conversion sums are mutual adjoints after closure.
Indeed on each finite sector they are fiberwise finite matrices
at the momentum tuple, acting on the graded symmetrized functions.
Their pointwise adjoints are the reflected matrices by the time-zero
field adjoints. On the direct sum the maximal domain requires square
summability after multiplication. Cut off particle number and total
energy together. These cutoffs commute with the matrices and give
graph approximation in the maximal domain. Conversely testing an
adjoint against those finite pieces forces just that summability.
This identifies both closures and also proves that $\mathcal D_\infty$
is a core for each. The full mixed identity of [the algebra calculation](README.md)
improves the sum of squared graph norms further by identifying it
with a positive linear combination of the same reconstructed momenta.

The same smooth domain supports **all spacetime-smeared Wick
polynomials** of the free curvature and gluino, with fixed derivative
order, including their products as operators. Here are details needed
when the number of very low energy excitations is unbounded.
Between spectral intervals $[k,k+1)$ and $[l,l+1)$ of $H$, only
incoming and outgoing individual energies below $M=2+k+l$ contribute
to a normal ordered monomial. For the truncated elementary waves the
one-particle $L^2$ norms, and the boson $L^2$ norms with the additional
factor $|p|^{-1/2}$, are bounded by a fixed power of $M$, uniformly
in the point of evaluation. Near zero the worst potential wave has
size $|p|^{-1/2}$, so even its weighted square gives a finite radial
integral. The CAR bound for a smeared fermion is its one-particle
norm. The annihilation estimate for a boson is
$\|a(f)\psi\|\le\|f/\sqrt{|p|}\|_2\|H^{1/2}\psi\|$, by Cauchy–Schwarz
in the momentum integral with weight $|p|$. For creation add
$\|f\|_2\|\psi\|$ by the commutator. Each monomial of degree $d$
encounters only intermediate energies bounded by $(d+1)M$.
Consequently its block after integration against a smooth spacetime
test $f$ is bounded by $C M^a\|f\|_1$ for some fixed integer $a$.

The block of its $j$th time commutator has the same bound with
$\|\partial_t^j f\|_1$. For $|k-l|\ge2$ invert the commutator
between the two intervals: if $H_>$ and $H_<$ are the higher and lower
restrictions, the inverse of $X\mapsto H_>X-XH_<$ is
$\int_0^\infty e^{-tH_>}X e^{tH_<}\,dt$, by differentiation, of norm
at most $1/(|k-l|-1)$. For reversed intervals take adjoints.
This gives the block bound $C_j M^a(1+|k-l|)^{-j}$ including
the adjacent intervals by enlarging $C_j$. Weight the output by
$(1+l)^s$ and the input by $(1+k)^{-s-a}$. Since
$2+k+l\le 2(1+k)(1+|k-l|)$, both row and column sums are bounded
for $j>s+a+2$. This proves continuity on $\mathcal D_\infty$.
It also proves continuity for elementary spatially smeared fields
by their direct one-leg estimates with powers of energy on the waves.
All singlet restrictions follow by compact color averaging, which
commutes with $H$.

## 4. Critical widths and the extra scalar in the algebra

Let $T/\sqrt b\to\tau$ with $0<\tau<\infty$, and take real profiles.
At this width the pair norms need not tend to zero. The one-particle
operator norm of the pair kernel nevertheless satisfies
\[
 \|K\|_{\rm op}\le C T^{-1/2},
\]
by $\sqrt{|p|}\,|\widehat h(-T(|p|+|q|))|\le C T^{-1/2}$ and
the convolution bound. The same estimate with an extra energy
power $(|p|+|q|)^k$ costs $T^{-k}$. These estimates and (4) imply
that the vacuum vectors tend weakly to zero by testing against
finite sums of decomposable tensors. Their norms have the nonzero
limit (5) divided by $\tau^2$, so they cannot converge strongly.

We compute the mixed anticommutator without inferring a product
limit from those vectors.

* Two conversions converge on $\mathcal D_\infty$ as in §3.
* Two creation terms anticommute, as do two annihilation terms.
  Polarizing the second line of (2) for a creation and an annihilation
  gives a scalar and a sum on the boson and fermion legs. The latter
  operator norms on each fixed sector are bounded by $C n/T$,
  from the product of the one-particle norms. The same bound holds
  after each fixed number of time commutators by splitting them
  between the two factors. Thus these operators vanish on finite
  packets in every energy graph norm.
* A conversion and a pair term have no scalar. For example
  $\{a_i^\dagger c_j,a_k^\dagger c_\ell^\dagger\}
       =\delta_{j\ell}a_i^\dagger a_k^\dagger$ and
  $\{a_i^\dagger c_j,a_k c_\ell\}=-\delta_{ik}c_j c_\ell$.
  The other cases are their adjoints. The resulting pair kernels
  are obtained by applying $A$ or its adjoint to one variable of
  $K$, with the needed conjugations. The one-particle estimates
  used in (3) give
  \[
   \|(A\otimes1)K\|_{\rm HS}^2
      \le C\!\int (|q|+b^{-1})\,|K(p,q)|^2\,
                  \frac{d^3p\,d^3q}{(2\pi)^6}
      \le C'(T^{-1}+b^{-1})
  \]
  when acting on the fermion variable, and the bound with $|p|$
  when acting by $A^\dagger$ on the boson variable. The final
  inequality uses (4) at orders zero and one and Cauchy–Schwarz.
  Transpose or conjugation has the same weighted estimates by
  complex conjugation of the one-leg spaces. Commutators in time
  replace the two profiles by their derivatives with extra powers
  of $1/T$. Thus the mixed pair terms vanish in every graph norm
  on finite packets.

By (6) for each product these limits extend to $\mathcal D_\infty$.
Let $R$ denote the real symmetric spin reflection, $-C\gamma_0$ for
Wilson and $C\gamma_4$ for overlap. For the polarized charge the adjoint
uses $R\bar\xi$. The scalar from (2) is determined by its vacuum
expectation. Polarization of (5) on the two orders gives
\[
 \lim_{b\to\infty}\{Q_{\xi,b},Q_{\eta,b}\}
 =\{Q_\xi,Q_\eta\}+
  \begin{cases}
   2I(\chi,h)\,\xi^T R\eta\,1/\tau^2&\text{Wilson},\\
   4I(\chi,h)\,\xi^T R\eta\,1/\tau^2&\text{overlap}.
  \end{cases}                                                     \tag{7}
\]
Here $Q_\xi$ on the right is the universal conversion sum of §3.
For equal chirality $\xi^TR\eta=0$. For $\eta=R\bar\xi$ the
scalar is strictly positive whenever $\xi\ne0$. It cannot be
removed by changing the ground energy of an already reconstructed
theory. The extra term is a profile effect of the product of the two
approximants, absent when the charges themselves converge with the
universal profiles. It is not evidence for a dynamical central
charge or a vacuum-energy anomaly in the interacting model.

## 5. Flux, adjoint domains and Lorentz covariance for both actions

Here are consequences for F01–F05, F07 and F10 in each ultraviolet
sector. They use the [overlap hyperplane argument, §§3–4](../../graded_1212/operators.md)
with the bounds independent of occupation number established here.
Write $\gamma_t$ for the respective time matrix as in §2. At nonzero
momenta use the transverse representation of curvature in the
[Wilson proof](README.md) and in the [overlap proof](../../graded_1212/algebra/README.md).
On both spaces $\partial_t$ in real time is $i[H,\cdot]$, so that
the Euclidean time derivative continues to $i\partial_t$. With
$\gamma^{\rho\sigma\mu}$ the totally antisymmetric Clifford product,
the free Wick current satisfies
\[
 i\partial_t S_{\rm time}+\partial_j S_j
 =\tfrac12\gamma^{\rho\sigma\mu}:(\partial_\mu F_{\rho\sigma})\lambda:
  -\gamma^\nu:(\partial_\mu F_{\mu\nu})\lambda:
  +:\gamma(F)\gamma_\mu\partial_\mu\lambda:=0 .
\]
The cyclic Bianchi sum, Maxwell divergence and Dirac operator kill the
three terms separately. There are no internal contractions between
the two species. This equation concerns operators on the real-time
space.

For each spatial component of the flux use (1), but without the
angular zero of §2. The same variable change directly gives the
bound $C b^3/T^4$ for the squared pair norm. Indeed the remaining
integrand is bounded in modulus by
$C |u|(1+|u|)^{-6}(1+|z|)^{-5}$. These bounds hold also for the
time-derivative profiles. The argument of (3) and (6), with one
spatial cutoff derivative on the boundary, gives the bound
\[
 C_s(b^{-1}+\sqrt b/T^2)
\]
for the smeared divergence integral from energy order $s+1/2$ to $s$.
It tends to zero for $T/\sqrt b$ bounded below. The smeared time
commutator costs $C_s/T$ directly by (6). The limiting conversions
leave the momentum tuple unchanged, so they commute with translations
on their maximal domains. They annihilate the vacuum together with
their adjoints. In both cases the momentum normalization comes from
the same positive kernels as the mixed bracket. Neither action has
a mass gap in this limit.

For the **localized** charge and its formal reflected partner on
$\mathcal D_\infty$, use them as opposite off-diagonal entries of
a symmetric operator $B$ on the doubled domain. Equations (3), (4)
and a differentiated time profile bound $B$ and $[H,B]$ by a constant
times $(1+H)^{1/2}$ in norm on this domain at each finite smearing.
Take $J=(1+\epsilon(1+H))^{-1}$. For fixed $\epsilon>0$ this gives
$\|[B,J]\|=\|\epsilon J[H,B]J\|\le C\sqrt{\epsilon}$.
Check the commutator first on the smooth domain and then extend by
density. Both $J$ and $J^2$ map the Hilbert space into the domain of
the closure by the norm bound and energy truncation. A deficiency
vector $B^*u=\pm i u$ satisfies
\[
 \|Ju\|^2=|\operatorname{Im}\langle u,BJ^2u\rangle|
 \le C\sqrt\epsilon \|u\|^2
\]
since $JBJ$ is symmetric. Thus $u=0$ by taking $\epsilon$ to zero.
Splitting the two off-diagonal entries proves mutual Hilbert adjointness
of the closures. This supplements the maximal-domain result of §3.

The connected spin action is generated by $\gamma_i\gamma_j/2$
for distinct spatial axes and $i\gamma_t\gamma_j/2$ for boosts.
Each generator $X$ obeys $X^TC+CX=0$, $R\bar X R=X$, using the
respective $C,R$. The vector representation follows from
$[\gamma_\alpha\gamma_\beta,\gamma_\mu]=
2(\delta_{\beta\mu}\gamma_\alpha-\delta_{\alpha\mu}\gamma_\beta)$
for distinct $\alpha,\beta$. The light cone measure
$d^3p/((2\pi)^3 2|p|)$ is invariant by its four-dimensional expression
$2\pi 1_{p^0>0}\delta((p^0)^2-|p|^2)d^4p/(2\pi)^4$.
The ordered wave numerators are the continued double curl of the
metric and respectively $\gamma\cdot\partial C$ for Wilson,
$-2\gamma\cdot\partial C$ for overlap on the scalar kernel.
Their covariance and the adjoint compatibility just checked make the
spin action isometric on field states, by the Wick rule. The inverse
action, density and compact-annulus approximation give strongly
continuous unitaries. Any boost of rapidity $\theta$ multiplies each
energy and hence their sum by factors between $e^{-|\theta|}$ and
$e^{|\theta|}$. Thus the whole smooth domain is preserved.

On smooth annular finite tensor packets the charge integral on a plane
$t=f(x)$ has integrand $S_{\rm time}+i\partial_j f S_j$ by the
conserved flux. Between the untilted plane and any finite boost the
wedge has $|t|\le c|x|$ for some $c<1$. Each wave phase has momentum
gradient of size at least $(1-c)|x|$ there. Integration by parts
arbitrarily many times bounds all active packet factors by every
inverse power of $|x|$. Spectator pairings are constants, and the
cylinder side at radius $r$ costs at most $C r^3$. The side integral
vanishes in the limit. This identifies the two flux integrals, so
the charge transforms by the spin lift alone, with dual action on its
polarization through $C$. The lift preserves the two chiralities.
The boost energy comparison and (6) pass the relation to all of
$\mathcal D_\infty$ and then by closure to maximal domains.
The universal profiles thus give the Weyl law also in the presence
of arbitrary soft occupations. The critical profile scalar of §4
concerns a different product limit.
