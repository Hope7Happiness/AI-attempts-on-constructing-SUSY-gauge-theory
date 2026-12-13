# A separate subspace for each longitudinal run of overlap cells

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root,
proof and exact diagnostics. 13 December 2026, Los Angeles.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.

## 1. Averaging along just one direction

Use [the original hierarchy §§1–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**,
[the rectangular estimate (1)](overlap_rectangular_words_dec13.md)
**9414c32ae065763a6d87404ae670722b04e347a6**
and the [polynomial rank argument §§2–4](overlap_polynomial_rank_dec13.md)
**bd0fa872a77c65f6248e49812027060c6e28bc6b**.
Use its same three laws, the physical gauge marginal at
$0\le m\le1$, the homogeneous coefficient laws through
$j_{\rm f}(1/2)$ and the original zero-mass terminal top
in its own normalization. Retain the original collar,
periodic gauge and spatial spin, antiperiodic time spin,
positive Majorana exponent and full thermal half overlap.
Put $N=32b$, $b=3^i$, $V=N^4$, $\beta/\log N$ in a
compact positive interval, $\eta=\beta^{-1/220}$ and
$r_b=\lceil V\eta/b\rceil$.

Fix an axis $\mu$ and denote its unit lattice step by
$\hat\mu$. In this note $Q_{a,y}^{\rm cell}$ means the
twelve rows of **one** cell of ternary width $a\le b$
rooted at the fine site $y$. The notation $Q_{a,x}$
without the superscript continues to denote a whole grid.
For a real number $k>0$ and a positive matrix $P$, use

$$
     \operatorname{Tr}_k P
       =\sup_{\substack{0\le F\le1\\\operatorname{Tr}F\le k}}
                      \operatorname{Tr}(FP).
$$

This adds leading eigenvalues in decreasing order with
a fractional last weight if needed, by testing diagonal
entries in the eigenbasis. For a longitudinal run put

$$
 \begin{aligned}
 Y_{a,k}
  &=\frac1{12 V}\sum_{y\ {\rm fine\ roots}}
        \operatorname{Tr}_k\left(
          \frac1a\sum_{\substack{0\le z<a\\{\rm longitudinal\ shifts}}}
             (Q_{a,y+z\hat\mu}^{\rm cell})^T Q_{a,y+z\hat\mu}^{\rm cell}
                             \right),\\
 M_{a,k}&=\|Y_{a,k}\|_{L^{r_b}} .
 \end{aligned}
$$

There is a different optimizing subspace at **each**
$y$, common only to its $a$ shifts. For every fixed
$0<\epsilon<1$, uniformly over widths and directions,

$$
  \boxed{\displaystyle M_{a,k}\le C_\epsilon\eta
                    \qquad(0<k\le aN^{-\epsilon}).}                  \tag{1}
$$

The average is over roots on the given field before
taking the scalar moment norm. No randomization of the
spin seam or of the gauge law is used.

## 2. Paths avoiding a prescribed axis at the chosen edge

The elementary bound is $Y_{a,k}\le\min(1,k/12)$.
Suppose $k>\eta$, so $a>\eta N^\epsilon$. Take the
least ternary power $w\ge a N^{-\epsilon/8}$. For large
$N$ we have $w\ge N^{\epsilon/2}$.

Group four successive original steps at a time, so the
radix is $B=3^4=81$. For an offset
$Y\in\{0,\ldots,B-1\}^4$ in units of a width $\ell$,
follow the actual path from the width-$B\ell$ root to
the width-$\ell$ root. Use its last edge in a direction
$\nu\ne\mu$, provided there is such an edge and a
positive displacement in some direction different from
$\nu$ has already occurred. Call the other offsets
exceptional and denote their number by $d$.

We have
$$
             1\le d\le (4+9\cdot4)B=40 B<B^2 .                      \tag{2}
$$

Indeed the offsets supported on at most one axis give
at most $4B$. Two nonzero axes distinct from $\mu$
ensure a usable edge by monotonicity. Otherwise a
remaining exceptional offset has just one such axis
$\nu$ and all $\nu$ steps precede every $\mu$ step.
If the last $\nu$ step lies in digit $j$ counted
from the coarsest, there are at most $3^j$ choices of
its coordinate and $3^{5-j}$ choices for the $\mu$
coordinate. This allows both to occur in the same
digit. Sum over three directions and four digits.

Put $\rho_t=(d/B^4)^t$ and let $J$ be least with
$\rho_J\le\eta$. Then $J=O(\log\beta)$ and $B^J w\le a$
eventually. In the width-$a$ cell use the first
nonexceptional offset, scanning groups of four digits
from the width-$w$ subcells upwards. For $0\le t<J$
fix the first such offset $Y$ after $t$ exceptional
ones. As in the polynomial rank argument the numbers are

$$
    \ell=B^t w,\qquad n=N/a,\qquad D=(a/(B\ell))^4 .
$$

There are $D$ parents in a cell and one chosen child
per parent. Denote its twelve-row map on the retained
$d^t$ width-$w$ subcells by $Q_{\ell,E_t}^{\rm cell}$,
suppressing the root. The product with its transpose
is $\rho_t1_{12}$. The weight before upper transport
in the whole map is $(\ell/a)^2=1/(B^2\sqrt D)$.

## 3. Replicating the tests, keeping the same gauge variables

Fix a base origin $x$ and a starting shift $z_0$ in
$\{0,\ldots,a-1\}$. For the chosen $\nu$ use transverse
shifts $0,3,\ldots,\ell-3$ in each of the other three
directions. Write $u$ for the two components other
than $\mu,\nu$ and $v$ for the component on $\mu$.
In each grid cell numbered by
$I\in\{0,\ldots,n-1\}^4$ take the root and shift

$$
     y=x+aI+u,\qquad z=(z_0+v)\bmod a ,
$$

where $u$ is included in the four-dimensional grid
with zeros in the other directions. The actual cell
root is $y+z\hat\mu$. Its test is $F_y$ of trace at
most $k$, the same for every $v$. The family $F_y$
can vary with the whole field. At fixed $u,v$ all the
roots still form a translated grid. Averaging $x,z_0$
uniformly and averaging $I,u,v$ gives precisely the
uniform average over $y,z$ in §1.

In each chosen path select the last $\ell$ positive
links of the edge of §2. The displacement on $\nu$
at its end is $Y_\nu\ell$. It has a transverse coordinate
nonzero modulo $B\ell$ because of the earlier displacement
on a different axis. Later edges are only in direction
$\mu$. The number of shifts and words is

$$
       p=(\ell/3)^3,\qquad M=p n^4 D=V/(27 B^4\ell).
$$

The transverse grids of distinct shifts are separated
modulo $\ell$ by at least three in one direction.
Reducing $z_0+v$ modulo $a$ preserves these residues
since $B\ell$ divides $a$. The path above width $B\ell$
uses only the transverse $B\ell$ grid for its $\nu$ links
and cannot meet a selected segment, even across shifts.
Indeed shift differences modulo $B\ell$ have representatives
of modulus less than $\ell$ on each transverse axis.
Within the four steps, different parents have disjoint
interiors in their shift and only the one designated
path is used. The selected segment is traversed once.
Below these steps all paths stay in the $\nu$ interval
$[Y_\nu\ell,(Y_\nu+1)\ell)$ within the parent, disjoint
from the selected interval $[(Y_\nu-1)\ell,Y_\nu\ell)$.
All shifts agree longitudinally on $\nu$. Thus no
other factors use the selected links and no two
selected links share a plaquette. The assertions
include wraps on the torus.

Stack outputs with blocks of twelve rows for $I,u,v$.
Use a separate copy of the fine input space for each
$I,u$, with the same $F_y$ on that copy for every $v$.
This is just a direct sum of tests on one field. For
each of the nine centered adjoint entries write the
stacked map for this entry as
$$
    \frac{\sqrt{\rho_t}}{B^2\sqrt D}
                \sum_{j\ {\rm words}}G_j T_j .
$$
The matrices $T_j$ of the rectangular estimate
each contain the map $Q_{\ell,E_t}^{\rm cell}/\sqrt{\rho_t}$
on the indicated input copy, followed by an exterior
matrix of norm at most one into one output block.
They have squared Hilbert–Schmidt norm at most twelve,
disjoint inputs within each output block and output
square sum at most $D1$.

The total test trace is at most
$K=n^4(\ell/3)^2 k$. This lies between one and $12V$
eventually by $k>\eta$, $w\ge N^{\epsilon/2}$ and $k\le a$.
The rectangular estimate applies on the span of the
input rows of all $T_j$, of dimension at most
$12M\le12V$. Indeed compress the direct sum test to
that span. Both squared norms and the input trace in
the estimate use only this compression, still a positive
contraction of trace at most $K$. One may use ordered
Gram–Schmidt there and pad by zero. The output dimension
is at most $12V$ as well.

## 4. Passing to a finer run

In rectangular estimate (1) take $q=2r_b$, $h=D$.
Here $\ell$ dominates every fixed power of $\beta$,
$M\le V\eta/\beta$ and $(k_0+q)/M\le C\eta$ as in the
polynomial rank proof, since $\ell\le b$.
After division by $\sqrt M$ the squared error in the
$L^{2r_b}$ estimate costs at most

$$
       C\left(\eta+\frac{KD\log^2(2V)}M\right)
       =C\left(\eta+\frac{3k\log^2(2V)}\ell\right)
       \le C'\eta .                                                  \tag{3}
$$

For a fixed $t,Y$ write $Q_{a,y+z\hat\mu;t,Y}^{\rm cell}$
for the original cell map restricted to this group.
Let $Y_{a,k;t,Y}$ denote §1's quantity with this map.
For the input square before the probability norm define

$$
 U_{t,Y}=\sup_{(F_y)}
   \frac{1}{12 V a D}
    \sum_{\substack{y,\ 0\le z<a,\ 1\le j\le D\\
                     {\rm roots,\ shifts,\ parents}}}
       \operatorname{Tr}\!\left(
             F_y (Q_{\ell,E_t}^{\rm cell})^T Q_{\ell,E_t}^{\rm cell}
                         \right),
$$

using the chosen child of parent $j$ at root $y+z\hat\mu$.
Then

$$
 \|\sqrt{Y_{a,k;t,Y}}\|_{L^{2r_b}}
     \le C\left(\|\sqrt{U_{t,Y}}\|_{L^{2r_b}}
                              +\sqrt{\rho_t\eta}\right).             \tag{4}
$$

Indeed divide the stacked squared norm by $12pn^4$,
include the map factor of §3, and average over $x,z_0$.
This costs $\sqrt{\rho_t}/(B^2\sqrt{12})$ on the
rectangular bound divided by $\sqrt M$. The input
square per word is bounded by the same child square
divided by $\rho_t$, which cancels this fraction.
The common family $F_y$ allows taking the average
before the supremum there. The error is already
uniform in the tests, so the triangle inequality on
its square in $L^{r_b}$ suffices. Sum the nine entries
by triangle inequality on the original maps.

Let $D_{\min}=(a/(B^J w))^4$ and $k'=k/(\eta D_{\min})$.
We claim the fieldwise estimate

$$
          U_{t,Y}\le (d/B^2)^{2t}(Y_{w,k'}+2\eta).                   \tag{5}
$$

Apply Cauchy to the $d^t$ subcells of each chosen
child, exactly as in polynomial rank (3). This bounds
its square by $\rho_t$ times the sum of their
width-$w$ squares. Split the $a$ values of $z$ into
consecutive intervals of length $w$. For a fixed
$y$, interval and each of the $D d^t$ subcells, compress
$F_y$ to the union of the sites used by this subcell
along that interval. This leaves its contribution
unchanged. These unions have multiplicity at most
two. Indeed the starts are distinct on a width-$w$
grid, with transverse side $w$ and longitudinal span
$2w-1$, including at the periodic or signed seam.
Thus the sum of compressed traces is at most $2k$.

For each compression of trace at most $k'$ use the
optimal run of §1 at width $w$ rooted at its starting
site. For a compression of larger trace bound its
normalized contribution by one, since the twelve
rows are orthonormal. There are at most $2k/k'$ such
compressions. For the first terms we can sum over
**all** subcells by nonnegativity. At fixed parent,
subcell and interval the starting site is a translate
of $y$, so its average gives $Y_{w,k'}$. Altogether

$$
   U_{t,Y}\le\rho_t\left[d^t Y_{w,k'}+\frac{2k}{D k'}\right]
          \le\rho_t d^t(Y_{w,k'}+2\eta).
$$

This is (5). In particular the many different tests
in §3 have not been charged the full rank $k$ in
each finer cell.

## 5. Summation and stopping

Sum (4) using (5), $d/B^2<1$, and the bounded number
of choices of $Y$ per level. The remainder after $J$
levels has relative trace $\rho_J\le\eta$. Triangle
inequality on the maps over all roots and shifts,
then on the moment norms, gives

$$
             \sqrt{M_{a,k}}
                 \le C\left(\sqrt{M_{w,k'}}+\sqrt\eta\right).
$$

Real $k'$ is allowed. In fact

$$
          \frac{k'}w=\frac{k}a\,
                    \frac{B^{4J}}{\eta}\left(\frac wa\right)^3
                 \le\frac{k}a\le N^{-\epsilon}
$$

eventually since $B^{4J}/\eta$ grows at most as a fixed
power of $\beta$. Each step decreases the width by
at least $N^{\epsilon/9}$ eventually. After at most
$\lceil9/\epsilon\rceil$ steps $k\le\eta$ must have
been reached, proving (1).

[Exact tests](check_overlap_longitudinal_runs_dec13.py)
check the digit and axis condition, cyclic shifts,
compression multiplicity, trace costs and stopping.
The result concerns the average over starting roots,
with a separate optimizing test on each run. It gives
no moment estimate at a deterministic root by itself.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
