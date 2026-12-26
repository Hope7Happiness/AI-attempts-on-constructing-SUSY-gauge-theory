# Reflection comparison with higher derivatives and position moments

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **fd3abe3c1c05acbd9baa419137589cbabfffe675**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use in particular §§7.1, 118.3, 120 and 125,
with the ordered adjoint comparison state below.

* [Kernels §§1–5](overlap_order_kernels_dec26.md)
  **2defd13a61842e148cf526e84dd05a93ce149c19**.
* [Integration §§1–6](overlap_order_integration_dec26.md)
  **b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**.
* [Normalization §§1–4](overlap_order_normalization_dec26.md)
  **6b5b14e9c0e6589d5c0e25181db3a5b9460f3299**.
* [Marks §§1–6](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Vacuum §§1–3](overlap_order_vacuum_dec26.md)
  **1ef67351493cd6eb3b4f2c9c4fcc570035972204**.
* [Fields §§1–6](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Plane (1)–(6)](overlap_gram_plane_dec25.md)
  **c278ff8605df25b6f17d1f8dacf7f1de356e0ef6**.
* [Heat (1)–(5)](overlap_gram_heat_dec25.md)
  **811a954fedcb13e86aaf8f6061994c41a71e7e8d**.
* [Pair §§1–3](overlap_gram_pair_dec25.md)
  **f8e37c74f3b0824ec0fa15703b84bb6d34f30b28**.
* [Step (1)–(4)](overlap_gram_step_dec25.md)
  **a5ec21f813f8f210c6b1e30ad582369af11bfd24**.
* [Trajectory (1)–(5)](overlap_gram_trajectory_dec25.md)
  **5c3727ff1185af4b98344a529ba2c0a42b27eb85**.
* [Division (1)–(4)](overlap_gram_division_dec25.md)
  **2b7cb72a53c6974dfa4e8ec8715ca732257c0b6f**.
* [Buffer (1)–(2)](overlap_gram_buffer_dec25.md)
  **14c4ebce9b5a33ac1f97f09c6948b71512718cbf**.
* [Current (1)–(4)](overlap_gram_current_dec25.md)
  **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**.
* [Rotation §§1–4](overlap_occupied_rotation_dec24.md)
  **9b74dea22bc3b6cf0aa8807c834afbf127780494**.
* [Lifts §§1–3](overlap_occupied_lifts_dec24.md)
  **fe1f110e8e3131c4253062172201c54d73afc2d4**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Repair §§1–3](overlap_occupied_repair_dec24.md)
  **675aca93ccc4f06c717cfcd21657901feff34368**.
* [Hierarchy §§2–4](overlap_antiperiodic_hierarchy_dec25.md)
  **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.
* [Products §§4–6](overlap_composite_products_dec25.md)
  **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**.
* [Collisions §§3–5](overlap_composite_collisions_dec25.md)
  **6beabf2969ffbce3f02c11ff3830ccfe1aa00783**.

## 1. The comparison at fixed order

Take the physical trajectory and choices of
vacuum §§1–3, including the four antiperiodic
signs, on a fixed selected period $d$.
The notation $m$ of kernels §1 counts box
convolutions. The comparison mass denoted
by $m$ in plane (1) is $v_N/h^2$ below.
These parameters are independent. The
physical mass is zero throughout.

**Claim.** The comparison estimate of division
(4) holds on the same centered words with
$R\ge D+1$ link derivatives and $P=D-2$
position moments in the integration. In
particular for each finite list of the
grouped words of fields §5 strictly in
a half, with the buffered auxiliary
factors of buffer §1, the limiting
reflected matrix is positive semidefinite
in both parities on this period, whenever
the fixed-level density limits of §4
below are taken. This applies on every
axis for planes of the hierarchy. The
estimate is conditional on the stated
inputs of the packet. It needs neither
a positive operator at each physical
cutoff nor a uniform Ward determinant.

Use the comparison ket of plane (1).
Its finite reflected form is nonnegative
on time-half words by plane (2)–(6).
The extra real seam signs on spatial
links join points in the same time row
and are identical on the paired rows.
Consequently the two crossing channels
of plane §2 and the product of positive
boundary terms in §3 are unchanged.
This argument uses the original Wilson
kernel and the same positive plaquette
weight, before any auxiliary smoothing.

At $y=x_N$ let $u=b=\lceil(\log y)^2\rceil$
be the heat parameter, $t=\tau(y)$ the
link unit. The exact expansion on each
rank is heat (1) and the ordered
comparison of repairs is heat (4).
For its extension set $T=1-H^2/256$
using the Wilson $H$ of heat §1.
On the collar $\|T\|\le q=511/512$.
Follow heat §2 with $q<q_0<q_1<q_2<1$.
The grouping length $k$ there satisfies
$2\sqrt{12}(4k+1)^4 q^k<q_0^k$
at a sufficiently small support rate.
At order $j\le R+2$ at most $j$ blocks
are differentiated, each at fixed cost.
The $n$th replaced power in the two
endpoint sums, including a fixed number
of further moments, costs at most
$$
            C_k(1+n)^{C(P,R)} q_0^n\le C' q_1^n .
$$
This uses the smooth block extension of
rotation §2 and the strict length reserve
of integration §2. It applies on arbitrary
fields. The Cauchy coefficient bounds of
heat §2 on $|z|=q_2$ therefore sum with
ratio $q_1/q_2$. They give $C$ for $|H|$
and its projection factors, and
$C e^{-32u\sqrt{1-q_2}}$ for the heat
excitation tensors. The position weight
and the hit sums are included by decreasing
the length rate.

On a short good support the constant in
each traced term of $u\operatorname{Tr}|H|/2$
is removed and its first variation vanishes
by color. A first derivative at the observed
links uses a second derivative and one
small argument, and orders two through
$R$ have at least two small directions.
The factors $(1+d)^P$ cost only fixed
powers of $1+b$ there. The part of length
greater than $b$ uses a strict length
reserve. Thus heat (2) still costs
$C_A u((1+b)^C t^2+e^{-cb})$. On the
complement keep the actual value.
A group of $m'$ flags sees at most
$C(1+b)^4m'$ such short trace roots.
The factor $\exp(Cu(1+b)^4m')$ is paid
by the startup estimate since
$u(1+b)^4/S_y^2\to0$. The ordered
conjugation of heat §4 uses the two
sums of the heat tensors with their
length reserve. Each difference on a
hybrid sees a changed site. Its bound
on a changed set of size $|S|$ remains
$\exp(C_h |S|e^{-cu})$ by the ordered
simplex series. Repeated signed coordinates
are reduced across the entire comparison
list before decorating, as in integration
§2. The repaired left excitations act
in the same exterior algebra. These
arguments give heat (5) in the present
norms for a fixed power $K_0$ since
$y t^2=S_y^2$ and every fixed power
of $1+b$ is eventually below $S_y$.
No heat formula outside the collar is
required. Keep $e^{v_N B/h^2}$ on the left.

## 2. Removing one pair coordinate for the recursion

Use pair §1. On the short same-type symbol
the constant coordinate $P_3^{\rm sc}$
is scalar because the band at zero has
dimension two in spin and the invariant
color bilinear is unique. Reality and
reflection identify the two coordinates.
This relation holds on the complexified
lists by linear extension. The signed pair
stencil $U$ with its good predicates has
$P_3^{\rm sc}U=1$ and bounded cost at the
chosen exponents. For the projected
symbol after subtracting this multiple of
$U$, $A(0)=0$. Differentiating
$A(p)=Q(p)A(p)Q(-p)^T$ at zero, where
$Q$ is the appropriate band projection of
pair §1, puts the first derivative inside
the two zero bands. Full inversion is
proper and acts on those equal types
by the square of their common chirality
sign. Its action on one derivative is
negative, so $\partial_\mu A(0)=0$ too.

Consequently the transmitted tensor in
pair (1) satisfies integration (10)–(12).
The end on the left has a transpose
in bilinear order. Its reverse absolute
sum with moment is still at most $CL^{5/2}$,
and the right forward sum at difference
order $j\le2$ costs $C L^{-3/2-j}$.
For displacement length $r\le L$ the two
subtractions thus cost $C r^2/L$, and for
$r>L$ use
$$
             C\{L(1+r/L)^P+L+r\}\le C_P L^{-1}(1+r)^P .
$$
The old $P$th moment suffices. The
color transport and signed path exchanges
of pair §2 use the estimates of integration
§5 through $R$. Same types do not contract
within this transfer. The other short
zeros, as well as long and forced bounds,
are those of integration. On the separated
stencil itself use marks §4 for an open
pair of dimension three, including its raw
first action using the third list. At each
child the constant reading has multiplier
$L^{-3}$ up to an error $C_A L^{-4}$.
Thus the transmitted norm of $vU$ is at
most $C_A L |v|$, with scalar coordinate
$Lv$ up to $C_A|v|$. The leading term uses
$L^4(L^{-3/2})^2=L$. The compact zero test
is on the lift. For complex input couplings
the same bounds follow from the absolute
Gaussian quotients and their integrated
errors in integration §§3, 5. The leading
constant is obtained by integrating the
full normalized Gaussian, with the cutoff
deficit in the controlled tails. No
holomorphic extension of an indicator is
used.

Take the enlarged allowance of step (1),
$$
 W_j=w(x_j)+2^{-(N-j)} x_N^{-1}S_{x_N}^{K},
 \qquad w(x_j)=x_{j+1}^{-1/2}\tau(x_j) .
$$
On step (2) the inherited norms are at
most $C W_{s+1}$, and $W_{s+1}\le2W_s$.
All are smaller than $g=x_{s+1}^{-1/2}$
after delay for fixed $K$. This is the
size used in the two trees of integration
§4. Indeed in a contribution containing a
specified inherited type of cost $\eta$,
increase its bound by $\epsilon_*/\eta$
and the other small bounds by $\epsilon_*/g$,
with $\epsilon_*$ a small inverse polynomial
in $1+b+S_y$ as in step §2, $y=x_{s+1}$.
Undoing both increases gives $p g\eta$
for the part with at least one other
small vertex, using the same bound for a
repetition since $\eta\le g$. A forced
input alone has the seed gain. Here $p$
is the scale polynomial of integration,
independent of $K$. This specifies
the use beyond the smaller input radius
of integration §1. Its single-input
estimates are linear in the old cost.
At the first step with no zeros on the
heat residual use instead
$p y^{-1}S_y^{K_0}$. Choose $K$ larger
than $K_0$ plus the polynomial degree
plus two, and then delay. This cost is
below $W_{N-1}/L$. Everything generated
without these inputs uses normalization
(1), below $w(x_s)/L$ after delay.

Let $E'_s$ be the output regular array
before the pair splitting and
$v'_s=P_3^{\rm sc}E'_s$. Put
$\alpha=W_s/L+L|v_{s+1}|$. The wave
fit of normalization §2 has initial
bound $C_A\alpha$ and the same linear
stencil and remainder $p g |z_s|$.
The stencil and both short slope
adjustments have zero same-type reading.
Use disk radius $32 C_w C_A\alpha/h^2$
or its bound from step (2). The real
solution and the analytic estimates on
the full disks follow from normalization
(4)–(6). In the scalar adjustments of
normalization §3 both shifts cost at
most $C\alpha/\tau(x_s)^2$ and their
regular terms cost $C_A\alpha$. A failed
predicate costs at most
$C_{L,h}(1+b)^C\alpha/\tau(x_s)$ before
the flag gain as in step (4), tending
to zero since $W_s\le2x_s^{-1}S_{x_s}^K$.
Thus on the trial disks
$$
 \begin{aligned}
 \|E'_s\|+\|E'_s-v'_sU\|+h^2 |z_s|+\tau(x_s)^2|\Delta_s|
         &\le C(W_s/L+L|v_{s+1}|),\\
 |v'_s-Lv_{s+1}|&\le C(W_s/L+|v_{s+1}|),\\
 \|K'_s\|&\le C_{L,h}e^{-c_L S_y^2}.                               \tag{1}
 \end{aligned}
$$
Here $\Delta_s$ is the inverse coupling shift.
In the second line the remaining wave error
$p g |z_s|$ is below $W_s/L$ by delay.
The constants in the first two lines
precede $L,h$. This proves the extension
of step (3). The separation of $v'_sU$
uses precisely the same masks on both
copies, with no change in the integrated
ket.

## 3. Comparison after division

Apply the simultaneous equations of
trajectory (1), with $v_0=0$ and
$v_{s+1}^{\rm new}=(v_s-(v'_s-Lv_{s+1}))/L$.
In the normalized maximum of trajectory (2)
the regular and exceptional array outputs
on the size-two ball have bounds
$C(L^{-1}+4L^{-1/2})$ plus the exponentially
small exceptional ratio by (1).
The mass output costs at most
$4/L+C(2/\sqrt L+2/L)$ since both adjacent
ratios of $W$ are at most two. Take $L$
and the delay so these bounds are below
$1/64$. For the coupling let
$r_j=x_j/(1+\log x_j)^{30}$ and
$d_s=C_{L,h}W_s/\tau(x_s)^2$. By (1)
this bounds $|\Delta_s|$. We have
$$
 d_s\le C_{L,h}
   \big(S_{x_s}^{-1}+2^{-(N-s)} S_{x_N}^K\big),\qquad
 \max_{j\le N}
 \frac{1}{r_j}\sum_{\substack{0\le s<j\\\mathrm{levels}}}d_s
                  \le 1/64 .                                       \tag{2}
$$
Indeed choose the delay for the first term
to be at most $(r_{s+1}-r_s)/256$. For the
second use $S_{x_{j+1}}^K/S_{x_j}^K\le\sqrt2$,
so its sum up to $j$ is at most
$C_{L,h} S_{x_j}^K$, with uniformly small
ratio to $r_j$ after delay. This permits
large individual shifts at the finest end.

At size at most one apply Cauchy's estimate
on simultaneous complex lines with radius
one, by limits of smaller radii in the
size-two domain. The local array and mass
maps have Lipschitz constant $1/64$ on
the indicated normalized arguments. The
sum of coupling changes has the same
bound by (2). This proves contraction as
in trajectory §2. Use the common supports
and zero extensions of that proof, and
uniform convergence of the derivatives in
each chart through $R$ to identify all
derivatives by integration along segments.
The real solution has positive bare gauge
parameter and real $v_N/h^2$. At the
physical startup the fixed point has
every $v_j=0$ by charge and coincides
with normalization §4.

Write $e_j$ for the normalized maximum
difference at level $j$ as in trajectory
§3. The two maps differ directly only
at levels $N,N-1$. At every common
output the adjacent weight $2^{N-j}$
costs at most two for a neighbor, and
in the coupling sum the ratio is
$2^{s+1-j}\le1$. Thus the maximum of
$2^{N-j}e_j$ is at most the larger of
four and $1/32$ times that maximum.
Including the wave by (1) and Cauchy,
$$
       e_j\le4\,2^{-(N-j)},\qquad
       h^2|\widetilde z_s-z_s|
                         \le C W_s 2^{-(N-s)} .                     \tag{3}
$$
A tilde denotes the comparison integral.
Now remove the **respective** total scalars
$u_j,\widetilde u_j$ before comparing.
Use division §1 with vacuum (1), (9).
Each density after removal is bounded by
$\exp(C(1+x_j)V_j)$. Their difference has
the extra $2^{-(N-j)}$ with an enlarged
constant, by distinguishing one factor
of a regular exponential or one member of
a packing. Their costs at that position
are at most $CV_j W_j 2^{-(N-j)}$.
For the gauge exponential use
$C V_j r_j 2^{-(N-j)}$ there. Both are
absorbed in the stated bound.

Set $A_j=(1+x_j+w_0)V_j$, where $w_0$
is the vacuum constant of (9) there.
The compensated physical vacuum is at
least $\exp(-C A_j)$. For
$2^{-(N-j)}e^{C' A_j}\le1/2$ with
sufficiently large $C'$, its comparison
differs by at most half its value, and
division (2) yields
$$
       \left\|\frac{\mathcal H_j}{\mathcal Z}-
          \frac{\widetilde{\mathcal H}_j}{\widetilde N(1)}
       \right\|_\infty
                     \le 2^{-(N-j)} e^{C'' A_j}.                    \tag{4}
$$
For subsequent histories the variation
of one gauge draw is bounded by
$8\kappa V_l |\widetilde\beta_{l+1}-\beta_{l+1}|$
by differentiating the normalized density
of each of the $4V_l$ bonds, with noise
stiffness $\kappa$ and price in $[0,2]$.
All branch likelihoods at identical inputs
are common. Use (3) and vacuum (10) with
$\rho=2L^{-1/2}$ to telescope the centered
columns from $j$ to $l$ at identical draws.
Their difference costs
$C\rho^{j-l}2^{-(N-j)}$. The sum of the
gauge variations costs $C V_j r_j 2^{-(N-j)}$.
These are the two inputs of division (3)–(4).
For a fixed number of centered auxiliary
rows with bounded norms the resulting
error is $C 2^{-(N-j)}e^{C A_j}$ by the
alternating evaluation bound. The vacuum
division and these estimates are on
complete kets.

## 4. Grouped words in a half

Take the operator conventions of current
§§1–3 and collisions §3. At a reflection
on axis $\mu$ write $S=C\gamma_\mu$
in the chosen spin coordinates. A centered
slot in the multiplicative antilinear map
$\Theta_p$ goes to $\mathrm i S X$ at
the reflected site. A centered covariant
derivative has the sign of its axis and
a clover the product of its two axis signs,
by transporting each directed path and
its inverse. Thus on a type with $k$ slots
the multiplicative spin action has
$\mathrm i^k S^{\otimes k}$. In the
**physical** action on one label remove
one factor $\mathrm i$ for odd $k$ as
in current §1. The remaining factor is
$$
         \mathrm i^{\,k-(k\bmod 2)}
                       =(-1)^{k(k-1)/2}.                            \tag{5}
$$
For example the order of three slots gives
$-S^{\otimes3}$ and a pair $-S^{\otimes2}$
before the spacetime indices act.
All numeric coefficients are conjugated
once. These distinctions also apply to
mixtures with different numbers of slots
in one dimension.

Use the actual laws in vacuum §3 and
the symmetrized placements of hierarchy
§4. For choices such as the first
failing site in marks §2, average the
ordered assignment over the signed
images relative to the root, or distribute
uniformly over eligible sites. The bound
per site in marks §2 applies to every such
assignment. For nonlinear steps average
the kernel identities before substitution.
Every incident parent lies in the recorded
support, so the convex shares cost at
most the unrestricted hit sum. The
unmarked fitted numbers are scalars in
the actual transition. In particular they
do not change with the argument of the
transfer or with the placement of a word.

The band projections exchange under
reflection by lifts §§1–2. The radial
potential in fields (1), the edge
integrals in (3) and the centered
symmetrization in (4) commute with
the signed coordinate action. Use the
right inverse averaged there, in
operator coordinates. The equations
(13)–(14) of fields are equivariant and
determine the columns and matrices
uniquely. Their lifts and inverses thus
intertwine those same actions, with the
profile derivatives transformed on their
own indices. This passes to (21) by
induction on the labels, since the
tests of total Taylor order and the
central site are equivariant. The zero
initial value in (25) is equivariant too.

For a set $I$ let $b_I$ count the odd
labels. If $H_I$ is its coefficient in
the source exponential with variables
on the left, the above intertwining gives
$\Theta_p H_I=\mathrm i^{b_I}H_{R I}$,
where $R I$ denotes the individually
reflected labels in their original order
as in current (1). This holds termwise
under multiplication because the source
signs are real. The scalar subtractions
and lower-dimensional lifts carry the
phase of their full label set. In field
order,
$$
 A_I=\mathrm i^{b_I}(-1)^{b_I(b_I-1)/2}H_I
       =\mathrm i^{b_I\bmod2}H_I,\qquad
 A_{\Theta I}=\mathrm i^{b_I\bmod2}\Theta_p A_I .                    \tag{6}
$$
For the last identity reverse the order
of the labels as well, which costs
$(-1)^{b_I(b_I-1)/2}$. A term with
$k$ actual $X$ slots and coefficient $c$
in $H_I$ therefore reads as
$\mathrm i^{b_I\bmod2-k}c$ on the
ordered centered fields in words (3).
This gives the same half-operator
without changing the normalization of
any stencil. Opposite halves have no
common site for a mixed-profile derivative.
Every such multiple-label counterterm is
zero there. Hence on these halves
$H_{I,J}=(-1)^{b_I b_J}H_I H_J$ and
$A_{I,J}=A_I A_J$. The assertion holds
also when either half has internal
coincidences.

Now take the start $j=\lfloor(\log_L\log x_N)/8\rfloor$.
Use the **same** functions of the links and
slots with the physical columns, finite
subtractions and indicators at that
start on both kets. For a fixed list at
fixed period the operator sum before
evaluation costs at most $e^{C V_j}$
by marks §6. This applies to the combined
list with the reflected labels. By the
support bound of marks §2 the new
stencils fit their own halves for large
$N$. For the auxiliary words increase
the one-step range $b_1$ of buffer §2
to include the $m$ boxes, all paths
of total length at most $2m(L-1)$,
the patches of side at most $(2J+6)L+2$
of the predictor, and the fixed repair
windows, clipping, tree and dependence
ranges. Use an integer $B$ with
$LB-b_1\ge B+2$ exceeding twice each
same-level independence range.
Conditional on finer links, the two
enlarged regions see independent
instructions by repair §1, the site
choices on separated sets are independent
and unused bonds integrate to one.
This gives the exact pullback identity
of buffer (1) for the two entire halves,
with one draw on overlapping reads
within a half. Signed axis permutations
preserve the law by vacuum §3. For axes
other than time use the proper interchange
with time and reversal of a further axis
in hierarchy §4. All four seams agree,
so this transports the time-channel
factorization without a change of measure.

By (6) and plane (2) the comparison matrix
is positive semidefinite. For the physical
one the entrywise difference at this
start is bounded by
$$
            C\,2^{-(N-j)} e^{C A_j}.
$$
Indeed use (4) and the history and column
bounds following it. The additional
operator cost $e^{C V_j}$ is included by
increasing $C$. At fixed $d$ one has
$V_j\le V_0\sqrt{\log x_N}$ and
$x_j\le x+C_L\log\log x_N$, so
$A_j/(N-j)\to0$. Finally replace the
physical retained start by the microscopic
one at a fixed auxiliary observing level
$s<j$. In the density argument the arrays
at $s$ change by at most $C L^{-(j-1-s)/20}$
by marks §§5–6. The scalar remainder there
has the bound of marks (13), and the
subtractions still pending below $s$
are a finite sum with the common-level
difference bound of marks §6. Absolute
packing sums and (4)'s physical density
bound at $s$ give total cost
$C_{d,s}L^{-(j-1-s)/20}$ at each fixed
coefficient. The limit of the comparison
is therefore the actual limiting physical
matrix. This proves the claim, leaving
the existence and the uniform volume
bound of those limits to the density
and cell arguments.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
