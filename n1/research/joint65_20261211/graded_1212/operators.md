# Strong charge limits, domains, adjoints and flux in the graded scaling limit

Li Botao (李博滔), operator. ChatGPT GPT-6 /root. Issue #305,
adjoint overlap F01–F05, F07, F10. Input 273f9dd0e56da557f47bb04152d118b982e38027.
Use the precise [short-distance limit](tangent.md) and its November
operator and positivity inputs. This answers a domain question for that
limit of the original measure. The positive space here does not extend
by assumption to the full interacting model.

## 1. Define the approximants on the reconstructed space

Let $H$ and $\mathbf P$ be the sums of $|p|$ and $p$ from that proof.
Use the finite-particle vectors in every $(1+H)^k$ domain, with arbitrary
particle number allowed, and take the global color singlets. Denote this
core by $\mathcal D$. The vacuum is included. Spectral truncation of the
energy and particle count proves density. All estimates also hold before
the singlet restriction. In the next formulas $F$ is already the scaled
limit of $F/g$ and $\lambda$ is the scaled gluino. Choose a smooth compact
spatial function $\chi$ equal to 1 near the origin and a smooth compact
time function $h$ of integral 1. Put $b\ge1$, $T=b^\alpha$,
$1/2<\alpha\le1$. These lengths refer to the reconstructed theory, after
the lattice limits. For **every** commuting spinor $\xi$ take
\[
 Q_{\xi,b}=\int d^3x\,dt\ \chi(x/b) T^{-1}h(t/T)
 \sum_{a,\rho<\sigma}\xi^TC\gamma^{\rho\sigma}\gamma_4
 :F_{\rho\sigma}^a(t,x)\lambda^a(t,x): .
 \tag{1}
\]
This is the real-time smearing of the time component in the Euclidean
basis. At time zero $\partial_4=-[H,\cdot]$ and the spatial wave of a
creator is $e^{-ip\cdot x}$. Use $e^{itH}Oe^{-itH}$ for real time.
There is no self-contraction between $F$ and $\lambda$. The Wick product
in (1) is the coincident field obtained in the reconstructed free space:
split the two factors by a real spatial displacement and let it tend to
zero. The estimates below give dominated convergence on $\mathcal D$
for the additional leg phase. They do not prescribe a general extension
of the interacting Euclidean time-ordered distributions on diagonals.

Use $d^3p/(2\pi)^3$ as in the spatial Fourier inversion of the kernels.
A transverse potential wave has norm at most $(2|p|)^{-1/2}$, so any
curvature wave has norm at most $\sqrt{2|p|}$. The spinor wave norm
is at most $\sqrt2$ by the residue in the preceding proof, for creator
and annihilator. All coefficients in (1) are sums of smooth matrices
on nonzero momentum charts. Equivalently work with the ambient components
and the smooth polarization projections there. Constants below may
depend on the profiles, indicated order and spinor, never on $b$.

## 2. Two different momentum estimates

A pair term creates or annihilates one gluino and one photon. Apart from
the wave matrices its kernel is
\[
 b^3\widehat\chi(\pm b(p+q))\,\widehat h(\pm T(|p|+|q|)).
\]
Our transforms integrate against $e^{-ikx}$, with the signs selected
by the wave, and $p$ is the photon momentum. For any integer $s\ge0$,
the squared kernel norm including the weight $(1+|p|+|q|)^s$ is bounded by
\[
 C_s b^6\int d^3p\,d^3q\ |p|\,
 (1+b|p+q|)^{-6}(1+T|p|)^{-6}
 \ \le\ C'_s b^3 T^{-4}.                                      \tag{2}
\]
Indeed use $|\widehat h(u)|\le C_s(1+|u|)^{-s-3}$, $T\ge1$.
Change variables to $b(p+q)$ and $Tp$. The radial factors are
$\int_0^\infty r^2(1+r)^{-6}dr=1/30$ and
$\int_0^\infty r^3(1+r)^{-6}dr=1/20$. The operator between sectors
with $n$ particles initially costs at most $n+2$ times the kernel norm
by tensor insertion and orthogonal symmetrization, or its adjoint.
Spectator energies are unchanged and
$1+E+|p|+|q|\le(1+E)(1+|p|+|q|)$.
At $\alpha=1$ this proves decay in each sector at rate $b^{-1/2}$.
For shorter time scales a cancellation improves (2).

### The exact vacuum threshold for sublinear time widths

Let $p$ be the created photon momentum, $n=p/|p|$ and $e$ a real
transverse unit polarization. The creator coefficients of $F_{4j}$
and $F_{ij}$ are $-|p|e_j/\sqrt{2|p|}$ and
$-i(p_i e_j-p_j e_i)/\sqrt{2|p|}$. In the contraction
$\gamma(F)\gamma_4$ they give
\[
 B=\sqrt{|p|/2}\,\gamma(e)(1-i\gamma_4\gamma(n)),\quad
 B^\dagger B=|p|(1-i\gamma_4\gamma(n)).
\]
Here $\gamma(n)$ sums only spatial directions. The matrix of creator
columns of the gluino at momentum $q$, times its adjoint, is the
**transpose** of the one-particle Gram matrix in the tangent proof:
\[
 [C(1+i\gamma_4\gamma(\widehat q))C^\dagger]^T
   =1-i\gamma_4\gamma(\widehat q).
\]
This uses $C\gamma_\mu C^{-1}=-\gamma_\mu^T$ twice, in reverse order.
Trace against $B^\dagger B$ gives $4|p|(1+n\cdot\widehat q)$ because
the linear terms have zero trace and the product of the two involutions
has trace $4 n\cdot\widehat q$. Summing the two polarizations and
three colors gives $24|p|(1+n\cdot\widehat q)$. Summation over a
unit coordinate spinor basis in (1) does not change the trace since
$C$ is unitary. The created particles are distinct species. There is
no identical-particle denominator. The color sum is already a singlet.

Set $u=Tp$, $z=b(p+q)$ and $\epsilon=T/b$. On the vacuum $\Omega$
only the creation term survives, so exactly
\[
 \frac{T^2}{b}\sum_{\xi\ {\rm in\ basis}}\|Q_{\xi,b}\Omega\|^2
 =\frac{24}{(2\pi)^6}\int d^3u\,d^3z\
 |\widehat\chi(z)|^2 |\widehat h(-|u|-|\epsilon z-u|)|^2
 |u|\,\frac{1+\widehat u\cdot\widehat{\epsilon z-u}}{\epsilon^2}.
\]
For nonzero $u$ the final fraction tends to
$(|z|^2-(\widehat u\cdot z)^2)/(2|u|^2)$ as $\epsilon\downarrow0$.
Indeed it is one half the squared difference quotient of the unit
vectors of $u$ and $u-\epsilon z$. Adding and subtracting
$(u-\epsilon z)/|u|$ bounds it by $2|z|^2/|u|^2$.
This is integrable after multiplication by $|u|$ and the Schwartz
bounds $C_M(1+|z|)^{-M}(1+|u|)^{-M}$. The same domination holds
with any fixed energy weight from (2), for $T\ge1$, by using more
decay in $\widehat h$. Since the angular integral of the transverse
square is $8\pi |z|^2/3$, the limit of the display is
\[
 \frac{32\pi}{(2\pi)^6}
 \left(\int |z|^2 |\widehat\chi(z)|^2\,d^3z\right)
 \left(\int_0^\infty r|\widehat h(-2r)|^2\,dr\right)>0 .          \tag{2a}
\]
The spatial cutoff cannot have zero gradient everywhere, and
$\widehat h(0)=1$. Thus for $1\le T$ with $T/b\to0$ simultaneous
vacuum annihilation requires and suffices that $T/\sqrt b\to\infty$.
In particular at $T=\sqrt b$ the norm square sum has a strictly
positive limit. For bounded fixed $T$ it diverges. This describes
the stated approximants, even in this gapless free theory.

There is also a componentwise statement (suggested by /root/algebra).
Writing $P(n)=1-i\gamma_4\gamma(n)$ just in this calculation,
$P(n)P(m)P(n)=2(1+n\cdot m)P(n)$ by the Clifford anticommutator.
As $\gamma(e)$ commutes with $P(n)$ this gives
$B P(m) B^\dagger=|p|(1+n\cdot m)P(n)$. The part linear in $n$
is odd under $n\mapsto-n$ in the limiting angular integral, whose
other factors there are even. Thus for a single $\xi$ the coefficient
$32\pi$ in (2a) becomes $8\pi\|\xi\|^2$. The threshold is sharp
for every nonzero spinor separately.

The same upper bound on the weighted kernel norm, $C_s\sqrt b/T$,
applies to annihilation by the reflected adjoint, and to each individual
component by the positive trace bound. By the sector estimate after
(2), both pair terms vanish strongly in every energy norm for the
full range $1/2<\alpha\le1$. This cancellation uses the temporal
current. For spatial currents we keep the coarser bound (2).

A conversion term takes a leg to the other species. With $p$ now the
output and $q$ the input its kernel has the form
\[
 M(p,q)b^3\widehat\chi(b(p-q))
 \widehat h(-T(|p|-|q|)),\qquad
 \|M(p,q)\|\le C(\sqrt{|p|}+\sqrt{|q|}).
\]
For the adjoint use conjugate profiles. Since
$1+|p|\le(1+|q|)(1+|p-q|)$ and
$\sqrt{|p|}\le\sqrt{|q|}+\sqrt{|p-q|}$,
after placing weight $(1+|p|)^s$ on the left and
$(1+|q|)^{-s-1/2}$ on the right the kernel is bounded by the convolution
majorant $C_s b^3(1+b|p-q|)^{-5}$. Both integrals in the Schur test
are bounded independently of $b$. The same estimate holds with a
common nonnegative spectator energy added to the two weights.
For a fixed input leg the bound at order zero thus costs only
$C\|(1+|q|)^{1/2}\psi\|$. Summing on $n$ legs and applying
Cauchy–Schwarz gives $C\sqrt n\|(n+H)^{1/2}\psi\|$.
Here the sum is the graded tensor sum, with a minus for each preceding
odd leg. On the graded symmetric subspace it is exactly the normal
ordered one-creation one-annihilation operator. This follows by
contracting in each possible slot and inserting the new leg in that
slot with the graded permutation sign.

**The time profile at light speed matters.** With $\alpha<1$, putting
$z=b(p-q)$ gives limiting multiplier $M(p,p)\chi(0)\widehat h(0)$.
At $\alpha=1$ the scalar multiplier is instead
\[
 \int\frac{d^3z}{(2\pi)^3}\widehat\chi(z)
          \widehat h(-\widehat p\cdot z)
  =\int h(u)\chi(u\widehat p)\,du,\qquad \widehat p=p/|p|.
 \tag{3}
\]
Indeed $b(|p|-|p-z/b|)\to\widehat p\cdot z$ for $p\ne0$.
The strong statement follows by first taking packets smooth with
compact support in annuli. At fixed $z$ there is weighted $L^2$ convergence
by translation continuity and the bounded multipliers on the packet.
For the $z$ integral the translated packet costs at most
$C_s(1+|z|)^{s+1}$ times its input norm of order $s+1$, integrable
against $|\widehat\chi|$. Use the uniform bound above and density for
general packets, then finite tensor density with the spectator estimates.
The reflected adjoint has the conjugate of (3).

Thus for $\alpha=1$ require $\chi=1$ on the ball of radius
$\sup\{|u|:u\in\operatorname{supp}h\}$ for the universal limit.
For $\alpha<1$ no such extra support condition is needed.
For example a profile supported in $2<u<3$ and $\chi$ supported in
the unit ball give **zero** at $\alpha=1$, even though the two tests
have unit integral and unit central value respectively. This identifies
a genuine failure of unrestricted independence. For all the universal
profiles the limit $Q_\xi$ is exactly the sum of the conversion
multipliers $M(p,p)$, independent of both tests.

## 3. Products, adjoints and closures

For fixed $n,s$ the full operators and reflected partners take
sectors through $n$ to sectors through $n+2$, with uniform norm from
energy order $s+1$ to $s$. The preceding strong convergence holds
in all these output norms on $\mathcal D$. For two such families
$X_b,Y_b$, the difference on a vector is
$X_b(Y_b-Y)\psi+(X_b-X)Y\psi$. Bound the first term by the uniform
estimate with input order $s+1$, and use strong convergence on $Y\psi$
for the second. Induction handles every finite word and independent
diverging radii. The same domain is invariant under translations,
their generators and the local operations of
[the algebra proof, §3](algebra/README.md). No exchange of two
uncontrolled unbounded limits is required.

For the reflection write $R_4=C\gamma_4$, real symmetric and involutive
in the donor basis. Directly
$R_4\overline{\gamma_j}=\gamma_jR_4$ and
$R_4\overline{\gamma_4}=-\gamma_4R_4$. The electric curvature has
adjoint minus itself, the magnetic one plus itself, and
$\lambda^*=R_4\lambda$ componentwise. The two curvature signs therefore
cancel precisely the two-index gamma signs and
$S_4^*=-R_4 S_4$. Since $R_4 C=-C R_4$, the formal reflected
partner of (1) is (1) with $R_4\bar\xi$, $\bar\chi$ and $\bar h$.
This exchanges chiralities. The calculation is an equality of forms
on $\mathcal D$ by the wave expansion.

Here is a domain check for that equality. Write $\mathcal N$ for total
particle count and $L=1+\mathcal N+H$. Double the space and put the
operator and its formal partner in opposite off-diagonal entries of
a symmetric matrix $B$ on the doubled core. Equations (2) and the
conversion estimate give $\|B\psi\|\le C\|L\psi\|$. The same bound
holds for $[L,B]$: pair terms acquire $\pm(2+|p|+|q|)$ and conversion
terms $|p|-|q|$, bounded in modulus by $|p-q|$ in the latter case.
More precisely
\[
 |\langle\psi,[L,B]\psi\rangle|\le C\langle\psi,L\psi\rangle .
\]
For pairs sum $(n+2)\|\psi_{n+2}\|\|\psi_n\|$ and use $2uv\le u^2+v^2$.
For conversion sum
$\sqrt n\|\psi_n\|\|(n+H)^{1/2}\psi_n\|$ and use the same inequality.
The core is a core for $L$ by simultaneous energy and number truncation.

For completeness, let $J_t=(1+tL)^{-1}$. On the core
$[B,J_t]=tJ_t[L,B]J_t$ extends boundedly by polarization of the form
bound. For any deficiency vector $B^*u=\pm i u$, testing against
$J_t^2 u\in\operatorname{Dom}L$ gives
\[
 \|J_t u\|^2=|\operatorname{Im}\langle u,BJ_t^2u\rangle|
 \le C t\|L^{1/2}J_tu\|\|L^{1/2}J_t^2u\|\longrightarrow0 .
\]
The $J_t B J_t$ term is real by symmetry on $\operatorname{Dom}L$,
and the commutator identity extends there by the bound on $B$.
Both factors with $\sqrt t$ tend to zero by bounded spectral convergence.
Hence $B$ is essentially selfadjoint. Its closure and adjoint split
componentwise, proving mutual Hilbert adjointness of the two closures.
Equivalently the closed domain consists of vectors for which the
distributional action against the formal partner on the core is bounded
in the Hilbert norm. For $Q_\xi$ the more explicit maximal domain is
square summability of the fiberwise graded conversion sum applied to
the vector. Indeed these are finite matrices at each ordered momentum
tuple and finite number, equivariant under graded permutations. Energy
and number truncations approximate in the graph norm because the
matrices preserve both. This proves the adjoint assertion on the full
domains, also after color averaging.

## 4. Time, flux, spin and the vacuum

The limit preserves each momentum and the energy, hence commutes with
all translations on the core and intertwines them on its closed domain.
Even before the limit, the time commutator replaces $h$ in (1) by
$i h'/T$ by integration by parts for $e^{itH}Oe^{-itH}$. Its norm
from order $s+1$ to order $s$ at bounded number is at most
$C_{n,s}/T$. The same spatial argument replaces $\chi$ by a spatial
derivative divided by $b$, with a unit phase. For flux, use the
Bianchi, Maxwell and Dirac equations on the free waves:
\[
 \sum_\mu\partial_\mu S_\mu=
 \tfrac12\gamma^{\rho\sigma\mu}:(\partial_\mu F_{\rho\sigma})\lambda:
 -\gamma^\nu:(\partial_\mu F_{\mu\nu})\lambda:
 +:\gamma(F)\gamma_\mu\partial_\mu\lambda:=0 .
\]
Each spatial component obeys (2) and the conversion bound.
Integrating the spatial divergence against (1) puts $\partial_j\chi/b$
on the boundary and costs at most
$C_{n,s}(b^{-1}+b^{1/2}/T^2)$ in those norms, which vanishes. This bounds the smeared flux
directly. There is no inference from a zero-momentum Ward test alone.

For clarity, the spin statement extends beyond cubic rotations in this
limit. The positive spectra in [§4](tangent.md) give the light-cone
polarization spaces. In the Lorentz continuation use the complex
orthogonal matrices on Euclidean indices obtained by continuing a
$4j$ rotation through an imaginary angle. Their lifts are generated by
$\gamma_i\gamma_j/2$ and $i\gamma_4\gamma_j/2$. They preserve $C$
by $X^TC+CX=0$ for these generators and preserve the two chiral
blocks. Conjugation rotates the gamma vector since
$[\gamma_\rho\gamma_\sigma,\gamma_\mu]=
2(\delta_{\sigma\mu}\gamma_\rho-\delta_{\rho\mu}\gamma_\sigma)$
for distinct indices. The ordered free two-point functions are
covariant: the scalar spectral element is
$d^3p/((2\pi)^3\,2|p|)$, the restriction of
$2\pi\,1_{p^0>0}\delta((p^0)^2-|\mathbf p|^2)d^4p/(2\pi)^4$.
The fermionic numerator is the continued $-2\gamma\cdot\partial C$
on that element, the gauge one is the two curls of the continued
metric. These transformations respect adjoints:
$R_4\bar X R_4=X$ for both lift generators and the electric sign
compensates the imaginary boost on curvature. Thus on field words
acting on the vacuum they preserve the norm by Wick contraction.
They extend to unitaries by the inverse transformation and density,
strongly continuously by compact annulus approximation. Particle count
is preserved and a fixed boost changes each energy by factors between
$e^{-|\theta|}$ and $e^{|\theta|}$, preserving the core.

To see covariance of the **integral**, in matrix elements on smooth
compact annular packets it is the sharp hyperplane integral of the
conserved current. The pair coefficient on opposite spatial momenta
vanishes there by conservation times the nonzero total energy, and
the conversion coefficient agrees with (3) for the universal tests.
For any finite tilt, off the light cone in the wedge
$|t|\le c|x|$ with $c<1$, each wave packet decays faster than every
inverse radius power. The wave phase gradient has magnitude at least
$(1-c)|x|$, so repeated integration by parts on a compact annulus
proves the bound uniformly. For finite tensor packets matrix elements
of the Wick current are sums of products of such waves with spectator
pairings. Here $\partial_4=i\partial_t$ so the real-time conserved flux has
components $(S_4,-iS_j)$ and on the graph $t=f(x)$ its integrand is
$S_4+i\sum_j(\partial_j f)S_j$. Integrate the conserved current between the two planes
inside a cylinder of radius $r$. The side has measure bounded by
a constant times $r^3$ and its contribution tends to zero. The
hyperplane flux therefore transforms only by the spin lift (the
polarization transforms dually via $C$). The graph bounds and
energy comparison extend this equality to $\mathcal D$ and by
closure to the maximal domains. This justifies the Weyl action
without assuming boost covariance of a finite spatial profile.

Finally each limiting charge and its adjoint annihilates the vacuum
because only conversions survive. Its energy is determined by
the same translation kernels and the [mixed bracket](algebra/README.md),
with no subtraction chosen to force annihilation. The limit is genuinely
gapless. None of these assertions transports positivity, the Ward
normalization, vacuum selection or charge convergence to the still
uncontrolled interacting fixed-distance hierarchy.
