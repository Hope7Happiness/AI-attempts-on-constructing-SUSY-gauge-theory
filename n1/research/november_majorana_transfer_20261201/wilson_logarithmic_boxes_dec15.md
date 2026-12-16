# Logarithmic support volumes in the signed Wilson product estimate

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**e44ad93339fb660ee185daee73dc0e9892415fd5**.

## 1. Enlarged supports

Use [full cells (1)–(4)](wilson_full_cells_dec15.md)
**fb43f6125c0b54d4362ebb291d9676814ad0f26f**
at **cf48772f298e0c4227896b15fbbacc322b0e086c**.
Keep its signed integral $I^\eta$ with negative exponent
and charge divisor, all real spin signs, $Z_4$ with
four antiperiodic signs and every sufficiently large
integer side $N$. Keep $V=N^4$, $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval, and

$$
 \ell=1+\log\beta,\qquad A/\sqrt\beta\le u=|m|\le1/2592,
             \qquad r=\lceil u^{-1/2}\rceil .
$$

Here $A$ is the constant for [energy boxes (1)–(6)](wilson_energy_boxes_dec15.md)
**b1bcef7376f87e88649e32644270481923556a33**.
Use integer degree cap $R$ and closed cell side $L$
in bonds with $D_0$ fixed,

$$
 R\ge\ell,\qquad \max(4r,R\ell^7)\le L\le\sqrt\beta\,\ell^{D_0},
                          \qquad 8\mid L .
$$

Use the product $P$ in full cells §1, with $k$ ordinary
or initially unexpanded scalar factors, $p$ fixed-endpoint
transport entries of total length $\Lambda$, and the
following changes.

* The single-cube link polynomials and the link dependence
  of each matrix stencil entry may have radius up to
  $C_0\ell^{1/4}$. Keep the hopping range $r_1$ and fiber
  dimension fixed. The containing cube of an ordinary
  degree $d$ has radius $r_1d+r_0$ with
  $r_0=\lceil C_0\ell^{1/4}\rceil+2$. Keep unit supremum
  for the ordinary factors, deterministic unit or smaller
  endpoint columns and polynomial link degrees bounded by
  fixed powers of $\beta$.
* For an initially unexpanded factor of radius at most
  $C_1 R$, keep both its first expansion and the inclusion
  of all child cubes from full cells. Its bound is the
  product of $1+\beta^a Q_i$ over the assigned occurrences,
  possibly empty. Here $a\ge1$ is fixed. Use
  $0\le Q_i\le1$, a polynomial of degree at most
  $\beta^{d_0}$ on a listed cube of radius at most $r_0$
  contained in the parent. Require **bounded overlap of
  the listed cubes at every site over the entire word**.
  Single faces can be placed in a unit cube. Put
  $D=100(a+100)$ here for the small-value exponent.
  With $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ require

$$
   Q_i\le\beta^{-D}
   \quad\text{when}\quad
     \sum_{f\ {\rm faces\ of\ its\ listed\ cube}} E_f
                                 \le T\ell/\beta .
$$

Take $T$ sufficiently large for these fixed constants.
For $h$ ordered deterministic site rows of norm at most
one and every fixed $\epsilon>0$,

$$
 \boxed{\displaystyle
 \frac1{Z_4}\left|I^\eta\!\left[P
               \prod_{j=1}^h\lambda(v_j)\right]\right|
 \le(C\sqrt\beta)^h
       \exp\!\left(\epsilon k+C(p+\Lambda/L)\right) .}             \tag{1}
$$

The overlap condition concerns only the exceptional
polynomials. The ordinary stencils may repeat without
restriction. Here are the changes to the proof.

## 2. Short folds for small polynomials

First take the regular comparison torus $N=nL$
with $n$ even. Use [closed cells §§2–4](wilson_cell_seminorm_dec15.md)
**88274f3741579bf313441e193abba53de222231a**.
Allow the stated majorant for each cell function,
with the overlap bound within the cell. Repeating
one cell by alternating reflections costs at most
a factor sixteen on the overlap since cells meet
only on their closed boundaries. Any sublist of $j$
occurrences therefore uses at most $C_2 j\ell$ distinct
faces, each in at most a fixed number $b$ of cubes.
If all $j$ cubes exceed their total energy threshold,
the sum over **distinct** faces exceeds $T j\ell/(b\beta)$.
Energy boxes (6) applied to that union gives

$$
 \mathbb P_{\rm g}(\text{all }j\text{ exceptions})
 \le\exp\left(C_3 j\ell-c_2 T j\ell/b\right)
                        \le\beta^{-4Dj}.                            \tag{2}
$$

Here $\mathbb P_{\rm g}$ is the unmodified pure gauge
probability and $c_2>0$ is its moment constant. The
linear entropy in (6) is important at this volume.
Choose $T$ first to give (2), uniformly in $j$.
The argument applies after any short folds to the
intact cubes, since a retained cube avoids both mirrors
and its two copies lie in disjoint interiors. Reflected
deficits are again deficits of unoriented faces.

Expand each $Q_i^2$ by the bound $\beta^{-2D}$ plus
the indicator of its exception. The pure expectation
of a product of $j$ such squares is at most
$(\beta^{-2D}+\beta^{-4D})^j$. For the cell majorant
$U_B$ repeated $M=n^4$ times by the reflections
$\mathcal R$, the same expansion in its fourth
power as in closed cells (3) gives

$$
          \mathbb E_{\rm g}(\mathcal R U_B)^4
                       \le\exp(C M L^4\beta^{4a-D}).
$$

Indeed there are at most $C M L^4$ occurrences by
site overlap, including the shared boundaries.

For the signed seminorm $\|\cdot\|_\square$ in closed
cells §2 take a sublist $S$ of one cell and start with
$j=M|S|$ occurrences of the repeated polynomial product.
Put $L_0=\lfloor\beta^{1/8}\rfloor$ and take
$\lceil N/L_0\rceil$ random half-space reflections per
axis as there. The conditional hit probability for
each intact cube is at most $C\ell^{1/4}/N$ per reflection.
On a hit use [the product Haar expansion §2](wilson_nested_cuts_dec13.md)
**05f36235fcc169c28191e916c1b0561a36ad7ef3**.
There are at most $B_0=\lceil C_4\ell\rceil$ links
per cube, with $C_4$ also covering the degree-one
cubes in §3. On each link the dimension of the
restricted quaternion polynomials is at most
$(1+\lceil\beta^{d_0}\rceil)^4$. The tensor product
coefficient vector has norm at most one. Its absolute
sum and the evaluation norms together cost at most
this dimension to power $B_0$. Splitting the crossing
links costs at most the same again. Hence the log
price is $C\ell^2$, with at most $B_0$ elementary
entries on any chosen term.

As in the cited gluing, an elementary entry crossing
a later mirror costs $C\ell$ with probability at most
$2/N$ and keeps at most one occurrence in each choice
of side after the auxiliary Haar change of variable.
The count of intact cubes plus $1/B_0$ per elementary
entry is nonincreasing in conditional mean. The mean
log cost and mean count of intact terminal occurrences
$j'$ consequently satisfy

$$
 \begin{aligned}
  \text{mean log cost}
    &\le Cj(\ell^{1/4}\ell^2+B_0\ell)/L_0,\\
  \mathbb E j'&\ge(1-C\ell^{1/4}/L_0)j .
 \end{aligned}
$$

All footprints lie over the original cubes, of
radius $o(L_0)$. Thus the probability of a nonempty
terminal word is at most $CjL_0^4/V$ by the folded
arc estimate used for closed cells (4). Applying
the same clipped second moment there with
$s=\beta^{-221/220}$ and the pure product estimate
above gives in $Z_4$ units a log bound

$$
 Cj(\ell^{9/4}/L_0+s L_0^4)
     -(D-1)(1-C\ell^{1/4}/L_0)j\log\beta
             \le -(D/2)j\log\beta .
$$

The estimate on the empty word costs zero in the log.
Taking the $M$th root gives
$\|\prod_{i\in S}Q_i\|_\square\le\beta^{-D|S|/2}$.
Hence $\|U_B\|_\square\le(1+\beta^{a-D/2})^{C L^4}
\le1+\beta^{-40}$. This proves both majorant inputs
of closed cells §4. The test for a failed **large**
cell is unchanged. In particular $s L^4=o(\beta)$
and the repeated failure still costs $e^{-c\beta M}$
under the pure law. The all-pass sign and gap, the
scalar triangle inequality and the ordered row bound
give closed cells (1) with exactly the same
$\beta^{-20}$ per active cell in the logarithm.

On an arbitrary integer torus use full cells §2.
Long intervals still cost at most $C V\ell$ before
the small power from the slab inequality since the
number of exceptional slots on each array is $O(V)$
by overlap. Regular repeated cells use the result just
proved. Thus full cells (2) holds, including its
surface term $C N^3 L\ell$.

## 3. The grid with growing entry support

In this section use $D$ for the support count of full
cells §3. Take the sum of ordinary degrees, $C_2 R$
per unexpanded factor where $C_2$ bounds the number
of constituents at first expansion, and $1/B_0$ per
elementary entry. Enlarge the fixed power in the Haar
dimension estimate to cover all stencil and scalar
degrees. At an actual degree-one cut the expansion
costs $C\ell^2$ in the log and does not increase $D$.
At higher degrees the number of possible intermediate
sites is still at most $C(1+d)^4$ by the **hopping**
range. Splitting a degree $d$ at degrees $j,j'$ with
$j+j'\le d$ puts the second center at distance at most
$r_1 j$ from the first. Thus

$$
             r_1j+(r_1j'+r_0)\le r_1d+r_0 .
$$

In particular there is only one copy of the enlarged
link radius on this side of the containment calculation.

Take $j_0$ least with $2^{j_0}\ge R$. Use the separated
bands of full cells §3 with

$$
     B_1=10(r_1+r_0+2),\qquad W_j=B_1(j+1)2^j ,
$$

using integer $r_1$. The top width is at most
$C R\ell^{5/4}=o(L)$. The possible hits of a child
from a successful split have diameter at most
$2r_1 2^{j-1}+2r_0+2<W_j-2W_{j-1}$, so at most
one of the two child bands can meet it. The choices
are made on the uncut integral before drawing the next
bit, just as in that proof. The expected number of
successes one level later is at most one per ordinary
success, or at most $C_2$ on the first expansion of
an intact factor. An ordinary degree $d$ enters at
its least adequate level and the first hit probability
is bounded by $C d\ell^{5/4}/L$. An intact factor
enters at the top, using $R$ in place of $d$. This
uses the uniform translation marginal of the entry
level and the minimum spacing $L$ between planes.
It also covers the singleton test at degree one.

There are at most $C\ell$ levels. Charging even the
largest log price $C\ell^2$ at each success gives
a total mean log cost at most $C D\ell^{17/4}/L$
on the four-axis grid. Existing elementary entries
are assigned whole at site planes. After this step
there are at most $C B_0 D$ scalar occurrences apart
from the path fragments. The intact exceptional cubes
are still in their parents and cubes of expanded
occurrences have been removed from the majorant.
With the same path subdivision, the log bound replacing
full cells (3) is therefore

$$
 \begin{aligned}
 h\log(C\sqrt\beta)+C D\ell^{17/4}/L + C\Lambda/L
   + C\beta^{-20}(B_0 D+p+\Lambda/L)+C N^3 L\ell .
 \end{aligned}                                                       \tag{3}
$$

The original elementary entries and those formed
later can be assigned on all axes because every
child lies in its parent.

## 4. Preliminary folds

Before using (3), perform the preliminary folds of
full cells §4. In a single such reflection use the
same bands, with two mirrors instead of the grid.
The possible hit probabilities above use $N$ in
place of $L$ since the mirror spacing is $N/2$.
A prior elementary entry can itself be bisected with
probability at most $2/N$ and log cost at most
$C\ell$. The count of such entries is at most
$B_0D$. This adds at most $C D\ell^2/N$ per step.
On taking the fair half the conditional mean of $D$
does not increase by the same auxiliary Haar gluing
as in §2. Copies of intact factors avoid the mirrors.
Their exceptional supports are in disjoint interiors
on opposite sides and keep the original overlap bound.

Consequently after $\lceil N/L\rceil$ folds per axis
the mean log cost excluding rows and paths is at most
$C kR\ell^{17/4}/L$, the mean support count at most
$C kR$. The row cost $Ch$ and path cost $C\Lambda/L$
in the mean log, mean path count bound $p+C\Lambda/L$
and mean row count $h$ are unchanged. Apply (3)
only to nonempty terms. The initial footprints still
have radius $O(L)$, and full cells (4) still bounds
the probability of their survival. Thus the surface
cost after averaging is at most
$C(k+h+p+\Lambda/L)L^5\ell/N$. Finally

$$
 R\ell^{17/4}/L\le\ell^{-11/4},\qquad
       B_0 R\beta^{-20}\longrightarrow0,\qquad
                L^5\ell/N\longrightarrow0 .
$$

This proves (1). A threshold on the sum over a cube
of logarithmic volume can now be used on each intact
occurrence. A separate construction must keep the
overlap bounded when a path visits many sites of
that cube.

[Exact diagnostics](check_wilson_logarithmic_boxes_dec15.py)
test oriented face sharing, the threshold cost, enlarged
band margins and support counts.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
