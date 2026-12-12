# A subleading cost for removing the overlap spectral cutoff on a set of gauge fields

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c**.
[Long transports](overlap_transverse_transport_dec12.md)
**df7596cbc11f3d3c421a8212630a3d9fc3de5dfa**.

## 1. Gauge mass and uncapped determinants

Use [the original adjoint overlap law, §1](overlap_full_pressure_dec12.md)
at $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed
compact positive interval. Keep the original fundamental
Haar and collar weight $d\mu_\beta$, with $Z_{\rm g}$ its
total mass. Write $\mathbb P_{\rm g}=d\mu_\beta/Z_{\rm g}$
for the corresponding probability. Gauge and spatial spin
are periodic. The gluino is antiperiodic in time. Use the
[November half-overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64)
$D$, $D_m=m+(1-m)D$ and the orientation
$p_m=\operatorname{Pf}(C D_m)=|\det D_m|^{1/2}$
for $0\le m\le1$. Denote by $C_m(u)$ the product over
skew pairs of $\max(\sigma_i(D_m),u)$, one singular
value per pair.

There is a measurable event $\mathcal A$ with

$$
 \boxed{\begin{aligned}
 \mathbb P_{\rm g}(\mathcal A)&\ge\exp[-C V\beta^{-51/50}],\\
 0\le\log(C_m(\beta^{-1})/p_m)&\le C V\beta^{-51/50}
       &&\text{on }\mathcal A,\quad 0\le m\le1 .
 \end{aligned}}                                                       \tag{1}
$$

This removes the singular factors on one set at a smaller
log cost than $V/\beta$. The clipped product still varies
on the full pure ensemble. We have made no estimate of its
variation in (1).

## 2. A single periodic frame

Take $L,d,r$ as in [the transport estimate (3)](overlap_transverse_transport_dec12.md).
Let $q$ be the largest power of three at most $L$.
Eventually $q\mid N$ with even quotient. In an open box
of $q^4$ sites choose, for each of axes $2,3,4$ as time,
one transverse cube of size $d$ at every transverse site,
entirely inside the transverse box and fixed down the time
line. For instance use the interval extending in the positive
direction until the upper wall, translated backwards just
enough to fit. Compute (2) of that proof on internal links.
Call the box good if

* every one of these means has modulus at least $1/2$ and
  the normalized links satisfy the first line of (3),
* the second line holds for every indicated internal rectangle
  with these cubes, and
* every internal strip of width one and length at most $r$
  in either order of axes has chord at most
  $C\sqrt{r(1+\log\beta)/\beta}$.

Choose the constants sufficiently large. On the auxiliary
rectangular torus of that proof, all open $q$ boxes are good
simultaneously with probability at least $1/2$. Indeed the
mean bound follows from the $3h$ estimate of §2 there, and
the additional strips use [the thin strip inequality (1)](long_strip_dec12.md)
and a polynomial union bound. Only internal tests are used
when specifying a good box in the open integral.

In one such box form the increasing-axis tree path from the
lower vertex to a site, using original links in axis one
and the normalized links (2) in axes two, three and four.
Write $G_x$ for the inverse of its product, taking color
from the root to $x$. For every original straight internal
segment from $x$ to $y$ of length at most $r$,

$$
 |G_x^{-1} U_{xy} G_y-1|
 \le C\left(\beta^{-1/200}+r\sqrt{d(1+\log\beta)/\beta}\right)
       =o(1).                                                         \tag{2}
$$

In the tree product to $x$ followed by $U_{xy}$, move
that **original** segment past each later run. For one
exchange the two routes differ by the second line of (3)
of the transport proof, with that later axis as time. The
transverse segment on the other side is still original.
All runs remain inside the box. For a backwards segment use
the same inequality with reversed endpoints. When it reaches
its own axis, replace its links by the normalized ones if
that axis is not the first. This costs the second term
of (2). The remaining concatenation including cancellation
of reverse links is exact. There are at most three exchanges.

For any center $a$ at maximum-coordinate distance at most
$r$ from $x$, let $v_a(x)$ be the original increasing-axis
transport from $a$ to $x$ in the $G$ frame. The sum of four
bounds (2) controls $|1-v_a(x)|$ uniformly. At neighboring
$x,y$ both in this range, thin strips give

$$
 |v_a(x)-G_x^{-1}U_{xy}G_y v_a(y)|
              \le C\sqrt{r(1+\log\beta)/\beta}.
$$

Indeed the added single step moves across at most three
runs of length at most $r$, with the rebasings cancelling.
Use the bump weights $\omega_a(x)$ in [§3 of the pressure
proof](overlap_full_pressure_dec12.md), the normalized products
of $(1-|x_i-a_i|/r)_+$, with $a$ restricted to the box.
The denominator is at least $c r^4$ also on the boundary,
and the sum of the absolute weight changes across one edge
is at most $C/r$. The mean $v_x=\sum_{a\ \mathrm{centers}}
\omega_a(x)v_a(x)$ has norm at least $1/2$ by (2). Set
$g_x=G_x v_x/|v_x|$. The common weight at each adjacent site
pair gives the thin strip bound and the unmatched weight
costs at most $C/r$. Thus

$$
 \boxed{\max_{e=(x,y)\ \mathrm{internal}}
  |1-g_x^{-1}U_e g_y|
  \le C\left(r^{-1}+\sqrt{r(1+\log\beta)/\beta}\right)
  \le C'\beta^{-27/100}.}                                            \tag{3}
$$

Here $U_e$ transports from $y$ to $x$. No smoothed link
replaces a dynamical variable.

In the maximum metric on the original links, the normalized
temporal links in the tree have Lipschitz constant at most
$Cd$ on the tested fields by their path lengths and the
lower bound on mean norms. Thus $G_x$ costs at most $C qd$.
The $v_a(x)$ cost at most $C(qd+r)$ by using the two
endpoint frame factors and the original product between
them. The frame $g$ therefore has Lipschitz bound $C qd$
also between two fields in different parts of the good set.
The same bounds hold for the differentials there.

## 3. Comparing the boxes to the pure physical law

Use the common constants removed per face for this paragraph.
Partition the auxiliary torus by boxes with sides $q$,
adding any remainder to the last interval on each axis.
A fixed positive fraction of the volume is in full $q$ boxes.
Let $a$ be the fraction of the pure open integral of a full
box on its good event. If $M$ counts the full boxes and $V'$
is the auxiliary volume, dropping crossing factors gives

$$
 \tfrac12 e^{V' p_\infty}
 \le a^M \prod_{Q\ \mathrm{boxes}} Z_{\rm op}(Q)
 \le a^M e^{V'(p_\infty+C(1+\log\beta)/q)} .
$$

Here $p_\infty$ is the periodic pressure infimum and the last
inequality uses [the open comparison (4)](fan_rectangles_dec12.md).
It follows that $a\ge\exp[-C q^3(1+\log\beta)]$.

Record the boundary tangents in the frame $g$ in a common
bin of diameter $\beta^{-1}$ for each tangent, taking a
joint bin with largest good mass. This costs at most
$C q^3(1+\log\beta)$ in negative log. Tile the physical
torus by full boxes, using independent inputs in this bin
reflected in alternating directions, including at the wrap.
Continue the frames by reflection in their own boxes.
Integrate each crossing link within $\beta^{-1}$ of identity
in the resulting frame. Its Haar mass is at least $c\beta^{-3}$
conditionally on all interiors. Every crossing face has
chord at most $C/\beta$ by the two matched tangents or
four crossing links, so its gauge weight is bounded below
by a constant. The unrestricted physical integral is at
most the product of unrestricted open integrals by the
same deletion of crossing weights. We have obtained a
measurable set $\mathcal G$ with a periodic frame satisfying
(3) everywhere and

$$
 \mathbb P_{\rm g}(\mathcal G)\ge
      e^{-C V(1+\log\beta)/q}.                                        \tag{4}
$$

The frame still costs at most $C qd$ in the maximum metric,
using the prescribed pullbacks of the reflected fields.
The reflection comparison here concerns only the gauge
integral. The thermal seam in the following determinant
argument is unchanged.

## 4. The real deformation and the true vacuum

Use the principal logarithms $X_e=\log(g_x^{-1}U_e g_y)$.
For $z$ uniform on $I=[1-\beta^{-6},1]$ use the original
link map $U_e(z)=g_x\exp(zX_e)g_y^{-1}$. Its displacement
from $U$ has Lipschitz constant at most $C\beta^{-6}qd$
on $\mathcal G$. Indeed the middle difference
$\exp(zX_e)-\exp X_e$ and its derivative in $X_e$ are
bounded by $C|1-z|$ on the log ball by integrating the
exponential derivative. Apply also the preceding frame
estimate to both outer factors. The map is injective.
On identifying the tangent spaces by right translation,
the differential differs from identity in maximum norm
by at most $C\beta^{-6}qd$, including the translation
change. Its eigenvalue errors have this same bound up to
a fixed factor by complexifying or taking powers. The
absolute Haar log Jacobian therefore costs at most
$CV\beta^{-6}qd$. Every face stays in a fixed compact
neighborhood of identity where the original collar is
strictly positive with bounded logarithmic derivative by
(3). The gauge log change costs at most $CV\beta^{-5}$.
As in [the full-coordinate comparison (7)](overlap_full_pressure_dec12.md),
for any measurable event $\mathcal A$,

$$
 \int_{\mathcal G}\mathbb E_I
      \mathbf1_{\mathcal A}(U(z))\,d\mathbb P_{\rm g}(U)
       \le e^{C V\beta^{-4}}\mathbb P_{\rm g}(\mathcal A).            \tag{5}
$$

This uses all $12V$ real link coordinates, allowing
field-dependent $g$. The formulas are smooth on a neighborhood
of each input. No gauge orbit factor has been divided out.

Keep the original spin variables on the thermal grid. For
complex $|z|\le4$ use inverse rather than conjugate reverse
hops on the analytic ray in the frame $g$, and the Wilson
contour for the sign. Write $A(z)=\mathrm{chir}\,D(\exp(zX))$.
The free Wilson gap, finite stencil and resolvent identity
give $\|A(z)-A(0)\|\le D_0=C_*\beta^{-27/100}$ with $C_*$
fixed. For real $z$ this Hermitian matrix has the actual
singular values on the corresponding input. Use the free
thermal count $\#\{\sigma_i(A(0))\le u\}\le C V u^4$ with
all complex coordinates and the positive free gap at each
finite cutoff, as in [the thermal symbol bound](thermal_mass_response_dec12.md).
Raising the free moduli below $D_0$ to $D_0$ while preserving
sign gives the invertible Hermitian matrix $B$. For
$0\le s\le D_0$ set

$$
 Y_s=(A(z)-is-B)B^{-1},\qquad
 f_s(z)=\det(1+Y_s)\exp\operatorname{Tr}
                  (-Y_s+Y_s^2/2-Y_s^3/3).
$$

The [three-subtraction argument, §5](overlap_full_pressure_dec12.md)
applies with the smaller $D_0$. Explicitly $\|Y_s\|\le3$ and
the fourth Schatten norm satisfies

$$
 \|Y_s\|_4^4\le C D_0^4\operatorname{Tr}|B|^{-4}
       \le C V D_0^4(1+\log(1/D_0)).
$$

The last bound follows by dyadic free shells. Thus
$\log|f_s|\le C V D_0^4(1+\log\beta)$ by the fourth order
scalar upper bound on each eigenvalue and Schur
triangularization. At $s=z=0$ the log is bounded below by
$-C V D_0^4$ by integrating the free count against $du/u$
through $D_0$ and bounding the subtractions on these same
slots. Consequently $f_0$ has at most
$C V D_0^4(1+\log\beta)$ zeros in the disk of radius three
by Jensen at radius four. Divide out its zeros by Blaschke
factors on a zero-free boundary of radius in $(2,3)$.
The remaining harmonic log has the same upper bound and
the center lower bound, hence a lower bound
$-C V D_0^4(1+\log\beta)$ on $I$ by Harnack applied to the
upper bound minus this log. Each removed factor costs at
most $C+6\log\beta$ in negative mean log on $I$, by the
uniform interval integral of logarithmic distance.

At $s=\beta^{-2}$ the subtracted traces change from zero
imaginary shift at cost at most $C V s/D_0$ by telescoping
powers. We conclude

$$
 \mathbb E_I\log\frac{|\det(A(z)-is)|^{1/2}}{p_0(U(z))}
 \le C V\left[D_0^4(1+\log\beta)^2+s/D_0\right] .                    \tag{6}
$$

At real $z$ the number of singular values through
$u=\beta^{-1}$ is at most $C V(u+D_0)^4$ by perturbing
the free list. Every slot above $u$ contributes a
nonpositive log to $C_0(u)/|\det(A(z)-is)|^{1/2}$, where
$C_0(u)$ here denotes the clipped massless product. Each
slot below it costs at most $\tfrac12\log(u/s)$. Thus (6)
bounds the mean nonnegative $\log(C_0(u)/p_0)$ by
$C V\beta^{-27/25}(1+\log\beta)^2$. By Markov, at least
half the interval satisfies the massless bound in (1).
On the same inputs
$D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D$ makes the
ratio of the clipped to actual product nonincreasing in
$m$. Define $\mathcal A$ by the massless bound, excluding
a zero denominator. Combining (4)–(5) gives (1) since
$(1+\log\beta)/q\le C\beta^{-51/50}$.

[Finite checks](check_overlap_large_frames_dec12.py) exercise
the open containment, moving path order, reflection bins,
frame weights, multiplicities and the exponents in (1).

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
