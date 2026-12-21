# Signed propagation to a power distance from the Wilson one-loop mass

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08.5, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **3f27618e2d8f1de1a9e457dcd4ff264ff351fea7**.

Use [the moving phase (1)–(4)](wilson_moving_phase_dec21.md)
at **676c7df460be8fa6c9188a029803227512cbdc2d**. On every sufficiently
large integer side $N$ keep $\beta=4/g^2$ with $\beta/\log N$
in a compact positive interval, all periodic gauge links,
the original negative Majorana exponent, divisor $\operatorname{Pf}(C)$
and each real spin choice $\eta$. Write $Z_\eta=I^\eta[1]$
for the original signed vacuum and $Z_4$ for all-antiperiodic spin.
With $\alpha_*=2G_0+4I_W$ of [spatial symbol](wilson_spatial_symbol_dec19.md)
take
$$
 \epsilon=\beta^{-1/10^9},\qquad
 m=-u,\quad (\alpha_*+\epsilon)g^2\le u\le\beta^{-9/10},
 \qquad s=u-\alpha_*g^2,\quad \theta=s-\epsilon g^2/4 .
$$

## 1. Original signed bounds

Let $P$ be any product of $k$ true-link polynomials of supremum
at most one, degree bounded by a fixed power of $\beta$ and each
supported in a cube of radius at most $\lceil\beta^2\rceil$.
For deterministic rows $v_i$ of absolute coefficient sums
$\|v_i\|_1$, let $D$ be the minimum over pairings of the sum
of the maximum cyclic coordinate distances between paired
supports, minimized on each pair of sets. Use $D=0$ for no rows.
For any fixed $\delta>0$,
$$
 \boxed{\begin{aligned}
 0&\le 1-Z_\eta/Z_4\le e^{-N(s-\epsilon g^2/2)},\\
 \frac1{Z_\eta}\left|I^\eta\!\left[P
           \prod_{i=1}^{2h}\lambda(v_i)\right]\right|
 &\le 2(C\beta^{11})^h e^{\delta k-\theta D}
                            \prod_{i=1}^{2h}\|v_i\|_1
                       &&(0\le h\le\beta^{1/4}).
 \end{aligned}}                                                       \tag{1}
$$
For fixed $h$ one may replace $(C\beta^{11})^h$ by
$C_h(\beta/\epsilon)^{2h}$. For arbitrary $h$ use the second
line with $\theta$ replaced by $1/\lceil\beta^{8/5}\rceil$.
Odd words vanish. The second bound includes coincident rows
and arbitrary overlap of the polynomial supports.

## 2. Good rows and the additive loss in the exponent

Use the common labels of [spatial cuts §1](wilson_spatial_cuts_dec19.md).
Keep the row test and compression of
[spatial decay §1](wilson_spatial_decay_dec19.md), now with
$$
 S=\left\lceil\frac{4096\ell}{\epsilon g^2}\right\rceil,\qquad
          \omega=s-\epsilon g^2/8,\qquad
                            R_1=\lceil\beta^{8/5}\rceil .
$$
A row at $x$ is good if every cell whose recorded enlargement
meets the cube of radius $S+3$ about $x$ has no active pair.
Use the enlargement in moving form (1) for the entire record,
including coordinates outside the defining cell. On a good
cube $Q$ vanishes in all slots meeting that cube.

For a unit column supported in the radius-$S$ cube put
$v=\|H_{-u}z\|$. If $v<s$, (1) of moving phase gives
$$
 u-v\le (64/\epsilon)^2(u+v)^2+(\alpha_*+\epsilon/32)g^2,
 \qquad
 \frac{\epsilon^{-2}u^2}{\epsilon g^2}
                       \le \tfrac14\epsilon^{-3}\beta^{-4/5}\to0.
$$
It follows that $v\ge s-\epsilon g^2/16$, including $v\ge s$.
Compress $H_{-u}^2+t^2 1$ with $\Pi$ onto the radius-$S$ cube
as in spatial decay (3), obtaining $T$. For a coordinate tilt
of either sign of magnitude $\omega$, the same two Wilson
hopping projections as in (4) there give
$$
 \operatorname{Re}\langle z,T_\omega z\rangle
 \ge (s-\epsilon g^2/16-\cosh\omega+1)^2-\sinh^2\omega+t^2
 \ge c s\epsilon g^2+t^2 .                                          \tag{2}
$$
Indeed before the hyperbolic corrections the difference of squares
is $(\epsilon g^2/16)(2s-3\epsilon g^2/16)$. The corrections are
bounded by $C s^3=o(s\epsilon g^2)$, uniformly. Thus the exact
local left inverse $\Pi T^{-1}\Pi(H_{-u}-\mathrm i t)J^{-1}$
has entries of modulus at most
$$
           C(\beta/\epsilon)^2 (1+t)^{-1}e^{-\omega d(x,y)}
$$
in its central row, by choosing the coordinate of greatest
cyclic displacement $d(x,y)$.

For $0\le t\le\beta^{20}$ replace $T^{-1}$ by the polynomial
of spatial decay §1 with lower endpoint $c\epsilon/\beta$
on the scaled square root and index $\lceil\beta^{6/5}\rceil$.
Its error in inverse norm is at most
$$
 C(\beta/\epsilon)^2 e^{-c\epsilon\beta^{1/5}}/(1+t)^2
             \le\beta^{-200}e^{-s(S+2)}/(1+t)^2
$$
since $s(S+2)\le C\ell\beta^{1/10}/\epsilon$. The polynomial
is bounded by $C(1+\lceil\beta^{6/5}\rceil)^2$ before scaling
on the **entire** square interval by the Markov derivative
bound. Its support stays in the compressed box with a two-step
extension. Use its row in $Q_*$, and take the global polynomial
of moving phase §3 on every bad row. For
$D_*=1-Q_* B^\eta(t)$ and $0\le l\le d(x,y)$, good rows obey
$$
 \boxed{\qquad e^{\theta l}|(Q_*)_{xy}|
                \le \frac{C(\beta/\epsilon)^2}{1+t},\qquad
             e^{\theta l}|(D_*)_{xy}|\le\beta^{-100} .\qquad}        \tag{3}
$$
Inside the compression the residual uses only the polynomial
error. Outside it is supported within two steps and costs at
most $C(\beta/\epsilon)^2 e^{-\omega(S-1)}$ plus the error
times $C(1+t)^2$. The spare exponential is bounded by
$e^{-(\omega-\theta) S}\le e^{-512\ell}$.
The inequalities without tilt hold also on the bad rows.
For $t>\beta^{20}$ use the onsite $Q_*=(\mathrm i t)^{-1}J^{-1}$
and its exact residual. The prices $1/t,C/t$ are valid with
the tilt because $sL_a=o(1)$ and the residual range is $C L_a$.
All support radii including the deciding label lists are at
most $R_1$, by
$$
 (\beta^{3/2+1/100000}\ell+S+L_a)/R_1\longrightarrow0 .
$$

## 3. Charging a growing number of paths

Use the ordered running maxima of [spatial decay (7)–(8)](wilson_spatial_decay_dec19.md)
to select lengths $l_i$ for each inverse step and projection join.
The sum on a path equals its chosen end distance, or $N$ on a
winding path. Joins cost at most $e^{C s L_a}\le2$.
The starting sites testing a particular cell belong to a coordinate
interval of length $C(S+L_a)$ on each axis. The paid intervals
of a path are disjoint in the lifted distance interval $[0,N]$.
Those paid from this cell project within $R_1$ of its interval
of starts. Thus their total exponent is at most $C s R_1$ even
if the path repeatedly visits a bad cell. For **all** selected
paths together, when their number is at most $\beta^{1/4}$,
this is bounded by
$$
                    C\beta^{1/4+7/10}=o(\beta^{39/40}).             \tag{4}
$$
At each bad row an active pair is present in a deciding cell.
Bound the extra weight by the product over all such tested cells
of $\exp(\theta l_i h_B^+)$. Include at most two explicit
factors per pair of price $\beta^{-100}$, as in spatial cuts §2.
Equation (4) pays the combined exponent and their $200\ell$
per pair in the majorant of moving phase (4). Each cell used
is included whole in the records of every contributing factor.
A surviving copy under a reflection keeps at most the original
set of contributions to that copy, since a record meeting
the plane is expanded. Duplicated copies have disjoint interiors.
This verifies the subcollection hypothesis after each fold as
well as initially, by the same induction as spatial decay §4.
Unselected paths may carry the actual step distances at rate
$1/R_1$, costing at most $e$ per step, for any number of paths.

For arbitrary fixed labels the polynomials, including the good-row
choice made entirely on the labels, have polynomial degree and
polynomial unweighted supremum after price division. A selected
weight adds at most $C\beta^{7/10}$ in log at a hit. The spectator
polynomials already fit the full radius $R$ in moving phase (4)
and have price one. Apply that result to the complete list with
tolerance $\min(1,\delta)$.

## 4. Exact removal of the shift

For compatible labels use the absolutely convergent expansion
$(B^\eta(t))^{-1}=\sum_{j\ge0\ \mathrm{powers}}D_*^j Q_*$.
There are at most $C R_1^4\le\beta^8$ next coordinates.
With the fixed factors per step included, the numerical price
sums **after** the integrated product inequality satisfy
$$
 \begin{array}{c|cc}
    &0\le t\le\beta^{20}&t>\beta^{20}\\ \hline
 \text{residual row}&\beta^{-90}&C\beta^8/t\\
 \text{full inverse row}&\beta^{11}/(1+t)& C/t\\
 \text{fixed-end full inverse}&C(\beta/\epsilon)^2/(1+t)& C/t .
 \end{array}                                                        \tag{5}
$$
Indeed $\beta^8(\beta/\epsilon)^2=o(\beta^{11})$.
The geometric sums also converge before integration by the
untilted estimates. Use skewness before expanding a reversed
contraction. The weights in (3)–(4) can be selected after
specifying the sites and lifts since (5) is independent of them.

Apply [spatial endpoint §§2–3](wilson_spatial_endpoint_dec19.md)
at **bb0351b87101ed09cb0ba32e5af37dd872f14be3**.
For each active pair the restoration is
$1+\mathrm i\lambda(v_{j1})\lambda(v_{j2})$ and its inverse
is obtained by changing the plus sign to minus. This holds
also for dependent external and internal rows. The rank basis
and the two spin pairs per real range vector are exactly those
of that proof. The lifted signs remain exact since the global
polynomial, the common good-row cube, its two-step extension
and each pair join have range smaller than $N/2$. In particular
the high degree of the compressed polynomial does not permit
an extra winding inside the cube.

For the partition difference, the shifted ratio is fixed at
infinite $t$ and has logarithm given by spatial endpoint (3).
Its nonwinding traces cancel. In the complementary restoration
of (4) there, a marked cycle has multiplier $s_\gamma-1$,
where $s_\gamma$ is its relative seam sign. Thus each surviving
term has at least one winding. For external words sum the closed
cycles on unused pairs before bounding the open components.
On either calculation insert at most one inverse restoration
per used pair into the original signed integral, keeping the
common conditional labels. The cost of a join, including the
optional insertion and its two ordered rows, is at most
$$
 C L_a^8 \beta^{-100}
       \big(1+C L_a^8\beta^{1+1/100000-100}\big)\le\beta^{-94} .
$$
The two powers of $L_a^4$ count the next pair and the next
coordinate. The number of incident enlarged cells is bounded.
Only after applying moving phase (4) remove the label exclusions
in the nonnegative numerical sums.

Select one winding and give all others rate $1/R_1$. By (5)
each trace costs at most $C V\beta^{13}$ before that exponential,
using at least one residual above $\beta^{20}$ since the direct
term is seam independent there. The marked cycles with $j\ge1$
inverse pieces cost at most $C V(\beta^{11-94})^j$ by starting
at a coordinate. The cycle and trace factorials of spatial
endpoint §3 therefore give
$$
 |1-Z_\eta/Z_4|\le C V\beta^{13}e^{-N\theta}
                 \exp(C V\beta^{13}e^{-N/R_1}).
$$
Since $N\epsilon g^2/\log N\to\infty$, the prefactor is absorbed
by $e^{N\epsilon g^2/4}$. The parity comparison of
[plane endpoint §2](wilson_plane_endpoint_dec19.md) gives
$Z_4>0$ and $|Z_\eta|\le Z_4$. This proves the first line of (1).

For fixed $h$ use the last column endpoint fixed in each path
and sum $\sum_{j\ge1\ \mathrm{pieces}}(\beta^{11-94})^{j-1}$
by (5). For growing $h$ expand the rows in site coordinates
first. Repeated coordinates vanish. Start at the first unused
coordinate and sum the final site and component over the full
row in (5). They specify the partner uniquely among the unused
coordinates. Iteration costs at most $(C\beta^{11})^h$ without
a matching factorial. In both cases all $h$ paths can be selected
by (4) in the stated range. For arbitrary $h$ retain only the
unselected rate. Sum the external absolute coefficients and
use $Z_4/Z_\eta\le2$. This proves (1) with all auxiliary shifts
removed, including every originally singular field through its
undivided polynomial.

[Exact tests](check_wilson_moving_decay_dec21.py) cover the
additive tilt margin, simultaneous paths and endpoint counts.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
