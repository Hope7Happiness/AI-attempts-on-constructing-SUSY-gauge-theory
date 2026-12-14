# Two-ended bounds for transported overlap propagators and their ordered products

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at D01–D02.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact checks. 14 December 2026, Los Angeles. Input main
**1a0a748d3c970f62291a0e917bde8c9b18f16e15**.

## 1. The original ordered coefficients

Keep [exact blocking §§1–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**
and [the original law §1](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**.
Use the thermal adjoint half overlap $D$, positive Majorana
exponent, smooth gauge collar, periodic gauge and spatial
spin, antiperiodic time spin, $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval.
Write $u_0=\sqrt{\log\beta/\beta}$. Take a ternary block
width $a\le N/32$, $a u_0\le1$, with observed period
$n=N/a$. For the physical sea at $0<m\le1$,
$D_m=D+m(1-D)$, the conditional ordered covariance of
the original $\chi_a$ is

$$
  -\left[c_a1+a^{-1}Q_a D_m^{-1} Q_a^T\right] C^{-1},
                  \qquad c_a=(1-a^{-1})/2 .                         \tag{1}
$$

Here $C$ is charge and $Q_a$ is the actual iterated transport.
Take $2h$ ordered slots of these fields, $h\ge1$ fixed.
Their conditional coefficient is the Pfaffian of the indicated
submatrix. Allow finitely many adjoint link products on prescribed
paths of at most $C_* a$ fine steps each. Contract all color
slots at every vertex by deterministic rotation-invariant
tensors of norm at most one. This includes local singlets,
closed adjoint loops and short parallel transports. Keep
arbitrary spin components. Denote the resulting scalar by
$B$ and its value on free links at the **same** mass, period
and width by $B_{\rm f}$. Constants below can depend on
$h,C_*$ and the fixed tensor list. Uniformly in all placements,
including repetitions and arbitrarily large separations,

$$
 \boxed{\displaystyle
  \mathbb E_m |B-B_{\rm f}|
   \le C_h\left[(a u_0)^2+\frac{(a u_0)^4}{(am)^h}\right].}         \tag{2}
$$

The expectation is under the original normalized physical
gauge marginal. An arbitrary additional bounded gauge test
of modulus at most one can multiply the difference inside
the integral. Its own law is left unchanged. In particular
when $a u_0\to0$, the complete pair has vanishing error
for $m/(a^3u_0^4)\to\infty$. Every fixed order has vanishing
error if $a u_0\to0$ and $am$ is bounded below by a
positive constant.
This concerns blocks much smaller than those of
[the large cell estimate (2)](overlap_uniform_cell_readings_dec13.md)
**96cfd4db42cc7933a6e5db7eee43c6b665ab41cf**.

At $m=0$ write $B_>$ for the same Pfaffian test with
$D^{-1}$ in (1) restricted to $|D|>\tau$, zero on
the complement, $0<\tau\le1/a$. Here $|D|=(D^\dagger D)^{1/2}$.
Keep the contact unchanged. Compare with the **full free**
massless value, well defined by the thermal seam. Then

$$
 \boxed{\displaystyle
  \mathbb E_0 |B_>-B_{\rm f}|
   \le C_h\left[(a u_0)^2+(a\tau)^3+
                        \frac{(a u_0)^4}{(a\tau)^h}\right].}         \tag{3}
$$

For instance $a\tau=(a u_0)^{4/(h+3)}$ gives an upper
bound $C_h[(a u_0)^2+(a u_0)^{12/(h+3)}]$.
Section 6 retains the missing physical pair at zero
in terms of the first susceptibility. No saturation
bound for the omitted higher words is assumed in (3).

## 2. Comparison columns

Use the common event of [rectangle moments (1)](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**.
Its complement has probability at most
$\exp(-V\beta^{-1-1/440})$. On a field in the event,
translate the entire prescribed list by a fine site $x$,
writing $\langle\cdot\rangle$ for the mean over $x$.
Translate spin slots with the thermal signs on the torus,
including those along the cells. Translating the gauge
field and restoring the seam by the same signed permutation
gives the original fixed-list law. The free comparison
has the same signs. This permits the translation mean
inside the gauge integral of the absolute differences,
without conditioning a fixed-origin law on the event.

Write $y_i$ for the translated root of slot $i$, and
$J_i$ for the twelve columns of $Q_a^T$ there, acting
from root spin and color into the fine space. The columns
are isometric. Their free versions $j_i$ have scalar
site entries $\pm a^{-2}$ in that cell, zero outside,
and are extended to all free copies by the identity.
The notation $J_i,j_i$ includes the same pulled-back
spin signs at the root. Use [color resolution (1)](overlap_color_resolution_dec13.md)
**9e1b00a10c0d3b3d6d1eb0931b0969a01174264d**
and [its fourth moment (1)](overlap_resolution_fourth_dec13.md)
**d5a7f2ac563c08e315a742af23c68bcad7e8d632**.
The real color multiplication $F$ from copies onto
the physical space satisfies $F F^\dagger=1$. For an
adjoint hop $O(y,y')$ from $y'$ to $y$, the fourth
mean norm of $O(y,y')F(y')-F(y)$ is at most $C u_0$
in every direction. Use spin identity on these maps.

With $A=\mathrm{chir}\,D_m$ for spin chirality
$\mathrm{chir}$ and $A_{\rm f}$ its free copy operator, put

$$
 \begin{aligned}
 G_i&=F(y_i)^\dagger,\qquad R=AF-FA_{\rm f},\\
 U_i&=A_{\rm f}^{-1}j_i,\qquad W_i=F U_i G_i,\qquad
 e_i=J_i-AW_i=(J_i-F j_i G_i)-R U_i G_i .
 \end{aligned}                                                       \tag{4}
$$

Only a free inverse occurs in (4). The $U_i$ act
identically on each color and copy. We use operator
norm for such blocks and Hilbert–Schmidt norm for
columns with twelve inputs, written $\|\cdot\|_{\rm HS}$.
All matrix norms with both dimensions fixed are
equivalent with absolute constants.

Here are the spatial bounds, with $d$ the periodic
graph distance in fine units. The free inverse satisfies
$\|A_{\rm f}^{-1}(z,y)\|\le C(1+d(z,y))^{-3}$
uniformly down to zero mass. Indeed the November
[WilsonFrame, lines 21–51](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L51)
**db71bd3e8cf38dc64154e75552717e434acbc64d**
and [polar square and half overlap, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**
give the smooth free matrix of
[thermal aliases §1](overlap_terminal_aliases_dec13.md)
**02b0d415729e337beb8797db8ba1a182a139bbda**.
$A$ is Hermitian with $A^2=m^2+(1-m^2)|D|^2$.
The free $|D_{\rm f}(p)|$ on the centered momentum cube
is at least $c|p|$ by its only zero and the linear
Clifford term there. Thus on $|p|$ between $s/2$
and $2s$ the inverse symbol and its derivatives of
order $l\le4$ cost $C_l s^{-1-l}$ by the product rule.

Take a smooth dyadic partition of these annuli, with
one outer periodic piece and widths down to $c/N$,
below which there are no thermal momenta. Use differences
of a smooth radial cutoff equal to one on the unit ball
and zero outside the doubled ball. Each piece costs
$Cs^3$ in the Fourier sum by counting at most $CVs^4$
grid points. Four summations by parts in a direction
of maximal centered displacement give the alternative
$Cs^3(sd)^{-4}$ at distance $d>0$. Indeed a fourth
difference costs $Cs^{-1}(Ns)^{-4}$ by the derivative
bound, extending by zero across the inner boundary,
and the fourth power of the phase difference is at
least $c(d/N)^4$. Periodicity in momentum leaves the
antiperiodic spin sign unchanged. Summing the smaller
bounds proves the kernel estimate.

Summing over a cell, using the kernel sum through
radius $C a$ when near the cell, gives

$$
  \|U_i(z)\|\le \frac{C a^2}{(a+d(z,y_i))^3},\qquad
  \|U_i\|\le C a,\qquad \|W_i\|_{\rm HS}\le C a .                   \tag{5}
$$

The middle inequality follows by summing the squares
in four dimensions. For an array of columns write
$\|X\|_{L^p}=\langle\|X\|_{\rm HS}^p\rangle^{1/p}$
and use the corresponding operator or scalar norm for
blocks or numbers. We have

$$
                    \|e_i\|_{L^4}\le C a u_0 .                      \tag{6}
$$

For the first difference in (4), telescope the hopping
errors on the actual cell paths of length at most $4a$
as in [translated spectrum §2](overlap_translated_spectrum_dec14.md)
**0ec961909caaebe438388e53ada4805f15831c3c**.
Each site offset gives fourth mean norm at most $C a u_0$
before the weight $a^{-2}$. Sum squares over offsets
by the triangle inequality in $L^2$. For the last
term use [all rank inverse (3)](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901**.
Its block bound is $C e^{-c d(z,y)}\sqrt{M(z)}$ for
$R(z,y)$, with $\langle M^2\rangle\le C u_0^4$
under site translation. Convolution with an exponential
preserves the envelope in (5). The same squared sum
proves (6).

## 3. The inverse between the two errors

Let $P$ be any field-dependent orthogonal projection of
rank $k$ in the fine space, fixed while translating the
list. The following bounds keep the gain from both ends,

$$
 \begin{aligned}
 \|P J_i\|_{L^2}^2&\le C a^4 k/V,\\
 \|P W_i\|_{L^2}^2&\le C a^4\sqrt{k/V},\\
 \|P e_i\|_{L^2}^2&\le C a^4 u_0^2\sqrt{k/V}.
 \end{aligned}                                                       \tag{7}
$$

For each of the $a^4$ translation classes modulo $a$
the translated cells partition the torus. The $J_i$
of that class therefore have mutually orthogonal ranges,
giving the first line. The same fact holds for $j_i$
on copies. Drop $G_iG_i^\dagger\le1$ in the positive
trace for each translated column. All rank inverse (1)
with $K=F A_{\rm f}^{-1}$ and $L=R A_{\rm f}^{-1}$
bounds $\|PK\|_{\rm HS}^2,\|PL\|_{\rm HS}^2$ by
$C\sqrt{kV},C u_0^2\sqrt{kV}$ respectively. Multiply
by $a^4/V$ for the second line and the last term of (4).

For the remaining difference $X=J_i-Fj_iG_i$, write
$X_x$ to indicate the translation. In a given class
$\mathcal C$ the supports are disjoint. Hence

$$
 \begin{aligned}
 \sum_{x\in\mathcal C\ {\rm translations}}\|P X_x\|_{\rm HS}^2
 &\le \sqrt k\left\|
   \sum_{x\in\mathcal C\ {\rm translations}}X_xX_x^\dagger
                                                   \right\|_{\rm HS}\\
 &\le \sqrt k\left(\sum_{x\in\mathcal C\ {\rm translations}}
                            \|X_x\|_{\rm HS}^4\right)^{1/2}.
 \end{aligned}
$$

Cauchy–Schwarz over classes and division by $V$
give $a^2\sqrt{k/V}\|X\|_{L^4}^2$. Section 2 bounds
this by $C a^4 u_0^2\sqrt{k/V}$, proving (7).

Write $\Pi_s$ for the projection through $s$ of $|A|$.
Its rank is at most $CV(s+u_0)^4$ by all rank inverse §4.
For (2) take $H=A^{-1}$, $v=m$, $P=0$. For (3) take
$H$ the inverse of $A$ above $\tau$ and zero elsewhere,
$v=\tau$, $P=\Pi_\tau$. In either case $AH=HA=1-P$.
In the following identity restore the fixed spin factor
$\mathrm{chir}\, C^{-1}$ on the right and the minus sign
for the contribution in (1). Put

$$
 T_{ij}=a^{-1}(J_i^\dagger W_j+W_i^\dagger J_j-W_i^\dagger A W_j).
$$

Expanding both errors in (4) gives exactly

$$
 \begin{aligned}
 a^{-1}J_i^\dagger H J_j
 &=T_{ij}+a^{-1}e_i^\dagger H e_j\\
 &\quad-a^{-1}(J_i^\dagger P W_j+W_i^\dagger P J_j
                                      -W_i^\dagger P A W_j).
 \end{aligned}                                                       \tag{8}
$$

The projection terms together are bounded pointwise
by $C$ for (3) since $\tau a\le1$. Their first mean
norm is at most $C[a(\tau+u_0)]^3$ by (7), using
$\|PA\|\le\tau$ in the last one. The restriction in
(3) is skew after restoring the charge factor, since
$|D|^2=(D+D^\dagger)/2$ is charge symmetric under
transpose and commutes with $D$ and chirality.

For the inverse term, (6) immediately gives

$$
 \|a^{-1}e_i^\dagger H e_j\|_{L^2}
            \le C(a u_0)^2/(a v).
$$

Its **first** mean norm is at most

$$
                   C\left[(a u_0)^2+
                            \frac{(a u_0)^4}{a v}\right].            \tag{9}
$$

Indeed on $|A|>1/a$ use (6) and $\|H\|\le a$ on that
space. On $|A|\le u_0$ use (7) and $\|H\|\le1/v$.
On a band $s<|A|\le2s$ with $u_0\le s\le1/a$,
(7) and Cauchy–Schwarz give $C a^3 u_0^2 s$. Sum
geometrically from $s=u_0$ to $1/a$, cutting the last
band there. This is the gain over estimating the first
mean with the norm of the inverse on the entire space.

## 4. The color trace of the first variation

The completion (8) uses the same idea as the full trace in
[geometric transport §3](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**.
Here the rows at the two ends need not agree. Let
$d_{ij}=d(y_i,y_j)$, $b_{ij}=(a/(a+d_{ij}))^3$.
In this section take a common vertex and transport its
color into each root along fixed translated paths of
length at most $C_*' L$, with $L\ge a+d_{ij}$.
Compute matrices between the resulting root frames,
writing the corresponding maps in (4) with these
rotations on the right of $J_i,G_i$. This changes no
norm in (5)–(9). Let $T_{ij,{\rm f}}=a^{-1}j_i^\dagger U_j$
on one copy. It is scalar in color and has norm at most
$C b_{ij}$ by (5).

Expand $A W_j=Fj_jG_j+R U_j G_j$ in $T_{ij}$.
The term with $R$ is

$$
             Y_{ij}=-a^{-1}G_i^\dagger U_i^\dagger F^\dagger
                                                     R U_j G_j .
$$

Write $\widetilde T_{ij}$ for $T_{ij}$ with just
$Y_{ij}$ replaced by $Y_{ij}/\max(1,\|Y_{ij}\|)$.
This truncation is made only in the proof. The difference
is included in the error of §5. We claim

$$
 \boxed{\begin{aligned}
 \|\widetilde T_{ij}\|&\le C,\\
 \|\widetilde T_{ij}-T_{ij,{\rm f}}\|_{L^2}
                           &\le C L u_0 b_{ij},\\
 \|\operatorname{tr}_{\rm color}
          (\widetilde T_{ij}-T_{ij,{\rm f}})\|_{L^1}
                           &\le C (L u_0)^2 b_{ij}.
 \end{aligned}}                                                       \tag{10}
$$

For the three terms without $R$, the scalar spatial
weights have absolute sum at most $C b_{ij}$ by (5)
on the cell of either end, after division by $a$.
At each site the color matrices are products of two
frames into the copies, or include the projection
$F(z)^\dagger F(z)$ between them. More explicitly, if
$O_i(z)$ transports from the common vertex via $y_i$
to $z$ in its cell, the first term has color
$O_i(z)^T F(z) G_j$, the second its exchanged transpose,
and the third $G_i^\dagger F(z)^\dagger F(z)G_j$.
All maps from the vertex to copies here are real
isometries. The fourth mean norm of the difference
of any two of these frames is at most $C L u_0$
by telescoping the chosen paths. For two such isometries
$B_1,B_2$,

$$
 \operatorname{tr}(B_1^\dagger B_2-1)
                      =-\tfrac12\|B_1-B_2\|_{\rm HS}^2 .
$$

For the third term, inserting $1-F(z)^\dagger F(z)$
costs two frame differences since it kills
$F(z)^\dagger O_j(z)$. This proves all three bounds
for these terms together with the free subtraction.

For $Y_{ij}$ write $f_i(z)=a^2/(a+d(z,y_i))^3$.
For $l=0,1$ we use

$$
 \sum_{z\ {\rm sites}}[a+d(z,y_i)+d(z,y_j)]^l f_i(z)f_j(z)
                   \le \frac{C a^4}{(a+d_{ij})^{2-l}} .           \tag{11}
$$

In the union of the two balls of radius $2(a+d_{ij})$,
one denominator before cubing is at least
$(a+d_{ij})/2$, and the sum of the other inverse cube
is at most $C(a+d_{ij})$ by shell counting. Outside,
both distances are comparable and dyadic shells at
radius $r$ cost $C a^4 r^{l-2}$. Exponentially decaying
convolutions at either site preserve these estimates.
The block estimate for $R$ in §2, (5) and (11) give

$$
                \|Y_{ij}\|_{L^4}
                     \le C u_0(a+d_{ij}) b_{ij}\le C a u_0 .        \tag{12}
$$

To gain one more power in the color trace use the
Wilson contour of [momentum trace §§2–4](overlap_momentum_trace_dec13.md)
**91f4a6c1681606ccdc75c2fa8e0da525261d2b0c**.
For the Hermitian Wilson matrix $\mathrm{chir}\,H_0$
of that argument let $Z$ be its resolvent on the
indicated fixed contour, $Z_{\rm f}$ its free version
and $Q=(\mathrm{chir}\,H_0)F-F(\mathrm{chir}\,H_{0,{\rm f}})$.
Then $F^\dagger R$ is the contour integral with bounded
prefactor of

$$
   Z_{\rm f}F^\dagger Q Z_{\rm f}
       +Z_{\rm f}Q^\dagger Z Q Z_{\rm f} .
$$

This follows by expanding $F^\dagger Z$ once in
$F^\dagger Z Q Z_{\rm f}$. Each resolvent has
exponentially decaying blocks. Each $Q$ is supported
on hops with fourth mean norm at most $C u_0$.
Thus the second term in $Y_{ij}$ from this contour
has first mean norm at most
$C u_0^2 a^3/(a+d_{ij})^2$ by Cauchy–Schwarz and (11).

For the first term all free matrices are scalar in
color and copies. At a hop from $z'$ to $z$ put
$B=O(z,z')F(z')-F(z)$. The color trace is

$$
 \operatorname{tr}\!\left[G_i^\dagger F(z)^\dagger B G_j\right]
 =\operatorname{tr}(B F(z)^\dagger)
    +\operatorname{tr}\!\left[B(G_jG_i^\dagger-1)F(z)^\dagger\right].
$$

The first term is $-\|B\|_{\rm HS}^2/2$. For the second
use
$G_jG_i^\dagger-1=(G_j-G_i)G_i^\dagger-(1-G_iG_i^\dagger)$.
The first difference costs $C L u_0$ in second mean.
The projection applied to $F(z)^\dagger$ costs
$C d(z,y_i)u_0$ in second mean by telescoping from
$y_i$ to $z$, since it kills $F(y_i)^\dagger$.
All means use fixed relative displacements, so the
internal sum may first be written in those coordinates.
Cauchy–Schwarz and both estimates of (11) give at most

$$
 C u_0^2 a^3\left[\frac{L}{(a+d_{ij})^2}
                           +\frac1{a+d_{ij}}\right]
                 \le C(Lu_0)^2 b_{ij}.
$$

Finally the part removed from $Y_{ij}$ has first
mean norm at most $\|Y_{ij}\|_{L^2}^2\le C(Lu_0)^2 b_{ij}$
and second mean norm at most $\|Y_{ij}\|_{L^4}^2$.
Here we used the threshold one. Equation (12) also
bounds the retained term in second mean. This proves
(10), including the pointwise bound from (5) and
the truncation.

## 5. Every pairing and its contact terms

Pass from the actual matrix in (8) to $\widetilde T_{ij}$,
keeping the fixed spin factors and contact of (1).
On the common event the norm of the change has first
mean at most

$$
 C\left[(a u_0)^2+\frac{(a u_0)^4}{av}
            +\mathbf1_{\{m=0\}}(a\tau)^3\right]
$$

by (8)–(12), with the last term taken as zero in the
positive mass case. For $h\ge2$ its $h$th moment is
at most

$$
 C_h\left[(a u_0)^4(1+(av)^{-h})
            +\mathbf1_{\{m=0\}}(a\tau)^3\right].
$$

Indeed remove the projection terms first. These are
bounded and have the asserted first mean. The remaining
difference has second moment at most
$C(a u_0)^4(1+(av)^{-2})$ by (6), (8) and the fourth
power in (12). Its pointwise bound is $C(1+1/(av))$
by the original inverse bound and (10). This proves
the moment claim. In each ordered pairing, expand in
these changes. Other factors are bounded. A product of
$k$ changes is bounded by the mean of their $k$th powers,
and $t^k\le t+t^h$ for $1\le k\le h$, $t\ge0$.
Hence the cost is bounded by the respective right side
of (2) or (3).

For the remaining bounded products, draw an edge between
the two vertices of each paired field and keep all
specified gauge paths as additional edges between their
endpoints. An internal path vertex with a contraction
can equivalently split a path. Work separately in each
connected component. Put
$L=a+\max d_{ij}$ there, using zero for the maximum
if there are no paired fields. Choose a vertex, then
paths to all others using a spanning tree, with shortest
paths for the pair edges and the given gauge paths
elsewhere. Each resulting length is at most $C_h L$,
with the fixed list dependence of §1. Rotate all tensors
into this common frame. The color contractions are
unchanged by their invariance.

A gauge edge in that frame differs from identity in
second mean by at most $C_h L u_0$. Indeed it is a
closed path rotation $O$ and
$\|(O-1)F\|_{\rm HS}=\|O-1\|_{\rm HS}$ at the common
vertex. Telescope around the path. Its trace difference
is exactly $-\|O-1\|_{\rm HS}^2/2$. For the paired
fields (10) gives the corresponding bounds with the
extra factor $b_{ij}$. The free pair including the
contact costs $C b_{ij}$, since the contact is supported
at $d_{ij}=0$.

Expand the bounded product around all free entries.
A term with just one changed color matrix is a multiple
of its trace at each fixed spin entry. Indeed every
other matrix is color scalar, so the remaining linear
functional is invariant under simultaneous rotations.
Invariance under the three coordinate half turns removes
off-diagonal entries and the cyclic permutation equates
the diagonal coefficients. Thus each such term costs
at most $C_h(Lu_0)^2$ times the factor $b_{ij}$ of
a longest pair, if present. If that pair is unchanged,
its factor comes from the free entry.

For at least two changes use Cauchy–Schwarz on two,
including a longest pair if it changed. All remaining
entries are bounded. Again one retains its $b_{ij}$
or the factor one for no pairs. Since
$L^2(a/L)^3\le a^2$, the entire cost per component
is at most $C_h(a u_0)^2$. Telescope the components
using their bounded products and sum over the finitely
many pairings with the original signs. On the exceptional
set the actual and free coefficients cost at most
$C_h(1+(av)^{-h})$. Its probability is smaller than
$u_0^4$ eventually. This proves (2) and (3).

## 6. The full massless pair

For $h=1$ the original normalized coefficient also at
zero mass is $\mathbb E_0 B$, evaluating the full
inverse only on invertible fields. In fact a singular
field has at least four kernel slots by
[the quartet identity (7)–(8)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**.
Neither two sources nor their contact saturate these.
They contribute zero to the undivided pair polynomial.

Write $R_1=P_2/(V Z_0)$ as in
[fine susceptibility (1)](overlap_fine_susceptibility_dec14.md)
**1c02ecf7185b8a5dafeed5474473c7b7d565c215**,
with $P_2$ the integrated coefficient of $m^2$ and
$Z_0$ the massless partition. Then

$$
 \boxed{\displaystyle
  \mathbb E_0 |B-B_{\rm f}|
       \le C\left[(a u_0)^2+a^3 u_0^2\sqrt{R_1}\right].}           \tag{13}
$$

Use $\tau=u_0$ in (3). For the omitted pair the
translation mean of the absolute value is at most

$$
          \frac{C a^3}V\operatorname{Tr}
                 [\Pi_{u_0}|D|^{-1}].
$$

Indeed split the absolute inverse square root between
the two columns in Cauchy–Schwarz and sum separately
over the $a^4$ disjoint-cell classes of (7). The
expected rank divided by $V$ costs $C u_0^4$ by the
count and the exceptional probability. On invertible
fields, writing $v_i$ for the squared singular value
once per quartet and $p_0,p_2$ for the first two
mass coefficients,

$$
 \operatorname{Tr}[\Pi_{u_0}|D|^{-2}]
 \le 8\sum_{i\ {\rm quartets}}\frac{1-v_i}{v_i}
 =8 p_2/p_0 .
$$

Here $u_0^2\le1/2$ eventually. Integrating with the
vacuum density and adding the nonnegative singular
part of $P_2$ bounds the expected trace by $8 V R_1$.
Cauchy–Schwarz with the rank proves (13). In particular
$R_1$ bounded and $a^3u_0^2\to0$ would suffice for the
full pair. No uniform bound for $R_1$ follows here.

[Exact checks](check_overlap_blocked_propagator_dec14.py)
test the two-column identity, the projection correction,
color frames, contact signs, class counting and powers.
The estimates concern shrinking physical widths $a/N$.
The physical terminal width $N/32$, the low saturated
higher coefficients at zero mass and an interacting
limit at fixed physical separation remain open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
