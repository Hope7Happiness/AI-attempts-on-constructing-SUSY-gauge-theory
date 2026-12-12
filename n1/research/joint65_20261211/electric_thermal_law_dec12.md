# Thermal electric representations and temporal plaquettes on a logarithmic family

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Input main **04c6c744a6e8bbbf2a6531316e6fea11ecee35e2**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.

## 1. Two distinct measurements

Keep the original [Wilson and overlap integrals](thermal_mass_response_dec12.md)
on the common torus $N=32\cdot3^j$, $V=N^4$ with periodic space,
antiperiodic spin in time and $\beta/\log N$ in a fixed compact
positive interval. Wilson uses $\beta=4/g^2$, the full negative
Majorana exponent divided in the measure by $\operatorname{Pf}(C)$,
and any fixed compact mass interval $J\subset(-1,\infty)$. Overlap
uses $0\le m\le1$, $D_m=m+(1-m)D$ with the [November half
overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64),
its positive exponent and its own plaquette collar. The mass
may vary with $N$. Use
$\ell=\lfloor\beta^{1/12}\rfloor$ and $\eta=(1+\log\beta)/\ell$.

For one real color let $P$ be the orthogonal projection onto
periodic linear curls in the space of positively oriented faces,
as in the [rectangle calculation (5)](creutz_response_dec12.md).
For an ordered list of $k$ distinct faces let $P_k$ denote its
principal submatrix. The positive integer $k$ is fixed. Positions
and separations in the list may vary with $N$.

**Wilson electric labels.** Choose $k$ distinct positive spatial
bonds in one slice. Use their temporal faces in a single gap for
$P_k$. The commuting [electric representation projections](../wilson_signed_electric_flux/README.md)
have a joint probability law $Q$ on the kinetic-centered physical
state. Write $l_i$ for twice the spin on bond $i$, and
$R_i=(l_i+1)/\sqrt\beta$. Use
$\operatorname{sinc}x=\sin(x)/x$ at $x\ne0$, with value one at zero.
For real $|t_i|\le T$,

$$
 \boxed{
 \left|\mathbb E_Q\prod_{i\ \mathrm{bonds}}\operatorname{sinc}(t_iR_i)
   -\mathbb E\prod_{i\ \mathrm{bonds}}
                 \operatorname{sinc}(t_i|G_i|)\right|
 \le C_{J,k,T}\sqrt\eta .}                                            \tag{1}
$$

Here the $G_i$ are jointly centered three-component real Gaussians,
with independent color columns, each column with covariance
$1-P_k$. The identity has size $k$. The minus sign comes from the
translation of the kinetic kernel, as in the [ordered-limit
calculation (18)–(19)](../wilson_physical_flux_current/joint_law.md).
The present result takes one simultaneous limit. It uses a single
physical gap and no pointwise positivity of the signed gauge marginal.

**Original face chords.** Let $U_f$ be a fundamental plaquette
holonomy, $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$, and
$Y_i=\sqrt{2\beta E_{f_i}}$ for faces $f_i$. For overlap take
any list of $k$ distinct faces in spacetime. For Wilson here take
spatial faces of one slice. Let $F$ be any real function on
nonnegative $k$-tuples with supremum norm and Euclidean Lipschitz
constant at most one. In the original vacuum on either route,

$$
 \boxed{\left|\langle F(Y)\rangle_m
       -\mathbb E F\big((|G_i|)_{i\ \mathrm{faces}}\big)\right|
      \le C_{J,k}\sqrt\eta ,}                                         \tag{2}
$$

now with covariance $P_k$ per color. At zero overlap mass the same
bound holds in the [full terminal top law](../overlap_adjoint_20261205/terminal_normalization_equivalence.md)
at width $N/32$ if the entire pattern is translated by an independent
uniform site. This includes vacuum-null configurations.

For a **single face in any plane**, including a signed Wilson
temporal face, we also obtain

$$
 \boxed{\left|\beta\langle E_f\rangle_m-\tfrac34\right|
                         \le C_J\sqrt\eta .}                           \tag{3}
$$

In the original Wilson interval $|m|\le1/2592$, with
$U_f=q_0\,1-i\boldsymbol q\cdot\boldsymbol\sigma$ for a temporal
face and the three Pauli matrices $\boldsymbol\sigma$,

$$
 \boxed{
 \left|\mathbb E_Q\frac{l(l+2)}\beta-\tfrac32\right|
 +\left|\beta\langle|\boldsymbol q|^2\rangle_m-\tfrac32\right|
 +\beta|\langle E_f^2\rangle_m|
 \le C\eta^{1/4}.}                                                     \tag{4}
$$

The last two terms refer to the signed spacetime functional. Each
central temporal mark is inserted before the gauge integration.

## 2. Open Gaussian comparison with bounded tests

Use the [open chart and pressure (2)–(4)](creutz_response_dec12.md).
A translated product partition has sides in $[\ell,2\ell]$.
In a box with $v$ sites and internal energy $E_{\rm box}$ the
good region is $\beta E_{\rm box}\le A_0 v$. In its tree frame,
with $X_e$ the fundamental link logarithms, the linear curl $BX$
and $d=C_{A_0}\ell^{5/2}/\sqrt\beta$ obey

$$
 \max_e |X_e|\le d,\quad
 \sqrt\beta d^2\le C_{A_0}/\ell,\quad
 \big|\sqrt\beta\|U_f-1\|_{\rm op}-\sqrt\beta|(BX)_f|\big|
       \le C/\ell .
$$

The last bound follows from the product expansion and both
reverse triangle inequalities. The reference measure after the
upper comparison has independent boxes with Gaussian precision
$\beta(1-C/\ell)$ on the curl range in each of three colors.
Extend its one-color projection $P_{\rm box}$ by zero outside
the internal faces. Relative to the full pure integral, the
Gaussian masses cost $\exp(C V\eta)$ and the bad region in one
box, even at three quarters of its action, costs at most
$e^{-c_{A_0}v}$ times that box's Gaussian mass, with $c_{A_0}$
as large as desired. Removed common collar constants cancel.
The [same-mass bounds (1), (5)](thermal_mass_response_dec12.md)
transfer upper comparisons to the integral with $|p(D_m)|$ in
units of the **original** $Z_m$ at extra log cost $C_J V\eta$
on $\beta E\le A'V$, with $E$ the sum of all deficits. Outside
this shell even a mark bounded by $e^{C V+\beta E/4}$ costs at
most $e^{-V}$ for large fixed $A'$ by reserving another quarter
of the action for the tail. This follows from
$|p(D_m)|\le(9+|m|)^{6V}$ and the pure half-coupling partition
comparison with the same constants removed.

Let $F_x$ mean $F(Y)$ on the pattern translated by site $x$.
For real $|s|\le1$ the log of the absolute integral with
$e^{s\sum_{x\ \mathrm{sites}} F_x}$, divided inside the log by
$Z_m$, is bounded above by

$$
 s V\,\mathbb E F\big((|G_i|)_{i\ \mathrm{faces}}\big)
                 +C_{J,k}V(\eta+s^2),                               \tag{5}
$$

with the covariance of (2). Here are the error estimates. Drop
patterns touching a crossing face at cost $C_k|s|V/\ell$, since
each face occurs at most $k$ times. For a specified set of bad
boxes with total site count $v_{\rm bad}$ drop the affected
patterns at log cost $C_k|s|v_{\rm bad}$. For the remaining
patterns replace chords by curls at log cost $C|s|V/\ell$.
Extend the good-box Gaussian integrals to their whole spaces.

Represent the good curls by projecting independent standard
normals, with the precision correction above. The sum of the
remaining tests is $C_k\sqrt V$-Lipschitz in these normals by
Cauchy–Schwarz, bounded overlap and the projection norm. For a
function $H$ of standard normals with Lipschitz constant $L_H$,
$\log\mathbb E e^{s(H-\mathbb EH)}\le\pi^2s^2 L_H^2/8$.
Indeed subtract an independent copy by Jensen, rotate the two
inputs through a quarter circle, integrate the derivative and
apply Jensen again with the uniform angle. At each angle the
velocity is an independent standard normal, giving this bound
by its scalar exponential moment. Smooth approximation gives
the Lipschitz case.

To compare means use the same standard normals for the periodic
projection and the full open projection, restoring dropped tests
at cost $C_k(V/\ell+v_{\rm bad})$ in the unscaled sum. The
[rank comparison](creutz_response_dec12.md) gives
$\|P-P_{\rm box}\|_{\rm HS}^2\le C V/\ell$. Consequently the mean
error from changing projections is at most $C_k V/\sqrt\ell$ by
Cauchy–Schwarz, including the relative $C/\ell$ precision
correction. Multiplication by $|s|$ costs $C_k V(s^2+1/\ell)$.
Summing the bad-box choices costs at most
$\prod_{\rm boxes}(1+e^{-c v})$ after increasing $A_0$.
This proves (5).

On Wilson spatial patterns the original log partition is convex
in $s$ by [spatial multiplication and the physical trace](../wilson_signed_magnetic_contact/README.md).
Its derivative at zero is $V\langle F(Y)\rangle_m$ and its
unmarked ratio is one. On overlap apply Jensen under the
positive vacuum. For the terminal variant the same upper bound
holds with a fixed extra log constant. Indeed the top insertion
of rank $r=12\cdot32^4$ is bounded by $2^r C(32/N)$ by its
contact expansion, and its integral is at least $2^{-r/2}Z_0$.
Use (5) with this clipping height and apply Jensen under its
own normalized law. Both signs $s=\pm\sqrt\eta$ prove (2).

For a unit face the periodic one-color diagonal is
$(V-1)/(2V)$, by rotation symmetry and the rank $3(V-1)$ of
the curl. The three-color mean of the quadratic energy is
$\mu=3(V-1)/(4V)$. For $|s|\le c$ the log of the absolute
integral in original units with
$e^{s\beta\sum_{f\ \mathrm{one\ orientation}} E_f}$
is at most

$$
 V\,[s\mu+C_J(\eta+s^2)].                                             \tag{6}
$$

This is [the tilt (6)–(7)](creutz_response_dec12.md) at unit
lengths. The translated partition includes the face at fraction
$1-O(1/\ell)$, the filling map has norm one, and the open and
periodic traces differ by at most $CV/\ell$. The log determinant
remainder is bounded by $C V s^2$. This verifies the same estimate
without the growing rectangle lengths. The preceding spatial
and positive arguments give (3) except for Wilson temporal faces.

## 3. A bounded electric multiplier and its unbounded real kernel

At a single kinetic boundary the [class translation formula (18)](../wilson_physical_flux_current/joint_law.md)
on bond $i$ at angle $\theta_i=t_i/\sqrt\beta$ has eigenvalue

$$
 \frac{\operatorname{sinc}(t_iR_i)}{\operatorname{sinc}(\theta_i)}
 =\frac{\chi_{l_i/2}(\theta_i)}{l_i+1},
$$

where $\chi_{l_i/2}$ is the character of spin $l_i/2$. Its
modulus is at most one since the representation is unitary.
Let $H$ be the product of these eigenvalues on the pattern.
In the spacetime integral the corresponding ratio of kernels
for this product is

$$
 F_{\rm el}=\prod_{i\ \mathrm{bonds}}\int_{S^2}
 \exp\!\left[\beta(\cos\theta_i-1)q_{0,i}
           -\beta\sin\theta_i\, e_i\cdot\boldsymbol q_i\right]d\sigma(e_i),
                                                                        \tag{7}
$$

where the plaquette quaternions use (4), $e_i$ are independent
unit color directions and $d\sigma$ is sphere probability.
All other factors including the gauge projection and the whole
Fock density stay unchanged.

Select disjoint spatial translates of the bond list, the same
choice on each time slice. A greedy packing has at least
$N^3/k^2$ members, since any choice excludes at most $k^2$
translation vectors by overlap of equal bonds. Write $d_0 V$
for the total number of selected patterns, $d_0\ge k^{-2}$.
At each boundary modify the kinetic multiplier by the product
of $1+sH$ over these patterns, with $|s|\le1/2$. Call the
resulting partition $Z(s)$. The new convolution is strictly
positive in every representation and commutes with the Gauss
projection. The physical log partition is convex along the
line in the **logarithm of the multiplier** by the [electric
source argument (2)](../wilson_signed_electric_flux/README.md).
In detail, for $A$ the sum of the $\log(1+sH)$ on one boundary
and $T_m$ the unperturbed kinetic-centered transfer, the
partition along this line is
$\|T_m^{1/2}e^{zA/2}\|_{2N}^{2N}$ for real $z$, using the
Schatten norm on the physical space. Right unitary factors on
vertical lines give log convexity. The tangent at zero and
translation invariance give

$$
 d_0 V(s\mathbb E_Q H-C s^2)
 \le d_0 V\mathbb E_Q\log(1+sH)\le \log[Z(s)/Z_m].                   \tag{8}
$$

No independence of electric labels is asserted. Expanding the
kinetic product on disjoint bonds and returning to the spacetime
integral gives the product of $1+sF_{\rm el}$ there. In particular
one cannot replace these factors by $e^{sF_{\rm el}}$ at a
uniformly bounded cost.

### A Gaussian product estimate

Suppose $Y_j=B_j X$ are real linear images of one standard normal
vector, $B_j B_j^*=1$ on each target, and
$\sum_{j\ \mathrm{images}} B_j^*B_j\le p\,1$ with $p\ge1$.
Then for nonnegative tests $f_j$,

$$
 \mathbb E\prod_{j\ \mathrm{images}} f_j(Y_j)
 \le\prod_{j\ \mathrm{images}}
                  (\mathbb E f_j(Y_j)^p)^{1/p}.                      \tag{9}
$$

For a proof take smooth bounded positive tests bounded below,
with bounded derivatives. Put
$h_j(v,y)=\log\mathbb E[f_j(e^{-v}y+\sqrt{1-e^{-2v}}X_j)^p]$
with a fresh standard normal $X_j$ in the target space. Gaussian
integration by parts gives
$\partial_v h_j=(\Delta-y\cdot\nabla)h_j+|\nabla h_j|^2$.
Apply this to the expectation of
$\exp(\sum_{j\ \mathrm{images}}h_j(v,B_j X)/p)$. After another
integration by parts its derivative is the expectation of
this exponential times

$$
 \frac1p\sum_{j\ \mathrm{images}}|\nabla h_j|^2
 -\left|\frac1p\sum_{j\ \mathrm{images}} B_j^*\nabla h_j\right|^2
 \ge0 .
$$

The inequality is the operator norm bound on the stacked maps.
Taking $v$ from zero to infinity proves (9). Approximate bounded
measurable tests in the marginal Gaussian spaces by smooth
bounded functions, take an almost everywhere convergent common
subsequence and then use monotone truncation for general tests.

For a pattern of internal electric faces within one time gap
the open one-color covariance restricted to the pattern,
before the precision correction, is bounded below by $1/12$
times the identity. Indeed the adjoint of the unrestricted open
curl applied to the face vector includes both horizontal edges
of every marked face. These edges are distinct. Thus its squared
norm is at least twice the squared face-vector norm. The curl
has squared norm at most $24$, and the unrestricted range
equals the tree-gauge range by subtracting a gradient. This
proves the lower bound on the projection. It also works across
different boxes with all marked faces internal, using the
direct sum. Whiten each such pattern by the inverse square
root of its covariance. For disjoint patterns the unwhitened
stack before precision correction is a restriction of a projection
on three colors, with norm at most one. The common precision
factor cancels under whitening. Thus (9) holds with $p=12$.

## 4. Comparing the marked partition

For $F>0$ set
$\Phi_s(F)=\tfrac12\log(1+2sF+2s^2 F^2)$. Then

$$
 \log|1+sF|\le\Phi_s(F),\qquad
 |\partial_{\log F}\Phi_s(F)|\le C,\qquad
 \Phi_s(F)\le\log(1+2|s|F).
$$

These follow from $1+2x+2x^2\ge1/2$ and the rational logarithmic
derivative. We claim that with $M_N$ the Gaussian expectation in (1),

$$
 \log[Z(s)/Z_m]\le s d_0 V M_N+C_{J,k,T} V(\eta+s^2).                \tag{10}
$$

Take absolute values in the spacetime integral and use $\Phi_s$.
The outside-shell bound of §2 applies since each face appears
at most once and
$\Phi_s(F_{\rm el})\le C_{k,T}+C_T\sum_{i\ \mathrm{bonds}}\sqrt{\beta E_{f_i}}$.
Inside the shell apply the same-mass comparison. In the remaining
pure integral keep only selected patterns whose faces are all
internal to boxes, possibly different boxes. The fraction $\rho$
of translations for which this holds is independent of the base
point of a pattern and at least $1-Ck/\ell$ by the union bound.
The sum of $\Phi_s$ equals the average of its retained sums
divided by $\rho$. Apply Jensen to the exponential before dropping
crossing weights. This avoids paying for large crossing holonomies.

Fix the translation and a set of bad boxes. For each retained
pattern touching such a box, use the last bound on $\Phi_s/\rho$.
For all these patterns the cost on bad faces is at most
$C_{k,T}v_{\rm bad}+\beta\sum_{\rm bad\ boxes}E_{\rm box}/4$,
by disjointness and Young's inequality. At most $C_k v_{\rm bad}$
good faces participate in these same patterns. Their cost is
at most $C_{k,T}$ times the sum of $1+|\sqrt\beta(BX)_f|$
on this list. After the Gaussian upper comparison, the second
exponential moment of this last cost is at most
$\exp(C_{k,T} v_{\rm bad})$: bound each linear term by a
constant plus a sufficiently small multiple of the square, and
use the covariance norm at most two on at most $C_k v_{\rm bad}$
coordinates. Separate these terms by Cauchy–Schwarz. This leaves
twice the tilt on patterns consisting entirely of good faces,
with an outer square root.

For a good pattern put $Y_i'=\sqrt\beta(BX)_{f_i}$ in the
three-color frame. In (7) replace the face exponents by
$-t_i^2/2-t_i e_i\cdot Y_i'$. The uniform error per exponent
is bounded by $C_T/\ell$ from $\sqrt\beta d^2\le C/\ell$,
$|1-q_0|\le C d^2$ and the sine and cosine remainders.
The independent direction averages allow a separate frame on
each face. For

$$
 F_*=\int\exp\left[-\tfrac12\sum_{i\ \mathrm{bonds}}t_i^2
             -\sum_{i\ \mathrm{bonds}}t_i e_i\cdot Y_i'\right]
                       \prod_{i\ \mathrm{bonds}}d\sigma(e_i)
$$

we have $|\log F_{\rm el}-\log F_*|\le C_{k,T}/\ell$. Thus the
change in $\Phi_s$ costs $C_{k,T}V/\ell$. Under the enlarged
open Gaussian, every fixed power moment of $F_*$ is bounded
uniformly by the covariance norm. For $1\le a\le48$ we have

$$
 \log\mathbb E e^{a\Phi_s(F_*)}
 \le a s\mathbb E F_*+C_{k,T}s^2 .
$$

Indeed $(1+2x+2x^2)^{a/2}$ has Taylor remainder at zero bounded
by $C x^2(1+|x|^{48})$ uniformly on that interval of exponents.
Apply (9) with $a=2p/\rho$, then restore the outer square root.
The first-order log cost is $s/\rho$ times the sum of the
individual Gaussian means of $F_*$, with error $C V s^2$.

For each pattern, if $P'$ is its actual one-color Gaussian
covariance, its mean equals the sphere average of

$$
 \exp\left[-\tfrac12\sum_{i\ \mathrm{bonds}}t_i^2
      +\tfrac12\sum_{\substack{i,j\\\mathrm{ordered\ bond\ pairs}}}
                   P'_{ij}t_it_j\,e_i\cdot e_j\right].
$$

At $P'=P_k$ this is $M_N$, by the Gaussian characteristic
function with covariance $1-P_k$. The mean is uniformly
Lipschitz in the entries for $\|P'\|\le2$. The sum of the
entry errors from $P_{\rm box}-P$ over all included patterns
is at most $C_k V/\ell$. Indeed disjoint principal blocks of a
Hermitian matrix have sum of trace norms at most the trace
norm of that matrix, by testing with the direct sum of their
signs. The rank bound in §2 and bounded operator norm give the
claim. The precision correction costs at most $C_k V/\ell$ too.
The number of patterns lost to crossing or bad boxes is at most
$C_k(V/\ell+v_{\rm bad})$. Restoring their means and replacing
$1/\rho$ by one costs at most $C_{k,T}(V/\ell+v_{\rm bad})$.
Absorb the bad-box costs by the choice of $A_0$ and sum as in
§2. This proves (10).

Use (8) and (10) at $s=\pm\sqrt\eta$, and
$\prod_{i\ \mathrm{bonds}}\operatorname{sinc}(\theta_i)
 =1+O_{k,T}(\beta^{-1})$ to obtain (1). For any sequence of
patterns on which $P_k$ converges, the joint radii converge in
law to the stated Gaussian radii with the limiting covariance.
Indeed attach independent uniform directions to the measured
radii. Their characteristic functions are exactly the products
of sinc functions averaged in (1). Apply the continuity theorem
and take radii. In particular a single electric label has
limiting radius with three component variances $1/2$.

## 5. The signed temporal first moment

Write $\nu=l+1$, $c=\nu+1/2$. At temporal coupling $x>0$ let
$I_\nu$ denote the modified Bessel function,
$\lambda_l(x)=2e^{-x}I_\nu(x)/x$ the central multiplier and
$\phi_c(x)=\sqrt{x^2+c^2}-x$. The [thermal spectral estimate
(6)](../stage45_wilson_signed_magnetic_20261128/signed_thermal_electric_spectrum.md)
gives $\mathbb E_Q\phi_\nu(\beta)\le C_J$ on the entire
interval $J$. Since the derivative in the subscript is at most one,
$\mathbb E_Q\phi_c(\beta)\le C_J$. Also
$c\le\sqrt{2\beta\phi_c(\beta)}+\phi_c(\beta)$, so
$\mathbb E_Q c\le C_J\sqrt\beta$.

Put $r=I_{\nu+1}(x)/I_\nu(x)$ and
$b_c=(\sqrt{x^2+c^2}-c)/x$. The [adjacent ratio calculation
(8)](../wilson_signed_electric_flux/README.md) gives
$0<r<b_c$ and $r'=1-2cr/x-r^2$. Hence

$$
 \begin{aligned}
 (b_c-r)'&=b_c'-(b_c+r+2c/x)(b_c-r),\\
 b_c+r+2c/x&\ge1,\qquad
 b_c'=\frac{c b_c}{x\sqrt{x^2+c^2}}\le c/x^2,\\
 0&\le x(b_c-r)\le x e^{-x/2}+4c/x,\\
 D_\nu(x)&=x\partial_x\log\lambda_l(x)
          =\phi_c(x)-3/2-x(b_c-r).
 \end{aligned}                                                       \tag{11}
$$

The third line integrates the first from $x/2$, with initial
difference at most one. The last uses $D_\nu=l+x(r-1)$.
Since $|x\phi_c'(x)|\le\phi_c(x)$, integrating (11) for real
$|h|\le c_0$ with fixed small $c_0$ yields

$$
 \mathbb E_Q\log\frac{\lambda_l(\beta e^h)}{\lambda_l(\beta)}
 = h\,\mathbb E_Q D_\nu(\beta)
      +O_J(h^2+|h|/\sqrt\beta).                                      \tag{12}
$$

Here the law on both sides is the original one at $\beta$.
Apply the log-multiplier tangent in (8) to this log ratio on all
bonds in one spatial direction. Truncate the log ratio to
$[-M,M]$ first. At fixed volume its mean converges by (11).
The one-link marked eigenvalues are bounded by
$\lambda_l(\beta e^h)+\lambda_l(\beta)$, summable with multiplicity
$(l+1)^2$ by the character expansions at the identity. Thus the
convolutions converge in trace norm, also after the finite tensor
product, spatial congruence, Gauss compression and thermal power.
The positive limiting partition changes precisely the coupling
of the corresponding temporal orientation. By (6) with $s=1-e^h$,

$$
 h\,\mathbb E_Q D_\nu(\beta)
 \le -h\mu+C_J(\eta+h^2+|h|/\sqrt\beta).
$$

Use both signs $h=\pm\sqrt\eta$. Differentiating the one-orientation
partition at zero in the two representations gives

$$
 -\beta\langle E_f\rangle_m=\mathbb E_Q D_\nu(\beta)
      =-\mu+O_J(\sqrt\eta),\qquad
 \mathbb E_Q\phi_c(\beta)=3/4+O_J(\sqrt\eta).                         \tag{13}
$$

The differentiated multiplier series converges locally absolutely
with multiplicities by the Bessel series. This proves (3).
It uses no convexity of the signed spacetime integral in the
plaquette coupling.

## 6. Removing the electric moment cutoff

Now assume $|m|\le1/2592$. Take $R=\nu/\sqrt\beta$, $t=\eta^{1/8}$
and let $A_t(R)=6(1-\operatorname{sinc}(tR))/t^2$. Integrating
$1-\cos(utR)$ for $0\le u\le1$ gives $0\le A_t(R)\le R^2$.
The one-bond case of (1) gives

$$
 \mathbb E_Q A_t(R)=
 \frac{6}{t^2}\left(1-e^{-t^2(V+1)/(4V)}\right)
       +O(\sqrt\eta/t^2)=3/2+O(\eta^{1/4}).                           \tag{14}
$$

Write $\phi=\phi_c(\beta)$. For $R\le6/t$,

$$
 R^2\le c^2/\beta=2\phi+\phi^2/\beta,\qquad
 \phi\le c^2/(2\beta)\le C/t^2 .
$$

For $R>6/t$ we have $A_t\le12/t^2$ and
$\phi\ge\phi_\nu(\beta)\ge36/[t^2(\sqrt{1+36/(\beta t^2)}+1)]
\ge15/t^2$ eventually. Therefore $2\phi-A_t\ge\phi$ in that
tail. Its negative part on the lower interval is bounded by
$C\phi/(\beta t^2)$. Equations (13)–(14) imply
$\mathbb E_Q[\phi\,\mathbf1_{R>6/t}]\le C\eta^{1/4}$.

For fixed sufficiently large $A$, on $l\le A\beta$ one has
$R^2\le C_A\phi$. Above this cutoff use the [charge-preserving
screening estimate (27)](../wilson_physical_flux_current/screening.md)
with powers zero and two at the actual signed mass. Thus

$$
 \mathbb E_Q[R^2\mathbf1_{R>6/t}]
 +|\mathbb E_Q R^2-3/2|
 +\mathbb E_Q[R^2-A_t(R)]\le C\eta^{1/4}.                             \tag{15}
$$

Indeed the upper bound on the mean follows by the low-region
bound $R^2\le(2+C/(\beta t^2))\phi$ and the tail estimate.
Equation (14) supplies the lower bound and the last term.

Finally [the one-face Bessel identity (7)](../stage45_wilson_signed_magnetic_20261128/signed_thermal_electric_spectrum.md)
gives exactly

$$
 \begin{aligned}
 \beta\langle|\boldsymbol q|^2\rangle_m
 &=\mathbb E_Q\frac{3(\beta+1+D_\nu(\beta))-\nu^2-2}{\beta}
 =3-\mathbb E_Q R^2+\frac{1+3\mathbb E_Q D_\nu(\beta)}{\beta},\\
 \beta\langle E_f^2\rangle_m
 &=2\beta\langle E_f\rangle_m-\beta\langle|\boldsymbol q|^2\rangle_m .
 \end{aligned}
$$

Since $l(l+2)=\nu^2-1$, (13) and (15) prove (4). The absolute
value in (4) is outside the signed expectation. These estimates
give no absolute spacetime bound for arbitrary marked fermion
coefficients at physical resolution. C14 and C18 remain open
beyond the stated observables.

[Finite checks](check_electric_thermal_law_dec12.py) cover the
Bessel reductions, character coefficients, real majorant,
open-box projections and bond packing. They do not certify the
thermal limit or its uniform estimates.
