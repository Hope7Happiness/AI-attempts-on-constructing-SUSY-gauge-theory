# Shortening constrained plaquette sheets in the original gauge support

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **287c3079a6ded46bd4c71e432f8da23c6c810fdc**.

Use the full positive support and the trial fillings of
[local comparison §1](overlap_collar_comparison_dec19.md)
at **57cb0b064e57f1f0466cb3630fb14b9e2bea3d81**.
The angular radius of a face is $\alpha=4\arcsin(1/480)$.
The cosine margin is $s_f=\operatorname{Tr}(U_f)/2-\cos\alpha$.
Throughout this calculation all links are fundamental $SU(2)$
matrices. Use the unit quaternion three-sphere, with geodesic
distance $d$ and the ordinary real four-dimensional scalar
product denoted by a dot. Inversion, left and right translation
are isometries. The argument is deterministic.

## 1. What a single link can change

With all other links frozen, the six margins at a link with
value $x$ have the form $x\cdot a_j-\cos\alpha$ for unit
quaternions $a_j$, one per incident face. This follows by
cyclicity of the fundamental trace and inversion. Take $v$
nearest zero in the Euclidean convex hull of the six centers.
Then
$$
     \max_{|y|=1}\min_j (y\cdot a_j-\cos\alpha)
                           = |v|-\cos\alpha .                        \tag{1}
$$
In fact $x\cdot v>\cos\alpha>0$, and
$v\cdot(a_j-v)\ge0$ by minimization along each segment in
the hull. Taking $y=v/|v|$ attains the upper bound from
$y\cdot v\le |v|$. The maximizing link is within $2\alpha$
of the input since both are within $\alpha$ of each center.
Here $2\alpha<1/58$ by
$\arcsin u\le u/\sqrt{1-u^2}$ for $0\le u<1$.

There is no strictly positive uniform lower bound in (1).
Choose $x=1$, two centers $\exp(\pm t X)$ for one fixed unit
Pauli generator $X=\mathrm i\sigma_3$ and $0<t<\alpha$, and
the four other centers equal to one. Then $v=\cos(t)\,1$.
These data occur in the original lattice. Take two mutually
opposite parallel neighbors of the link, one transverse step
on either side, with those two values, and every other link
equal to identity. No elementary face contains both altered
links for the periods here. All face angles are zero or $t$.
The best possible margin of this fiber tends to zero as
$t$ increases to $\alpha$. Freezing each of those neighbors
is material.

## 2. A chain on the three-sphere

Fix an integer $m$ with $m\alpha>\pi$. For every $\epsilon>0$
there is $\delta_m(\epsilon)>0$ with this property. If
$x_0,\ldots,x_m$ lie on the unit three-sphere and
$d(x_{j-1},x_j)\le\alpha$ throughout, they can be moved
by less than $\epsilon$ each with both endpoints fixed so
that **every** new step has angle at most
$\alpha-\delta_m(\epsilon)$.

First prove strict improvement with no uniform margin. Join
successive vertices by the unique short geodesics. If the
total length is strictly less than $m\alpha$, let $l_j$
be the original step lengths and $\bar l$ their arithmetic
mean. On that same broken geodesic place the vertices at
successive spacings $(1-u)l_j+u\bar l$ for sufficiently
small $u>0$. These spacings are all strictly below $\alpha$.
The distances are at most the spacings. This includes zero
steps.

If the total equals $m\alpha$, every step is saturated.
At a corner where the incoming and outgoing unit velocities
differ, vary that vertex along the negative gradient of the
sum of its two distances. The gradient is the incoming
velocity minus the outgoing one by the first variation formula.
The total length strictly decreases. Redistribute the new
length equally on the new broken geodesic. As the variation
tends to zero these new vertices converge to the initial
ones since every step tended to the same length $\alpha$.

It remains to treat a single continued great circle.
Use a unit vector $v$ perpendicular to its two-dimensional
real plane, let $h_j=\sin(\pi j/m)$ and replace $x_j$ by
$\cos(u h_j)x_j+\sin(u h_j)v$. The endpoints stay fixed.
For the new total length $\ell(u)$, taking the arccosine of
the scalar product at consecutive vertices gives
$$
 \begin{aligned}
 \ell'(0)&=0,\\
 \ell''(0)&=\frac1{\sin\alpha}
     \sum_{\substack{1\le j\le m\\\mathrm{chain\ steps}}}
        [\cos\alpha\,(h_{j-1}^2+h_j^2)-2h_{j-1}h_j]\\
   &=\frac{2(\cos\alpha-\cos(\pi/m))}{\sin\alpha}
             \sum_{\substack{1\le j<m\\\mathrm{interior\ vertices}}}h_j^2
       <0 .
 \end{aligned}                                                       \tag{2}
$$
The recurrence for the sine and $h_0=h_m=0$ give the
second equality. Redistribute the shortened curve as before.
For uniformity, the original chains with nonstrict constraints
form a compact space. A strictly improved interior list
within $\epsilon/2$ works with the perturbed endpoints of
every sufficiently close input, at less than $\epsilon$
and with at least half its margin. A finite cover suffices.

For this gauge action,
$$
      376\alpha<\pi<377\alpha .                                      \tag{3}
$$
Indeed $376\alpha\le1504/\sqrt{480^2-1}<333/106<\pi$
and $377\alpha>377/120>355/113>\pi$. For $m\le376$ a
chain along an arc of length $m\alpha$ is minimizing between
its endpoints, so strict improvement of all its steps at
fixed endpoints is impossible. This proves sharpness for the
chain assertion.

## 3. Noncommuting faces with two incidences per moving link

Select $m$ distinct faces and $m-1$ distinct stored links.
Suppose every selected link is on precisely two of these
faces and that joining those two faces by the link gives
a tree on the $m$ faces. Other links, including any further
shared links, are fixed. All selected face angles are at
most $\alpha$. If $m\ge377$, then with arbitrarily small
prescribed upper bound on the displacement per link one
can give all $m$ faces a strictly positive common margin
depending just on this bound and $m$.

To verify the reduction, write each oriented face product
with its original basepoint. Treat the $m$ resulting matrices
as the requested outputs. At a leaf the equation contains
one remaining variable $U$ once, in orientation $\tau=\pm1$,
so $A U^\tau B=F$ is solved by $U^\tau=A^{-1}F B^{-1}$.
Here $F$ denotes that face output and $A,B$ are fixed products
at the first elimination. Substitute in the parent in its
actual orientation, inverting the entire word where required.
Continue from leaves to the root. At any stage the factors
beside the remaining pivot can also be words in the eliminated
face outputs of disjoint descendant subtrees. Each such
output occurs once, possibly inverted. Thus the final root
equation is one ordered word, with every requested output
occurring exactly once with exponent $+1$ or $-1$ and all
other factors fixed. It is also sufficient by back substitution.

Move all fixed factors to the right by conjugating the
individual outputs by fixed partial products. This gives
$$
                  Y_1Y_2\cdots Y_m=Q
$$
with $Q$ fixed, each $Y_j$ an isometric conjugate of one
output or its inverse, at the same distance from identity.
Use the successive prefix products from $1$ to $Q$ as
$x_0,\ldots,x_m$ in §2. Changing a vertex by at most $\epsilon$
changes either adjoining step matrix by at most $2\epsilon$.
Each recovered pivot is a word in at most $m$ distinct
outputs and fixed factors, so moves by at most $2m\epsilon$
by bi-invariance. Equations (2)–(3) give the assertion,
with cosine margin $\cos(\alpha-\delta_m(\epsilon))-\cos\alpha$.
The signs and any self-intersections away from the selected
links do not affect the argument.

## 4. Fixed pieces with some links held fixed

For any fixed $K$ also allow a set of at most $K$ faces
with positive margins and freeze any subset of their links
whose graph on lattice sites is a forest. For any fixed
displacement budget $\epsilon>0$ the other links of the
piece can be changed by less than $\epsilon$ to give all
its faces margin at least $c(K,\epsilon)>0$.

Here is a compactness argument accounting for the frozen
values. If false, pass to a single incidence pattern,
orientations, and choice of forest, possible since $K$ is
fixed. Take a convergent subsequence of the incoming link
lists for which the supremal margin tends to zero. Select
one sufficiently late **strictly admitted** list as a
reference. For all still later lists use site rotations
of the reference in this piece to align its forest links
exactly with the new ones. Set a root rotation to identity
in each tree, and solve along the edges. At distance $j$
from the root the rotation has angle at most $j$ times
the largest link discrepancy by bi-invariance. Use identity
at unused vertices. Hence the changed reference can be
placed within $\epsilon$ of every later list, by choosing
the initial tail with diameter less than
$\epsilon/(2+8K)$. Its face margins are those of the
chosen reference, with positive minimum independent of
the later list, a contradiction. Insert just the resulting
unfrozen link values into the original field. No rotation
of the surrounding links or of the physical sources is used.

This argument uses approach by strictly admitted lists.
It does not infer that every solution of a nonstrict
plaquette cap is approximable by such lists at fixed
boundary holonomies.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
