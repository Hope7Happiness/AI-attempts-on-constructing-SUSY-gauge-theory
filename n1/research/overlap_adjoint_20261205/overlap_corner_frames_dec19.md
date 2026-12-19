# Removing the spectral floor by fixing only cell corners

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**fcf3f2d092f3446d3b4547941baa4109aa82f4bf**.

Use [reflected pressure §1](overlap_reflected_pressure_dec16.md).
In particular $N=32\cdot3^i$, $V=N^4$, $\beta=4/g^2$ and
$\beta/\log N$ belongs to a fixed compact positive interval.
The gauge links are periodic, with the [smooth collar](gauge_weight.md),
and $\mathbb P_{\rm g}$ is their normalized pure law. Spin time
is antiperiodic and spatial spin periodic. Keep the
[November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
$D$, $D_m=D+m(1-D)$, positive exponent and original charge $C$.
For $0\le m\le1$, $p_m=\operatorname{Pf}(CD_m)=|\det D_m|^{1/2}$
in the prescribed orientation. $C_m(u)$ replaces each singular
value below $u=\beta^{-1}$ by $u$ before taking the square root
of the product. Write $\ell=1+\log\beta$.

## 1. A lower event

For all sufficiently large $N$ there is a measurable event
$\mathcal A$ with
$$
 \boxed{\begin{aligned}
 \mathbb P_{\rm g}(\mathcal A)&\ge
                    \exp(-C V\ell^{16}/\beta^2),\\
 0\le\log[C_m(u)/p_m]&\le C V\ell^{17}/\beta^2
           &&\text{on }\mathcal A,\quad 0\le m\le1 .
 \end{aligned}}                                                       \tag{1}
$$
At $m=0$ take the log ratio to be infinite on an exact kernel.
This strengthens the lower event (7) of reflected pressure.
Only a lower integral will be restricted to this event.

Take $r$ the largest power of three at most $\sqrt\beta/\ell^4$.
Use the closed cubes of $r$ bonds per axis with $N/r$ even.
In one cube impose the following two requirements.

1. Every axis rectangle $I$ contained in it satisfies
   $|1-U_I|\le\ell\sqrt{a_I/\beta}$, with $a_I$ its number of
   unit faces, $U_I$ the ordered fundamental boundary holonomy
   and the unit quaternion chord. The
   [rectangle estimate (1)](../november_majorana_transfer_20261201/wilson_plane_rectangles_dec19.md)
   with the auxiliary grid $D=9r$ gives failure probability at
   most $C(r+1)^8 e^{-c\ell^2}=o(1)$ by the union bound.
2. Each of the 32 straight products on the cube edges between
   its sixteen corners has chord to identity at most $1/1000$,
   in the original link variables.

The joint probability is at least a fixed positive number.
Indeed on the first event choose at each corner the product
along the coordinate-order path to it from the lowest corner,
using the inverse when required by the frame convention.
In this choice of frames each edge product differs from one
by at most $3r\ell/\sqrt\beta$. This follows by moving that
edge past at most three other runs and cancelling. For each of
the sixteen corners take the independent Haar rotation into
a ball of chord radius $1/10000$ about this choice. Left and
right multiplication preserve distances. The added chord is
at most $2/10000$ per edge. Invariance of the pure law under
these vertex rotations and Fubini give the lower bound, with
sixteen fixed Haar masses only.

Let $\mathcal G$ impose both requirements in every cube on the
original torus. With $M=(N/r)^4$, the four
[slab inequalities](../november_majorana_transfer_20261201/wilson_line_sign_dec19.md)
give for the single-cube indicator $F$
$$
              \mathbb E_{\rm g}F\le
                   \mathbb P_{\rm g}(\mathcal G)^{1/M},
 \qquad \mathbb P_{\rm g}(\mathcal G)\ge e^{-C M}.                    \tag{2}
$$
Here are the boundary details. Assign the indicator to that
one cube and one to all the others. In one direction form
the integral kernel on the two slices of tangential links,
with the square root of the slice weights on each side.
A function involving an end link multiplies the kernel at
that same integration variable. Two adjacent slabs may depend
on the same variable. Their product still has the original
single integration and weight. The kernel of the reflected
slab is the adjoint, since the normal links are inverted and
the internal Haar measures are invariant. Trace Hölder at
even exponent $N/r$ thus gives the alternating copies of the
chosen slab with power $r/N$. Empty slabs have unit price in
normalized units. In each subsequent direction retain the old
assignments of the closed faces, including those on the walls.
The two requirements are invariant under the cube reflections.
Repeated indicators on shared links are ordinary products.
Explicitly for a direction with $n=N/r$ slabs, write $X,Y$
for tangential configurations on the two end slices and $\xi$
for the other links of the slab. Let $w_{\rm end}$ be the whole
tangential slice weight, $w_{\rm int}$ the product on all
remaining slab faces, and $F_i$ the entire assigned multiplier.
The kernel is
$$
 A_i(X,Y)=\sqrt{w_{\rm end}(X)w_{\rm end}(Y)}
    \int F_i(X,\xi,Y)w_{\rm int}(X,\xi,Y)\,d\xi .
$$
All kernels are Hilbert–Schmidt by boundedness and finite Haar
mass. Fubini, reflection as above and trace Hölder give
$$
 \frac{|\operatorname{Tr}(A_1\cdots A_n)|}{Z_{\rm g}}
 \le\prod_{i=1}^n
   \left(\frac{\operatorname{Tr}[(A_i^*A_i)^{n/2}]}
                    {Z_{\rm g}}\right)^{1/n}.
$$
The trace in each factor is exactly the integral with the
assigned multiplier and its reflections alternating throughout
this direction. In an empty slab the numerator is $Z_{\rm g}$.
With one initially occupied cube, after each step the copies
occupy just one slab of each unused direction. Hence after four
steps the exponent is $n^{-4}$, proving (2) even for the gauge
dependent second requirement. The proof needs only this kernel
identity, with no fermion transfer or gauge projection.

## 2. One frame on the full periodic grid

First, every rectangle of side lengths at most $C_0 r$ on
the short lift satisfies, on $\mathcal G$,
$$
                    |1-U_I|\le C_{C_0}\ell\sqrt{a_I/\beta}.          \tag{3}
$$
Cut at the grid planes normal to its two axes. The chord of
the boundary is bounded by the sum of the subrectangle chords
by concatenation and unitary invariance. Cauchy–Schwarz costs
at most the square root of the number of pieces, bounded
independently of $r$. On a transverse wall choose either
containing cube for each piece.

Let $d$ be the largest power of two at most $r$. For each site
$x$ use a uniform offset modulo $d$ in the four directions of
its lift. Write $x_j$ for the lower anchor at dyadic side
$j=1,2,\ldots,d$ in this nested grid. Thus $x_1=x$. After
$x_d$ go to the lower corner of its half-open **original**
$r$-cube, using the periodic lift of that grid. Let $v_x$ be
the average over offsets of the ordered fundamental product
from these vertices, in succession, with coordinate-order
runs between them. The product takes a color vector at the
last corner into the frame at $x$. A change of lift by a
period permutes the offsets and translates the corners by
that period. Thus $v_x$ is periodic even if $d$ does not divide
$N$. All paths have length at most $Cr$.

For two offsets at $x$, the final corners can be joined by
at most eight coarse edges. Compare the path products after
this joining. Sort the combined runs by coordinate and cancel.
There are at most $C\ell^2$ interchanges, each a rectangle
in (3) of side lengths at most $Cr$. The distance between the
two original products is therefore at most
$$
                     8/1000+C\ell^3 r/\sqrt\beta <1/4
$$
eventually. In particular $|v_x|\ge3/4$.

For neighboring $x,y$, couple the offsets in one common lift.
At the first common anchor of dyadic side $j>1$, all later
runs including the last corner agree. The two prefixes and
the extra edge have total length at most $Cj$. Their difference
costs at most $C\ell^3 j/\sqrt\beta$ by the same sorting.
This event has probability at most $2/j$, since at side
$j/2$ the changing coordinate must cross a grid wall.
If there is no meeting, of probability $1/d$, use the bound
two. With $U_{xy}$ the original link carrying $y$ to $x$,
$$
 |v_x-U_{xy}v_y|\le 2/d+C\ell^4/\sqrt\beta,\qquad
 g_x=v_x/|v_x|,\qquad
 \max_{e=(x,y)} |1-g_x^{-1}U_e g_y|\le C\ell^4/\sqrt\beta .           \tag{4}
$$
The last step uses equivariance and Lipschitz continuity of
radial projection away from zero. The map to the frame has
Lipschitz constant $Cr$ in the maximum chord metric on
$\mathcal G$ by telescoping the unitary products. The same
differential bound holds at every such field.

A local variant will also be useful. On a closed cube of
$H$ bonds per axis, $1\le H\le r$, impose just requirement 1
with right side multiplied by a fixed number at least one.
Take the last dyadic side to be the **least** power of two
at least $H$. Clamp all anchors on the lift to the cube
coordinate by coordinate and end at its fixed lowest corner.
The clamping is distance nonincreasing and preserves a meeting.
The two paths now always end at the same corner. In the case
of no meeting, costing probability at most $1/H$, sort the
two full paths at cost $C\ell^3 H/\sqrt\beta$ instead of two.
No edge exits the cube. This gives the last bound in (4) on
the internal links, with no requirement 2. Differentiation
with respect to any **one** link in a unit Lie direction costs
at most $C\ell$ on every frame, since each coordinate run
visits it at most once. These frames are smooth on an open
neighborhood of the specified fields.

## 3. Lower integral in the original coordinates

For $U\in\mathcal G$ put $X_e=\log(g_x^{-1}U_e g_y)$ with
the principal fundamental logarithm. On the real interval
$I=[1-\beta^{-6},1]$ set
$$
           U_e(z)=g_x\exp(zX_e)g_y^{-1}.
$$
The displacement is $g_x(\exp(zX_e)-\exp X_e)g_y^{-1}$.
The middle factor and its derivative in $X_e$ are bounded
by $C|1-z|$ by integration in $z$. Thus the displacement
has Lipschitz constant $Cr\beta^{-6}<1/2$ even between
different components of $\mathcal G$. This gives injectivity
on $\mathcal G$ since
$$
 \|U(z)-U'(z)\|_\infty\ge
                (1-Cr\beta^{-6})\|U-U'\|_\infty .
$$
Here $U'$ is a second input. For derivatives use the open set
where every $|v_x|>2/3$ and every framed link has chord below
$1/2$ to identity. It contains $\mathcal G$ eventually. On this
whole open set radial projection and the log have uniformly
bounded first derivatives. For a tangent $\dot U$ of maximum
norm one, the product rule gives $\|\dot v\|_\infty\le Cr$,
then $\|\dot g\|_\infty+\|\dot X\|_\infty\le C'r$, whence
$\|\dot U(z)-\dot U\|_\infty\le Cr\beta^{-6}$. Thus
$$
 \|\dot U(z)U(z)^{-1}-\dot U U^{-1}\|_\infty
 \le \|\dot U(z)-\dot U\|_\infty+
               \|U(z)^{-1}-U^{-1}\|_\infty\le C'r\beta^{-6}.
$$
The right translated bases have equal product Haar elements.
Writing the real differential in them as $1+B$ gives
$|\log|\det(1+B)||\le 12V\sum_{j\ge1\ {\rm log\ series}}
 \|B\|_\infty^j/j\le C V r\beta^{-6}$ by the trace series.
For the local area formula one can subdivide $\mathcal G$ into
disjoint measurable pieces in countably many inverse-function
neighborhoods. The images at fixed $z$ are disjoint by the first
inequality. By (4) all face arguments stay
in a fixed neighborhood of one with positive collar of bounded
logarithmic derivative. The log change in the gauge weight
is at most $C V\beta^{-5}$. Thus for a measurable set $\mathcal B$,
with $\mathbb E_I$ the uniform interval mean,
$$
 \int_{\mathcal G}\mathbb E_I\mathbf1_{\mathcal B}(U(z))
      \,d\mathbb P_{\rm g}(U)
              \le e^{C V\beta^{-5}}\mathbb P_{\rm g}(\mathcal B).    \tag{5}
$$
This is the full-coordinate change of variables in
[large frames §4](../joint65_20261211/overlap_large_frames_dec12.md)
with the differential in (4).

## 4. A Schur complement on the free low subspace

Keep $U\in\mathcal G$ fixed. In the frame (4) let
$A(z)=\mathrm{chir}\,D(\exp(zX))$. For $|z|\le4$ use inverse
reverse hops and the Wilson Riesz contour as in large frames §4.
The free gap, the finite Wilson stencil and the resolvent identity
give, uniformly in this disk,
$$
       \|A(z)-A(0)\|\le D_0=C_*\ell^4/\sqrt\beta                         \tag{6}
$$
with fixed $C_*$ large enough. In fact the free Hermitian
Wilson kernel has absolute spectrum in $[1,13]$ by the free
symbol at mass $-1$ and the hopping bound. A fixed rectangle
with real endpoints $1/2,14$ and imaginary endpoints $-1,1$
surrounds its positive spectrum at distance at least $1/2$.
Each analytically continued adjoint hop changes by at most
$C\ell^4/\sqrt\beta$ on the disk, and there are only eight
hops per row and column. The free contour inverse times this
perturbation has norm below $1/2$ eventually, so the Neumann
series converges uniformly. The contour projection changes
by at most $C\ell^4/\sqrt\beta$ by the resolvent identity.
The polarity is twice that projection minus one and the
factor two cancels against the half in $D$. This proves (6)
on an open neighborhood of the closed disk.
On the real interval the singular
values are the original ones at $U(z)$ by periodic covariance.

Let $P$ be the free projection through absolute spectral height
$4D_0$ and $n$ its complex rank. By the
[thermal grid count](../joint65_20261211/thermal_mass_response_dec12.md),
$n\le C V D_0^4$ and $A(0)$ has no kernel. In the orthogonal
splitting by $P,1-P$ write the four blocks of $A(z)$ as
$A_{11},A_{12},A_{21},A_{22}$. The off-diagonal blocks have
norm at most $D_0$ and $\|A_{22}^{-1}\|\le1/(3D_0)$. Thus
$$
 \begin{aligned}
 S(z)&=A_{11}-A_{12}A_{22}^{-1}A_{21},\qquad \|S(z)\|\le6D_0,\\
 A(z)&=
 \begin{pmatrix}1&A_{12}A_{22}^{-1}\\0&1\end{pmatrix}
 \begin{pmatrix}S(z)&0\\0&A_{22}\end{pmatrix}
 \begin{pmatrix}1&0\\A_{22}^{-1}A_{21}&1\end{pmatrix}.
 \end{aligned}
$$
The triangular inverses have norms at most $4/3$. In increasing
order each singular value of $A$ is at least $9/16$ times
the corresponding value of the middle factor, by min–max.
Since $16u/9<3D_0$ eventually, the high block costs zero.
For real $z\in I$, including infinite values at zeros,
$$
 0\le\log\frac{C_0(u;U(z))}{p_0(U(z))}
 \le\frac12\sum_{\substack{j\le n\\\mathrm{complex\ slots}}}
              \log^+\frac{16u}{9\sigma_j(S(z))}
 \le-\frac12\log |f(z)|,\qquad
                  f(z)=\det\big(S(z)/(6D_0)\big).                  \tag{7}
$$
Here $\log^+x=\max(0,\log x)$. For zero rank take $f=1$.

We have $|f|\le1$ throughout the disk. At zero the off-diagonal
blocks vanish. The same free count, integrated against $dh/h$
up to $6D_0$, gives $-\log|f(0)|\le C V D_0^4$. Jensen's disk
formula bounds the number of zeros through radius three with
multiplicity by $C V D_0^4/\log(4/3)$, or one can use any
outer radius strictly between three and four. Choose a radius
$R\in(2,3)$ missing all zeros. Divide out the zeros $\zeta$
inside it using $R(z-\zeta)/(R^2-\bar\zeta z)$. The modulus of
each factor on the boundary equals one. The negative log
modulus of the quotient is nonnegative harmonic, with value
at zero at most $C V D_0^4$. Harnack at $|z|\le1$ costs at most
$(R+1)/(R-1)\le3$. On $I$ the negative log of each removed
factor has mean at most $C+6\log\beta$, by
$|z-\zeta|\ge|z-\operatorname{Re}\zeta|$ and integration of
$-\log|x|$ over an interval of length $\beta^{-6}$ centered
at zero for the largest mean. Hence
$$
 \mathbb E_I\log\frac{C_0(u;U(z))}{p_0(U(z))}
      \le C V D_0^4\ell\le C' V\ell^{17}/\beta^2 .
$$
At least half of $I$ obeys twice the upper bound. Since
$D_m^*D_m=m^2+(1-m^2)D^*D$, the clipped ratio decreases
with $m$. Take $\mathcal A$ to be the massless inequality
with this doubled constant. By (2) and (5),
$\mathbb P_{\rm g}(\mathcal A)\ge
\tfrac12 e^{-C V\beta^{-5}-C M}$, proving (1).
The proof used only the free spectral subspace in the analytic
ray estimate. No interacting quartet has been removed from the
original integral.

[Exact checks](check_overlap_corner_frames_dec19.py) cover the
anchors, walls, path order, face sharing, block factors, log
inequalities in product form and powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
