# Small first derivatives of a whole thermal cluster in the hard measure

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **25a5c5338536ca36d70a1e318499826213f64ad5**.

Use [cluster opening §§1–2](overlap_cluster_opening_dec19.md),
blob **36b1130430bb25383c041b7713440a431077d814**,
[link divergence §§1–3](overlap_quartet_divergence_dec19.md),
blob **b9179b434666b304330024fb413938a9a0e04a93**, and
[the charged comparison §1](overlap_charge_vacuum_dec19.md),
blob **2caa73c801016529932a9365f918dfe7d3fa7db7**.
All estimates are in the original positive Majorana convention,
periodic links and spatial spin, antiperiodic time, full smooth
gauge weight $d\mu_\beta=w\,dU$ relative to product Haar.
$D$ is the [November half overlap, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
The raw axes are unit left rotations on the link three-spheres.

## 1. A uniform statement including stationary fields

Keep $N=32\cdot3^j$, $V=N^4$ and $\beta/\log N$ in a fixed
compact positive interval. In the following statement use the event
$\mathcal E$ of cluster opening (1) for fixed $q\ge1$, $h\ge0$,
index magnitude $2h$, at any fixed separated thresholds. The
low chiral spaces have quaternionic dimensions $q,q+h$.
Write $P$ for their joint orthogonal projection, $P_-,P_+$ for
its smaller and larger summands in the chosen order (fix either
order when $h=0$). Thus the low singular values are at most
$s_0/(2N)$, all others at least $g/(2N)$ with $0<s_0<g$.
With $G=2N\,\mathrm{chir}\,D$, $J=(1+G^2)^{-1/2}$,
the tests are
$$
 \sum_{\substack{f\\\mathrm{faces}}}(1-\operatorname{Tr}U_f/2)
 \le C_E V/\beta,\qquad \operatorname{Tr}J^2\le C_0 N^2,\qquad
 \#\{x:V|u(x)|\,|w'(x)|\ge\epsilon\}\ge\epsilon V
$$
for every unit $u,w'$ in the respective chiral spaces. The
prime distinguishes a test vector from the gauge density.
One may throughout intersect with the two-plane evaluation
test of charged comparison (1). Denote the chosen event by
$\mathcal A$ and any fixed strict relaxation by $\mathcal A'$,
with a positive gap still separating the spectral bounds.
The hard product $p_{\rm hard}$ uses one square root per
complementary complex singular value.

For a link $e$ let $B_e=w_e^{1/2}$ use the exponential endpoint
weight of link divergence (3). Take a smooth $0\le\xi_e\le1$
equal to one on the fixed regularity tests
$$
       V\|B_eP\|_{\rm HS}^2\le A,\quad
       N^2\|B_eJ\|_{\rm HS}^2\le A,\quad
       U_f\in K\quad(f\ni e)                                       \tag{1}
$$
and zero outside a fixed relaxation, as in
[real rotations §2](overlap_quartet_rotations_dec19.md).
Take $A$ sufficiently large and $K$ a sufficiently large compact
subcollar. Write $i$ for a link and one raw axis, $\xi_i=\xi_e$,
and $D_i$ for the raw derivative. Put
$$
                A_i=V P_+ D_i P_- .
$$
These matrices use $D$ in raw angles. The scaled axes of link
divergence would give different matrices. Quaternionic entries
below use the norm of the corresponding two by two complex block.

Let $\mathcal B$ be the part of $\mathcal A$ on which **some**
unit pair satisfies
$$
 \frac1V\sum_{\substack{i\\\mathrm{link\ axes}}}
                 \xi_i^2 |(w')^* A_i u|_{\mathbb H}^2
                              <\beta^{-24}.
$$
For every fixed $m>0$ and all sufficiently large $N$,
$$
 \boxed{\displaystyle
 \int_{\mathcal B}p_{\rm hard}\,d\mu_\beta
   \le C_m N^{-m}\int_{\mathcal A'}p_{\rm hard}\,d\mu_\beta .}       \tag{2}
$$
This retains the hard density at exact zeros. There is no
nonstationarity assumption in $\mathcal A$.

## 2. A derivative in moving chiral frames

The two-link placement in cluster opening §2 gives, for each
unit pair, at least $cV$ placements of a fixed shape $e,f$.
Both links satisfy (1), and some raw coordinate axes $i$ on $e$
and $j$ on $f$ satisfy
$$
 V|(w')^*(D_{ij}-D_iD_h^{-1}D_j-D_jD_h^{-1}D_i)u|_{\mathbb H}\ge c .
                                                                    \tag{3}
$$
Here $D_h^{-1}$ inverts $D$ on $1-P$ and is zero on $P$. Passing
from the unit directions there to the nine coordinate pairs costs
a fixed factor. For a witness to $\mathcal B$ at most
$V\beta^{-8}$ axes with $\xi_i=1$ have tested entry larger than
$\beta^{-8}$. Each is used a bounded number of times in this shape.
We may keep $c'V$ placements with (3) and
$|(w')^* A_i u|_{\mathbb H}\le\beta^{-8}$ simultaneously.

Take orthonormal quaternionic frames of the two spaces at a
reference. Nearby project these frames into the moving spaces
and multiply by the inverse positive square root of the new
Gram matrices. At the reference the first derivatives in these
frames have no component within the original spaces, by
$P P_j P=0$ for the raw derivative $P_j$. Chirality is fixed.
For two links satisfying (1), one has in these frames
$$
 \partial_j A_i
    =V P_+(D_{ij}-D_iD_h^{-1}D_j-D_jD_h^{-1}D_i)P_-+O(N^{-1}).       \tag{4}
$$
Indeed the sign contour in link divergence (7) gives
$D_j=B_f L_j B_f$ with $\|L_j\|\le C$.
On the separating circle for $G$ its resolvent $R$ satisfies
$|R|\le C J$. The formula for $P_j P$ with one insertion
$2N\,\mathrm{chir}\,D_j$ thus gives $\|P_jP\|\le C/\sqrt V$.
Differentiating $DP=PD$ on the two off-diagonal blocks gives
$$
 \begin{aligned}
 P_jP&=-D_h^{-1}D_jP+D_h^{-1}P_jP\,DP,\\
 PP_j&=-PD_jD_h^{-1}+PD\,PP_jD_h^{-1}.
 \end{aligned}
$$
On the left of the first error and right of the second insert
$B_e$. Each error then has norm at most $C/(N\sqrt V)$ since
$\|D_h^{-1}B_e\|+\|B_eD_h^{-1}\|\le C$ and $\|DP\|\le C/N$.
The other end of the remaining insertion costs $C/\sqrt V$.
This proves (4) for different links, the only case needed.
In particular the derivative of the tested entry in (3) has a
real quaternion component of absolute value at least $c''>0$.


## 3. Logarithmically many independent coordinates

Choose $d=\lceil\log N\rceil$ ordered placements from those
retained, imposing between every two distinct placements $x,y$
$$
       \operatorname{dist}(x,y)\ge N^{1/2},\qquad
       \|B_xD_h^{-1}B_y\|_{\rm HS}\le N^{-1}
                                                                    \tag{5}
$$
in both orders, with $B_x=(w_e+w_f)^{1/2}$ for the pair at $x$.
At least $(c_1 V)^d$ choices remain. Indeed for each retained
$x$ the sum of the squared norms in (5) over all $y$ is bounded
by a constant, as is the sum in the reverse order, by (1),
$|D_h^{-1}|\le C N J$ and bounded overlap of the weights.
Thus at most $C N^2$ placements per choice are removed by each
condition. This is also the bound for the distance test.
For $i,j$ on different chosen placements, the right side of
(4) is $O(N^{-1})$ by (5) and the exponential middle resolvent
of link divergence (7).

Fix the tuple and every exterior variable. On its $2d$ links
take product left exponential coordinates $z$ about any qualifying
reference with $|z|_\infty\le C_2\rho$, $\rho=\beta^{-4}$,
$C_2$ fixed. The following bounds are uniform in the tuple
and reference:
$$
 \begin{aligned}
 &\text{the entire box belongs to }\mathcal A',\\
 & C^{-1}\le
  \frac{(w p_{\rm hard})(z)}{(w p_{\rm hard})(0)}\le C,\\
 &\|A_i\|+\|\partial_j A_i\|+\|\partial_l\partial_j A_i\|\le C
            \quad(i,j,l\ \text{on selected links}).                \tag{6}
 \end{aligned}
$$
Here moving matrices are in the projected frames above, $D_i$
always uses the original left field, and the partial derivatives
in (6) are coordinate derivatives.

To verify these uniformities, on the separating circle and at
$\pm\mathrm i$ the base resolvents obey
$\|B_eR\|_{\rm HS}+\|RB_e\|_{\rm HS}\le C/N$ at every selected
link. Each differentiated Wilson resolvent in the sign contour
has two exponentially decreasing outer legs at the differentiated
links. In particular along the straight coordinate segment, using
uniform Wilson decay on the fixed collar,
$$
 \|(G(z)-G(0))R\|_{\rm HS}+\|R(G(z)-G(0))\|_{\rm HS}
 \le C d\rho,\qquad
 \|(G(z)-G(0))P(0)\|_{\rm HS}\le C d\rho\,N/\sqrt V .
$$
The local factors here are exactly those of link divergence (7)
after restoring the raw axes. The same estimates hold uniformly
on a bounded real interval of spectral parameters in the gap
at fixed distance from both original thresholds. Neumann inversion
therefore preserves separated heights with arbitrarily small
fixed relaxation. More explicitly, use circles just outside the
low bound and just inside the high bound. Their ranks are unchanged
and both equal the prescribed rank. It also preserves the bounds
on $B_e R$ and $R B_e$ and increases $\|J\|_{\rm HS}$ by at most
a factor $1+O(d\rho)$, using the resolvent at $\mathrm i$.
The Riesz difference multiplied on the right by $P(0)$, using
the moving resolvent localized on the left of the insertion,
costs $C d\rho/\sqrt V$. Equal ranks give the same bound up to
a fixed factor for $\|P(z)-P(0)\|$. Thus the local bounds on $P$
persist. The total deficit changes by $O(d\rho)$.
Pair corresponding frames by the projection above. For any
fixed unit column their sitewise differences multiplied by
$\sqrt V$ have mean square $O(d^2\rho^2/V)$. Discarding sites
where either rescaled original column exceeds a sufficiently
large fixed bound costs an arbitrarily small fixed fraction.
Markov's inequality on the frame differences then preserves all
co-presence and two-plane tests with the prescribed relaxation.
This argument is per pair with uniform counts.

For the gauge density the logarithmic price is $C(1+\beta)d\rho$
by the fixed incident margins. For the hard density differentiate
the trace of the smooth log on the hard band and zero on the
low band, as in link divergence §3. Each raw derivative costs
$C$ by the trace norm of $N B_e L_i B_e$ times the hard inverse
of $G$ inside the trace, using $\|B_e\|_{\rm HS}\le C$,
$\|B_e J\|_{\rm HS}\le C/N$. Thus the log price is $C d\rho$.
All selected faces keep their margin. If an untouched face has
zero weight the fiber contributes zero throughout.

For (6), first and second coordinate derivatives of the
projection cost $C/\sqrt V$. Indeed for one or two insertions
differentiate the Riesz integral with $P(z)$ on the right.
At the first hit from the right use $C N/\sqrt V$ on the low
column and $C/N$ on the preceding localized resolvent.
Each further insertion with its preceding resolvent costs
$C$. The twice differentiated stencil or sign has the same
two outer localized factors and prefactor $C N$. For the
complementary input use $P^2=P$ and self-adjointness.
The frame and its first two derivatives consequently cost
$C/\sqrt V$ after localization on a selected link, by differentiating
the Gram inverse square root in a fixed neighborhood of identity.
Differentiating $D_i$ up to twice gives products with the two
outer localized weights at selected links and bounded middle
norms. This follows by inserting at most three differentiated
fixed-range stencils in the sign contour, including derivatives
of the coordinate charts. These two localized low legs pay
the factor $V$ in $A_i$. This proves (6). The product Haar
Jacobian divided by its value at the center is bounded in both
directions by $\exp(C d\rho^2)$.

## 4. Volume of all small derivatives on a fiber

Use a maximal $\rho$-separated set of qualifying references for
the fixed tuple and exterior in the maximum of the individual
link distances. Inner coordinate cubes of side $c_2\rho$ are
disjoint, and the larger boxes of (6) cover, by fixed metric
comparisons at each link. In such a box take a net of the
unit pairs in the projected frames with mesh $\beta^{-9}$,
of cardinality at most $\beta^C$ since $q,h$ are fixed.
If the box qualifies at a point for this tuple, one net pair
has tested entries of modulus at most $2\beta^{-8}$ at every
selected first link. Some axes $i_x,j_x$ of its two links
and a real component at each placement have diagonal derivative
of modulus at least $c_3>0$ at this point. To check the use
of the box frames, the derivative of an orthonormal frame
within its plane differs from the reference-centered choice
by a skew matrix of norm $O(1/\sqrt V)$ by (6)'s frame bound.
The resulting two terms against the bounded $A_i$ vanish in
the limit. The coordinate axes differ from raw left axes by
$O(\rho)$, and quaternion components are taken in the chosen
pair coordinates. The net perturbation costs $C\beta^{-9}$
in a derivative.

Fix these choices, at most $\beta^C C_4^d$ possibilities.
Write $F_x(z)$ for the resulting real component of the first
link entry. The derivative matrix of the $d$ components in
the $d$ coordinates $z_{j_x}$ has off-diagonal entries at
most $C/N$ at the box center for **all** these choices by
(4)–(5). Every entry varies by at most $C d\rho$ on the
whole box by (6). If the chosen subset is nonempty, the
diagonal entries have fixed signs and absolute values at
least $c_3/2$ throughout the box. The off-diagonal absolute
row sums are $O(d/N+d^2\rho)=o(1)$. On fixing the other
$5d$ coordinates, integrate the derivative along the segment
between any two points $z,z'$ of that slice. In a coordinate
of largest difference the diagonal term gives
$$
                 |F(z)-F(z')|_\infty
                    \ge (c_3/4)|z-z'|_\infty .
$$
Consequently the small-entry set in the $d$ coordinates
fits in a box of side $C\beta^{-8}$. Its full coordinate
volume for all the choices is at most
$\beta^C C_5^d\rho^{5d}\beta^{-8d}$.

By (6) the integral on the covered part divided by that on
the disjoint inner cube is bounded above by
$\beta^C(C_6\beta^{-8}/\rho)^d$. Each inner cube is in
$\mathcal A'$. These are inequalities of fiber integrals,
so no measurable choice of centers is needed. All tested
sets are measurable by finite-dimensional compact projection
of the closed tests and countable approximation of strict
inequalities. Sum over the centers and integrate the exteriors.
Finally sum over at most $(C_7 V)^d$ tuples and divide by
$(c_1 V)^d$. The price is at most
$$
             \beta^C (C_8\beta^{-4})^{\lceil\log N\rceil} ,
$$
smaller than every fixed inverse power of $N$. This proves
(2). No bound for fields failing the hypotheses of
$\mathcal A$ is inferred.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
