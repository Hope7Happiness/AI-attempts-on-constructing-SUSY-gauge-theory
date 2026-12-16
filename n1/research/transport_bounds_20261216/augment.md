# Moving coincident overlap lines to distinct sites at every fixed order

Li Botao (李博滔), human operator. OpenAI Codex GPT-6 `/root/scope`,
16 December 2026, proof. [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
`overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D02.
Input `26b129885a391399e506eb9781f6badb5f4d6e26`.
The rank and support estimates below hold on individual admitted fields.

Use the original centered lines, kernel inclusions, periodic gauge and
spatial spin, thermal time, full adjoint Majorana law and notation of
[the position estimate](visibility.md). As in the [ordered coefficient
(1)](../overlap_adjoint_20261205/overlap_tree_moments_dec15.md),
repeating an identical line contributes zero by multilinearity in
each line strength. Distinct lines at the same site are retained. We extend its cubic-weight
inequality (7) to **every fixed even order**. In particular the
distinct-site test now covers the entire fixed terminal algebra.
No uniformity as the terminal grid grows is claimed.

The reason is that the overlap can have a small vector on a large
support without having a whole independent family of small vectors
there. If an attempted move of a duplicated line to a new site has
too small a coefficient, move it to an occupied site and try again
with a different line. The original lines at sites still untouched by
this search give exact triangular zeros.

## 1. A rank bound on any site set

For a set $S$ of $m\ge1$ sites, compress
$\sum_\mu(T_\mu+T_\mu^*)$ to the twelve complex components at each
of these sites. Write $J_S$ for this compression. Here $T_\mu$ includes
the adjoint link and spin seam. There is no complex subspace of
dimension $m$ supported in $S$ on which
$$
                 \|Dv\|^2\le \|v\|^2/2000                            \tag{1}
$$
holds for every vector.

Indeed use [WilsonFrame, H0 and H](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L51)
and [Safe.polar_square, Safe.polar_star and overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
Keep [the adjoint collar bounds](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md)
$H^2\ge1/2$ and $\|H\|\le13$. On chirality $\sigma=\pm1$, for
$v_\sigma$ supported on $S$,
$$
 \begin{aligned}
 3\|v_\sigma\|^2-\tfrac12\langle v_\sigma,J_S v_\sigma\rangle
 &=\langle v_\sigma,\sigma H v_\sigma\rangle\\
 &\le-\|v_\sigma\|^2/\sqrt2+(13+1/\sqrt2)\|Dv_\sigma\|^2.
 \end{aligned}
$$
The gamma differences change chirality. By spectral diagonalization
the polarity is a self-adjoint involution, so
$D=(1+\mathrm{chir}\,\mathrm{sign}(H))/2$ gives
$D^*D=(D+D^*)/2$, commuting with chirality. Thus
$\|Dv_\sigma\|^2$ equals the squared norm of the positive spectral
projection of $\sigma H$ on $v_\sigma$. Sum the two inequalities
using $\sum_\sigma\|Dv_\sigma\|^2=\|Dv\|^2$. Under (1),
$$
 3-\tfrac12\langle v,J_S v\rangle/\|v\|^2
 \le -1/\sqrt2+(13+1/\sqrt2)/2000<-7/10
$$
for each nonzero vector in that subspace. By the variational principle
$J_S$ would have at least $m$ eigenvalues greater than $37/5$. The
bipartite sign anticommutes with $J_S$, since $N$ is even and each
edge joins opposite parities. The opposite eigenvalues also occur.
But $N\ge96$ and each site has at most eight distinct neighbors,
each contributing a unitary twelve-dimensional block. This gives
$$
 2m(37/5)^2<\operatorname{Tr}(J_S^2)
     =12\sum_{x\in S}\deg_S(x)\le96m ,
$$
a contradiction. This argument allows arbitrary internal links.

## 2. A bound for a fixed occupied set

Let $M_k(A)$ be the maximum of $B$ over all ordered lists of $k$
fine lines whose set of occupied sites is **exactly** $A$, including
all spin chiralities and colors. An impossible list has maximum zero.
Use $M_0(\varnothing)=p_0$, the vacuum density. Fix even $k\ge2$
and set
$$
 \tau_1=1,\qquad
 \tau_{m+1}=\frac{\tau_m^m}{10^6 k^2(3k)^{2m-2}}\quad(1\le m<k).
$$
These are positive and decreasing. For $1\le |A|<k$ we claim
$$
 \boxed{\displaystyle
 \tau_k M_k(A)
 \le\sum_{y\notin A}M_k(A\cup\{y\})
        +M_{k-2}(A)+\sum_{y\in A}M_{k-2}(A\setminus\{y\}).}         \tag{2}
$$

Assume the right side is smaller and write $M=M_k(A)>0$.
Start with a maximizing list. Remember one original occupant line at
each site. From a list of positive reading on this same set with a
duplicated site $x$, move one of the lines there. For this slot take
the vector $f_Y$ of [the moving-line identity (2)](visibility.md)
divided by $\sqrt M$, denoting it by $f$. Use a single complex column
of the quaternionic vector, so its norm squared at each quaternionic
line $i$ is exactly $B(i,Y)/M$. In particular it vanishes on every
other line of the list. For the opposite chirality this follows from
the support of the vector. For the same chirality it follows from
duplicate rows or columns. The entries at the six lines of any site
in $A$ each have norm at most one, since the old site is still
occupied. The following bounds hold for every such move,
$$
 \sum_{y\notin A}\|f(y)\|^2\le 6\tau_k,\qquad
                         \|Df\|^2\le k\tau_k .                        \tag{3}
$$
The first inequality uses the exterior sum in (2). For the second,
use only the cofactor part of [the proof before (9)](visibility.md),
which has no restriction on site count. Namely $Df=(1-D)z/\sqrt M$
with a possible overall sign, $\|1-D\|\le1$, and the squared norm
of $z$ is the sum of the smaller readings obtained by deleting the
moving slot and one opposite partner. Each remaining list covers $A$
or $A$ minus one site, since removing just the moving slot left $A$
unchanged. There are at most $k$ choices. This keeps every forced
kernel column in the augmented minor.

Select an initial duplicated site and take $f_1$ moving its remembered
line. At stage $m$ we have distinct sites $S=\{x_1,\ldots,x_m\}$
and vectors $f_1,\ldots,f_m$. The list used for $f_i$ has reading at
least $\tau_i M$, has a duplication at $x_i$ and still contains every
original occupant outside $\{x_1,\ldots,x_{i-1}\}$. It moves the
remembered occupant at $x_i$.

If any $f_i$ for $i\le m$ has squared norm at least $\tau_{m+1}$
at a line on a site $x_{m+1}\in A\setminus S$, perform that move
in the list for $f_i$. Its new reading is at least $\tau_{m+1}M$.
It keeps every original line on undiscovered sites and creates a
duplication at $x_{m+1}$. The incoming line is distinct there, since
the reading is positive. Obtain $f_{m+1}$ by moving the remembered
original line at that site in this new list. This extends the stated
properties without changing the earlier lists. Stop when no such
line exists, necessarily by $m=|A|\le k-1$.

Write $P_S$ for restriction to $S$ followed by extension by zero,
and let $F$ have columns $P_S f_i$. For each $x_j$ choose the complex
unit vector in the remembered line pointing along its component of
$f_j$. The resulting $m$ test vectors are orthonormal. Their matrix
of pairings with $F$ is upper triangular with diagonal at least
$\sqrt{\tau_m}$. Indeed columns $i<j$ vanish on that remembered line.
The norm of $F$ is bounded by its Hilbert–Schmidt norm
$\sqrt{6m^2}\le3k$. Bounding the other $m-1$ singular values of the
pairing matrix by $3k$ and using its determinant yields
$$
 \|F c\|^2\ge \frac{\tau_m^m}{(3k)^{2m-2}}\|c\|^2
                  =10^6 k^2\tau_{m+1}\|c\|^2
$$
for every complex coefficient vector $c$.

At termination each squared column norm on $A\setminus S$ is at
most $6k\tau_{m+1}$. By (3), $\tau_k\le\tau_{m+1}$ and
$\|D\|\le1$,
$$
 \begin{aligned}
 \|DFc\|^2
 &\le \|c\|^2\sum_{i=1}^m\|D P_S f_i\|^2\\
 &\le 2m(k+6k+6)\tau_{m+1}\|c\|^2
 \le 20 k^2\tau_{m+1}\|c\|^2 .
 \end{aligned}
$$
The $m$-dimensional image of $F$ would therefore satisfy (1) on $m$
sites, since $20/10^6<1/2000$. This proves (2).

## 3. Summation with the cubic tree weight

Let $w(A)$ be the minimum tree product of the clipped distances cubed
on **distinct** sites of $A$, with value one at zero or one site.
Every list covering $A$ of size $q$ has weight
$N^{-3(k-q)}w(A)$. Indeed a minimizing tree may connect all copies
at each site with shortest edges, then contract those edges.
Use
$$
 H_{k,q}=\sum_{|A|=q}N^{-3(k-q)}w(A)M_k(A).
$$
Set impossible terms to zero. For $1\le q<k$, (2) implies
$$
 \tau_k H_{k,q}
 \le k 8^k H_{k,q+1}
          +N^{-6}H_{k-2,q}+V N^{-3}H_{k-2,q-1}.                      \tag{4}
$$
For the exterior term remove the new vertex from a minimizing tree,
reconnecting all its other neighbors to its nearest tree neighbor.
Each replacement edge costs at most eight times the original by
the triangle inequality. The removed nearest edge costs at least
$N^{-3}$, so $N^{-3}w(A)\le8^{q-1} w(A\cup\{y\})$.
There are $q+1\le k$ possible new vertices in the resulting set.
The same-site-set deletion gives $N^{-6}$ from two fewer repeats.
For the last term $w(A)\le w(A\setminus\{y\})$ by extending a
tree by one edge of cost at most one. There are at most $V$ ways
to restore the deleted site. This proves (4).

The full weighted sum over lists at size $q$ lies between $H_{k,q}$
and $(6k)^k H_{k,q}$. At $q=k$ it has pairwise distinct sites.
Multiply (4) by $x_b^k/Z_0$ and integrate with the original
$d\mu_\beta$. The lower degree costs satisfy
$$
 x_b^2(N^{-6}+V N^{-3})\le 2\cdot64^2/N
$$
because $V=N^4$ and $x_b\le64/N$. Iterate (4) from $q=k-1$ down
to one and sum the resulting bounds. In the notation of
[the position estimate](visibility.md), this proves
$$
 A_k\le C_k(A_k^{\rm sep}+N^{-1} A_{k-2}),\qquad
 A_k\le C'_k\sum_{j=0}^{k/2} N^{-j} A_{k-2j}^{\rm sep}              \tag{5}
$$
by induction from $A_0=1$. The constants can grow rapidly with $k$.
In particular no infinite-degree sum with a cutoff-dependent
terminal rank follows from (5).

Thus bounded separated cubic tree moments in the position estimate at
all required orders implies its pure-contact conclusion on any fixed
terminal grid. A lower bound for a noncontact signal there would
require growth of separated moments at some order. The actual
tree estimates at physical resolution remain open. The stronger
ordinary test fails by [the shortest-distance result](min_distance.md).
