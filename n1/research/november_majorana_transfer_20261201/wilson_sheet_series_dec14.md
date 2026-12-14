# The complete Wilson series for spatially square-summable currents

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
14 December 2026, Los Angeles.
Input main **dce5cbed193068201e59df987be8b00d3a56507c**.

## 1. All orders including spatial zero momentum

We prove the estimates of
[current series (1),(2),(6)](wilson_current_series_dec14.md)
**9bad20a79f500ee8c433562bf0dccec5d6111cd0**
at **ec01dc3cf2112d6ea845aab691614cf81a8eabcd**
with the supremum over spatial positions replaced
by the supremum over independent **unit spatial
square-norm profiles**, inside every time sum.
The profile $N^{-3/2}$ on the whole slice now costs one.
Its spatial absolute sum would cost $N^{3/2}$ per row.
All constants below are independent of the number of rows.

Keep exactly that signed thermal law, $N=32\cdot3^j\ge36$,
$\beta=4/g^2\ge4$ with $\beta/\log N$ in a fixed positive
compact interval, real mass $m\in J\Subset(-1,\infty)$,
negative Majorana exponent, periodic gauge and spatial
spin, antiperiodic spin time. Each $O_i$ is an original
clover–gluino probe or supercurrent component divided by
$g$, in the order specified with bounded readouts.
Use the profiles of [sheet rosters §§1–2](../joint65_20261211/wilson_sheet_rosters_dec12.md)
**d30581f9540a39c22c960c63ff601bb0b2b3c38a**,

$$
 \begin{aligned}
 O_i(t,f_i)&=\sum_{x\ {\rm spatial\ sites}} f_i(x)O_i(t,x),
 \qquad
 \|f_i\|_2^2=\sum_{x\ {\rm spatial\ sites}}|f_i(x)|^2\le1,\\
 A&=\langle O_1(t_1,f_1)\cdots O_k(t_k,f_k)\rangle_m,\qquad
 M_k(E)=\frac1{N^k}
 \sum_{\substack{0\le t_1,\ldots,t_k<N\\{\rm center\ times}}}
 {\bf1}_E\,\sup_{m,f_1,\ldots,f_k}|A|^2 .
 \end{aligned}
$$

For $k\ge2$ let $d$ be the least cyclic distance
between labels. For $\delta>0$, $0<\theta<1/2$,
$0<\epsilon<1$,

$$
 \boxed{\begin{aligned}
 M_k(d\le2)&\le k!C_\delta^k\beta^{2+\delta}/N,\qquad
 M_k({\rm all})\le k!C_\delta^k,\\
 M_k(d\le\epsilon N)&\le k!C_{\delta,\theta}^k
               [\epsilon^{1-2\theta}+\beta^{2+\delta}/N],\\
 \sum_{\substack{k\ge2\\{\rm current\ orders}}}
       \frac{|z|^k}{k!}\sqrt{M_k({\rm all})}
   &\le\sqrt2\,e^{C_\delta |z|^2},
 \qquad
 \sum_{\substack{k\ge2\\{\rm current\ orders}}}
       \frac{|z|^k}{k!}\sqrt{M_k({\rm all})}
                         \longrightarrow0 .
 \end{aligned}}                                                       \tag{1}
$$

The limit is locally uniform for complex $z$.
For the normalized sum over center times the profile norm
per row can therefore be taken to be
$(N^{-1}\sum_{t\ {\rm times}}\|f_i(t,\cdot)\|_2^2)^{1/2}$
by Cauchy–Schwarz. These estimates include the full
ordered coefficients, also when several temporal
plaquettes share a kinetic kernel.

## 2. Simultaneous electric factors on distinct bonds

Use [static multiplicity §§1–4](wilson_static_multiplicity_dec14.md)
**73ac4a4f1886bb37da757ee6214bab6a91dc2544**
and the kinetic factors of
[sheet contacts §§2–4](../joint65_20261211/wilson_sheet_contacts_dec12.md)
**dd8f6241c361890f95cbfe325402554f88dc5fd8**.
In a static sector $R$ with at most $168$ ends per site
write $G_R=B^{1/2}K^{1/2}$ in that restriction, where
$B$ is the spatial weight times the canonical density
and $K$ the temporal convolution. Let $l_e$ be the
doubled link spin and $u_l=\log(I_1(\beta)/I_{l+1}(\beta))$
its energy in terms of modified Bessel functions.
On any nonempty set $S$ of distinct bonds,

$$
 \|G_R{\bf1}_{\{\sum_{e\in S\ {\rm bonds}}u_{l_e}\ge h\}}\|_{2N}
     \le C e^{-ch}\|G_R\|_{2N},\qquad h\ge A_0\beta |S|.              \tag{2}
$$

Here the indicator is a joint spin projection and
the norm is Schatten. Indeed use
[screening (25)–(26),(29)](../wilson_physical_flux_current/screening.md)
**b94a1c81f6fa372c762f1f9b66c21eb205e77c36**
with the exterior multiplicity calculation of static
multiplicity §2 before specializing to one bond.
Starting with the endpoint tiles of **all** bonds in
$S$, at radius $r$ there are at most $C|S|(r+1)^3$
internal bonds. The replacement, multiplicities and
comparison constants there are uniform in the static
sector. At the first radius with boundary energy at
most a sufficiently small fixed fraction $\alpha$
of the internal energy, the latter is at least
$h(1-\alpha)^{-\max(r-1,0)}$. Therefore choosing
$A_0$ large pays the full deletion and independent
label sums at every radius and leaves
$C\exp[-ch-\beta|S|(r+1)^3]$ in (29).
Sum over radii and take square roots, using the
polar decomposition of $G_R$, to give (2).

For $r=|S|\ge1$ put $R_e=(l_e+1)/\sqrt\beta$.
The energy bound $l+1\le C(\beta+u_l)$ in screening
then gives, by arithmetic and geometric means,

$$
 \prod_{e\in S}R_e\le
    (C\sqrt\beta)^r
    \left(1+\frac{\sum_{e\in S\ {\rm bonds}}u_{l_e}}{\beta r}\right)^r .
$$

Below $A_0\beta r$ use the supremum. Above it,
use shells $j\beta r\le\sum u_{l_e}<(j+1)\beta r$
with $j\ge A_0$ and integer $A_0$. The sum of
$(j+2)^r e^{-cj\beta r}$ is bounded by
$(\sum_{j\ge A_0\ {\rm shells}}(j+2)e^{-4cj})^r$.
It follows that

$$
       \left\|G_R\prod_{e\in S}R_e\right\|_{2N}
                \le(C\sqrt\beta)^r\|G_R\|_{2N}.                     \tag{3}
$$

Consider a product $Y$ of $r$ endpoint rows from
sheet contacts (2), each summed with its own profile
$g_j$, with disjoint possible bond supports across
factors. Each row preserves the whole spin tuple.
In its blocks (3) of that reference bounds the
two squared moduli by $C\sum_e w_{j,e}R_e^2$, with
nonnegative weights of sum at most $C\|g_j\|_2^2$
on the possible bonds. Multiply the scalar bounds,
take congruence with $G_R$ and expand the positive
sum. Each resulting product uses distinct links.
Apply (3) after the Schatten $N$ triangle inequality
and take a square root. This gives

$$
 \max(\|G_R Y\|_{2N},\|Y G_R^\dagger\|_{2N})
  \le (C\sqrt\beta)^r\|G_R\|_{2N}
                   \prod_{j\ {\rm rows}}\|g_j\|_2 .                  \tag{4}
$$

For unbounded angular factors one can first take
finite joint spin cutoffs. The convergent shell sums
give the stated bounds upon taking their limits.
The empty product costs one in relative units.

## 3. Keeping the spatial exclusions with exponential constants

Use the cyclic order of current series §2, with zero
gaps at ties. A label with both adjacent gaps at
least three is isolated in time. Take the $a$ other
labels and let $n_t$ be their number at time $t$.
We estimate their maps on the union of their three-slice
intervals, including a possible full circle.

For these $a$ labels only, call two centers neighbors
when their cyclic times differ by at most two and their
periodic spatial graph distance is at most ten. This
includes identical centers of different labels. Split
the labels into those having a neighbor and the rest.
Write $c_t$ and $r_t$ for their respective counts at
time $t$, so $c_t+r_t=n_t$. There are at most $2^a$
choices of this split. First fix the spatial positions
of all labels having a neighbor. At any spacetime site
allow at most twelve such labels since the complete
original polynomial already vanishes above this count.
This restriction precedes all transfer manipulations.

**The absolute cost of fixing these positions.**
For a fixed subset, the spatial sum of the products
of absolute profiles over positions in which none of
these labels is alone is bounded by

$$
                 C^{\sum_t c_t}\prod_{t\ {\rm times}}\sqrt{c_t!}.    \tag{5}
$$

Indeed take any maximal matching in their neighbor
graph. Every unmatched label has a neighbor among the
matched endpoints. Partition the labels into left
endpoints, right endpoints and unmatched ones, at
most three choices each. Put
$D_t=\sum_{u:\,{\rm dist}(u,t)\le2\ {\rm times}}c_u$.
For fixed parts the number of pairings allowed by time
is bounded by the product of $D_t$ on the left, and
also by that on the right. Use their geometric mean.
A fixed matched pair costs at most a constant by
Cauchy–Schwarz and the finite spatial neighborhood.
For any positions of the matched labels, each unmatched
label at $t$ has at most $C D_t$ possible sites, giving
$C\sqrt{D_t}$ by Cauchy–Schwarz. Sum unmatched labels
first. Together these factors cost at most a constant
per label times $\prod_t D_t^{c_t/2}$. For positive
total count, weighted arithmetic and geometric means give

$$
 \prod_{t:\,c_t>0}(D_t/c_t)^{c_t}
       \le 5^{\sum_t c_t}
$$

since $\sum_t D_t=5\sum_t c_t$. Use $c^c\le e^c c!$,
with the empty case interpreted as one. This proves (5).

**The remaining independent sums.** Delete from each
remaining profile every center neighboring a fixed
label. We must still require these remaining labels
to be mutually nonneighboring. On the graph of all
spacetime sites with the same adjacency between
distinct vertices, orient every edge independently
with equal probabilities. Retain a vertex only when
all incident edges point toward it. No adjacent pair
survives. For any mutually nonadjacent set the retention
events are independent because their edge lists are
disjoint. This regular graph has degree $\Delta_0$
bounded independently of $N$, so each probability
is $p=2^{-\Delta_0}$.

At each time $t$ with $r_t>0$, independently at each
vertex assign a uniform color among the $r_t$ remaining
labels at that time. Restrict each remaining profile
to retained vertices of its own color, obtaining $g_i$.
These random restrictions now enforce distinct centers
even at the same time. For any ordered multilinear
expression the desired restricted sum is **exactly**
the expectation with these profiles multiplied by

$$
                  p^{-\sum_t r_t}\prod_{t:\,r_t>0}r_t^{r_t}.
$$

This holds coefficient by coefficient. Every allowed
tuple has the same survival probability. Also

$$
 \mathbb E\prod_{i\ {\rm remaining}}\|g_i\|_2^2
         \le p^{\sum_t r_t}\prod_{t:\,r_t>0} r_t^{-r_t},
$$

by the same identity with squared absolute profiles
and the independent unrestricted sum bounded by one.
Thus a product norm estimate for these restricted
profiles costs after averaging at most

$$
                 C^{\sum_t r_t}\prod_{t\ {\rm times}}\sqrt{r_t!}     \tag{6}
$$

by Cauchy–Schwarz. The auxiliary random variables
implement only the spatial sums. The measure of
gauge fields and the thermal spin signs are unchanged.

## 4. The transfer estimate on the nonisolated intervals

Keep the fixed positions of §3 and one realization
of the restrictions. We claim that the product of
the relative norms on the nonisolated intervals
in Schatten Hölder is bounded, after expansion and
summation over types, by

$$
       (C_\delta\beta^{1/2+\delta/4})^a
                   \prod_{i\ {\rm remaining}}\|g_i\|_2 .            \tag{7}
$$

For the fixed positions retain the exact temporal
link matrices of every leaf and their joint Haar
projection as in static multiplicity §4. Each temporal
leaf uses one fundamental pair on its transition,
at most $168$ ends per site. The sum of pair counts
over transitions is at most the number of fixed
labels. Spatial matrices, color sums and the
original $1/g=\sqrt\beta/2$ on fixed labels cost
at most $C\sqrt\beta$ per label.

For any remaining label every possible center in its
restricted support is more than ten spatial steps
from every other allowed center whose time is within
two steps. This assertion compares **different**
labels, including all fixed positions. A spatial
leaf gives a one-row block with coefficient bounded
by $C\sqrt\beta$. For a temporal leaf use the private
derivative of [temporal clover (1)](../wilson_temporal_clover_sources/README.md)
**3b7dba0c5327349111559c0e0d488c220c8fbc9e**
as in sheet contacts §4. We give the locality and
ordering details because the circle need not have
an unused slice.

On each individual transition keep its temporal
links as Haar variables. In the frame of the current
center, the opposite spatial link is transported by
the two temporal links. Differentiating the corresponding
kinetic kernel in the **center** spatial variable
therefore gives exactly the imaginary quaternion
component of that leaf times $\pm\beta/2$, for the
appropriate left or right generator. The temporal
variables are held fixed. With central convolution
one may commute the generator through its half on
the center side, before integrating those variables.
Equivalently the rotated opposite argument carries
the site action through that half. This is the
[transition projection through (38)](../wilson_physical_flux_current/ward_compression.md)
**ff8145f7bf99f077c344e5e0376721b78376ed99**
on each transition, with all fixed static indices
included. If differentiations occur at opposite
ends of the same transition, their bonds are distinct.
None differentiates a fixed leaf entry. The argument
therefore uses the same identity at the seam, retaining
the given fermionic sign. It needs no global temporal
gauge with an empty interval.

At the center slice, for its joint matrix $C_*$,
move the scaled derivative $D/\sqrt\beta$ to the
annihilator side or creator side of $C_*$ as dictated
by the matching row, using the two commutator
identities of sheet contacts (7). Its factor is
bounded by an absolute constant since
$1/(g\beta)=1/(2\sqrt\beta)$. Keep both terms.
The outside derivative contracts with its matching
row beyond the corresponding half convolution.
Like-type rows pass each other with just their
Grassmann signs. These outside factors are the
endpoint operators of (4). The contracted operators
are intertwiners, so the static restriction applies
to the entire half factor.

In the commutator the derivative of the spatial
weight divided by that weight is bounded by
$C\sqrt\beta$, while the derivative of the Fock
density inserts an additional local quadratic
hopping polynomial in the **same** coherent integral,
with coefficients bounded by $C/\sqrt\beta$.
The matching gluino therefore belongs to a one-
or three-row odd block. Derivatives at other private
centers on this slice hit disjoint lists of bonds
and plaquettes. They do not differentiate any
coefficients already created. This is why the fixed
radius and the local time window in §3 suffice.
No differentiated frame is used here.

The result is exactly the ordered form of sheet
contacts (8) on each slice,

$$
         Y_{\rm left}\,G_{\rm left}^\dagger
                     H G_{\rm right}\,Y_{\rm right}.
$$

The static sectors on the two sides are those
of the fixed leaves. Use (4) for each outside
product, since possible bond supports there are
disjoint across the remaining labels. In $H$ use
[joint odd blocks (4),(5)](wilson_joint_odd_blocks_dec14.md)
**cc6dac600abbedcea6c5fbd9a239033720b0cbf2**
at **9876df4961a507eebdad50d4691c632cf7ab93f6**
for all the odd block sums and fixed rows at once,
conjugating the full relative matrix by the stated
unitary. This bounds each occurrence by its profile
norm times $C\sqrt\beta$ including its scale.
All scalar entries can be estimated before summing
the fixed color indices. For a fixed type the original
signs depend on the ordering of labels and row types
and are independent of the remaining spatial positions.
Thus the independent profile sums used above are
in their actual positions. The number of choices
of leaf, row, placement and commutator terms is
bounded by a constant per label.

Finally use the $2N$-norm on each half, divided
by $\|G_1\|_{2N}$ on the neutral sector. The product
of the static ratios is at most
$(C_\delta\beta^{\delta/4})^a$ by static multiplicity
(1). Every boundary cut is neutral, or the intervals
cover the entire circle. This proves (7), counting
reciprocal exponent $1/(2N)$ per half, including
unmarked halves.

## 5. The cost at ties cancels in the time sum

Combine (5)–(7) and $c_t!r_t!\le n_t!$. The nonisolated
estimate of current series §2 now has the extra
factor $\prod_t\sqrt{n_t!}$. On time-isolated
placements the two-sided thermal norms hold for
all our profiles by sheet rosters (2) and the
interpolation of [two-sided time (8),(9)](../joint65_20261211/wilson_two_sided_time_dec12_second.md)
**1eb269bd52c98777aa073a07a9537a12ea0fdc54**
by ChatGPT GPT-6 Astra Pro /root/wilson_supplier2.
Use exactly the neutral powers in current series
§2. In cyclic order with gaps $d_i$, starting after
a largest gap, this gives

$$
 |A|^2\le C_\delta^k\beta^{(1+\delta/2)a}
    \left(\prod_{t\ {\rm times}} n_t!\right)
    \prod_{i\ {\rm isolated}}
           \min\left\{\beta,\frac{3N}{d_{i-1}+d_i}\right\}.           \tag{8}
$$

For a fixed anchor time and gap list let $m_t$
be the multiplicity of each center time. Since
the last gap is positive, no tie is split at
the anchor. There are exactly
$k!/\prod_t m_t!$ assignments of labels to the
prescribed time multiset. The right side of (8)
is independent of those assignments. At a tie
$m_t=n_t$, and when $m_t\le1$ both factorials
equal one. Thus the entire extra cost in (8)
cancels. If several largest gaps are possible
we merely overcount in summing the positive bound.

The separated result (2) of current series follows
with the sheet constant. Apply the same Hilbert
chain and the short-gap sum (5) there, now with
exactly the same $k!$ prefactor. This proves the
first two lines of (1). The factorial series and
the close-pair series bounds then follow from
current series §5. For every fixed order the
supremum used here is already that of sheet
rosters (1) at power two and difference order
zero. Its vanishing and the summable bound give
the last limit in (1).

[Exact checks](check_wilson_sheet_series_dec14.py)
test the masks, matching estimates, electric
products and tie counting. The result controls
the complete bare series. It leaves the physical
inverse-spacing factors, Ward sign and renormalized
source normalization open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
