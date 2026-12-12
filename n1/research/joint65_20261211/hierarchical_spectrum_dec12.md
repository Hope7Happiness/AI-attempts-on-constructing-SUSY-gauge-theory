# Two-sided estimates on every transported terminal spinor

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14, C15 and C18. Input main **e2c0e78b887cf0c8b8591b9bfafae6c57f13b829**.
[Ordered block estimate](blocked_curl_dec12.md) **e659ddde22728557566a1fc67766fb99e02210ac**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.

## 1. Physical terminal rows

Use the [original thermal laws](thermal_mass_response_dec12.md),
$N=32b$, $b=3^j$, $V=N^4$, $\beta/\log N$ in a compact positive
interval, and $\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$.
Take $m$ in a fixed compact $J\subset(-1,\infty)$ on Wilson and
$0\le m\le1$ on overlap. Each route uses its own mass, seam,
spatial spin basis, integration weight and Majorana orientation.
For [Wilson](wilson/inputs/04_exact_blocking.md) and
[overlap](../overlap_adjoint_20261205/uv20_exact_blocking.md)
write $Q_b$ for the **composed** ternary transport coisometry.
Its $r=12\cdot32^4$ rows have the actual hierarchical paths and
the original physical mean is $b^{-1/2}Q_b\lambda$. Thus for a
terminal spinor $u$ and $v=Q_b^*u$, at each site of a terminal
cell $X$ the column value is $b^{-2}$ times the adjoint parallel
transport of $u(X)$ from the cell root. In particular

$$
 \|v\|=\|u\|,\qquad |v(x)|\le b^{-2}\|u\| .
$$

Write $D_W(0)$ for the Wilson operator at mass zero and $D$ for
the November massless half overlap on its collar. The operator
$D_m$ denotes $D_W(m)$ and $m+(1-m)D$, respectively. Define
$D_0$ by the corresponding mass-zero choice. With constants
$c,C>0$, outside one event specified below, **simultaneously
for every** $u$,

$$
 \boxed{
 c\frac{\log\beta}{\beta}\|u\|^2
 \ \le\ \|D_m Q_b^* u\|^2,\qquad
 \|D_0 Q_b^*u\|^2
 \ \le\ C\left(\frac{\eta}{\beta}\right)^{1/5}\|u\|^2 .}             \tag{1}
$$

This bounds both ends of the restricted quadratic form, with no
choice of spin, color or cell before inspecting the field.
For every $A>0$ the excluded event $\mathcal B$ can be chosen
independent of the allowed mass, with

$$
 \frac1{Z_m}\int_{\mathcal B} C(u')\,d\mu_\beta\le e^{-A V\eta}
 \quad (0<u'\le\eta^{1/4}) .                                         \tag{2}
$$

Here $C(u')$ is the [clipped Majorana product (5)](thermal_mass_response_dec12.md).
The same exception can be used for the [entire mixed-stop
estimate (1)](mixed_stop_exclusion_dec12.md) at each fixed
polynomial weight exponent by increasing the constants.
In particular the result holds in the ordinary overlap vacuum
and its zero-mass top law up to exponentially small probability.
For Wilson the exception is an absolute integral in signed
vacuum units.

In the translation-invariant overlap vacuum there is a further
improvement over the [energy-only exponents](../overlap_adjoint_20261205/carry_loop_filling.md),

$$
 \boxed{\mathbb E_m\|D Q_b^*\|_{\rm op}^2
                     \le C_r(\eta/\beta)^{1/4}.}                      \tag{3}
$$

The constants use the fixed physical resolution. We will also
record the distinction between (1) and an inverse estimate
on the actual retained operator.

## 2. Two directions at each of many levels

Use axes numbered by position in each route's increasing-coordinate
tree. At a ternary side $R$ dividing $b$, a parent of side $R$
has children of side $h=R/3$. Take $d$ the least ternary power
at least $C_0\log\beta$, with a fixed large $C_0$ specified in
§4. Use the levels

$$
 d^{12}\le R\le\eta^{-1/6}.                                           \tag{4}
$$

For sufficiently large cutoff their number lies between
$c\log\beta$ and $C\log\beta$, since
$\log(\eta^{-1/6})=(\log\beta)/72+O(\log\log\beta)$.
For each level choose **all** triples of integers $y,z,t$ with

$$
 0\le y,t<h,\qquad h\le z<2h,\qquad
 y,z,t\bmod d\ \in[d/3,2d/3).
$$

There are $(h/3)^3$ choices. In local parent coordinates take
the two edges

$$
 (h-1,y,z,t)\to(h,y,z,t),\qquad
 (y,h-1,z,t)\to(y,h,z,t).                                            \tag{5}
$$

All selected endpoints are distinct across the triples, parents
and levels. An edge changes just its selected axis across the
$h$ boundary. The other coordinates are interior modulo $d$.
The boundary coordinate is divisible by $h$ but not by $3h$,
which determines the level.

Construct a based fundamental loop for each edge by following
the hierarchical path in this parent to the initial point,
traversing the edge and reversing the hierarchical path to its
final point. Call their holonomies $U_1,U_2$ and their fine
integer currents $J_1,J_2$. A common prefix above this parent
has canceled. Each loop consists of two monotone paths with
the same endpoints and lengths at most $4R$. The path to the
final point of the first edge starts with the first $h$ edges
of the first coordinate ray from the root. Its competing path
starts with $h$ steps along the **third** axis. The second
loop has the second coordinate ray instead of the first.
Consequently each of these two length-$h$ rays occurs exactly
once in only its own loop. For real $\xi_1,\xi_2$,

$$
 \|\xi_1 J_1+\xi_2 J_2\|^2\ge h(\xi_1^2+\xi_2^2).                     \tag{6}
$$

Write $U_i=q_{0,i}1-i\boldsymbol q_i\cdot\boldsymbol\sigma$ and
$Y_i=\sqrt{\beta/R}\,\boldsymbol q_i$. Let $f(Y_1,Y_2)$ be the
square of the smaller of one and the least singular value of
the real three-by-two matrix with these columns. This is
invariant under simultaneous rotation, bounded by one and
two-Lipschitz in the Euclidean entries. At each fixed triple
and level we claim that, outside the event of (2), in **each**
terminal cell,

$$
 \frac{R^4}{b^4}\sum_{\mathrm{parents\ in\ the\ cell}} f(Y_1,Y_2)
 \ge c_1>0.                                                          \tag{7}
$$

Here $c_1$ is independent of the triple and level.

The [bounded test proof §§3–5](blocked_curl_dec12.md) applies
uniformly to this pair of growing fine paths with $R$-spaced
roots. We give the changes since these are not bounded words
in straight coarse edges. In the dyadic strip construction each
monotone path has at most $Cs$ edges within distance $Cs$ of
any point, by telescoping its coordinate increments there.
The last translated filling sorts each path in at most $CR^2$
swaps. The same expected multiplicity norm $C\sqrt R$ results.
Thus the enlarged boxes of radius $CR$, the noncommutative
chord bound (7) of that proof and its linear operator bound
(8) hold with absolute constants. A local filling is obtained
by sorting. The chart expansion still costs $C R^{3/2}/\ell$
per vector with $\ell=\lfloor\beta^{1/12}\rfloor$ since the
length is at most $8R$. In the comparison on the retained list
the projection difference still has rank at most $CV/\ell$.
Use the finite periodic Gaussian means directly, without the
straight-edge asymptotic (3) of that proof.

If $w_i$ fills the fine loop $i$, the per-color covariance
has entries $w_i^T P w_j/R$ for the fine periodic curl
projection $P$. Its norm is bounded by the linear filling bound.
It is at least $1/48$ times the identity. Indeed $J_i=B^*w_i$
for the fine curl $B$, $\|B\|^2\le16$ by its Fourier symbol
and $B^*=B^*P$. Apply (6). Thus the Gaussian mean of $f$ has
a positive lower bound. One can multiply a standard three-by-two
Gaussian by the covariance square root on the right. On a fixed
open ball around the first two unit columns its least singular
value after multiplication is bounded below by a positive constant.

Apply the centered exponential estimate (9) of the block proof
to the test $f/2$ with weights the indicator of one terminal
cell. Its fraction of the coarse sites is $32^{-4}$. Hence
the claimed mean bound follows from that proof's clipped tail
bound since $R^2\sqrt\eta\le\eta^{1/6}\to0$, with the fixed
factor $32^4$ allowed. There are at most $C32^4(1+\log\beta)
\eta^{-1/2}$ choices of cell, level and triple. Their union is
absorbed in (2). This proves (7) simultaneously.

## 3. The jumps in every spin and color direction

Let $T_i$ denote the actual forward adjoint shift with its spin
sign, as in the [November Wilson frame, lines 21–53](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L53).
For each selected edge $(x,i)$ the discrepancy
$(1-T_i)v(x)$ has norm $b^{-2}$ times the norm of
$(1-\operatorname{Ad}U_i)$ acting on the terminal spinor
transported to that parent, up to replacing $U_i$ by its
inverse. Both loops use the same parent frame. For real color
vectors $\boldsymbol q_i$ and any complex color vector $a$,

$$
 \begin{aligned}
 \sum_{i=1,2\ \mathrm{loops}}|(1-\operatorname{Ad}U_i)a|^2
 &=4\sum_{i=1,2\ \mathrm{loops}}
     (|\boldsymbol q_i|^2|a|^2-|\boldsymbol q_i^T a|^2)\\
 &\ge4(R/\beta) f(Y_1,Y_2)|a|^2 .
 \end{aligned}
$$

The adjoint action is a rotation through twice the fundamental
angle. The difference of the trace of the color Gram operator
and its largest eigenvalue is its second eigenvalue, the
squared smaller singular value before clipping. The inequality
therefore holds on each spin component. At one level in one
cell, summing the two edges over parents and all triples gives
at least

$$
 \frac{4R}{\beta b^4}\,c_1\,\frac{b^4}{R^4}
          \left(\frac{R}{9}\right)^3 |u(X)|^2
   =\frac{4c_1}{729\beta}|u(X)|^2 .
$$

Summing the levels and cells gives

$$
 \sum_{(x,i)\ \mathrm{selected\ edges}} |(1-T_i)v(x)|^2
 \ge c\,\frac{\log\beta}{\beta}\|u\|^2 .                               \tag{8}
$$

## 4. Restricting to the two endpoints

Let $P_{\rm end}$ project onto all endpoints in (5). For
each selected edge the transverse coordinates are at least
$d/3-1$ from the boundary of their length-$d$ intervals.
Even within distance $d/10+4$, a unit step in any of the
three directions transverse to that edge stays in a single
side-$d$ cell. At the initial endpoint the backward step along
the edge axis, and at the final endpoint the forward step,
also stay in a side-$d$ cell. This is where divisibility by $d$
and the interior restrictions were used.

Let $\mathcal S$ be all plaquettes within distance $20d$ of
these endpoints. Each family of endpoints lies on coordinate
hyperplanes spaced by $R$. Enlarging to the entire hyperplanes
and summing over levels gives $|\mathcal S|\le C V d^{-11}$
by (4). Uniformly outside an exception as in (2),

$$
 \beta\sum_{f\in\mathcal S\ \mathrm{faces}} E_f
    \le C (|\mathcal S|+V\eta)\le C V d^{-11}.                         \tag{9}
$$

For details, use the unit-face exponential tilt of [the
electric input (6)](electric_thermal_law_dec12.md), now retaining
only this deterministic mask with a small fixed positive
coefficient. Translation of the box partition gives the same
fraction for every member of the mask. A bad box spends at
most a quarter of the action. For the good-box estimate use
the single-face error (3) of [the chart proof](creutz_response_dec12.md).
The scaled tilt costs $C/\ell$ per present face in addition
to a bounded positive quadratic tilt on its three Gaussian
entries. This tilted matrix has norm less than $1/2$ after
fixing the small coefficient and rank at most $3|\mathcal S|$,
since the internal curls are projections up to the common
precision factor. The log determinant thus costs
$C|\mathcal S|$, including all orientations. The same-mass
and chart comparisons cost $CV\eta$ in log, also for
$C(u')$ in (2). The resulting exponential Markov bound gives
(9) for any required exclusion exponent. Here
$\eta d^{11}\to0$.

For a unit difference $(1-T_j^{\pm1})v(y)$ staying within
a side-$d$ cell the two paths share the prefix to that cell.
Sorting the residual monotone paths takes at most $C d^2$
interchanges. Thus the difference norm is at most
$C b^{-2}\|u\|d^2$ times the maximum fundamental chord
in that cell. For a backward step use the forward discrepancy
at the neighboring site transported back. For the transverse
steps within $d/10+4$ and the two other steps specified above,
each such cell is within the enlargement used in (9). Bound
the maximum squared chord by the sum of the squared chords
there. Each face occurs in at most $C d^4$ of the resulting
sums over **distinct** sites and a bounded list of directions
and offsets. Their total squared discrepancy is bounded by

$$
 C b^{-4}\|u\|^2 d^8 \sum_{f\in\mathcal S\ \mathrm{faces}} E_f
                   \le \frac{C}{\beta d^3}\|u\|^2,                   \tag{10}
$$

since $V/b^4=32^4$. In a neighborhood assigned to two endpoints
of the same axis choose that axis once. Neighborhoods of
different selected axes cannot intersect within $d/10+4$,
since a transverse coordinate is interior modulo $d$ whereas
an interface has coordinate zero modulo $d$. These facts
also hold on the periodic grid.

In the [Wilson frame](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L39-L52)
let $P_i^\pm=(1\pm\gamma_i)/2$ be the two spin projections
and use

$$
 \mathrm{inc}_i=P_i^-(1-T_i)+P_i^+(1-T_i^*),\qquad
 D_W(m)=m+\sum_{i\ \mathrm{axes}}\mathrm{inc}_i .
$$

On the selected pair of endpoints keep $m v$ and only
$P_i^-(1-T_i)v$ on the initial site, $P_i^+(1-T_i^*)v$
on the final site. The deleted terms over all endpoints
have squared norm at most (10) times a fixed constant.
The squared norm of the two retained derivative terms sums
to $|(1-T_i)v(x)|^2$, by unitary transport and orthogonality
of the spin projections. On either site, the two projected
values before taking the difference have identical norms,
since color transport is unitary and the terminal spinor is
the same. Thus the cross term with the mass is $m$ times the
squared norm of that difference. The pair contributes exactly

$$
 m^2(|v(x)|^2+|v(x+\hat i)|^2)+(1+m)|(1-T_i)v(x)|^2 .
$$

Use (8), (10), $\inf_{m\in J}(1+m)>0$ and the reverse triangle
inequality. This proves

$$
 \|P_{\rm end}D_W(m)v\|^2
                 \ge c_J (\log\beta)\|u\|^2/\beta.                   \tag{11}
$$

The same algebra at zero mass in the spin basis of the overlap
route gives (11) for $H_0+1=\sum_{i\ \mathrm{axes}}\mathrm{inc}_i$
on that route's own fields.

## 5. Passing the lower bound through the polar factor

For overlap use $X=(H_0H_0^*)^{1/2}$ in this section, distinct
from a cell label. The [collar bound and polar identity](../overlap_adjoint_20261205/plaquette_low_mode_count.md)
give $1/2\le X^2\le49$ in operator order and

$$
 H_0+1=2 X D+(1-X),\qquad
 1-X=(1+X)^{-1}(1-X^2).                                               \tag{12}
$$

This uses the [November half overlap, lines 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63).
We localize the second term of (12). Each one-direction
operator satisfies
$\mathrm{inc}_j\mathrm{inc}_j^*=\mathrm{inc}_j+\mathrm{inc}_j^*$.
Consequently

$$
 X^2-1=
 \sum_{\substack{j\ne k\\\mathrm{ordered\ axis\ pairs}}}
       \mathrm{inc}_j\mathrm{inc}_k^* .
$$

At a site within $d/10$ of an endpoint at least one direction
of each product is transverse. Expand into constant spin matrices
times two differences. If the rightmost difference is transverse,
(10) applies to it at the site and its neighbors. Otherwise
interchange only the two shift differences, preserving spin order.
Their commutator is the difference of two unitary paths around
one elementary plaquette and costs at most
$C b^{-2}\|u\|\sqrt{E_f}$. Spin-seam signs have unit plaquette
product. Thus for $P_{\rm near}$ the projection on the union
of these neighborhoods,

$$
 \|P_{\rm near}(1-X^2)v\|^2
       \le C\|u\|^2/(\beta d^3) .                                    \tag{13}
$$

Here the sum over sites of the commutator losses uses (9)
with bounded multiplicity. All other losses use (10), with
at most a fixed number of shifts per site.

Approximate $x\mapsto(1+\sqrt{x})^{-1}$ on $[1/2,49]$ by the
Taylor polynomial about $25$ of degree $\lfloor d/25\rfloor$.
The function is analytic on the closed disk of radius $99/4$
about $25$ using the positive branch. On the real interval
the Taylor ratio is at most $98/99$. Cauchy's estimate gives
uniform error $C(98/99)^{\lfloor d/25\rfloor}$, at most
$\beta^{-2}$ by fixing $C_0$ large in §2. The polynomial in
$X^2$ has bounded norm and range at most $2\lfloor d/25\rfloor$.
Its product on the left by $P_{\rm end}$ is unchanged by
inserting $P_{\rm near}$ on the right. Since $\|1-X^2\|\le48$,
(12)–(13) now imply

$$
 \|P_{\rm end}(1-X)v\|
   \le C[(\beta d^3)^{-1/2}+\beta^{-2}]\|u\|.
$$

The lower bound for $P_{\rm end}(H_0+1)v$ from (11) and
$\|2X\|\le14$ give (1)'s lower estimate for $D$.
For $0\le m\le1$ the circle identity gives
$D_m^*D_m=m^2+(1-m^2)D^*D\ge D^*D$. No inverse of $D$ was used.

## 6. Upper bound from the intermediate gauge energy

For a ternary divisor $R$ of $b$ use the actual ordered link
products at that width. Let $E_R$ be the sum of fundamental
half-trace deficits on all $6V_R$ elementary faces of that
grid, $V_R=V/R^4$, and let $E=E_1$. Denote the normalized
total row gradient by

$$
 \mathcal E_b=\frac1r\sum_{i\ \mathrm{axes}}
                      \|(1-T_i)Q_b^*\|_{\rm HS}^2 .
$$

For the remaining ternary steps write $\mathcal E_{b/R}^{(R)}$
for the same quantity starting with the width-$R$ links and
their induced spin shifts. For every field,

$$
 \begin{aligned}
 \mathcal E_b
 &\le C R^5 E/V+\frac{2}{R}\mathcal E_{b/R}^{(R)},\\
 \mathcal E_{b/R}^{(R)}
 &\le C\left[\frac{R}{b}
            +\left(\frac{E_R}{V_R}\right)^{1/5}\right].               \tag{14}
 \end{aligned}
$$

For the first inequality use $Q_b^*=Q_R^*(Q_{b/R}^{(R)})^*$
by the actual composition. An edge internal to a side-$R$ cell
compares its two path transports within that cell. At an edge
crossing to the adjoining cell, insert and subtract the straight
coarse shift between its two roots followed by the path to the
final endpoint. The two paths compared in this error start at
one root and reach the same fine site, following monotone words
of length at most $5R$. They have equal spin signs in the common
lift through any periodic cut. By [the strip estimate §3](blocked_curl_dec12.md)
and the adjoint chord bound, the squared error after the
normalized column trace is at most
$C R/V$ times the sum of fine deficits within distance $CR$
of the cell. There are at most $C R^4$ such edges per cell and
bounded overlap between enlarged cells, giving the first term.
The other term is the coarse discrepancy transported unitarily
and multiplied by $R^{-2}$. Each coarse edge occurs $R^3$ times,
yielding $R^{-1}$ after squaring, and the bound on the square
of a sum provides the factor two.

For the second inequality apply the [geometric carry estimate](../overlap_adjoint_20261205/carry_loop_filling.md)
to the ordered coarse links. Its gradient proof needs no
admissibility of those products. At each ternary side $s$
on that lattice, at most $C s^3$ inter-child edges per
side-$s$ parent have that smallest common parent. The unitary
bound costs $C/s$ per level. The strip estimate costs
$C s^4 E_R/V_R$ by the same local counting. Summing the
smaller of these bounds over ternary sides gives the power
$1/5$. Different terminal cells contribute $C R/b$ by
orthogonal row supports.

Take $R$ the largest ternary side at most $\eta^{-1/4}$. By
the [ordered exponential estimate (9)](blocked_curl_dec12.md)
and its exceptional bound, outside (2),

$$
 E/V\le C/\beta,\qquad E_R/V_R\le C R/\beta .
$$

Use the six face orientations at both widths, with unit
weights and bounded Gaussian center. At the larger width we
need only $R^2\sqrt\eta\le1$, and (9) is uniform at that
endpoint. Therefore

$$
 \mathcal E_b\le C\left[R^5/\beta+1/b+R^{-4/5}\beta^{-1/5}\right]
             \le C(\eta/\beta)^{1/5}.                                \tag{15}
$$

The first term is absorbed since $R\le\beta^{1/48}$ and
$\eta\ge\beta^{-1/12}$. The union of all exceptional estimates
in §§2–6 satisfies (2) on enlarging the exponents in the
individual bounds. They use the same clipped comparison, so
the [mixed word counting](mixed_stop_exclusion_dec12.md)
applies after the union.

The Wilson directional identity
$\mathrm{inc}_i^*\mathrm{inc}_i=(1-T_i)^*(1-T_i)$ yields
$\|D_W(0)Q_b^*\|_{\rm HS}^2\le4r\mathcal E_b$ by Cauchy–Schwarz.
For overlap, lift a chiral orthonormal basis of the terminal
space. Each column $v$ still has chirality $\epsilon=\pm1$.
For $H=\mathrm{chir}\,H_0$, the [spectral projection
calculation](../overlap_adjoint_20261205/terminal_row_spectrum.md)
gives

$$
 \|Dv\|^2=\|\mathbf1_{\{\epsilon H>0\}}v\|^2
 \le(1+1/\sqrt2)^{-2}\|(H_0+1)v\|^2 .
$$

Indeed $\|Dv\|=\|(\epsilon+\operatorname{sign} H)v\|/2$ and
$|H|\ge1/\sqrt2$. Summing the columns gives the same upper
bound with the additional displayed factor. The operator norm
is bounded by the Hilbert–Schmidt norm, with $r$ fixed.
This proves the remaining part of (1).

## 7. Translation-invariant vacuum improvement

For this section take $R$ the largest ternary side at most
$\eta^{-1/3}$. The sparse estimate at (9) of the block proof
was for smaller widths. We need only the mean of one square
in the overlap vacuum here. We give the dense version with
all fine translates. Let $S$ denote the sum of $\beta E_\square$
over all fine translates of an $R$ by $R$ square in a single
plane. For a small fixed $c>0$,

$$
 \frac1V\log \mathbb E_m \exp(c S/R^4)
                    \le C(\eta+1/R^3) .                              \tag{16}
$$

We verify the width dependence directly using [the rectangle
argument (5)–(7)](creutz_response_dec12.md). Its periodic
quadratic mean per site is at most $CR$ by decomposing into
the four sides. Each side has a squared Fourier sum in its
longitudinal direction with mean $R$, and the three transverse
directions give a bounded mean inverse Laplacian with the full
zero mode omitted. The linear filling map on all translates
has norm at most $R^2$. Each retained square has deficit at
most $R^2$ times the sum of its face deficits by telescoping.
Each face is used at most $R^2$ times, so the exponent spends
at most a quarter of the action in each bad box and on the
outside shell for small $c$. Translation of the charts retains
a fraction $1-O(R/\ell)$ before Jensen.

On a good box the scaled chord error is at most $C R^2/\ell$
since the path length is $4R$. This gives an upper bound on
$\beta E_\square$ by a constant times the squared linearized
scaled curl sum plus $C R^4/\ell^2$. The constant part after
the tilt costs $C V/\ell^2$. The Gaussian quadratic matrix
has norm $Cc$ after the tilt. Its trace is at most
$C V c(R^{-3}+\ell^{-1})$: before the factor $c/R^4$, the
periodic trace is bounded by $CVR$ and the projection rank
cost is at most $C V R^4/\ell$. The retained periodic trace
is bounded by the full one by positivity, and the precision
and retained-fraction corrections stay bounded.
The log determinant is at most a fixed multiple of this
tilted trace by reducing $c$. The chart and same-mass
comparisons cost $C V\eta$. These estimates apply throughout
$R\le\eta^{-1/3}$, since $R/\ell\to0$ and the good-chart
link log bound times $R$ tends to zero. They prove (16).

Jensen, positivity and translation invariance imply the mean
bound $C R/\beta$ for every elementary plaquette of the
width-$R$ grid, since $R^3\eta\le1$. The mean version of the
second line of (14) is now at most
$C[R/b+(R/\beta)^{1/4}]$. Indeed the two monotone paths on
any level $s$ can be joined by at most $Cs^2$ plaquette
interchanges. Squaring and taking expectations costs at most
$C s^4 R/\beta$ per marked edge including repetitions. Its
fraction at that level is at most $C/s$. Summing
$\min(C/s,Cs^3 R/\beta)$ gives the claim. Consequently

$$
 \mathbb E_m\mathcal E_b\le
 C\left[R^5/\beta+1/b+R^{-3/4}\beta^{-1/4}\right]
       \le C(\eta/\beta)^{1/4}.
$$

The elementary fine mean bound here is from the [thermal law
(3)](electric_thermal_law_dec12.md). The last inequality uses
$R\le\beta^{1/36}$. Apply the column estimate in §6 to obtain
(3). This improvement is stated for the vacuum. The anchored
top density need not be invariant under fine translations.

## 8. Direct compression and low modes

For Wilson the real part of $D_W(0)$ is half the sum of the
squared covariant differences. By (8) the direct compression
has real part at least $c(\log\beta)/\beta$ times the identity.
Adding the scalar $m$ therefore preserves half this lower
bound for $m\ge-M/\beta$ in $J$ at any fixed $M$ for
sufficiently large $N$. On overlap $\operatorname{Re}D=D^*D$
by the [circle relation](../overlap_adjoint_20261205/spectral_mass.md).
Thus for $m+(1-m)D$ the same lower bound follows from (1)
at $m=0$ and interpolation to the identity. In those ranges,

$$
 \boxed{\|(Q_b D_m Q_b^*)^{-1}\|\le C\beta/\log\beta .}                \tag{17}
$$

For the full mass range of (1) let $\Pi_t$ be the right singular
projection of $D_m$ through threshold $t$, with zero included.
Since $\|D_m\|\le C_J$, (1) and the spectral theorem give

$$
 Q_b\Pi_t Q_b^*\le (1-c'\log\beta/\beta)\,1_r
        \quad\text{if}\quad t^2\le c(\log\beta)/(2\beta).
$$

In the other direction at mass zero,
$1_r-Q_b\Pi_t Q_b^*\le C(\eta/\beta)^{1/5}t^{-2}1_r$ for $t>0$.
These are bounds on the singular subspaces seen by the rows.
In (17) the inverse is taken **after direct compression**.
The [integrated top-word criterion](../overlap_adjoint_20261205/terminal_spectral_probability.md)
instead involves a Schur operator, which includes the
complement. The estimate gives no lower bound on the probability
that this latter operator has a uniform gap. Physical source
normalization and the critical Wilson trajectory remain open.

[Finite checks](check_hierarchical_spectrum_dec12.py) test the
paths, spin projections, two-axis polar expansion and width powers.
The uniform estimates use the arguments above.
