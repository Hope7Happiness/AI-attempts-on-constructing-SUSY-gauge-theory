# Physical collision orders for the full defect at every fixed source degree

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51**.

## 1. Original word and statement

Use the [full Wilson equations and defect (1)–(13)](../joint65_20261209/wilson/equation_surplus_defect_dec09.md)
**1562c0e1fdadac919f4fa5e91f5d79759179b694**,
[current (1)–(22)](../stage30_20261124/wilson/ward/current_and_ward.md)
**05529a8a27a14f7d99d927dc5f1daac5a51e85f5**
and the [position estimates (1)–(7)](wilson_all_position_orders_dec13.md)
**72f775f4200552b9cead57106b739ab8ca3a1c82**. In particular take

$$
 a=(36\cdot3^n)^{-1},\quad N=36\cdot3^{2n},\quad
 g^2=1/\log N,\quad \beta=4/g^2,\qquad
 -cg^2<m\le1/2592,\quad 0<c<\alpha_*=2G_0+4I_W
$$

with $c$ fixed. Keep periodic gauge and spatial spin,
antiperiodic time, the full Majorana field, negative
exponent, $\operatorname{Pf}(C)$ division and the signed
partition $Z_m$. In this order take the defect $B$,
$k$ equations $D_W\lambda$, $l$ ordinary gluinos $\lambda$
and $h$ gauge spectators. All counts are fixed.
Apply the original equation–equation contact exponential
to the **combined** word before extraction, at all masses.
The identity holds by [the undivided calculation (3)–(6)](wilson_equation_distributions_dec07.md)
**3e30c28545f76b2563ca8681e35fe39fafca7275**
and polynomial continuation. No new contact prescription
is made for $B$.

Use unit-bounded spin-color rows at their indicated sites,
a unit-bounded defect covector and unit-bounded gauge
multipliers, allowed joint dependence on all positions
and links. Permit a further total bound $a^{-P}\beta^D$
on their product of individual suprema, where $P\ge0$
is an integer and $D\ge0$ is fixed. This includes rows
growing by fixed physical powers. Take a smooth compact
joint scalar test $\Phi$ with physical anchors in a fixed
box, with $X=ax$ the defect position. Denote by
$\mathcal B(\Phi)$ the resulting physical reading with
the factors $a^{-1/2}/g$, $a^{3/2}$ per equation,
$a^{5/2}$ per ordinary field and $a^4$ per spectator.
The same bounds apply to fixed finite sums by addition.

For even $k+l$ or $k>l+3$ this reading is zero by
parity or the equation identity. Otherwise write
$r=(l+1-k)/2$, an integer at least $-1$. The following
are sufficient derivative orders for convergence to
zero **on tests vanishing through those orders**.

| Degree | Order $s$ in any one fermion anchor at $X$ |
|---|---|
| $r=-1$ | $P$ |
| $0\le r\le P+3$ | $P+3-r$ |
| $r>P+3$ | no vanishing required |

Explicitly, the condition is that for every equation
or ordinary anchor $Y$, with all other arguments free,

$$
        \partial_Y^\nu\Phi|_{Y=X}=0
       \quad\text{for every derivative multi-index }\nu,\quad
                          0\le|\nu|\le s .                          \tag{1}
$$

Gauge anchors are not included. For this table we obtain

$$
 \boxed{\displaystyle
 |\mathcal B(\Phi)|\le C_{\Phi,c,k,l,h,P,D}\,
           a\,\beta^{D+2\max(r,0)+P+16} .}                          \tag{2}
$$

The constant uses the support and derivative suprema
through order $s+1$ for (1), or only the supremum
if no vanishing is required. In particular unrestricted
bounded tests at $P=D=0$ suffice for $l\ge k+7$
on odd total degree. For $k=l+3$, $P=D=0$, one also
has $O_\Phi(g)$ without any vanishing condition.
For $k=l+1$, $P=D=0$, the [local chord result (2)](wilson_local_cubic_dec13.md)
**e8df06a4c59657022666b6f46e918057b16bd827** needs only the equation anchors,
and gives convergence at order two with a chord factor.

## 2. Why a collision is forced

For the event $G$ of no bad boxes use the original
Wick matrix $G_\varnothing=D_W(m)^{-1}C^{-1}$
from the position proof. Above its fixed $m_1$ take
all fields. The physical vacuum $P_m$ is positive
there, with $\int_G P_m\,d\mu_\beta/Z_m\le2$.
On $G^c$ do not divide the minors. By
[exterior restoration (1)](wilson_defect_exterior_dec13.md)
**0c714bb29691da2bb622e73988fe60d271efcd0e**
and [the signed divisor (2)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**,
the integrated absolute coefficient of any fixed
remaining even row list costs at most
$C_{k,l}\beta^{l+3}V e^{-\kappa/g^4}$ in signed units.
This includes the supremum over the unit rows.
The original contact determinant, physical powers and
position sums cost at most fixed powers of $a^{-1},\beta$
for fixed counts and budgets. Thus this part is smaller
than any power of $a$, since $|\log a|=O(\beta)$.
This uses the whole original coefficient at singular
fields, including saturation.

On $G$, expand each monomial of $B$ with its given order.
Its number $d$ of ordinary slots is one or three. After
moving these past the $k$ equations the sign is $(-1)^{dk}$.
Number the $d+l$ ordinary slots in that order. Choose
$k$ of them for the equations. Moving those columns to
the front in increasing order and preserving the order
of the remaining columns contributes their permutation
sign. Multiply by $(-1)^{k(k-1)/2}$, the determinant
of equation contacts on the chosen columns and the Wick
Pfaffian on the rest. This is the ordered physical word
by the cited equation identity. Keep every term of both
expansions and bound its modulus. All remaining spin
and color sums at fixed degree cost constants.

The linear part uses $x$ and its nearest neighbors
by current (10),(19). The cubic has three slots at
these same possible offsets, with its original
coefficient $g^2/4$ and all differentiated hops.
Let $b$ count equation hits on the $d$ defect slots,
$t$ the number of internal Wick pairs among them,
$p$ their Wick pairs with ordinary tests and $j$
the number of test–test Wick pairs. Thus

$$
     b+2t+p=d,\qquad
            j+t+p=r+(d-1)/2,\qquad t\le1 .                           \tag{3}
$$

There are $k-b$ equation hits on ordinary tests.
In particular $b+p$ is odd and positive. At least
one fermion anchor is tied to the defect by a delta
or a propagating pair. This holds also for $k=0$.

## 3. Summation with the actual physical powers

The site norms of the unshifted inverse on $G$
are bounded for any two sites by residual inverse (2)
of [the inverse proof](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**,
using the projection onto those sites. Above $m_1$
use accretivity. Internal Wick pairs therefore cost a
constant. For test–test Wick pairs, (2) of the position
proof with the support indicator bounds the absolute
sum over both sites by $C_\Phi a^{-4}\beta^2$,
even retaining the exponential weight there.

For a test paired with a specified defect slot at
$x+z$, $|z|\le1$, the sum over the test site at fixed
$x$ costs at most $C\beta^4$. Indeed the bilinear
version of the same (2) follows by applying the
nonnegative quadratic bound to a weighted sum of two
profiles, scaling each to unit norm. Use a delta for
one and $e^{-\rho d(x+z,\cdot)/(2\beta)}$ for the other,
of norm at most $C\beta^2$ by four dimensional counting.
This retains $e^{\rho d(x+z,y)/(2\beta)}$ in the sum.
An equation hit imposes the exact site delta with
unit-bounded charge. All these sums can be performed
separately after taking the joint test supremum.
For the finitely many defect offsets, first expand
each term separately. No independence of rows or
random fields is required.

When (1) holds, choose one of the $b+p$ anchors in
(3). If it is an equation, Taylor's theorem supplies
an extra $C_\Phi a^{s+1}$. Otherwise for $Y=ay$
it supplies at most $C_\Phi a^{s+1}(1+d(x+z,y))^{s+1}$
since all support displacements and the collar fit in
the centered chart. Absorb the distance by the retained
exponential at cost $C_s\beta^{s+1}$. Thus in either
case we may multiply the following bounds by
$(a\beta)^{s+1}$ on the vanishing tests. No Taylor
expansion of the rows or gauge factors is used.

Before summing, the physical power including the
explicit defect coupling is

$$
      g^{d-2}a^{(3k+5l-1)/2+4h}
                   =g^{d-2}a^{4k+5r-3+4h}.
$$

The $h$ spectators, $x$ and $k-b$ test–test contact
anchors each cost $C_\Phi a^{-4}$. Thus before the
Taylor gain the integrated bound for a pairing is

$$
 C_\Phi a^{-P}\beta^D\,g^{d-2}
     a^{\,4k+5r-3-4(1+k-b+j)}\beta^{2j+4p}.
$$

Using (3), the exponent of $a$ before subtracting $P$ is

$$
 \boxed{\displaystyle
    \begin{cases}
     r-3&d=1,\\
     r-3&d=3,\ t=1,\\
     r+1&d=3,\ t=0 .
    \end{cases}}                                                       \tag{4}
$$

For $r=-1$ only $d=3$, $t=p=j=0$ is possible.
That case costs $C_\Phi a^{-P}\beta^D g$ before
Taylor. For $r\ge0$, $2j+4p\le2r+8$ because $p\le3$.
Use $g^{-1}=\sqrt\beta/2$, $s+1\le P+4$ and (4).
The stated choices leave at least one positive power
of $a$ in every case, proving (2). For $r>P+3$ no
Taylor gain is needed.

For example, one ordinary clover–gluino test with
coefficient $F_p/(g a^2)$ relative to an ordinary row
obeys the budget with $P=2,D=1/2$ and a fixed constant.
For $k=0,l=1$ the table gives order four in its
separation from the defect. Fixed positive separation
satisfies every such vanishing condition.

## 4. A distributional statement without choosing a pairing

For the first two lines of the table, for each fermion
anchor $Y$ let $T_Y$ take the Taylor polynomial in $Y-X$
through degree $s$ at $Y=X$ and multiply it by a fixed
smooth compact cutoff in $Y-X$ equal to one near zero.
These operations on different anchors commute and are
idempotent, since $X$ is held fixed. Their images on
compact tests remain compact. Consequently the test
$\prod_{Y\ {\rm fermion\ anchors}}(1-T_Y)\Phi$
obeys (1) for every anchor. Hence

$$
 \mathcal B(\Phi)=
 \mathcal B\left(\left[1-
       \prod_{Y\ {\rm fermion\ anchors}}(1-T_Y)\right]\Phi\right)
                 +O_\Phi(a\beta^{D+2\max(r,0)+P+16}).                \tag{5}
$$

The right side retains the full integrated coefficients
on each indicated jet, with intersections by inclusion
and exclusion. It requires only finite derivatives of
the original test since there are finitely many Taylor
operations. It is an estimate for the original distribution,
without a change to the Ward identity. The values of
the divergent local terms, their common operator mixing
and the critical trajectory are separate requirements.
In particular no nonzero continuum propagation is
obtained on this strict mass band.

[Exact checks](check_wilson_defect_orders_dec13.py)
test the ordered signs, every feasible type in a finite
range, physical exponents and joint Taylor projections.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
