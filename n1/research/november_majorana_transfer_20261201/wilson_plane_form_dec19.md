# A two-dimensional Wilson form estimate down to the inverse coupling parameter

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**45e030aaf409e7a36fb2bfb38bf1d0644ed6ae8b**.
Use the [rectangle bounds](wilson_plane_rectangles_dec19.md),
[line sign §2](wilson_line_sign_dec19.md) and the
[November WilsonFrame expansion](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216).
Keep the original adjoint Wilson operator, all twelve components
per site, periodic links and any of the sixteen real spin seams.
For $K=\operatorname{Re}D_W^\eta(0)$,
$H_m=\mathrm{chir}\,D_W^\eta(m)$ one has
$$
 H_{-1}^2\ge 1+\mathcal K,\qquad
 2\langle z,Kz\rangle
    =\sum_{\substack{xy\\\mathrm{unordered\ edges}}}
                     |z(x)-T_{xy}z(y)|^2 .
$$
Here $T_{xy}$ carries $y$ to $x$ in adjoint color with the spin
boundary sign. The local form proof also allows flat unitary phases.
For a fixed $0<\sigma<1/20$ and sufficiently large fixed $K_1$ use
$$
 \ell=1+\log\beta,\quad \frac{\ell^{80}}{\beta}\le u=|m|
                    \le\frac1{\sqrt\beta},\quad r=\lceil u^{-1/2}\rceil,
 \qquad s=2^{\lceil\log_2(K_1\ell^3/(u\sqrt\beta))\rceil}.
                                                                    \tag{1}
$$
All estimates are for sufficiently large periods with $\beta/\log N$
in a fixed compact positive interval. In particular
$s/r\le 2K_1\ell^{-37}$, $2s\le \sqrt\beta/\ell^4$ eventually.
The logarithmic powers in (1) keep room for the signed integral.

## 1. Ordered merging in a plane

Fix an axis pair in increasing order. In its plane take a rectangle
of between $s$ and $2s$ bonds per side. A node is split in each
direction of length greater than one into consecutive halves differing
by at most one, until individual faces remain. Each node $I$ has
$a_I$ faces and longer length $d$ in this note. At depth $j$ every
length is a floor or ceiling of the initial length divided by $2^j$,
with minimum one. Thus the aspect ratio is at most four. Use the
$a_I$ lower face corners as sites, excluding the two far edges.
Write $\|z\|_I^2$ for the sum of squared site norms there and
$\mathcal E_I$ for the internal edge sum in the preceding formula.
Put $A=2\ell^3/\sqrt\beta$. A subtree passes when
$$
      |1-U_J|\le A\sqrt{a_J}\quad
                   \text{at every node }J\text{ of the subtree}.    \tag{2}
$$
The holonomy starts at the lower corner, first along the first axis.
Define $v_I=\operatorname{Im} U_I$. For any one fixed real-linear
matrix $B(v)$ from [line sign (6)](wilson_line_sign_dec19.md), with
$\|B(v)\|\le C|v|$, its spin factor commutes with transports and
its color factor is a constant times the cross product by $v$.
For every fixed $\zeta>0$, on a passing subtree,
$$
 \boxed{\displaystyle
 \left|\sum_{\substack{f\in I\\\mathrm{faces}}}
   \langle z(x_f), B(v_f)z(x_f)\rangle\right|
 \le \zeta\mathcal E_I+
      \left(C A/d+C_\zeta A^2\ell^4\right)\|z\|_I^2.}                \tag{3}
$$
Here $x_f$ is the lower corner. The constants in the $A/d$ term
are independent of $\zeta$.

First, every axis rectangle inside $I$ has chord at most $C A d\ell$.
Subdivide the tree only across its boundary, accepting maximal nodes
inside. There are at most $C2^j$ boundary nodes at depth $j$, since
a straight boundary segment meets at most two rows or columns
transversely and at most $2^j$ along its length. Each accepted node
therefore costs at most $C A d/2^j$ at that level, with at most
$C2^j$ nodes. The chord of the whole loop is bounded by their sum.
Indeed recursively split the intersection of the rectangle with
each current node first in one axis and then the other. For a
vertical cut the whole loop equals the transported right loop
times the left loop. The transport is along the bottom to the cut.
For a horizontal cut it equals the bottom loop times the transported
top loop, using the left edge to the cut. These identities follow
by adjacent inverse cancellation on the shared side. Conjugation
preserves chord and $|1-UV|\le|1-U|+|1-V|$. There are $O(\ell)$
levels. This also proves the bound for rectangles touching the
outer boundary.

For any two anchors $x,y$ of $I$ and either ordered two-run path
between them let $P(x,y)$ be its transport. Write
$M_I=\max_{x\in I}|z(x)|$. We claim
$$
 \begin{aligned}
 M_I&\le C d^{-1}\|z\|_I+C\ell\sqrt{\mathcal E_I},\\
 |z(x)-P(x,y)z(y)|
    &\le C\ell\sqrt{\mathcal E_I}+C A d\ell^3 M_I .                 \tag{4}
 \end{aligned}
$$
For $x$ take the nested rectangles of anchors containing it. Sample
one uniform anchor at each size independently. At the singleton
use $x$. Join successive anchors by ordered coordinate runs.
At a parent of size $d'$ any given internal edge has probability
at most $C/d'$ to be used. For a horizontal run its row is fixed
by one of the two uniform endpoints, and for a vertical run the
column is fixed by the other. Each path has at most $2d'$ edges.
Cauchy–Schwarz bounds the expected sum of edge differences in norm
on the path by $C\sqrt{\mathcal E_I}$. For the first line apply
this to the scalar $|z|$ and average the top value, using
$||z(x)|-|z(y)||\le |z(x)-T_{xy}z(y)|$ for an edge.
For the second line use the same top anchor for the two constructions
at $x,y$. The concatenated path has $O(\ell)$ runs. Sorting the
axes uses at most $C\ell^2$ rectangular interchanges. They stay
within $I$ because each coordinate visits its original values in
the original order before canceling backtracks. Each change costs
at most twice the corresponding fundamental chord in the adjoint
representation. Flat phases cancel around these loops.
Take expectations of the edge and interchange bounds. This proves
(4) without a fixed path carrying all endpoint differences.

For one internal node of longer length $d'$, let $J$ run over its
children. The exact cut rule above gives its loop as an ordered
product of the transported child loops. Each path to a child is a
coordinate run or two such runs. On expanding the product,
the difference between the imaginary part and the sum of the
transported $v_J$ has size at most $C(A d')^2$. For this bound
expand in $U_J-1$ with at most four factors. The displacement of
the column from a child corner to the parent corner obeys (4)
in the parent. Thus the absolute error on replacing all child
pairings by the parent pairing is at most
$$
 C A d'\ell M\sqrt{\mathcal E}
                   +C(A d')^2\ell^3 M^2,
$$
where $M,\mathcal E$ refer to that parent. Apply the first line of
(4), and sum over the disjoint nodes at one level. The bound is
$$
 C A\ell\|z\|_I\sqrt{\mathcal E_I}
 +C A^2\ell^3\|z\|_I^2+
 C(A d\ell^2+A^2d^2\ell^5)\mathcal E_I .
$$
Summing over levels and applying Young's inequality to the first
term costs at most $\zeta\mathcal E_I/2+C_\zeta A^2\ell^4\|z\|_I^2$.
The energy coefficients from the last term tend to zero since
$A s\le4K_1\ell^6/(\beta u)$. The final pairing costs
$C A d M_I^2\le C A\|z\|_I^2/d+C A d\ell^2\mathcal E_I$.
This proves (3).

## 2. Stopping on the original lattice

In each axis partition the circle into intervals of $s$ to $2s-1$
bonds, placing any remainder in the last interval. For every plane
and each transverse position take the resulting top rectangles.
Assign each node to its lower corner. Define the site list
$\mathcal L_x$ to contain these assigned nodes and all individual
faces in the closed radius-five cube about $x$. A failed node means
failure of its own inequality in (2). A subtree can also fail
because of a proper descendant. Put
$$
 Y_I=|1-U_I|^2/a_I,\qquad
 Q_{Y_I}(h)=\Pr\{\operatorname{Bin}(\lceil2\beta\rceil,Y_I/4)
                        \ge3h\ell^6/4\},\quad h=1,2,\qquad
 q_x=1-\prod_{I\in\mathcal L_x}(1-Q_{Y_I}(2)).
$$
Here $Y_I\le4$. As in [line penalty (2)](wilson_line_penalty_dec19.md),
for any fixed $D_0$ eventually, with $X_I=\beta Y_I$,
$$
 X_I\le h\ell^6\ \Longrightarrow\ Q_{Y_I}(h)\le\beta^{-D_0},
 \qquad
 X_I\ge 2h\ell^6\ \Longrightarrow\ Q_{Y_I}(h)\ge1-\beta^{-D_0}.
                                                                    \tag{5}
$$
The mean lies between $X_I/2$ and $11X_I/20$ and the two exponential
tests at $\pm\log(4/3)$ suffice. The site scalar $q_x$ lies in
$[0,1]$, has degree at most $C\beta s\ell$ in the real link
coordinates and is independent of the spin seam. There are at
most $C\ell$ labels per site and at most $C\ell$ uses of a face
in all the **areas** of the lists. In particular (4) of the
rectangle estimate applies on regular periods to any sublist.

With $q$ acting on all twelve coordinates,
$$
 \boxed{\displaystyle H_{-1}^2\ge
               1-\frac{\sigma}{100}(K+u1)-121 q .}                  \tag{6}
$$
To prove this, use the anchored reduction of
[line sign (5)–(6)](wilson_line_sign_dec19.md) on all passing
singletons. Its cost is at most $\zeta\langle z,Kz\rangle+
C_\zeta A^2\|z\|^2$. On failed singletons use the original path
differences directly. Both endpoint maps are translations at each
term type. The weight sum $6(2+1+1+1)=30$ and the represented
chord bound two give at most sixty per affected site as in
[line penalty §2](wilson_line_penalty_dec19.md). At each such site
$q_x\ge1-\beta^{-D_0}$.

Take the maximal passing subtrees. They partition the remaining
singletons. Apply (3). All energy and $A^2\ell^4$ costs sum with
bounded overlap. On passing tops $A/d\le 2u/K_1$. For any other
maximal passing subtree its parent contains a failed node with
anchor $y$. On the parent sites, by the scalar construction of (4)
without any chord hypothesis,
$$
 \frac{A}{d}\|z\|_I^2\le C A d
                    (|z(y)|^2+\ell^2\mathcal E_{\rm parent}).
$$
There are at most $C\ell$ such uses of any site or edge. At $y$,
$q_y\ge1-\beta^{-D_0}$. Thus the cost of these terms is
$o(1)\langle z,(q+K)z\rangle$ by $A s\ell^3\to0$.
Choose $\zeta$ small and then $K_1$ large. Since
$A^2\ell^4/u\le4\ell^{-70}$, this proves (6). On columns supported
in a region meeting only passing top subtrees and with no failed
singletons in the radius-five lists there, the proof gives (6)
without the $121q$ term.

## 3. A second bound on regular cells

Let $L_a$ be the least power of two at least $16r$. Use a common
closed grid of $L_a$ bonds per axis on $N=n L_a$ with even $n$.
Then $16s\mid L_a$ eventually. In each cell $B$ use the plane
trees from §2 on the half-open grid of lower corners, so each
top has $s$ bonds per axis. Include all sixteen cell reflections
when testing the cell. Also fix a dyadic length $M_0$ independent
of $\beta$, and a fixed small $\delta>0$. Mark every closed
$M_0$-cube of the aligned subdivision containing a face of chord
greater than $\delta$. Both choices will be specified in the
[reference construction](wilson_plane_phase_dec19.md).
All its vertices and the sites within distance six of these
vertices are called marked sites for $B$, including those outside
$B$. Their **index list** depends only on the links in $B$.

For every cell let
$$
 W(B)=\sum_{\substack{I:X_I>4\ell^6\\
                    \mathrm{all\ reflected\ trees\ in}\ B}}Y_I .
$$
This includes all original singletons and all faces of the closed
cell by reflection, including boundary faces. A marked cube
requires a singleton with $Y_I>\delta^2$. Multiplicity of cubes
at a face is bounded. Thus the marked site count is at most
$C_{M_0,\delta} W(B)$. We prove that there are local projections
$P_B$ (on spin times real site and color space, complexified)
and coordinate projections on the marked sites, whose sum over
all cells is denoted by $Q$, with
$$
 \begin{aligned}
 0\le Q\le C1,\quad [Q,\mathrm{chir}]&=0,\qquad
 H_{-1}^2\ge1-\tfrac1{10}(K+u1)-C Q,\\
 h_B=\lfloor C_1\ell^2 W(B)\rfloor
    &\ge \operatorname{rank}P_B+
               12\,\#\{\mathrm{marked\ sites\ for}\ B\}.             \tag{7}
 \end{aligned}
$$
The projections are Borel functions of links in $B$ and the fixed
real seam, spin independent and real symmetric on sites and color.
Here $C_1$ is sufficiently large and fixed. In particular $Q$ is a
different auxiliary operator from the polynomial site scalar $q$.

To verify (7), repeat the stopping calculation but retain the
$C A/d$ weight at every anchor of a nontop maximal passing subtree.
For each such subtree the sum of its squared weights is at most
$C A^2$. One failed node pays for at most four siblings at each
ancestor level and has $Y_I>A^2$. This costs at most $C\ell W(B)$
in the sum of squares over sites, including the bounded number of
planes and term types. For a failed singleton of chord at most
$\delta$, use the original two endpoints with weights at most
$C|1-U_f|$. Move their absolute squares to the lower corner along
the bounded paths of line sign §2. This costs at most $C\delta$
times the edge energy summed over the lattice, by bounded incidence.
The squared weights at the anchors sum to at most $C W(B)$.
Larger chords use the marked coordinate projections. Take $\delta$
small enough to absorb the energy term. Thus for a nonnegative
scalar site multiplier $W_B$ supported on $B$,
$$
 \sum_{\substack{x\in B\\\mathrm{sites}}} W_B(x)^2\le C\ell W(B),
 \quad 0\le W_B\le C .
$$
All the other errors can be made less than
$\langle z,(K+u1)z\rangle/20$ as in §2. This allocation uses
only the forward trees. The reflected tests ensure the same bound
regardless of how a cell is repeated.

Let $K_B$ be the restriction of the edge form to edges internal
to the closed cell with both endpoints retained. Write
$D=K_B+u1$. Its inverse square at each site satisfies
$$
             \operatorname{tr} (D^{-2})_{xx}\le C\ell .               \tag{8}
$$
Indeed the exponential of $-tK_B$ is dominated blockwise by the
scalar reflecting walk kernel. Expand after subtracting $K_B$
from $8\,1$ so every diagonal coefficient is nonnegative and
each off-diagonal block is a positive scalar times a unitary.
For the scalar interval of $n'=L_a+1$ sites the normalized
eigenvectors are the constant and the cosines
$\sqrt{2/n'}\cos(\pi j(k+1/2)/n')$,
$1\le j<n'$, $0\le k<n'$. The eigenvalues are
$1-\cos(\pi j/n')\ge2j^2/(n')^2$ by direct substitution,
including the two ends. Tensoring gives diagonal heat bound
$C((n')^{-1}+(1+t)^{-1/2})^4$. Integrating against
$t e^{-tu}$ proves (8) since $(n')^{-4}u^{-2}\le C$.

Set $T=D^{-1/2} W_B D^{-1/2}$ on the cell.
By $2W_B(x)W_B(y)\le W_B(x)^2+W_B(y)^2$ in the block trace,
$$
 \operatorname{Tr}T^2\le
 \sum_{\substack{x\in B\\\mathrm{sites}}}
      W_B(x)^2\operatorname{tr}(D^{-2})_{xx}\le C\ell^2 W(B).
$$
For a fixed small $\epsilon>0$, the part of $T$ above $\epsilon$
has rank at most $\epsilon^{-2}\operatorname{Tr}T^2$.
After congruence by $D^{1/2}$ this positive part is bounded by
$W_B$. Use its range projection $P_B$. Hence
$W_B\le\epsilon D+C P_B$. Every site or edge belongs to at most
sixteen closed cells. Choose $\epsilon$ so the resulting form
cost is at most $(K+u1)/20$. Marked coordinate projections also
have bounded overlap, since $L_a$ tends to infinity. Functional
calculus of real symmetric matrices gives the claimed reality and
Borel dependence. This proves (7) with an integer rank budget.

## 4. Probability and orientation

For $j$ distinct cells and integers $h_i\ge1$,
$$
 \boxed{\displaystyle
 \Pr\{h_{B_i}\ge h_i\ \text{for each }i\}
   \le\exp\!\left(-\frac{c\beta}{\ell^6}
                  \sum_{\substack{1\le i\le j\\\mathrm{cells}}}h_i\right)}
                                                                    \tag{9}
$$
under $\mathbb P_{\rm g}$ and $\mathbb P_{+u}^{(4)}$ separately.
For fixed depth, orientation and cell reflection the rectangles
are face-disjoint across the forward tiling. Use a bounded extra
coloring at shared walls if necessary. There are $C\ell$ classes
and at most $C j L_a^4\ell$ tests. By Hölder and
[rectangles (5)](wilson_plane_rectangles_dec19.md) the log moment of
$c\beta\sum_{i\ \mathrm{cells}} W(B_i)/\ell$ is at most
$C j L_a^4\ell e^{-c'\ell^6}$. Markov with (7) gives (9),
even with the indicated weaker logarithmic power.

If every $h_B=0$, all plaquettes have chord at most $\delta$
and $Q=0$. For every $u\le b\le1$,
$$
 \sigma_{\min}(D_W^\eta(-b))\ge b/2,\qquad
        \operatorname{Pf}(-CD_W^\eta(-b))/\operatorname{Pf}(C)>0 .   \tag{10}
$$
Take any unit column $z$ and let $t=\|H_{-b}z\|$. The real part
of the $D_W^\eta(-b)$ pairing gives $\langle z,Kz\rangle\le b+t$.
The signed remainder $\mathcal K$ need not be positive. Apply
**(7)** with $Q=0$, and use
$H_{-1}=H_{-b}-(1-b)\mathrm{chir}$, to obtain for this actual $t$
$$
 0\le\|H_{-1}z\|^2-1+\tfrac1{10}(b+t+u)
   \le (1-b+t)^2-1+\tfrac1{10}(b+t+u).
$$
The right side is increasing for $t\ge0$. Its value at $t=b/2$
is at most $-b+b^2/4+b/4\le-b/2<0$ because $u\le b\le1$.
Therefore $t>b/2$ for every unit column. In particular no column
of the small norm assumed in the [first review](wilson_plane_form_first_review_dec19.md)
can exist.
The form with $Q=0$ also holds for unitary spin phases by the
same proof, or by the open-cell conjugations removing the phases
in $D$ and $P_B$. Take $\delta<1/960$. The untwisted adjoint
index at $-1$ is divisible by four on this support by the
[index proof](../overlap_adjoint_20261205/nonabelian_center_index.md).
Use the [charge congruence §3](wilson_restricted_sign_dec12.md)
and continuity as in line sign (11). This gives (10) for every
real seam. A positive mass $+u$ has gap $u$ and positive sign
everywhere by accretivity and continuation.

The [exact tests](check_wilson_plane_form_dec19.py) check ordered cuts,
the scalar weights, anchor probabilities, stopping assignments,
the trace inequality and powers at both endpoints. Run
`python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_plane_form_dec19.py`.
The 11,034 assertions concern finite identities and inequalities.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
