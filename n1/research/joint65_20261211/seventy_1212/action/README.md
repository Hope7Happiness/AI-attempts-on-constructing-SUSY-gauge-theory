# The Wilson supercurrent generates the algebra with coefficient two in its ultraviolet limit

Li Botao (李博滔), operator. ChatGPT GPT-6 /root/wilson_algebra, internal AI author.
12 December 2026 UTC. Issues [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
and [#16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16).
Task `november-majorana-source-pressure-20261201`, Wilson–Majorana F06, F08 and F09.
Input main `96521ccab2fe4edeb7b144998da93f2a101f5bf7`.
The missing test is whether the actual Wilson transformation and stress contacts
give the same momentum as the Hilbert reconstruction, with the stipulated
coefficient. We show that they do on a positive **ultraviolet** singlet
space supplied by the new Wilson correlations. This leaves their
interacting fixed-distance counterparts open.

## 1. Input and reconstructed fields

Use the [Wilson limiting law](../wilson/README.md), [Ward calculation](../wilson/ward.md)
and [original action, current and variation (1)–(5), (13), (15)](../../../stage30_20261124/wilson/ward/current_and_ward.md).
The order of limits and permitted tests are exactly those of the Wilson
law. In particular the unfiltered fixed-box proof takes weak coupling
before removing the torus. This argument needs only the joint separated
kernels and their finite products at distinct points, including arbitrary
color contractions transported to common frames. It does not assume a
uniform interacting estimate at physical distances. All spin and color
components, the temporal seam and the gauge measure in the input remain.
Below $F$ is the limit of $F/g$ with curvature engineering power two,
$\lambda$ has power $3/2$ and $S_\mu$ is the resulting
$\sum_a:\gamma(F^a)\gamma_\mu\lambda^a:$ with power $7/2$.
Normal ordering is with respect to the limiting free vacuum.

In the [transfer basis (2)](../../../continuum_20261124/all_slab_majorana_transfer.md)
and [centered Wilson reflection, §2](../../wilson_1212/README.md), with
$\epsilon=i\sigma_2$,
\[
 \gamma_0=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 \gamma_j=\begin{pmatrix}0&i\sigma_j\\-i\sigma_j&0\end{pmatrix},\quad
 C=\begin{pmatrix}0&\epsilon\\\epsilon&0\end{pmatrix},\quad
 R=-C\gamma_0,\qquad \Theta\lambda=R\lambda
\]
at the reflected argument. Reflection is antilinear and reverses
order. $C^T=-C$, $C^2=-1$, $\gamma_\mu^T C=-C\gamma_\mu$,
$R^T=R$, $\bar R=R$ and $R^2=1$.
The sign in the weight is negative and the Wilson kinetic derivative
has coefficient one. Thus the limiting ordered spinor covariance per
color, using $G(x)=1/(4\pi^2|x|^2)$, is
\[
 \gamma\cdot\partial G\, C,\qquad
 \widehat{\langle\lambda(t)\lambda(0)^T\rangle}(p)=
 \tfrac12[-\operatorname{sgn}(t)\gamma_0+i\gamma(\widehat p)]C
       e^{-|p||t|},\qquad t\ne0 .                              \tag{1}
\]
Indeed the negative quadratic gives $(CD_W)^{-1}$ in an invertible
background, so $(-i\gamma\cdot k)C^{-1}/|k|^2=i\gamma\cdot k\, C/|k|^2$
in the massless scaling symbol. No division on singular backgrounds
is involved in the lattice input. Here $\widehat p=p/|p|$ for a
nonzero spatial momentum and $\gamma(\widehat p)=\sum_j\gamma_j\widehat p_j$.
The spatial Fourier inversion uses $e^{ip(x-y)}d^3p/(2\pi)^3$.
The temporal inverse of $1/(k_0^2+|p|^2)$ is
$e^{-|p||t|}/(2|p|)$, giving both derivatives in (1).

The reflected kernel at time gap $s>0$ is
\[
 \frac12 R(\gamma_0+i\gamma(\widehat p)) C e^{-|p|s}
  = C\frac{1+i\gamma_0\gamma(\widehat p)}2 C^\dagger e^{-|p|s}.
\]
The matrix before the exponential is a rank-two orthogonal projector.
The gauge kernel is the double curl of $\delta_{\mu\nu}G$.
The reflection sign on $F_{0i}$ is negative, and on spatial
components positive. Its physical one-particle space therefore uses
the transverse potential modes of weight $1/(2|p|)$ and projector
$P^\perp_{ij}=\delta_{ij}-p_ip_j/|p|^2$. Indeed
\[
 \frac{k_0^2\delta_{ij}+p_i p_j}{k_0^2+|p|^2}
   =\frac{k_0^2 P^\perp_{ij}}{k_0^2+|p|^2}+\frac{p_i p_j}{|p|^2}.
\]
The second term has support at equal time. Any magnetic curl kills
the longitudinal piece. Thus away from equal times $F_{0i}=\partial_0 A_i$
on transverse waves and $F_{ij}=\partial_i A_j-\partial_j A_i$.
This does not delete the equal-time distribution in the Euclidean Ward
identity.

In the November [GChess.lean, coreSchwarz lines 24–33](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33)
the sesquilinear kernel needs positivity on every vector before
Cauchy–Schwarz can be used. Here the reflected kernels above are positive.
In Wick words the cross contractions of curvature rows are symmetric
tensor products. Reversal on the left gives determinants of the spinor
kernels, hence exterior tensor products. Finite Gram matrices including
odd words are positive. Subtracting within-word contractions at distinct
times is triangular and invertible in the degree. Color-invariant
words can first be rooted separately in the two time halves, and then
transported into a common frame, since an entire singlet is unchanged by
this last rotation. The image is dense in the singlet part of the
colored Fock space: away from momentum zero the spatial curls span the
transverse modes, the spin rows span their projector range and each
fixed positive-time exponential is invertible on compact annuli.
Take distinct such times in the separate slots. Smooth spatial tests
are dense by Fourier approximation, and removing annular cutoffs and
averaging the tensors under the compact color group give the assertion.
In particular a single colored photon is a useful computational mode,
not a claimed physical singlet state. The energy $H$ and spatial
momenta $P_j$ on this space are sums of $|p|$ and $p_j$ with no
constant term because of those same translation kernels.
No inference about a nonzero interacting sector follows from this step.

## 2. The charge, signs and the physical action

Let $\xi,\eta$ be arbitrary commuting four-component polarizations.
Use the positive temporal integral
\[
 Q_{\xi,b}=\int d^3x\,dt\,\chi(x/b)\,h(t/T)T^{-1}\xi^T C S_0(t,x),
 \qquad Q_\xi=\lim_{b\to\infty} Q_{\xi,b}.                       \tag{2}
\]
Here $t$ is real time, $S_0(t)=e^{itH}S_0(0)e^{-itH}$. Take the
universal profiles of [the domain proof, §§1–3](domain.md), for
example $T=b$ with the entire time support inside the spatial plateau
in the rescaled variables. That proof gives strong limits including
both orders of products on $\mathcal D_\infty=\bigcap_{k\ge0}
\operatorname{Dom}(1+H)^k$, local Wick operation bounds and mutual
adjoints on their maximal conversion domains. It uses only §1 here
for the Wilson input. In particular this domain does not truncate
the number of arbitrarily soft particles.

The time-zero adjoint of the gluino is $R\lambda$ componentwise.
The identities $R\bar\gamma_\mu R=s_\mu\gamma_\mu$, with
$s_0=-1$, $s_j=1$, and $F_{\rho\sigma}^*=s_\rho s_\sigma F_{\rho\sigma}$
give $S_0^*=-R S_0$. Thus $RC=-CR$ gives
$Q_\xi^\dagger=Q_{R\bar\xi}$ on the indicated core and for the
closed operators. In the ordering of §1 earlier Euclidean times
stand to the left. A creator wave is $e^{-ipx}$ at the boundary
so $\partial_0=-[H,\cdot]$ and $\partial_j=-i[P_j,\cdot]$.
The jumps from negative to positive time, with the odd exchange
included, are
\[
 [F_{0i},A_j]=P^\perp_{ij},\qquad
 [A_i,A_j]=[F_{0i},F_{0j}]=0,\qquad
 \{\lambda,\lambda^T\}
 =\tfrac12(\gamma_0 C-(-\gamma_0 C))=\gamma_0 C=R.               \tag{3}
\]
The first equality uses $\partial_0 e^{-|p||t|}/(2|p|)$ on the two
sides, $1/2$ and $-1/2$. All three statements are spatial multipliers
with a color delta. They hold as operator identities because the
linear wave fields have scalar graded brackets.

The temporal charge in (2) is also the sharp spatial integral as a
form between smooth compact annular packets. Integrating in space
pairs opposite momenta for two creators or two annihilators. Their
coefficient vanishes by $1+\widehat p\cdot\widehat q=0$ in
[the pair calculation](domain.md), or by the adjoint. The remaining
equal-momentum conversion is precisely the universal limit in (2).
This justification concerns integrated forms. A sharp-time localized
quadratic expression need not give a normalizable vector.
Using (3) between such packets, the electric part
$\sum_i\gamma_0\gamma_i\gamma_0 F_{0i}=-\sum_i\gamma_i F_{0i}$
and the fermion jump give
\[
 \begin{aligned}
 [Q_\xi,A_i]&=-P^\perp_{ij}\xi^T C\gamma_j\lambda,\\
 \{Q_\xi,\lambda\}^T&=\xi^T C\gamma(F)\gamma_0 R
 =\xi^T C\gamma(F) C,\\
 \{Q_\xi,\lambda\}&= C\gamma(F)^T C\,\xi=\gamma(F)\xi .
 \end{aligned}                                                   \tag{4}
\]
The color of each field is understood. Put $L_\nu=\xi^TC\gamma_\nu\lambda$.
The spatial curl removes the projector gradient. For the electric part,
$\partial_j L_j=-\partial_0 L_0$ by the Dirac equation and
$\partial_0^2 L_0=-\Delta_{\rm space} L_0$, so
$\partial_j\partial_0 L_j=\Delta_{\rm space} L_0$. This proves
$(P^\perp\partial_0 L)_i=\partial_0 L_i-\partial_i L_0$ and
\[
 [Q_\xi,F_{\rho\sigma}]
 =-\xi^TC(\gamma_\sigma\partial_\rho-\gamma_\rho\partial_\sigma)\lambda .
                                                                    \tag{5}
\]
The signs in (4) and (5) give minus the Ward derivation (15) at
linear order. A divergence test shrinking around the field takes
the **later** flux minus the **earlier** flux, which with the
earlier insertion on the left is the negative graded commutator.
This fixes the orientation and leaves the original coefficient one
in the gluino shift. An equivalent Ward-oriented charge has the same
square. No change of the field, current or spinor normalization is made.

For general smeared fields take packet cutoffs first. The estimates
in [domain.md §3](domain.md) allow passage in every energy graph norm.
The limiting conversion preserves the vacuum and maps creator
commutators to creators and annihilator commutators to annihilators.
Consequently it differentiates a Wick product by the graded product
rule with sign $(-1)^{\text{number of preceding odd factors}}$,
including smeared coincident Wick products. One can see this by first
using the rule on finite tensors of modes and then the energy-interval
bounds there for the local products. An extra differentiated field
raises the polynomial degree in the energy cutoff by at most one,
so the argument still applies. The wave equations here are on-shell
operator identities. Their time-ordered contacts are retained in
[the separate Ward argument](../wilson/ward.md).

## 3. Stress contact and algebra

Set $v_\nu=\xi^T C\gamma_\nu\eta$, $\gamma(v)=\sum_\nu v_\nu\gamma_\nu$.
The following symmetric local contact is an operator-valued distribution
on the same core:
\[
 \begin{aligned}
 &\tfrac12(\{Q_\xi,\eta^TC S_\mu\}+\{Q_\eta,\xi^TC S_\mu\})\\
 &=2\sum_{\nu,a}v_\nu:
   \left(\sum_\rho F^a_{\mu\rho}F^a_{\nu\rho}
       -\frac{\delta_{\mu\nu}}4\sum_{\alpha,\beta}F^a_{\alpha\beta}F^a_{\alpha\beta}
   \right):
   +\sum_{\nu,a}v_\nu:\lambda^{aT}C\gamma_\mu\partial_\nu\lambda^a: .
 \end{aligned}                                                   \tag{6}
\]
For the first term insert (4) into the current. To check
$\gamma(F)\gamma_\mu\gamma(F)$, rotate a real two-form into
$F_{01}=f$, $F_{23}=h$. The blades commute with each other,
square to $-1$, and for each $\mu$ exactly one anticommutes with
$\gamma_\mu$. Thus cross terms cancel. The answer is
$(f^2-h^2)\gamma_\mu$ on axes $0,1$ and
$(h^2-f^2)\gamma_\mu$ on axes $2,3$, giving the first term in
(6) by covariance and polarization. For the second term put
$X=(\xi\eta^T+\eta\xi^T)C$. The matrices with $X^T C=-CX$ have
dimension ten with basis the four vectors and six blades.
The vector projection of $X$ is $\gamma(v)/2$ by
$\operatorname{Tr}(\gamma_\rho X)=2v_\rho$.
Summing conjugation by the four gamma matrices multiplies each
vector by $-2$ and each blade by zero. Thus
$\sum_\sigma\gamma_\sigma X\gamma_\sigma=-\gamma(v)$.
Using (5) and $\gamma^{\rho\sigma}=\delta_{\rho\sigma}-\gamma_\sigma\gamma_\rho$
in a single color gives
\[
 \begin{aligned}
 &-\tfrac12\sum_{\rho,\sigma}
   :(\partial_\rho\lambda)^T C\gamma_\sigma X\gamma^{\rho\sigma}\gamma_\mu\lambda:\\
 &=-\tfrac12\sum_\rho
   :(\partial_\rho\lambda)^T C
   [\gamma_\rho X+\gamma(v)\gamma_\rho]\gamma_\mu\lambda:\\
 &=-\sum_\rho v_\rho:(\partial_\rho\lambda)^T C\gamma_\mu\lambda:
  =\sum_\rho v_\rho:\lambda^T C\gamma_\mu\partial_\rho\lambda: .
 \end{aligned}
\]
The penultimate step uses $\gamma(v)\gamma_\rho=2v_\rho-\gamma_\rho\gamma(v)$
and the transposed Dirac equation. The last uses odd exchange.

To identify the integral with physical momentum, the graded Jacobi
identity and (4) give the transverse projection of
\[
 -(\gamma(F)\xi)^T C\gamma_i\eta
 -(\gamma(F)\eta)^T C\gamma_i\xi
 =\xi^T C[\gamma(F),\gamma_i]\eta
 =2\sum_\rho v_\rho F_{\rho i}.
\]
This is $2v_\rho\partial_\rho A_i$ after projection. For curvature
the derivative of this expression is $2v_\rho\partial_\rho F$ by
the Bianchi identity. The gluino calculation is
\[
 \begin{aligned}
 -\sum_{\rho,\sigma}\gamma^{\rho\sigma}X\gamma_\sigma\partial_\rho\lambda
 &=\sum_\rho(\gamma_\rho\gamma(v)+X\gamma_\rho)\partial_\rho\lambda\\
 &=2\sum_\rho v_\rho\partial_\rho\lambda
     +(X-\gamma(v))\sum_\rho\gamma_\rho\partial_\rho\lambda .
 \end{aligned}
\]
Only the last summand vanishes on the free waves. Consequently
$\{Q_\xi,Q_\eta\}+2(v_0H+i\sum_jv_jP_j)$ commutes with all the
colored fields. It annihilates the vacuum because conversions and
the reconstructed translations both do. Field words on the vacuum
are graph dense: first cut off number and energy, then approximate
in each finite sector by annular smooth tensors and Wick subtract
the lower words. The elementary spans were checked in §1. Number
and energy cutoffs are removed by dominated convergence in every
fixed energy norm. Product continuity from (6) of the domain proof
therefore yields
\[
 \boxed{\{Q_\xi,Q_\eta\}=-2\left(v_0 H+i\sum_{j=1}^3v_jP_j\right)} .
                                                                    \tag{7}
\]
Equivalently the left side is the integral of (6) for $\mu=0$
under the universal smearing limit. This follows by exchanging the
two orders of the localized products using the same graph bounds,
not by equating stress densities up to a postulated constant.

The physical sign can be read without Euclidean index conventions.
In this basis $\gamma_5=\gamma_0\gamma_1\gamma_2\gamma_3$ has off-diagonal
blocks $-1$. An orthonormal chiral coordinate inclusion of sign $s=\pm1$
is $u\mapsto (u,-s u)^T/\sqrt2$, written $E_s u$. The adjoint parameter
$R\overline{E_s u}$ has opposite chirality. Matrix multiplication gives
\[
 E_s^TC\gamma_0 R E_s=-1,\qquad
 -iE_s^TC\gamma_j R E_s=s\sigma_j^T,\qquad
 \{Q_{E_su},Q_{E_sw}^\dagger\}
 =2u^T\left(H\,1+s\sum_j\sigma_j^T P_j\right)\bar w .             \tag{8}
\]
This is the coefficient **two** for the original unit components.
For two unreflected parameters of the same chirality $v=0$,
since $C$ preserves chirality and $\gamma_\nu$ exchanges it.
Thus the symmetric local contact and the same-chirality bracket
vanish. The original [overlap result](../../graded_1212/algebra/README.md)
instead has coefficient four by its different kinetic residue and
reflection. Neither one is imported into the other.

Color averaging commutes with the calculations, and the pure
gradient has been killed by the transverse projection or curl.
The vacuum sector consists of normalizable massless wave packets
without external interface or flux data on spatial $\mathbb R^3$.
The adjoint energy bounds and the vacuum argument rule out any
additional scalar or field-commuting surface term here. At the
critical time width the pair norm
produces [an explicit scalar](domain.md) even on this sector.
That profile does not give a strongly converging charge. No claim
is made for a domain wall or a different sector. All graded Jacobi
identities hold on the invariant domain by ordinary associativity.

## 4. What remains

The original signed tuning, removal of symmetry-breaking terms in
the interacting limit, full renormalized stress contact and positive
interacting charge domains are unresolved. This supplies the operator
and normalization tests in a specified short-distance limit only.
From this directory use `python3 -I -B check_wilson_action.py`
and `python3 -I -B check_charge_domain.py` for the independent finite
identities. The analytic domain assertions require the estimates above.

