# Normalization of the unmarked integration at arbitrary fixed order

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **fd3abe3c1c05acbd9baa419137589cbabfffe675**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use (10.20), (12.6)–(12.9), (14.1)–(14.5),
Lemma 14.1, (14.10), (14.13), (15.2)–(15.10),
(120.1)–(120.7) and (122.1)–(122.3).

* [Kernels §§1–5](overlap_order_kernels_dec26.md)
  **2defd13a61842e148cf526e84dd05a93ce149c19**.
* [Integration §§1–6](overlap_order_integration_dec26.md)
  **b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**.
* [Fields §§2, 7](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Mixed (1)–(5)](overlap_occupied_mixed_dec24.md)
  **0acf56e684731b3bb5b6cabfb00e02c4c1bd8326**.
* [Generated §§1–3](overlap_occupied_generated_dec24.md)
  **a13af93f6505d5b66921d18e16d2f1fcfe3a5bcb**.
* [Lifts §§1–3](overlap_occupied_lifts_dec24.md)
  **fe1f110e8e3131c4253062172201c54d73afc2d4**.
* [Wave (1)–(6)](overlap_occupied_wave_dec24.md)
  **98e52052436fd601bd05b5449c38bdfced0c89c0**.
* [Reset (1)–(7)](overlap_occupied_reset_dec24.md)
  **24c9d1a2838b102f244d857bf10b0a29ab61f043**.
* [Trajectory (1)–(6)](overlap_occupied_trajectory_dec24.md)
  **861e6c03a5bd8857304e336f339076d1115f7b58**.
* [Readings (1)–(2)](overlap_occupied_readings_dec24.md)
  **a92a78a081cec9d934485e182e62f6b4763a7286**.
* [Running (2)–(4)](overlap_occupied_running_dec24.md)
  **52565373e8e22a80c3396679b6485691534042a8**.
* [Integrand §1](overlap_occupied_integrand_dec24.md)
  **2d7533f6e81eb64d8a9b608248764072445d4367**.
* [Hierarchy §§1, 4](overlap_antiperiodic_hierarchy_dec25.md)
  **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.
* [Four signs §4](overlap_spin_blocking_dec25.md)
  **6fed84d8d5d02c84bd0cedd9387feaf24a0713ba**.
* [Common §1](overlap_antiperiodic_common_dec25.md)
  **7b906167516995dad0b39bbe0d74309ae5ea4eb4**.
* [Ward §§1–4](overlap_antiperiodic_ward_dec25.md)
  **6ef50c5fd45efc5c925354a156d48a4df93dede7**.

## 1. The estimate after matching the prescribed rows

Use the hypotheses of integration §1 with the short
zeros in §5 there, the periodic gauge and four
antiperiodic spin prescription and its symmetries from
hierarchy §§1, 4. At $E=z=0$ retain all exceptional
inputs. The regular correction to the outgoing action
with coefficient $\beta+u_{g,s}+u_{f,s}$, loop row and
stationary scalar and graph has anchored norm
$$
       \le C_{L,h}\{g^2(1+b)^j+g^3(1+b+S_y)^j\}                     \tag{1}
$$
for some fixed $j$ at each requested exponent $A$.
Here and below $g,b,S_y,t,t',w(x),P,R,p$ are those of
integration §1. In particular
$$
 \frac{g^2}{w(x)}=\sqrt{x/y}\,S_x^{-1},\qquad
 \frac{g^3}{w(x)}=g\sqrt{x/y}\,S_x^{-1}.
$$
For fixed $L,h$ the right side of (1) divided by
$w(x)$ therefore tends to zero. In proving (1) it is
essential to keep $S_y$ out of the first term.

The orders at least three are bounded by integration
§4. For the gauge-only part of the other two orders
use (14.3)–(14.5), Lemma 14.1 and (15.2)–(15.6)
at $k=R$, direction power $P$. These unmarked terms
contain exactly the Wilson rows, fixed tree law,
no-hole affine square and covariance of that
calculation with the compact group and stiffness
of kernels §1. The loop radius is bounded by the
gauge iteration with $J\ge\max(6,D)$. At real
coupling the mean and covariance coefficients
enter in the ordinary Taylor expansion of the
classical action through degree four and the
unscaled loop through degree two. There is no
inherited potential in these two orders. For
complex trial coupling retain the absolute
marginal (3) of integration for removal of the
profiles on bounded covers. Each unprofiled
pair in the physical displacements gives $C/\beta$,
since the covariance of $Z$ is $yC/\beta$
and $g^2 y=1$. After extracting these powers,
the tensors are the same real tensors. Apply
the two norms of (14.10) to the same Fourier
comparisons and curvature identities, before
taking absolute values. The constants with
power $\beta^{-1}$ kept outside (15.6) cost
$C_L g^2(1+b)^j$. The other errors in (15.6)
at zero incoming regular size are bounded by
$p g^3$, since for each fixed $i,j$
$$
 g^{-i}\left(e^{-c_L b}
       +e^{-c_L S_y^2/(1+b)^j}\right)\longrightarrow0 .
$$
In moving the base to the actual clipped action
use the signs in generated §1. On a failed selector
the preliminary hit is at most $C_L(1+b)^j t'$,
and the new shift on the higher classical paths
costs at most $C_L(t')^3$. The latter uses the
true path length reserve for $R$ derivatives.
The occupied compensation uses the full unit
action from mixed (1).

For the remaining terms the differences in choices
from generated §§2–3 are the new column, the order
of the derivatives, the two powers of distance and
the spin character. We verify the dependence.
With $W_1,W_2$ the first two homogeneous link terms
of mixed (1) and $R_3$ the positive-action cubic
of generated §2, the extra two cumulants in the
positive logarithm are
$$
   \mathbb E(W_1+W_2)-\beta\operatorname{Cov}(W_1,R_3)
                     +\tfrac12\operatorname{Cov}(W_1,W_1).          \tag{2}
$$
This includes the square at a single label
and the ordered two-vertex terms. Here covariance
is bilinear without conjugation and uses the
joint tag law. Each term has at most four slots.
The complement of the profiles costs
$g^{-C}p e^{-c_L S_y^2/(1+b)^C}$ also through
$R$ derivatives by integration (3)–(4) on
these bounded covers. Unprofiled, at power
$r$ of $\beta$ after the Gaussian pairings
the minimum external degrees are
$$
 \begin{array}{c|c}
  \text{term}& (r,\text{minimum degree})\\\hline
  W_1&(0,1)\\
  W_2,\ W_1 W_1&(0,2),\,(-1,0)\\
  \beta W_1 R_3&(1,4),\,(0,2),\,(-1,0).
 \end{array}
$$
Each pair removes two arguments and one
power of $\beta$. The unpaired mean and
external arguments vanish at identity.
Before cancellations all these terms cost at
most $p g$ on their old domains by (10.20).
Make the common indicator change at the
first occupied root as in generated §2.
The differences therefore join flags with
the allowed costs of integration §4.

On that common axial chart retain degrees
through $2+2r$. A term vanishing through
degree $2+2r$ has derivatives bounded in the
normalized directions by
$$
 C_{L,h}(1+b)^C |\beta|^r
                     (C_L(1+b)^C t')^{3+2r}\le p g^3 .             \tag{3}
$$
Indeed if $i$ logarithm arguments are hit,
each brings one factor $C_L(1+b)^C t'$ or
better, and when $i<3+2r$ the remaining
$3+2r-i$ follow from Taylor of that derivative.
The largest ordinary order needed in this
use is $\max(5,R)=R$. For the occupied jets
in (2) one first takes their fixed degrees
one and two in the original links. Even if
these two derivatives are taken in addition,
integration §3 and kernels §3 give $R+2$.
Every new weight of a slot on this chart
is bounded by $C_L(1+b)^P$. A degree-zero
term with $r=-1$ is retained with its actual
exterior slots and inverse transports. Its
coefficient uses the flat rows and covariance
at zero and is bounded by $C_{L,h}g^2(1+b)^C$.
Only the inverse paths need derivatives in
that representative. Their normalized factors
of $t'$ are bounded by one after delay. Thus
no power of $S_y$ is charged in this term.

For the remaining degrees make the comparison
at each first occupied root. With
$\epsilon_b=C_L(1+b)^C e^{-c_L b}$, the
errors at that root in ordinary coefficients
are bounded as follows.

* Restore the omitted lengths of the first
  two occupied jets. The bound is $\epsilon_b$
  in the first norm of (14.10), since the
  lifted kernels of kernels §§3–4 have all the
  required tree length moments. In particular
  this restores the derivative of a frame
  multiplying the linear term. The cap and
  clipping are inactive on the identity germ.
  Use §14.2 for the cubic, the mean through
  order two and the covariance at zero. Their
  changes have the same bound, with inserted
  arguments zero on tree coordinates.
* At fixed tags each surviving paired covariance
  joins the two vertices. Sum the second root
  **after** taking that difference. A telescoping
  change to the ideal rows contains a discrepancy
  on a connected product. Sum inward to the first
  root with a smaller positive length rate as
  in generated §3. This costs $\epsilon_b$ with
  no factor of the number of sites. The power
  $(1,4)$ with no such joining pair cancels at
  fixed tags.
* In the covariance of conditional means over
  the tags, the linear first-root sum differs
  from the tag-independent ideal value by at
  most $\epsilon_b$ uniformly at the root.
  Root-fixing invariance of the ideal value
  follows from kernels §4 and mixed §2.
  The cut list reads only tags in its own
  $C_L b$ neighborhood. Against each second
  list include the disjoint zero covariances
  before summing that first list. Only
  $C_L(1+b)^4$ second roots can contribute.
  Subtract the ideal constant in their
  covariances. This leaves $\epsilon_b$
  after increasing the polynomial power,
  including the no-pair case just mentioned.

For the ideal terms use (14.13) at fixed tags.
The mean has quadratic part $\nu_2$, the stationary
slice has quadratic part $a_2$, and the flat inverse
precision is $C_{\rm id}(0)$ as in mixed (2).
Gaussian integration by parts in mixed (4)
gives, with all arguments evaluated at the
linear solution and the specified external field,
$$
 (\partial_a W_1)\nu_2
 -(\partial_a W_1) C_{\rm id}(0)\partial_a(R_{\rm int})_3
                 =(\partial_a W_1)a_2 .
$$
Here $R_{\rm int}$ is the classical action minus
the output base and affine energy of mixed §1.
The contracted quadratic term in its differentiated
cubic is a color-invariant linear functional on an
adjoint slice link and vanishes. The last two
terms of mixed (5) have zero external degree
and keep the $g^2(1+b)^C$ bound above. The
linear and quadratic parts involving the external
field now equal the rooted stationary differences
by mixed §2. This rooting uses the diagonal
Gram logarithm and the two actual metric factors
on their row root, before any sum over it.
It applies to the changed column by the identical
normalization at zero and the stationary proof
of kernels §4. The four spin signs multiply on
each lifted path, so the discrepancy in that
identity is bounded by $C_L e^{-c_L n_s}$.
Thus on the common chart the surviving coefficient
bound is $\epsilon_b+C_L e^{-c_L n_s}$.
Differentiation of the retained finite polynomials
and their paths, and conversion to a hit or
position moment, cost at most a polynomial in
$1+b$ at fixed $L,h$ before multiplication by
$|\beta|$. Equation (2) of integration pays these
losses even with that multiplier. This proves
(1), including the cases with external fermions.

## 2. Wave and short moments

Use the side $n_s=3^i n_0 L^s$ with
$n_0=32\cdot3^{j_0}$, $j_0\ge1$. First
fix all cover reserves, $L,h,x$ as in
integration, then take $n_0$ above the required
thresholds, in particular $2\pi/n_0\le e^{-L}$.
Use the two momenta of four signs §4 and
the actual test (1) of hierarchy, with
$q_f=\pi/n_0$, $e=(1,1,1,1)$. On all spin
meshes $q_f e$ and $-q_f e$ are available
since $3^i L^s$ is odd. For the finite
reading $W^\chi_{q_f}$ keep the signed centered
lifts and tie averages. Write $m_L$ for the
least integer with $m_L^3\ge L$, and $J_{<}$
for the common derivative coefficient in
lifts (1) on supports of cover below $m_L$.
The projections in that equation have uniformly
bounded first two derivatives by kernels §2.
Translation averaging before taking the
triangle inequality costs two moments as
in integration (9), available since $P\ge2$.
Taylor on short supports and subtraction of
the constant on long supports give wave (2)
with the harmless factors $|e|=2$, $|e|^2=4$.
Indeed the spin matrices
$T_\mu=(\mathrm i/2)P_+\gamma_\mu P_-$ of
lifts §3 have squared norm $1/2$ in the
Hilbert–Schmidt metric and are mutually
orthogonal. The $T_0^\dagger$ trace applied
to the derivative in direction $e$ gives
$(2/3)\cdot3\cdot(1/2)=1$ times $J_{<}$.
No statement about a physical zero spin mode
is required.

With $M$ now the accumulated **output** width,
let $\mathcal D$ be the transported wave
stencil of wave (3). Its symbol is
$-(1-P_M(p))P_+P_M(p)$ and its derivative
at zero is $-T_\mu$ by kernels (1). Each
of its lifted paths of length $l$ has
cover at most $C(1+l/b)$. The differentiated
transporter through $R$ costs at most
$C_R(1+l)^{(P+1)R}$, and the slot moment
at most $(1+l)^P$. Take a smaller rate
of the free band strip for these powers
and delay $x$ for the term $CA l/b$.
Hence with constants fixed before $L,h$,
$$
 \|\mathcal D\|_A\le C_A h^2,\qquad
 |W^\chi_{q_f}(\mathcal D)+1|\le C q_f.                              \tag{4}
$$
The paths in (4) include every winding and
the actual indicators. Anchor exchange uses
the whole transformed contribution and its
signed corrections, as in wave §2. Its
estimate uses the interchanged end sums.
Signed permutations and their averages act
on complete tensors with the transformed
read sets as in lifts §§1–2 and hierarchy §4.

For the regular correction $E'(z)$ before
short subtractions use (1) and integration
§§5–6 at $z=0$. On the original fixed lists
one obtains
$$
 \|E'(0)\|_A\le C_A w(x)/L,\qquad
 \|E'(z)-E'(0)-z\mathcal D\|_A\le p g |z|
                      \quad (|z|\le g).                            \tag{5}
$$
For the second bound extract the additional
flat scalar of wave §2 in full. There is an
unmasked linear stencil on the output links,
since the zero-wave graph is zero by kernels
(2). Take it outside the integral, then
restore its missing part on failed predicates
with positive sign. Each remaining linear
summand on the short rectangles vanishes
in the flat arguments when the same
displacement transporter is subtracted.
By the one-weak-factor estimate of integration
§3, including all normalized derivatives, its
hit is at most $p g|z|$. After link derivatives
use a smaller fixed wave disk for the remaining
Taylor terms, giving $p|z|^2$. A long term
costs $C_{L,h}e^{-c_L b}|z|$ with the decreased
rate for the additional paths. On a seed
product differentiate the entire bounded
factor along the wave segment. Its preliminary
factor $|z|$ times polynomial losses is paid
by the seed rate. Finally vary the wave in
the open, contraction and comparison maps
alone on a sufficiently small disk independent
of $g$ at fixed $L,h$. Kernels §3 allows a
factor of two on the open bound by reducing
this disk, and the contraction majorant can
be fixed in advance for that disk. These
changes all multiply an incoming coefficient
or occur with a seed. Their sum over both
tree expansions is bounded by $p g$ throughout
that disk. Apply Cauchy to the individual
majorized terms on a smaller disk and sum.
For the additive changes use the same two
tree estimates with one changed occurrence,
retaining the gain $p g|z|$. This proves (5)
and the corresponding preliminary flag bounds.
The separation into the two wave variables
keeps the additive exponent on its original
disk of radius $g$.

Take $C_w\ge1$ for the constants of the reading,
$C_A\ge1$ for (5) and
$r_z=32 C_w C_A w(x)/(Lh^2)$. After delay
$r_z<g/2$. With $Cq_f,C_w p g/h^2\le1/32$
the map $z\mapsto z+W^\chi_{q_f}(E'(z))$
has modulus at most $3r_z/32$ on this disk
of radius $r_z$. Its derivative has modulus
at most $3/16$ on the closed half disk.
The unique fixed point there obeys
$$
 W^\chi_{q_f}(E'(z))=0,\qquad
 h^2|z|+\|E'(z)\|_A\le C'_A w(x)/L .                               \tag{6}
$$
The fixed point is holomorphic on the
admissible input lines by geometric convergence.

As in wave §3 transfer $J_{<}$ to a long
copy by the nearest-neighbor stencil with
derivative $-T_\mu$. For $A m_L\le L$
the two copies cost at most
$$
 C_A h^2 e^{A m_L}|J_{<}(E'(z))|
 \le C'_A e^{A m_L}(q_f+e^{-A m_L})\|E'(z)\|_A
 \le C''_A\|E'(z)\|_A.
$$
All slot positions, differentiated link
arguments and anchors are those of the
original stencil even for the copy of cover
$m_L$. At identity the two copies cancel
in the full reading. The short projected
value and all four first derivatives are
now zero. Keep the opposite of the net
change with the actual two indicators in
the forced part. Its preliminary hit
costs at most $C_{L,h}(1+b)^C w(x)$ and it
meets a supplying flag.

## 3. Gauge test and the correction to the inverse coupling

Use the scalar operations of reset §§2–3.
For a regular norm $\alpha\le C_A w(x)/L$
after §2, extract the short constant with
the signed attachment $-(1-\chi_i)c_i$ of
that note. An affine potential of unit curl
times $t'$ fits the normalized directions
on a short lift with fixed constant. Thus
the short affine Hessians have bilinear
forms of total anchored cost at most
$C\alpha/(t')^2$. Subtraction of their
clover representatives kills the affine
Hessian on each original short term.
By the symmetries of lifts §3 the removed
sum on common masks is one clover square
with coefficient $d_{\rm loc}$ as in
reset (2). Put this coefficient into the
extracted action with the shift $-d_{\rm loc}$.
The residual regular difference uses
response minus atom, including both metric
factors since their total zero-momentum
multiplier with the direct part is one.
For each curvature, the bound on a
positive derivative retains one factor $t'$. The extra length powers through
order $R$ for any transport are bounded by
$C_R(1+l)^{(P+1)R}$. The pre-$L$ metric
rates in Theorem 8.1 sum them with the
same placement of masks as on p. 187.
The higher classical paths of Theorem 9.1
use the fixed-$L$ rates and three weak
factors. This gives the regular bound
$$
 C_A|d_{\rm loc}|(t')^2+
             C_{L,A}|d_{\rm loc}|(t')^3\le C'_A\alpha
$$
with $C'_A$ fixed before $L$ after delaying
$x$. Keep the discrepancy of the actual
clipping from the good-domain atoms and
all the changes of indicator in the forced
part. As in (15.10) the relaxed squared rows
are bounded by the relaxed chord estimates
on their tested paths. The total preliminary
hit of the attachments is bounded by
$C_L(1+b)^C(\alpha+|d_{\rm loc}|)$.

Let $E_1$ be the regular result at a reserved
exponent $A_1>1$. In reset (4) use $q=q_g=2\pi/n_0$
and the periodic sine test polarized in
direction $1$. The periodic gauge removing
the constant at the anchor has a jump on
the coordinate reset. There the transformed
field of that test costs at most $C n_s/q$
and the distance is at least $n_s/2-1$,
so $P\ge2$ pays this even when a support
winds. On a short support the linearization
has error bounded by $Cq(1+d)^2$ at distance
$d$ from the anchor. The affine pair gives
zero. The omitted long terms have the
cover gain. Consequently
$$
 |G_q(E_1)|\le C(t')^{-2}
        (q+e^{-A_1m_L})\|E_1\|_{A_1},\qquad
                    \kappa_q\ge c>0 ,
$$
where $\kappa_q$ is the unit classical response.
Its lower bound uses the same flat metric and
$2\sin^2(q/2)/q^2\ge2/\pi^2$. Add
$d_q=-G_q(E_1)/\kappa_q$ to the coupling
and $d_q S_{\rm cl}$ to the correction
exponent. Raise every short atom of this
change to cover $m_L$ without changing its
arguments. The cost is bounded by
$C_{A_1}(t')^2 e^{A_1m_L}|d_q|\le C'_{A_1}\alpha$.
The long changes now cancel the full response
and leave the short Hessians zero.

The shifts satisfy
$$
 \Delta=d_{\rm loc}-d_q,\qquad
 |\Delta|\le |d_{\rm loc}|+|d_q|
      \le C_{L,h} w(x)/(t')^2
      =C_{L,h}\sqrt{x/y}\,S_x^{-1}.                                \tag{7}
$$
This also makes every preliminary hit small
enough for the forced mergers of integration
§4 even after the allowed powers of $1+b$.
The scalar difference is exactly reset (7)
with the same count $(3L^4+1)n_s^4$ of
fine non-tree bonds. Use the complete
normalizer, the flat Gram logarithm of kernels
§3 and the short constant bound, giving
$|u_s-u_{s+1}|\le C_{L,h}(1+\log y)n_s^4$.
No new determinant ratio depending on the
number of kernel convolutions is dropped.

## 4. Iteration and physical conditions

**Theorem.** For every fixed choice in kernels §1
there is a threshold for $L$, followed by thresholds
for $h$, $x$ and $n_0$, such that the unmarked
hypotheses of fields (S2) hold with these orders.
On an admissible trajectory the estimates include
the original integration at every period and
depth, with the prescribed four spin signs and
the massless physical ket. Each such scheme
admits its own fit with common terminal data
over its periods and cutoffs. This statement
does not identify the normalized fields of
different schemes.

Indeed use the finite list of reserves from
the last application back to the first. In
§§2–3 the only exponential costs depending on
$m_L$ for a leading term were combined with
$e^{-A m_L}$ or $q_g\le e^{-L}$ at that same
exponent. The costs on the true path lengths
use the fixed analytic rates for leading
stencils. Contributions with fixed-$L$ rates
carry extra small factors in the leading
norm estimates. The larger powers of $1+b$
used for preliminary hits of changes of
indicator are paid before joining them to
forced terms. Thus one can choose $L$ first
for the leading factors $C_A/L$, $A m_L\le L$
and the geometry of integration. After choosing
$h$ for the contracted pairs, delay $x$ for
(1), the input bands, caps and all error bounds,
including those to be below $L^{-D-2}$ when
their coefficient tends to zero. The outputs
of §§2–3 have unit cover exponent and satisfy
$$
 \begin{aligned}
  \beta'&=\beta+u_{g,s}+u_{f,s}-\Delta,\qquad
                    |\Delta|\le C_{L,h}/S_x,\\
  \|E'\|_x&\le w(x)/1000,\qquad
  \|K'\|_x\le C_{L,h} e^{-c_L S_y^2}\le w(x)/1000,\\
  W^\chi_{q_f}(E')&=0,\qquad G_{q_g}(E')=0.                          \tag{8}
 \end{aligned}
$$
Here $E',K'$ include all the prescribed
redistributions. The short zeros hold by §§2–3.
All scalar adjustments leave the charge and
the lifted symmetries intact. The maps are
holomorphic on the same input lines as in
integration §1 by the common lists, absolute
bounds and (6). Only real links have been
differentiated. The function $w$ is decreasing
by the logarithmic derivative in reset §4,
so (8) implies the array hypotheses at the
adjacent step with exactly the required distance
power and all $R$ regular derivatives. Integration
(1) and its starting forced bound give these
same inputs at the first step, since dividing
the regular bound by $t/\sqrt{y+\ell}$ gives
at most a fixed polynomial of $1+b(y)$ times
$$
 y^{-1/2}S_y^4+y^{1/2}S_y^2e^{-c b(y)}
                    +y^{-1}S_y^3\longrightarrow0 ,
$$
where $\ell=11\log L/(3\pi^2)$.

For the actual coupling take $x_j=x+j\ell$,
$Z(v)=1+\log v$, $r_j=x_j/Z(x_j)^{30}$
and the centers $c_j$ of trajectory §2.
By kernels (9)
$$
       \left|c_j-x-\frac{3j}{\pi^2}\log L\right|\le 2C_g+Z_L .
$$
Since $9/11>3/4$, take $x$ so all the disks
$|\beta_j-c_j|<3r_j$ obey the bands of
integration. Formula (8) can be evaluated at
every such trial vector using successive array
updates from the bare end. Set
$d_j=C_{L,h}/S_{x_j}$ as in trajectory §2.
After further delay
$400 d_j Z(x_{j+1})^{32}\le\ell$.
Thus trajectory (5) gives
$4d_j\le r_{j+1}-r_j$ and
$$
      \sum_{\substack{j\ge0\\\mathrm{levels}}}
             d_j/r_{j+1}\le1/(400 Z(x)) .
$$
For $|x_*-x|<r_0/8$ the map of trajectory (4)
preserves the closed disks of radii $r_j$.
At a point of a segment in these disks the
complex line in any unit maximum-norm direction
of the arguments of $\Delta_j$ has radius
$r_{j+1}$ inside the trial domain. Cauchy's
estimate gives contraction constant at most
$1/400$ by the displayed sum. This is uniform
in the vector length. The solution obeys
trajectory (6), so the map from real $x_*$
to $\beta_{\rm bare}=\beta_N-2\kappa$ is strictly
increasing with derivative between $398/399$
and $400/399$. Here $\kappa$ is the original
collar slope. Formula (7) gives the required
integrated input to kernels §5, proving running
(3)–(4) for the fit and (3) on any admitted
interval. No absolute summability of the
undivided $\Delta_j$ is inferred.

The normalization conditions can be read from
the actual source polynomial by readings (1)–(2)
with the new composite auxiliary column. That
identity uses the exact contact and holds
after the observed word. The mass coordinate
is fixed by the quarter-turn symmetry of all
the ranks, with the physical **local** Ward
weight and the nonzero determinant condition of
Ward (10). In using four signs §4 we use only
its momentum and blocking argument. On this
mesh we follow Ward §§1, 4 of the common
trajectory. Its localized prescription replaces
the thermal slice formula at distance $1/3$.
Choose the additional lower bound on $n_0$
there. The exceptional sets for the Ward
test are countable by the nonconstant analytic
map just proved and the fixed-regulator result
of Ward §4. This gives the joint fit on the
same full-measure restriction as in common §1
when its further target selection is made.
It supplies no uniform lower bound on the Ward
determinant. The marked estimates, the limit
of the signed normalized functions and their
identification across orders require further
arguments.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
