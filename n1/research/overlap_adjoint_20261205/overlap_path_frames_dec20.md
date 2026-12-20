# One periodic frame for all straight segments through a growing length

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**3b406b13ce754b73f3da17b249a471f61a8f1258**.

## 1. The event

Keep the original pure probability $\mathbb P_{\rm g}$ with smooth
collar, thermal grid $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval,
$\ell=1+\log\beta$, of [corner frames](overlap_corner_frames_dec19.md)
at **fddb7a749391f731eb1e863c68ea7c518478eaea**.
In this proof the same pure result holds for Wilson on this grid.
Take a fixed $0<\delta\le1$ and let $r$ be the largest power of
three at most $\delta\beta/\ell^2$. For all sufficiently large $N$
there is an event $\mathcal G$ with
$$
 \mathbb P_{\rm g}(\mathcal G)
             \ge \exp[-C(V/r^4)(1+\log\ell+|\log\delta|)].           \tag{1}
$$
On this event there is a periodic unit quaternion frame $g_x$ such
that every straight axis segment from $x$ to $y$ of length
$1\le h\le r$, with ordered product $U_{xy}$, satisfies
$$
 \boxed{\displaystyle
       |1-g_x^{-1}U_{xy}g_y|\le C\sqrt{h\ell/\beta}.}                \tag{2}
$$
The constant in (2) is independent of $\delta$.
There is also a purely local assertion on a closed cube of side
$H\le r$. It needs only the rectangle condition below on that cube.
The frame then satisfies (2) for all its internal segments.

On each closed $r$-cube require for every internal rectangle $I$
of longer length $L_I$ that
$$
                   |1-U_I|\le K\sqrt{L_I\ell/\beta}.
$$
By [perimeter (1)](overlap_path_perimeter_dec20.md)
at **7141e276b4565e432fc255eb049d30129dcb6c3f** the probability
of failure in any **one specified cube** is at most
$C(r+1)^8\exp(-c K^2\ell)=o(1)$ for fixed $K$ large enough.
Fix this $K$. Also require the 32 straight products on its
coarse edges to have chord to one at most
$(3K+2)\sqrt{r\ell/\beta}$ in the original frame. Indeed the
sixteen coordinate-order paths from the lowest corner define
corner rotations for which every edge costs at most three
rectangle chords by interchange. Independent Haar rotations
within chord $\sqrt{r\ell/\beta}$ of these rotations give the
required edge conditions. Each ball has Haar mass at least
$c(r\ell/\beta)^{3/2}$ by the three-dimensional sphere volume
element. Invariance and Fubini as in corner frames §1 therefore
give joint probability at least $c'(r\ell/\beta)^{24}$ in
one cube. The two conditions are invariant under cube reflections,
using all corners and both chord orientations. Impose them on all
cubes to define $\mathcal G$. Apply the closed-cube slab inequality
(2) there to this one indicator. Since $N/r$ is even and
$r\ell/\beta\ge\delta/(3\ell)$, this proves (1). On $\mathcal G$
all rectangles of lengths at most $C_1r$ on the lift satisfy the
same rectangle bound with a constant depending on $C_1$. Cut
each side at grid planes and sum the bounded number of chords.

## 2. Comparing two paths at every scale

Use the periodic averaged paths of corner frames §2. Explicitly
let $d$ be the largest dyadic integer at most $r$. In one lift
choose the four offsets uniformly modulo $d$. At each dyadic
side $s=1,2,\ldots,d$ the lower anchor $x_s$ has each coordinate
equal to the largest integer below or equal to the corresponding
coordinate of $x$ congruent to that offset modulo $s$. Thus $x_1=x$.
Follow coordinate-order runs between successive anchors, ending
with the runs from $x_d$ to the lower corner of its original
half-open $r$-cube. Let $v_x$ be the average product from $x$
to this final vertex. Period translates permute the offsets and
translate the coarse grid to itself, giving a periodic $v_x$.

A path up to side $s$ differs from the ordered direct path to
that anchor by at most $C\sqrt{s\ell/\beta}$. To verify this
inductively, retain a sorted prefix of at most four runs. Append
the next at most four runs and sort these at most eight runs
by coordinate, cancelling or joining adjacent parallel runs.
Each of at most 28 swaps costs a rectangle chord with longer
length at most $Cs$ at this level. The sum of $\sqrt u$ over
dyadic levels $u\le s$ is at most $(1-2^{-1/2})^{-1}\sqrt s$.
The last move to the $r$-corner adds one such cost at scale $r$.
This also compares two ordered paths with a joining segment by
sorting their bounded number of runs at the final scale.

Two possible final corners at $x$ are connected by a bounded
number of coarse edges since their distance is at most $Cr$.
Inserting that connection costs $C\sqrt{r\ell/\beta}$ by the
edge condition. Sorting as above compares the original products
within $C\sqrt{r\ell/\beta}=o(1)$. Therefore $|v_x|\ge3/4$
eventually.

Couple the same offsets for $x,y$ at distance $h$ along an axis.
At a first common anchor of side $s>1$ the remaining products
agree, and comparison of both prefixes and the segment costs
$C\sqrt{s\ell/\beta}$ since $h<s$. The probability of this
event is at most $\min(1,2h/s)$ by the wall at side $s/2$.
In the absence of a meeting the final corners are still connected
by a bounded number of coarse edges. Thus
$$
 \begin{aligned}
 |v_x-U_{xy}v_y|
 &\le C\sqrt{\ell/\beta}\left[
     \sum_{\substack{2\le s\le d\\\rm dyadic\ levels}}
                 \min(1,2h/s)\sqrt s+\min(1,h/d)\sqrt r\right]\\
 &\le C'\sqrt{h\ell/\beta}.
 \end{aligned}
$$
The two geometric sums split at $h$ and $r<2d$.
Radial projection $g_x=v_x/|v_x|$ is equivariant and Lipschitz
on $|v_x|\ge3/4$. This gives (2). The maximum-norm Lipschitz
constant of the frame on $\mathcal G$ is at most $Cr$ by path
length, also for its differential on the open set $|v_x|>2/3$.

For the local assertion take $d$ the least dyadic integer at
least $H$. Clamp all anchors to the cube and use its fixed lowest
corner at the end. The probability of failure to meet can only
decrease. Even if clamping gives an earlier meeting that would
later separate, use only meetings of the **unclamped** paths in
the estimate. At a meeting of those paths all subsequent clamped
runs coincide. All sorting stays in the cube, since the clamped
paths descend coordinatewise and may be sorted as separate
prefixes from the two starting points. For the last comparison
sort the positive segment starting at the smaller endpoint
together with the path from the larger endpoint to the common
anchor, or to the fixed corner. More explicitly, first sort the
latter path to coordinate order. Move the positive segment right
only across the runs preceding its own axis and combine that axis.
All intermediate vertices are between the corresponding starting,
larger-endpoint and common-anchor coordinates, hence in the cube.
The last cost is $C\sqrt{H\ell/\beta}$ times at most $h/d$.
There is no coarse edge condition.

## 3. The ordered sum of logarithms

For an oriented bond $e=(x,y)$ write $X_e=\log(g_x^{-1}U_e g_y)$
with principal fundamental logarithm. In the direction of any
straight segment $I$ of length $h\le r$ one has
$$
 \boxed{\displaystyle
 \left|\frac1h\sum_{e\in I\ {\rm bonds}} X_e\right|
      \le C\left(\sqrt{\frac{\ell}{\beta h}}
                           +\frac{\ell^2}{\beta}\right).}          \tag{3}
$$
Indeed at each binary split of a subsegment, let $P,Q$ be its
successive framed unit products. Then
$$
             PQ-1=(P-1)+(Q-1)+(P-1)(Q-1).
$$
The last term costs at most $C\ell/\beta$ times the parent length
by (2). Halve lengths with integer rounding until single bonds.
At each depth the lengths sum to at most $h$ and the number of
depths is at most $1+\log_2 h$. The replacement of each framed
bond minus one by $X_e$ costs $C\ell/\beta$ by the log series.
Divide by $h$ and apply (2) at the top. This proves (3) with
noncommuting product order preserved. The same argument applies
to every internal segment of the local frame.

[Exact checks](check_overlap_path_frames_dec20.py) cover meetings,
clamping, lifts, binary products, log-series remainders in norm
majorants and the probability powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
