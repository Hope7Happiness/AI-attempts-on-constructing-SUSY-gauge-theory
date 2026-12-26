# A lower bound by folding near the flux sheets

Use the [same measure](../anchors.md) at the [pinned input](README.md#provenance).
Divide every face weight by $e^\beta w(1)$, writing $\bar Z$ for this
shift. Every gauge factor is at most one and ratios are unchanged.
Take $N=32\cdot3^j$, $V=N^4$, $0\le\beta\le K_0\log N$,
$m=e^{-t}$, $t\ge0$, $T=t+\log N$. Choose $2l\mid N$ with
$l\to\infty$ and $l/N\to0$. For $T\le N$ and every period label,
$$
 \boxed{\displaystyle
 \log \frac{Z_{B,m}}{Z_{0,m}}
       \ge -K\left(\frac{V}{l}T^2+N^2 l^2 T\right).}               \tag{F1}
$$
The first term pays for tile walls. The second pays for neighborhoods
of six sheets of dimension two. Dividing the numerator by $m^h$ can
only improve this bound.

## 1. Open tiles at positive mass

Partition into $M=(N/l)^4$ cubes of $l^4$ sites. For each tile $Q$,
double by reflection in each direction about its link walls, with
identity crossings and AP spin cuts on the doubled torus of size
$2l$ outside the original tile. Let $D^Q_m$ be the compression of
the exact doubled $D_m$ to the original tile. The doubled faces are
conjugate to internal faces or their inverses, or are identity.
Thus the full sign has the Wilson gap. Put $p_Q=|\det D^Q_m|^{1/2}$.
Since $2D-1$ is unitary, $\operatorname{Re}D_m\ge m$ as a Hermitian
form, giving singular values in $[m,1]$ also on compression.
Tile reflections preserve $p_Q$ by the spin conjugation and moving
seams of [pressure §2](../pressure.md). Let $J\le1$ be the integral
of $p_Q$ with internal shifted faces and probability Haar on internal links.

For a union of $M-r$ intact tiles without internal background we have
on every supported full field
$$
 \left|\log p_m-\sum_{Q\ {\rm intact}}\log p_Q\right|
        \le K\left(VT^2/l+r l^4 T\right).                          \tag{F2}
$$
Use identity blocks on the other $r l^4$ sites. Truncate the sign
separately in the full and doubled matrices using
[AP regulator §1](../../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md)
with degree $O(T)$ and norm error at most $mN^{-6}$. The orientation
gives the half determinant modulus. Each truncation costs $O(VN^{-6})$
in log by the floor. Polynomial rows agree away from width $O(T)$
along walls by signed path equality, placing AP cuts on tile walls.
The rank difference is at most $K(V T/l+r l^4)$. Singular-value counts
differ by at most that rank by restriction to the kernel of the
difference in min–max. Integrate against $ds/(2s)$ on $[m/2,2]$.
This proves (F2), also for tiles smaller than the range. Dropping
crossing weights with all tiles intact gives
$$
             \bar Z_{0,m}\le e^{K V T^2/l} J^M .                   \tag{F3}
$$

## 2. A boundary class with a usable interior sample

Put $c(U)=-\log(e^{-\beta}W_\beta(U)/w(1))\ge0$ on the open support.
For fundamental rotation angle $\theta\in[0,\pi]$ set
$\alpha=2\arcsin(1/480)$ and $\delta=2\alpha-\theta$.
On this support $\delta>0$ and
$$
 c_1/\delta-K\le c(U)\le K(1+\beta+\delta^{-1}).                   \tag{F4}
$$
The angle metric on unit quaternions is geodesic. Both bump arguments
have angles below $\alpha$ on a nonzero integrand, and the sum of
their distances to that cap is at most $\delta$. The bump exponent
denominator is comparable to distance to the cap by the simple zero
at $\alpha$. This gives the upper bound on the convolution needed for
the left side. A ball of radius $\delta/4$ about the midpoint of a
shortest arc between the centers has Haar mass at least $c_2\delta^3$
and both distances to the cap at least $\delta/4$. This proves
positivity for $\delta>0$ and the other direction including the Wilson cost.

Restrict internal links to a sufficiently small fixed ball at identity
and use $p_Q\ge m^{6l^4}$. This gives $J\ge e^{-K l^4 T}$.
Thus tile fields with $\sum_{f\subset Q}c(U_f)\le K' l^4 T$ carry
at least half the $J$ integral for large $K'$, by $p_Q\le1$.
Their smallest angular margin is at least $c_3/(l^4 T)$ by (F4).
Bin all tangential links on tile walls in chord cells of diameter
$\eta=N^{-8}$. There are at most $K l^3$ binned links,
so at most $e^{K l^3\log N}$ joint bins by a compact net.
Fix a heaviest restricted bin $\mathcal D$, retaining integral
at least $e^{-K l^3\log N}J$. Choose one tile $U^*$ in it.
Use $\mathcal D$ to constrain the independently integrated intact
tiles and $U^*$ to prescribe centers for the remaining links.
The interiors of intact tiles need not agree.

## 3. A graph map with constant value near all pair intersections

Let $s$ on the $N$-cycle be the alternating fold. On residues modulo
$2l$ it lists $0,\ldots,l-1,l-1,\ldots,0$. Choose centers $z_i$ on
the four coordinate cycles. Put
$$
 R=8l,\quad d_i(x)=(R-\operatorname{dist}_{N}(x_i,z_i))_+,\quad
 p_i=s(z_i-R)=s(z_i+R),\quad y_i=s(x_i).
$$
Here $p_i$ is a coordinate. For $d_i>0$, $|y_i-p_i|\le d_i$.
Let $D_2$ be the second largest depth counting ties. Let $S(y,p,a)$
move $y$ by $a$ integer steps toward $p$ and stop there. Define
$$
 F_i(x)=S(y_i,p_i,a_i),\qquad
 a_i=\begin{cases}
       \max_{j\ne i} d_j & d_i>0,\\
       (D_2-i l)_+ & d_i=0,\quad 1\le i\le4 .
      \end{cases}                                                  \tag{F5}
$$
Outside $D_2>0$ this is the usual fold. For $D_2\ge5l$ it is constant
$p=(p_i)$. Every edge maps to the same vertex or two adjacent vertices.

Indeed only depth $d_k$ and value $y_k$ can change on an edge in axis
$k$. If the depth stays fixed only $F_k$ can change, by at most one.
Orient the other edges with $d_k$ increasing from $a$ to $a+1$.
At $0\to1$ the first endpoint has $y_k=p_k$, so on this edge one
may use the first rule for $k$ at both ends. Set $b=\max_{j\ne k}d_j$.
If $a\ge b$, every other positive-depth coordinate is already
collapsed, $D_2=b$ is unchanged and only the $k$th output can move.
If $a<b$, the $k$th output is fixed at $p_k$. Among the other
positive depths only a unique strict maximum can have a noncollapsed
output, and its damping increases by at most one. When $D_2$ stays
fixed, inactive coordinates are unchanged. When $D_2$ increases
from $v$ to $v+1$ with $v<l$, inactive coordinates still do not
change. If $v\ge l$, every active coordinate is already collapsed
at both ends and at most one inactive coordinate can move, because
the steps of the four inactive dampings before saturation occupy
disjoint integer intervals $[il,(i+1)l)$. This proves the assertion
also at intersections of three or four strips.

Pull $U^*$ back along $F$, assigning identity to a collapsed edge.
Every elementary square maps to a closed walk of length at most four
in the open grid. After deletion of backtracks and constant steps
it is empty or one elementary square up to reversal and choice of
initial vertex. Thus no plaquette cost is created by composing
noncommuting curls.

There is a choice of centers for which the cost of all copied faces
in the enlarged region where **at least two coordinates** are within
$R+4l$ of their centers is at most $K N^2 l^2 T$. Indeed choose
$z_i$ independently uniformly and sum first over displacements $x-z$
in that region. For each fixed displacement the depths and dampings
are fixed. Each $F_i$ is one of $p_i,y_i+a_i,y_i-a_i$. Both $p_i$
and $y_i$ are uniform on the tile coordinate, so the point mass at
each possible value is at most $3/l$. The four coordinates are
independent. For a face based at $x$, bound its cost by the sum of
the costs of all template faces incident to $F(x)$. Its expected
cost is at most $4(3/l)^4\sum c(U^*_f)\le KT$. There are at most
$K N^2l^2$ such displacements and six orientations. This proves
existence. Fix the centers henceforth. Their choice moves only the
representative of the external class by [anchors](../anchors.md).

## 4. Inserting the flux and integrating a full-dimensional set

Choose a fixed integer $q$ with $\pi/q<1/4000$, and then $l>q+4$.
For each desired $ij$ with $i<j$, put a factor on the $i$-link at
$x_i=z_i$ depending only on $r=x_j-z_j$ in cyclic coordinates.
Use
$$
        \exp(-\mathrm i\sigma_3\pi(1-r/q))\quad(0\le r\le q)
$$
and identity at other residues. Multiply all factors on each link.
They commute. They lie entirely in $D_2\ge5l$ together with all
incident faces, where the unmodified pullback links are identity.
On $ij$ faces the jump from $r=-1$ to $0$ gives $-1$, canceled by
putting the external sheet at $x_i=z_i,x_j=z_j-1$. All remaining
angles have magnitude at most $\pi/q$. Other factors give zero curl
on that orientation. These sheets are closed and have the desired
periods. In particular no global projectively flat representative
has been assumed at odd parity.

Declare a tile removed if it meets $\{D_2>0\}$. Also remove its
neighbors in the tile grid at maximum coordinate distance one.
The removed sites and all faces touching them have base points in
the enlarged region of §3, so $r l^4\le K N^2l^2$ for $r$ removed
tiles. There is no change to the ordinary fold or any added factor
within one fine step of an intact tile. Draw intact tiles independently
from $\mathcal D$ with alternate folds in all axes, using their actual
internal Haar measures with internal gauge factors and $p_Q$. For
**every** link not internal to an intact tile integrate independently
over the chord ball of radius $\eta$ at the modified pullback link.
Their count is at most $K(V/l+N^2 l^2)$. The product of Haar masses is
at least $\exp[-K(V/l+N^2l^2)\log N]$.

For a face outside one intact interior, any incident intact internal
edge is tangential to a wall. Its link differs by at most $\eta$ from
the pullback by the joint bin, also for reversed edges. Thus the whole
face differs by at most $4\eta$, and angular errors are at most $K\eta$.
On unaffected folded crossings the target is identity. In the tube the
targets are identity, a small corrected angle, or a copied face. For
copies $K\eta$ is less than half the margin from §2 since $l^4T\le N^5$.
By (F4) the actual cost is at most $K(1+\beta+c(U_f^*))$ for a copy,
and $K(1+\beta)$ otherwise. The total cost outside intact interiors
is at most $K(V/l+N^2l^2)T$ by the choice in §3.

Apply the lower side of (F2). With the bin and volume payments,
$$
  \bar Z_{B,m}\ge J^{M-r}
      \exp[-K(V T^2/l+N^2l^2 T)].
$$
Since $J\le1$, (F3) proves (F1).

## 5. Exponents and the original zero mass

For $m\ge N^{-p}$ with $p$ fixed positive, take $l$ the largest power
of three below $N^{2/3}(\log N)^{1/3}$. Then $2l\mid N$ eventually.
This gives lower logarithmic error $K_p N^{10/3}(\log N)^{5/3}$.
For any label with an unused axis choose it as time, so (C1) of
[cuts](cuts.md) holds at both $B=C$ and zero background.
Take instead
$$
 t=N^{1/4}(\log N)^{3/8},\qquad
 l\asymp N^{3/4}(\log N)^{1/8}
$$
with the same divisor convention. For $0\le m\le1$ increase the
comparison mass to $v=\max(m,e^{-t})$. The cost of increasing
the numerator is at most $K[N^3+V(1+\log t)/t]$ by monotonicity
and (C1) if $m<v$. Increasing the denominator only helps a lower
bound. At $v$ use (F1) with its own $T\le t+\log N$. Thus
$$
    -K N^{15/4}(\log N)^{5/8}
         \le \log(Z_{B,m}/Z_{0,m})\le K N^3 .                       \tag{F6}
$$
This applies at zero mass for every single period. The upper side
uses (C5). The lower proof requires a literal coordinate spectator.
It does not infer one by changing basis modulo two. On this set
$h=0$. For $h=1$ there is no such axis and the first line of (C1)
would be false with its unadjusted zero denominator.
