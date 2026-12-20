# Filling a spatial Wilson cube at fixed boundary holonomy

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

## 1. The boundary estimate

Use the fundamental $SU(2)$ link product and Wilson face deficit
$E_f=1-\operatorname{tr}_{\mathbf 2}U_f/2$ of
[static limit §1](wilson_static_limit_dec19.md). Thus
$\|1-U_f\|_{\rm op}^2=2E_f$. Let $Q$ be a spatial cube of side
$n=2^j$ in bonds, with all oriented boundary bonds prescribed
and the usual inverse on reversal. Write $E_{\partial Q}$ for the
sum of deficits of the elementary squares on the six faces.
There is a choice of the remaining bonds with
$$
 \boxed{\displaystyle
 \sum_{\substack{f\subset Q\\\mathrm{elementary\ squares}}} E_f
   \le C\sum_{\substack{1\le d\le n\\\mathrm{dyadic\ lengths}}}
         \min\{d E_{\partial Q},n^2/d^3\}
   \le C' n^{1/2} E_{\partial Q}^{3/4}.}                             \tag{1}
$$
No restriction on the boundary links is imposed.
When the boundary is flat every square in the filling is flat.
This removes the fixed cost per boundary face in the spatial
comparison. The construction below is deterministic.

## 2. Coarse edges and the cost of one layer

Center the real cube of side $n$ at the origin. Take concentric
copies $t_d\partial Q$ of its surface at
$t_d=1-(d-1)/(2n)$ for $d=1,2,4,\ldots,n$. Use the images of the
$d$-grids on the original faces. On every edge of such a grid
prescribe the ordered product along its original length-$d$ edge
on $\partial Q$. Thus all coarse data are in the frames of
the corresponding original vertices.

Between $t_d$ and $t_{2d}$ use one solid per $2d$-square, bounded
by its two copies and four radial trapezoids. The outer base has
four $d$-squares. Each trapezoid has its outer edge divided in two.
Give the four radial edges identity transport. Its two bases then
give the same product along each side, so the trapezoid holonomy is
one. Use the last cube of side $t_n n$ as a single solid.
A solid of scale $d$ has diameter at most $Cd$ and inradius at
least $cd$, and each of its planar faces has the corresponding
two-dimensional bounds. Indeed $1/2\le t_d\le1$, the normal
separation in a layer is $d/4$ and the tangential shift of any
vertex is at most $\sqrt2\,d/4$. All edge pieces have lengths
between $cd$ and $Cd$. The final cube has scale $n$.
The number of faces and edges of an individual solid is bounded.

For a solid $P$ let $\delta_P$ be the largest chord
$\|1-U\|_{\rm op}$ of its face products, taking the **four**
outer squares separately. For the last cube take its six faces.
On the original boundary the product about any $d$-square is
an ordered product of conjugates of its elementary plaquettes,
with the chosen traversal orientations. One can peel strips of
squares, cancelling the two traversals of each common edge after
transport to the same base vertex. Chord subadditivity under
unitary multiplication and Cauchy–Schwarz give
$$
 \|1-U_{\rm square}\|_{\rm op}^2
 \le 2d^2\sum_{f\ {\rm in\ the\ square}} E_f .
$$
The upper square at scale $2d$ uses the same argument with $2d$.
There are $6(n/(2d))^2$ solids in a layer. Hence, including the
last cube by the same estimates,
$$
 \sum_{P\ {\rm of\ scale}\ d}\delta_P^2
       \le C\min\{d^2 E_{\partial Q},(n/d)^2\}.                      \tag{2}
$$

## 3. Interpolation on a solid

We give the details ensuring that neighboring solids use exactly
the same transports on their common face. Use local frames
and piecewise smooth anti-Hermitian traceless matrix one-forms $A$.
Along a curve the product starting at its initial point solves
$\dot U=U A(\dot x)$, $U(0)=1$. In a new frame $g$ the product
from $x$ to $y$ is $g(x)U g(y)^{-1}$,
$$
 A^g=gAg^{-1}-(dg)g^{-1},\qquad
 dA^g+A^g\wedge A^g=g(dA+A\wedge A)g^{-1}.
$$
Here $d$ acting on forms is exterior differentiation. Differentiating
the product and using $d(g^{-1})=-g^{-1}(dg)g^{-1}$ proves the
identities. Norms of forms below are on unit tangent vectors.

On each polygon fix vertex frames along a tree of its edges so
all tree products become one. The last edge is its face product
up to conjugation or inversion. In those frames put the constant
connection $\log U_e/L_e$ on the oriented edge of length $L_e$
using arc length, choosing a shortest logarithm and its negative
on reversal. Its norm is at most $C\delta_P/d$, since
$|\theta|\le(\pi/2)|1-e^{i\theta}|$ for $|\theta|\le\pi$.
On a shared edge two such descriptions are related by a change
of frame. In fact for old and new constant coefficients $A_0,A_1$
the map
$$
 g(s)=e^{-s A_1}g(0)e^{s A_0},\qquad 0\le s\le L_e,
$$
has precisely the prescribed other endpoint by the edge product
rule, and $\|g'\|\le\|A_0\|+\|A_1\|$. The map is unique with the
given initial value. Thus these identifications compose on edges.

Extend the form from the perimeter of the polygon by cones.
For a point on the segment from the center to the perimeter let
$\rho$ be the fraction of the segment and $\pi$ projection back
to the perimeter. Take $A=\chi(\rho)\pi^*A_{\partial}$ with
$\chi=0$ on $[0,1/3]$, $\chi=1$ near one and smooth with bounded
derivative. On its support $\|d\rho\|\le C/d$ and $\|d\pi\|\le C$
on each piece by the shape bounds. In each cone
$$
 dA+A\wedge A=
 d\chi\wedge\pi^* A_{\partial}
 +\chi\pi^*(dA_{\partial}+A_{\partial}\wedge A_{\partial})
 +(\chi^2-\chi)\pi^*(A_{\partial}\wedge A_{\partial}).               \tag{3}
$$
This gives $\|A\|\le C\delta_P/d$ and curvature norm at most
$C\delta_P/d^2$. Tangential components agree along cone seams
because the radial component is zero. Choose each polygon
connection just once, independently of the incident solids.
Its own face chord suffices in these bounds.

Now take vertex frames on the **whole graph** of one solid by a
spanning tree. Each remaining edge chord in these frames is at
most $C\delta_P$. Indeed the finitely many tree loops are products
of conjugated face boundaries. The graph with its polygons is
a subdivided sphere. For each simple loop use its disk of faces,
cut along a tree to read the product with inverse edge pairs.
There are only the fixed layer and final-cube incidence types.
Choose the same constant edge prescription in the new frames.
On each polygon perimeter the resulting change from its polygon
frame has derivative at most $C\delta_P/d$ by the edge formula
and agrees at vertices. Extend that change to the polygon
with the same bound up to a constant, as follows.

Identify $SU(2)$ with the unit three-sphere of quaternions in
the chord metric. The image of the perimeter has length
at most $C\delta_P\le2C$. Some point of the three-sphere lies
a fixed distance from this curve. Indeed balls of radius
$2\eta$ in number at most $2+2C/\eta$ cover the curve and its
$\eta$-neighborhood, with total volume bounded by
$C'(1+C)\eta^2$. Choose $\eta$ sufficiently small. In stereographic
coordinates from such a point the derivative on the perimeter
is bounded by $C\delta_P/d$ and the diameter by $C\delta_P$.
Extend to the interior by multiplying the difference from one
fixed perimeter value by $\chi(\rho)$ after projection, as above.
Inverse stereographic projection has bounded derivative.
This gives a continuous piecewise smooth frame change with
$\|dg\|\le C\delta_P/d$, also when the chord vanishes.
Thus in the solid's frame the tangential connection agrees
along all edges and satisfies the same size and curvature bounds
on each polygon. The change of frame between incident solids
on a common polygon is the composition through its single
polygon frame, including on the edges by uniqueness.

Apply the cone construction once more from the solid boundary
to an interior center with distances at least $cd$ to every
supporting plane. Formula (3) and $\delta_P\le2$ give
$$
 \|A\|\le C\delta_P/d,\qquad
 \|dA+A\wedge A\|\le C\delta_P/d^2 .                                 \tag{4}
$$
These piecewise smooth forms have matching tangential traces
inside the solid, by agreement of the boundary edge forms
and the zero radial component. The construction takes place
in the fundamental representation of $SU(2)$ throughout.

## 4. Return to unit bonds

Use the interpolated products along all unit lattice links,
changing frames at interfaces. Choose a single frame per lattice
vertex, the prescribed one at the original boundary vertices.
The composition rules give the same link for a segment lying
on a seam in either description. In particular the original
boundary bonds are unchanged.

A planar triangle in any one smooth piece has holonomy chord
bounded by its area times the supremum of the curvature norm.
To see this, write its radial parametrization from one vertex
as $x(s,t)=x_0+s(y(t)-x_0)$ with $y$ linear on the opposite
edge and $0\le s,t\le1$. Trivialize along the radial segments
by solving the transport equation. The pulled-back $s$ component
is zero and the $t$ component vanishes at $s=0$. Hence its
$s$ derivative is the curvature evaluated on
$\partial_s x,\partial_t x$. Integration in $s,t$ bounds the
chord on the opposite edge by the asserted curvature integral,
since the transport is unitary. Subdivide any elementary square
by the interpolation pieces and triangulate. Internal paths
cancel up to conjugation, so the bound adds over the pieces.
Use tangential traces on a face of positive intersection area,
charging it to one incident solid. Thus by Cauchy–Schwarz
and unit square area,
$$
 E_f\le C\sum_{P\ {\rm solids}}
           \operatorname{area}(f\cap P)\,\delta_P^2/d_P^4 ,
$$
where $d_P$ is the scale of $P$. At most $C d_P^3$ elementary
squares meet $P$. Summation gives $C\delta_P^2/d_P$ per solid.
Now (2) proves the first inequality of (1). For positive
$E_{\partial Q}$ split the geometric sums at
$(n^2/E_{\partial Q})^{1/4}$. The smaller lengths cost at most
$C E_{\partial Q}(n^2/E_{\partial Q})^{1/4}$ and the larger
ones at most $C n^2(E_{\partial Q}/n^2)^{3/4}$, including
empty ranges. This proves (1).

The [exact checks](check_wilson_cube_filling_dec20.py) test the
oriented cell boundaries, radial identifications, scale counts,
gauge product order and the chord and geometric estimates.
Interpolation and uniformity use the proof above.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
