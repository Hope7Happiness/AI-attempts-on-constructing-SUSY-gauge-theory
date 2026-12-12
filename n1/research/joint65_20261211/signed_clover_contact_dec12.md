# The signed temporal clover, its Dirac contact and saturated overlap insertions

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14, E10, E12 and E13. Input main **04c6c744a6e8bbbf2a6531316e6fea11ecee35e2**,
[electric input](electric_thermal_law_dec12.md) **fb10ac2bd657d0e0352e556a258618d23626cc60**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.

## 1. The six-plane coefficient

Use the [two thermal measures and scales](electric_thermal_law_dec12.md)
with $N=32\cdot3^j$, $V=N^4$, $\beta=4/g^2$, $\beta/\log N$ in
a compact positive interval, $\ell=\lfloor\beta^{1/12}\rfloor$ and
$\eta=(1+\log\beta)/\ell$. Space is periodic and spin antiperiodic
in time. Wilson here has **any** $|m|\le1/2592$ and no collar.
Overlap has its original collar and $0\le m\le1$, with the top
insertions below at zero mass. We keep the two fermionic exponents
and charge forms separate.

For planes $p,q$ write $F_p$ for the four-leaf based clover
[with factor $1/8$](../stage30_20261124/wilson/ward/current_and_ward.md)
and $F_p^r$ for its components in $T_r=-i\sigma_r/2$, with $\sigma_r$
the Pauli matrices. Use the [overlap contact notation (1)](graded_1212/ward/README.md)
for the scalar gauge observable and its coefficient. For $p=(i,j)$,

$$
 G_{pq}(x)=\sum_{r\ \mathrm{colors}}F_p^r(x)F_q^r(x)/g^2,\qquad
 \kappa=3\int_{[-\pi,\pi]^4}
 \cos^2(k_i/2)\cos^2(k_j/2)
 \frac{\sin^2(k_i/2)+\sin^2(k_j/2)}
      {\sum_{\mu\ \mathrm{axes}}\sin^2(k_\mu/2)}
 \frac{d^4k}{(2\pi)^4}.
$$

In each **original vacuum** we obtain, uniformly in the stated masses,

$$
 \boxed{\langle G_{pq}(x)\rangle_m
       =\kappa\delta_{pq}+
 \begin{cases}
 O(\eta^{1/4}) &\text{Wilson},\\
 O(\sqrt\eta) &\text{overlap}.
 \end{cases}}                                                        \tag{1}
$$

The Kronecker delta tests equality of plane labels. In particular
the signed temporal square is strictly positive for sufficiently
large $N$, since $3/14\le\kappa\le3/4$ by the [integral bounds
on $I=\kappa/3$](../overlap_adjoint_20261205/chiral_supercurrent_contact.md).
The [small negative Wilson band](seventy_1212/wilson/README.md)
previously allowed local free comparison for $m\to0$ and
$m\ge-c/\beta$. We do not assume a positive full-history law
elsewhere in the signed interval. The [previous electric bound
(28)](../wilson_physical_flux_current/screening.md) alone left
the sign of this coefficient undetermined.

## 2. Quadratic tests of spatial and spacetime faces

Let $P$ be the one-color periodic orthogonal curl projection in
the electric input. Choose a fixed finite patch of faces with
fixed paths to a common site. For each such face, use the
positively oriented holonomy based by these paths,
$U_f=q_{0,f}1-i\boldsymbol q_f\cdot\boldsymbol\sigma$.
For fixed real face coefficients $w$ put
$H_x=\beta|\sum_{f\ \mathrm{patch}}w_f\boldsymbol q_{x+f}|^2$,
using translates of the paths. For any real deterministic weights
$|a_x|\le1$, set

$$
 S=\sum_{x\ \mathrm{sites}}a_x(H_x-3w^TPw).
$$

For either route and for any such spacetime patch there is a
constant $c>0$ such that for real $|z|\le c$ and the [all-degree
clipped product](thermal_mass_response_dec12.md) at
$0<u'\le\eta^{1/4}$,

$$
 \frac1{Z_m}\int C(u') e^{z S}\,d\mu_\beta
       \le\exp[C V(\eta+z^2)] .                                      \tag{2}
$$

Here $d\mu_\beta$ is the original gauge weight with Haar measure,
$Z_m$ the original oriented partition, and constants may depend
on the patch and coefficients. We detail the quadratic extension
of the [electric input §2](electric_thermal_law_dec12.md).
Since $|\boldsymbol q_f|^2\le 2E_f$, for the half-trace deficit
$E_f=1-q_{0,f}$, the absolute uncentered sum is bounded by
$C\beta\sum_{f\ \mathrm{faces}}E_f$. The large-energy complement
costs at most $e^{-V}$ by shrinking $c$ and enlarging the shell.
On the shell remove the clipped product in pure partition units
at log cost $CV\eta$ by [the same-mass estimates (1), (5)](thermal_mass_response_dec12.md).

Translate the product partition of sides in $[\ell,2\ell]$. Retain
each patch only when wholly inside one box including its paths.
The common retained fraction $\rho\ge1-C/\ell$ allows Jensen for
the exponential after dividing retained terms by $\rho$. In each
bad box the tilt uses at most a quarter of its gauge action in
addition to a constant per site. In a good box the based path
and its inverse cancel at first order. With $B$ the linear curl
and $X$ the tree-frame link logarithms,
$\sqrt\beta\,|\boldsymbol q_f-(BX)_f|\le C/\ell$
in the common frame by the bounded word length and
$\sqrt\beta\max_e |X_e|^2\le C/\ell$. Consequently the total
error when replacing $H_x$ by the square of the same combination
of $\sqrt\beta BX$ is bounded by
$C(v+\beta\|BX\|^2)/\ell$ on a box of $v$ sites by bounded overlap.
Absorb this in the Gaussian precision and mass comparison.

For the retained translates $w_x$ in the partition, the signed
matrix $\sum_{x\ \mathrm{retained}}a_x w_x w_x^T/\rho$ has
bounded operator norm by bounded overlap. In the enlarged
Gaussian integral the one-color quadratic matrix is its compression
to the open curl range times $1+O(1/\ell)$. Its log exponential
moment is $z$ times its trace plus $O(Vz^2)$, since each eigenvalue
$\lambda$ gives $-\log(1-2z\lambda)/2$. The trace in three colors
differs from the retained centering divided by $\rho$ by at most
$CV/\ell$, using the trace norm bound
$\|P_{\rm box}-P\|_1\le CV/\ell$ of the electric input §4.
Here $P_{\rm box}$ is the direct sum of all open projections
extended by zero. The tilted Gaussian integral in each box
with its own centering is at least its reference mass times
$e^{-C v}$ by Jensen, with $C$ bounded independently of the
fixed good-box threshold for sufficiently large $\beta$.
Thus the arbitrarily strong bad-box suppression in [the open
chart estimate (2)](creutz_response_dec12.md) absorbs the bad
alternatives box by box. This proves (2), also for any fixed
real linear combination of these centered sums by the same
matrix argument.

For Wilson when the patch and paths are spatial in a single slice,
take $a_x=1$. Log convexity for spatial multiplication repeated
at every time and the two secants at $z=\pm\sqrt\eta$ give

$$
 \langle H_0\rangle_m=3 w^T P w+O(\sqrt\eta).                         \tag{3}
$$

For overlap, positivity gives (3) for every spacetime patch.
More generally the normalized expectation of $|S|/V$ is
$O(\sqrt\eta)$ by $e^{z|S|}\le e^{z S}+e^{-z S}$ and Jensen.
Polarization covers all real bilinear products from two patches
based in one frame. None of these steps takes an absolute
expectation against the signed Wilson history.

## 3. Two bonds coupled at the clover site

We now work only in the Wilson theory. Use the [physical
coupled measurement](../wilson_physical_flux_current/coupled_review.md)
on the outgoing bond $e=(x,i)$ and incoming bond $b=(x-\hat i,i)$.
Use the same labels for the two positive temporal faces above
these bonds and their respective unit face vectors. Write
$h=e+b$ and let $h_-$ be its backward time translate. Let
$j,k$ be the two bond spins and $s$ the spin of their simultaneous
gauge action at $x$. These three measurements commute with the
kinetic operator and the Gauss projection. The distribution in
the kinetic-centered physical trace is denoted by $Q$. For real
$|t|\le T_0$,

$$
 \mathbb E_Q\operatorname{sinc}\left(t(2s+1)/\sqrt\beta\right)
 = \exp\left[-\tfrac12 t^2(e-b)^T(1-P)(e-b)\right]
      +O_{T_0}(\sqrt\eta).                                           \tag{4}
$$

To prove this replace the two independent rotations in
[the electric input (7)–(10)](electric_thermal_law_dec12.md)
by **one** class rotation $A$ of angle $\theta=t/\sqrt\beta$
at the common endpoint. It acts on the initial links by
$U_e\mapsto A U_e$ and $U_b\mapsto U_b A^{-1}$.
Averaging its axis multiplies the coupled projection by
$\operatorname{sinc}((2s+1)\theta)/\operatorname{sinc}\theta$
by Schur's lemma. This is real and of modulus at most one.
For final links $V'_e,V'_b$ the two temporal leaves transform as

$$
 V'_e U_e^{-1}\mapsto V'_e U_e^{-1} A^{-1},\qquad
 U_b^{-1}V'_b\mapsto A U_b^{-1} V'_b .
$$

Thus the kernel ratio is the spherical average of
$\exp[\beta(\cos\theta-1)(q_{0,e}+q_{0,b})+
\beta\sin\theta\,n\cdot(\boldsymbol q_e-\boldsymbol q_b)]$
for a unit color direction $n$. Restoring temporal links
transports both leaves in the same site frame. Disjoint pairs
have the same positive-density packing and the real majorant
and bad-box estimates of the electric input. Require both
leaves inside **one** box, still with $\rho\ge1-C/\ell$. This
allows the common axis in the tree frame. The unwhitened
two-face covariance still has lower bound $1/12$ by the four
distinct horizontal edges. The same Gaussian product bound
applies to the paired test, whose moments of every fixed order
are bounded by the covariance norm. Its linear tilt coefficient
after the periodic replacement is

$$
 e^{-t^2}\,\mathbb E
       e^{t n\cdot(Y_e-Y_b)}
 =e^{-t^2+t^2(e-b)^TP(e-b)/2}
$$

for the Gaussian face field $Y$ with covariance $P$ per color,
independent of the axis. The two secants and
$\operatorname{sinc}\theta=1+O_{T_0}(\beta^{-1})$ prove (4).

**Second moments with the same bounded test.** For $t=\eta^{1/8}$
use $A_t$ of the electric input (14). For all $u\ge0$ and $t>0$,

$$
 c_1 u^2\min(1,t^2u^2)\le u^2-A_t(u)
                 \le C_1 u^2\min(1,t^2u^2).                          \tag{5}
$$

Divide by $u^2$ for $u>0$. The resulting function of $tu$ is
strictly positive by $1-\cos v<v^2/2$ for $v\ne0$ and integration
over the direction. It is $(tu)^2/20+O((tu)^4)$ at zero and
tends to one at infinity. Compactness gives (5). Since
$2s+1\le(2j+1)+(2k+1)$, the deficit on the resultant radius
is bounded by a constant times the sum of the two individual
deficits. Indeed the function $u^2\min(1,t^2u^2)$ is increasing
and at most sixteen times larger on doubling. By (15) of the
electric input its mean is $O(\eta^{1/4})$. Expanding only the
Gaussian side of (4) with $\sqrt\eta/t^2=t^2=\eta^{1/4}$ gives

$$
 \mathbb E_Q (2s+1)^2/\beta
 =3(e-b)^T(1-P)(e-b)+O(\eta^{1/4}).                                  \tag{6}
$$

For the clover use $D_i^r=L_e^r+R_b^r$, the sum of the skew left
and right derivatives with generators $T_r$. The simultaneous
gauge generator above was $L_e^r-R_b^r$. Let
$T=K^{1/2}vF_{\rm can}K^{1/2}$ be the kinetic-centered transfer
with convolution $K$, spatial gauge weight $v$ and canonical
Fock density $F_{\rm can}$. Write $P_{\rm G}$ for the Gauss
projector. Define the two color-summed traces of the [exact
clover insertion (2)](../wilson_temporal_clover_sources/README.md),

$$
 \begin{aligned}
 d &= Z_m^{-1}\sum_{r\ \mathrm{colors}}\operatorname{Tr}
      [P_{\rm G} T^N (D_i^r)^\dagger D_i^r],\\
 a &= Z_m^{-1}\sum_{r\ \mathrm{colors}}\operatorname{Tr}
      [P_{\rm G} T^{N-1}(D_i^r)^\dagger T D_i^r].
 \end{aligned}
$$

The intermediate transfer in $a$ acts on the kinematic space.
The coupled Casimir, (6) and the two single-bond moments give

$$
 \begin{aligned}
 d/\beta
 &=\beta^{-1}\mathbb E_Q[2j(j+1)+2k(k+1)-s(s+1)]\\
 &=\tfrac34\left(2 e^T(1-P)e+2 b^T(1-P)b
                   -(e-b)^T(1-P)(e-b)\right)+O(\eta^{1/4})\\
 &=\tfrac34 h^T(1-P)h+O(\eta^{1/4}).                                   \tag{7}
 \end{aligned}
$$

In the second line the individual moments use
$e^T(1-P)e=b^T(1-P)b=(V+1)/(2V)$ and $1/V\le C\eta^{1/4}$.

## 4. The colored intermediate

Use the edge vector $u$ with coefficient one on each of the
two spatial bonds and zero elsewhere. With the positive face
orientation $+\mu,+\nu,-\mu,-\nu$ for $\mu<\nu$, the periodic
linear curl is

$$
 Bu=w-h+h_-,\qquad \|w\|^2=8 .                                       \tag{8}
$$

Here $w$ is its spatial part. Each bond occurs on four spatial
faces, no spatial face uses both bonds, and the initial spatial
bond in a positive $0i$ face has negative sign. Thus the eight
nonzero entries of $w$ are the incidence signs. Base each such
positive plaquette at $x$, cyclically moving the differentiated
edge to the appropriate endpoint of its word. In the color basis
of §1,

$$
 D_i^r\log v=-\frac\beta2\sum_{f\ \mathrm{incident}} w_f q_f^r,
 \qquad
 (D_i^r)^2\log v=-\frac\beta4\sum_{f\ \mathrm{incident}}q_{0,f}.
                                                                         \tag{9}
$$

Indeed an insertion at either end gives
$\operatorname{tr}_{\mathbf2}(T_r U_f)/2=-q_f^r/2$, with the
opposite sign for an inverse edge. A repeated insertion gives
$T_r^2=-1/4$ times the identity. These formulas use the real
color components in the based frame.

The [double commutator identity](../wilson_physical_flux_current/tube_review.md)
gives $2(a-d)$ as the color sum of the normalized traces of
$P_{\rm G}T^{N-1}[D_i^r,[D_i^r,T]]$. In fact the first and
last terms of the expansion each give $-d$ upon summing and
cycling, since $[P_{\rm G},T]=0$, and the middle term gives
$2a$. Smooth kinetic kernels permit the finite representation
cutoff followed by the trace limit at fixed $N$. No individual
color generator is commuted through $P_{\rm G}$.

Writing $D=D_i^r$ inside the following calculation, the
commutator differentiates only $vF_{\rm can}$. In the
spatial-centered trace its relative insertion is

$$
 (D\log v)^2+D^2\log v+
 2(D\log v)F_{\rm can}^{-1/2}(DF_{\rm can})F_{\rm can}^{-1/2}
 +F_{\rm can}^{-1/2}(D^2 F_{\rm can})F_{\rm can}^{-1/2}.
$$

The relative first and second Fock derivatives have uniformly
bounded norm by the [joint two- and four-row bounds](../wilson_physical_flux_current/tube_review.md).
By (3), (9) and spatial Cauchy–Schwarz the last two terms
cost $O(\sqrt\beta+1)$ in expectation. The first two terms give,
by (3) and the single-face mean of the electric input,

$$
 \frac{2(a-d)}{\beta}
 =\tfrac34 w^TPw-\tfrac34\|w\|^2+O(\sqrt\eta)
 =-\tfrac34 (h-h_-)^T(1-P)(h-h_-)+O(\sqrt\eta).                       \tag{10}
$$

The last step uses $(1-P)Bu=0$ in (8).

## 5. Restoring all four leaves

The original same-gap central derivative and both opposite-gap
terms in [the exact transfer expression (2)](../wilson_temporal_clover_sources/README.md)
now give

$$
 \begin{aligned}
 \beta\langle |F_{0i}|^2\rangle_m
 &=3\langle q_0\rangle_m-2(a+d)/\beta\\
 &=3-3h^T(1-P)h+\tfrac34(h-h_-)^T(1-P)(h-h_-)
                                           +O(\eta^{1/4})\\
 &=\tfrac34(h+h_-)^TP(h+h_-)+O(\eta^{1/4}).                            \tag{11}
 \end{aligned}
$$

Here $q_0$ denotes the elementary temporal half trace. For the
last line use the parallelogram identity, translation invariance
and $\|h+h_-\|^2=4$. The two temporal shifts in the same-gap
rotation in (4) have opposite signs, whereas all four final
clover leaves in (11) have the same orientation.

For a spatial Wilson clover, or any overlap clover, let $w_p$
be the sum of the four positive face vectors based around $x$
in plane $p$. Since $F_p^r=\frac12\sum_{f\ \mathrm{leaves}}q_f^r$,
(3) gives $\beta\langle|F_p|^2\rangle_m=\frac34 w_p^T P w_p+
O(\sqrt\eta)$. In (11) exactly $w_{0i}=h+h_-$. Dividing all
these formulas by four gives the respective $G_{pp}$ readings.
The planes are mutually orthogonal in expectation by spatial
axis reflections. For two different planes at least one spatial
axis occurs in exactly one of them. Its reflection preserves
the measure, the temporal spin seam and the site after a
translation. It negates just one clover. Use the [Wilson lift
in (10)–(11)](../stage35_20261124/currents/positive_mass_contact.md)
and the [overlap lifts](../overlap_adjoint_20261205/e01_symmetry_audit.md)
separately. A real scalar mass preserves the same covariance.

At nonzero periodic gauge momentum $k$ the diagonal of $P$ in
plane $(i,j)$ is the sine quotient in §1, by the curl symbol.
The four offsets contribute
$|(1+e^{ik_i})(1+e^{ik_j})|^2=16\cos^2(k_i/2)\cos^2(k_j/2)$.
The zero mode of $P$ is zero. Thus $3w_p^TPw_p/16$ is the
periodic Riemann sum for $\kappa$ with zero mode omitted.
The error is $O(N^{-1})$ by the integrable gradient bound
$C/|k|$ away from zero and the bounded integrand on the few
cells touching zero. This proves (1).

## 6. The two fermion signs and the kinetic current

Use $\gamma^p=\gamma_\rho\gamma_\sigma$ for $p=(\rho,\sigma)$,
$\rho<\sigma$, with Euclidean Clifford matrices in the respective
source bases, and
$\gamma(F^r)=\sum_{p\ \mathrm{planes}}\gamma^p F_p^r$.
Write $\bar\lambda=\lambda^TC$ with the route's charge matrix.
For the ordered product with the equation row first, the
[Wilson equation (8)](../stage35_20261124/currents/positive_mass_contact.md)
has positive contraction, and the [overlap equation (7)](../overlap_adjoint_20261205/ward20_current_and_defect.md)
has negative contraction. In the ordinary vacuum these give

$$
 \begin{aligned}
 &\left\langle
 \left[\sum_{r\ \mathrm{colors}}\gamma(F^r(x))(D_m\lambda)^r(x)/g\right]
 \left[\sum_{t\ \mathrm{colors}}\bar\lambda^t(y)\gamma(F^t(y))/g\right]
 \right\rangle_m\\
 &\qquad=\delta_{xy}
 \begin{cases}
 -6\kappa\,1_4+O(\eta^{1/4}) & (D_m=D_W(m)),\\
 +6\kappa\,1_4+O(\sqrt\eta) & (D_m=m+(1-m)D\text{ on overlap}).
 \end{cases}                                                         \tag{12}
 \end{aligned}
$$

The delta uses representatives in a fundamental cell with spin
continuation across the seam. Indeed the undivided equation inserts
the vacuum Pfaffian times the site, spin and color identities with
the respective sign. Contract with the two clovers, apply (1) and
use $(\gamma^p)^2=-1_4$. No inverse at a Pfaffian zero is required.
For a general one-gluino row with matrix coefficients $M_{\mu p}$
in the [physical contact test (3)](graded_1212/ward/README.md),
the test matrix on planes is $\langle G_{pq}\rangle_m$.
Equation (1) thus bounds its inverse norm by $2/\kappa$ for all
sufficiently large cutoffs, including on Wilson throughout the
signed interval. These are bare local equation contacts. The
Wilson mass and Wilson-term variations have not been subtracted.

A distinct Wilson observable is the [kinetic part of the temporal
current, §5](../wilson_physical_flux_current/README.md). Put
$E_i^r=\mathrm iD_i^r$ with $\mathrm i^2=-1$, and let $c_\nu^r$
be the canonical color annihilator in the lower coherent spinor.
Use the inherited components
$J_\alpha=\sum_{i\ \mathrm{spatial\ axes}}\sum_{r\ \mathrm{colors}}
(\sigma_i)_\alpha{}^\nu c_\nu^r E_i^r$. Up to the original common
phase the canonically scaled kinetic row is $J_\alpha/\sqrt\beta$.
Writing $h_i$ for the face sum $h$ of §3 in direction $i$,

$$
 \frac1\beta\sum_{\alpha\ \mathrm{spin\ components}}
 \langle\{J_\alpha,J_\alpha^\dagger\}\rangle_{\rm phys}
 =\frac32\sum_{i\ \mathrm{spatial\ axes}} h_i^T(1-P)h_i
     +O(\eta^{1/4}).                                                  \tag{13}
$$

Moving the annihilator through the creator gives the leading
$2\sum_{i\ \mathrm{spatial\ axes}}d_i$ before division by $\beta$
from $\operatorname{tr}(\sigma_i\sigma_j)=2\delta_{ij}$. The
remaining commutators vanish for distinct axes. On the same
axis they are linear combinations of single-bond generators
times bounded fermion bilinears. Their expected absolute matrix
elements are bounded by $C\sqrt\beta$ by Cauchy–Schwarz and
the individual Casimirs in the electric input (4). Thus (7)
proves (13) with **no** projection on low labels. At each cutoff
the kinetic smoothing justifies reordering by first restricting
all incident labels and then removing the restrictions.
The right side has strictly positive limit. The symbol of
$1-P$ on the diagonal $0i$ is the sum of the two transverse
sine squares divided by the sum of all four off zero, and
$|\widehat h_i|^2=4\cos^2(k_i/2)$. Their product is positive
on an open set. The full supercharge anticommutator would
also require the other current terms and their contacts.

## 7. Overlap top words at every sufficiently late stop

Work at $m=0$ on overlap. For any ternary width
$\eta^{-1/4}\le b\le N/32$, take all $r=12V/b^4$ coordinates
at that stop. Let $I_J$ be the undivided coefficient for the
ordered subset $J$, $T_b$ the positive full top-word density
and $Z_T=\int T_b\,d\mu_\beta$. These are the [actual terminal
coefficients](../overlap_adjoint_20261205/terminal_normalization_equivalence.md)
applied to the sequence stopped at $b$. For any deterministic
real $|a_x|\le1$, put

$$
 L_{pq}=\frac1V\sum_{x\ \mathrm{sites}}a_x
             (G_{pq}(x)-\kappa\delta_{pq}).
$$

Uniformly in the stop, weights and plane labels,

$$
 \boxed{
 \frac1{Z_T}\int |L_{pq}|
 \max_{J\ \mathrm{subsets}}\!
   \left(\frac{1+b^{-1}}2\right)^{(r-|J|)/2}
    |I_J|\,d\mu_\beta \le C\sqrt\eta .}                               \tag{14}
$$

For the [Schur operator $D_b$](../overlap_adjoint_20261205/terminal_spectral_probability.md)
at $T_b>0$, completing the square gives $I_J$ equal up to the
ordered sign to $T_b$ times the complementary principal
Pfaffian of $CD_b$. The operator norm is at most $2/(1+b^{-1})$
and the charge form is unitary. An odd complement has zero
coefficient. Taking the square root of the determinant bound
gives the asserted maximum at most $T_b$, with equality on the
full word. Where $T_b=0$ all coefficients vanish. This pointwise
argument includes $T_b>0$ with zero vacuum density.

Now $T_b\le 2^r C(1/b)$ by the contact expansion and
$Z_T\ge 2^{-r/2}Z_0$ by the same Schur identity. Both logarithmic
costs are at most $C V\eta$ since $r\le12V\eta$. Apply (2) with
$u'=1/b$ to the polarized clover combination using (3) and the
periodic Gaussian value of §5. The Gaussian cross-plane
covariance is zero by reflections. Replacing the diagonal
Riemann sum by $\kappa$ in the weighted average costs $O(1/N)$.
The two exponential signs and Jensen in the normalized top law
prove (14).

At fixed resolution $N/b=32$ this controls **every** coefficient
with a fixed constant in top units, even after multiplying by
a common gauge spectator of modulus at most one. For a growing
terminal lattice the stated complementary factor is retained.
The observable in (14) multiplies a source coefficient as a gauge
function. Additional gluinos inside the equation in (12) would
also require the derivatives of those source rows.

There is a separate estimate in **vacuum units**. For each fixed
$q_0\ge0$ and $A>0$ choose $K$ sufficiently large. The event
$|L_{pq}|>K\sqrt\eta$ satisfies the entire [mixed-stop estimate
(1)](mixed_stop_exclusion_dec12.md) with weight $N^{q_0|F|}$.
Here $F$ indexes at most $\lfloor V\eta/\log N\rfloor$ earlier
coordinates, and all later coordinates at all widths at least
$\eta^{-1/4}$ may be retained together with their cross contacts.
Indeed (2) at $z=\pm\sqrt\eta$ bounds the exceptional clipped
integral at the reciprocal of the first such width by
$Z_0 e^{-B V\eta}$ for any fixed $B$ on increasing $K$. Apply
the word expansion and counting argument (2)–(3) of that proof,
choosing $B$ greater than $A$ plus its log cost per $V\eta$.
This last exceptional-integral assertion holds on **both**
routes for their full stated mass intervals by the same argument
in (2), with their own $Z_m$. It requires no positivity of the
Wilson history.

The ratio $Z_T/Z_0$ on the typical region and the renormalized
contact hierarchy remain unresolved. The [finite checks](check_signed_clover_contact_dec12.py)
test the signs, constants and discrete identities used above.
They do not establish any continuum limit.
