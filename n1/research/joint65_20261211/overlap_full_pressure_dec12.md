# Uniform pressure down to zero mass for the original adjoint overlap

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **596e349550ee9921d83db491597bdb181b0ce8cb**.
[Auxiliary rectangles](fan_rectangles_dec12.md)
**9291679d7174ae552ab2e44c09af51edb34a9fc3**.

## 1. Estimates

Use the [original thermal family](thermal_mass_response_dec12.md),
$N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed compact
positive interval. Keep the periodic gauge and spatial spin
variables, antiperiodic spin in time, the complete [overlap
collar](../overlap_adjoint_20261205/gauge_weight.md), Haar
probability on each link, positive Majorana exponent and the
[November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).
Write $D_m=m+(1-m)D$ at $0\le m\le1$ and $p(D_m)$ for the
[oriented Pfaffian](../overlap_adjoint_20261205/measure_and_chiral.md).
Use $d\mu_\beta$ for the pure gauge weight with Haar measure,
$Z_{\rm g}=\int d\mu_\beta$, $Z_m=\int p(D_m)d\mu_\beta$,
and $p(D_m(1))$ at identity links and the same mass.
With $C(u)$ the [full product clipped at $u$](transported_resolvent_dec12.md)
at that mass, we obtain uniformly

$$
 \boxed{\begin{aligned}
 \frac1V\left|\log\frac{Z_m}{p(D_m(1))Z_{\rm g}}\right|
     &\le C\frac{(1+\log\beta)^2}{\beta},\\
 0\le\frac1V\log\frac{\int C(u)d\mu_\beta}{Z_m}
     &\le C\left[\frac{(1+\log\beta)^2}{\beta}+u^4\right],
                         \qquad 0<u\le1 .
 \end{aligned}}                                                       \tag{1}
$$

This supplies the same order at $m=0$ as at a fixed positive
mass. The [previous zero-mass estimate (2)](long_strip_dec12.md)
had $\beta^{2/3}$ in the denominator. The change is in the real
gauge frames used to obtain the lower bound.

## 2. The open-box chart

Write $E_f=1-\operatorname{tr}_{\mathbf2} U_f/2$ for a face
deficit and $E$ for their sum. We use the common constant removal
of the rectangle proof when comparing pure weights. Fix
$h=1/100$. Choose $L$ the largest power of three at most
$c_0\beta/(1+\log\beta)$ with $c_0>0$ sufficiently small.
Put $r=\lfloor\beta^{1/4}\rfloor$. Eventually $L\mid N$ with
even quotient. Use the auxiliary torus of
[(1)–(4) of the rectangle proof](fan_rectangles_dec12.md).

With pure probability at least $1/2$ both of the following
hold on that torus.

* Every rectangle of length at most $L$ in a direction $2,3,4$
  and width at most $r$ in a different direction has fundamental
  chord at most $h$.
* Every strip of width one and length at most $r$ in any plane
  has chord at most $C\sqrt{r(1+\log\beta)/\beta}$.

Indeed there are at most $C\beta^6$ such tests for large $\beta$.
Use (1) of the rectangle proof at $b=10$, choosing $c_0$ small
enough that $c h^2\beta/L\ge10\log\beta$. The second bound uses
[(1) of the strip proof](long_strip_dec12.md) as extended in §6
of the rectangle argument. Chords are operator norms of
$1-U$ in the fundamental representation. Call a box of $L^4$
sites good when all the tests wholly inside it pass.

Partition each period into intervals of lengths in $[L,2L)$
by taking lengths $L$ and adding the remainder to the last
interval. At least a fixed positive fraction of the volume
belongs to boxes with all sides $L$. Indeed in each axis of
length $n\ge2L$ this fraction is at least
$(\lfloor n/L\rfloor-1)L/n\ge1/3$.
Let $v$ be a box volume, $Z_{\rm op}$ its pure open integral
and $p_\infty$ the pure pressure infimum of (4) of the rectangle
proof. Write $a$ for the ratio of the good to unrestricted
open mass at side $L$ and $M$ for the number of such boxes.
Dropping crossing weights gives

$$
 \tfrac12 \exp\left(p_\infty\sum_{\rm boxes}v\right)
 \le a^M\prod_{\rm boxes} Z_{\rm op}
 \le a^M \exp\left[
  \left(p_\infty+\frac{C(1+\log\beta)}L\right)\sum_{\rm boxes}v\right].
$$

The last bound is exactly the open estimate (4).
Since $M L^4\ge 3^{-4}\sum_{\rm boxes}v$, we have

$$
                    a\ge e^{-C L^3(1+\log\beta)} .                   \tag{2}
$$

This comparison makes no assumption on a conditional law at
a frozen exterior.

## 3. Smoothing the frame in one box

Transport from the lower vertex along increasing coordinate
paths to obtain a tree frame at every site, as in [the box
proof](../overlap_adjoint_20261205/square_root_terminal_pressure.md).
For $U_e$ transporting from $y$ to $x$, use $G_x$ for the
tree transport from the lower vertex to $x$ and
$V_e=G_x^{-1}U_eG_y$. Every straight segment of at most $r$
links inside the box has product in this frame at distance at
most $3h$ from identity. To check this, append the segment
to the path to its starting point. Commute it past each later
coordinate run as a whole. Each exchange uses just one of
the tested rectangles, with the long run in direction $2,3$
or $4$ and the segment as its width. Combine it with its own
run. Inversion and conjugation preserve the chord.

For each site $a$ of the box and $x$ with
$|x-a|_\infty\le r$, let $q_a(x)$ be the quaternion transporting
from $a$ to $x$ in the $V$ frame along increasing coordinate
segments, including negative steps when required. Thus
$|q_a(x)-1|\le12h$. If both $x,y$ lie in this range and
$e=(x,y)$ is one link, commuting the single step back through
the later runs now uses only thin strips. Consequently

$$
 |q_a(x)-V_e q_a(y)|\le C\sqrt{r(1+\log\beta)/\beta}.                 \tag{3}
$$

These open box coordinates do not wrap. Define weights
$\omega_a(x)$ by dividing
$\prod_{i\ \mathrm{axes}}(1-|x_i-a_i|/r)_+$ by its sum over
$a$ inside the box. The denominator is at least $c r^4$ also
at the boundary by taking the inward half of the support in
each direction. At neighbors the sum of absolute differences
of the normalized weights is at most $C/r$ by the elementary
bump difference bound. Put

$$
         v_x=\sum_{a\ \mathrm{sites}}\omega_a(x)q_a(x),
   \qquad g_x=G_x v_x/|v_x| .
$$

Quaternions of zero weight need not be evaluated. Since
$|v_x|\ge1-12h$, normalization is uniformly Lipschitz there.
For (3) on adjacent sites use the minimum of the two weights
and bound the unmatched terms by the sum of weight differences.
We obtain

$$
 \boxed{\displaystyle
 \|1-g_x^{-1}U_e g_y\|_{\rm op}
   \le C\left(r^{-1}+\sqrt{r(1+\log\beta)/\beta}\right)
   \le C\beta^{-1/4}.}                                               \tag{4}
$$

This construction uses the averaging principle of
[the quaternion frame](../overlap_adjoint_20261205/quaternion_averaged_gauge_frame.md)
with the orientation at each local center fixed by the long
tree paths. The wide rectangles keep the real weighted means
away from zero. The estimate is simultaneous on the box.

## 4. The real change of variables on the physical torus

In good boxes record all boundary tangents in the frame $g$
in bins of diameter $\beta^{-1}$. The joint bin of largest
mass costs at most $C L^3(1+\log\beta)$ in negative log.
Take independent boxes in this bin on the physical torus,
reflecting alternate boxes and their frames, including at the
periodic wrap. In each reflected box use the frame computed
on its pullback. Integrate each crossing link in the ball
$|1-g_x^{-1}U_e g_y|\le\beta^{-1}$. Its Haar volume is
independent of the interior variables held fixed at this stage.
Every crossing face has chord at most $C/\beta$ by matched
tangents or four short crossing links. Using (2) and the
[reflection and gluing calculation](../overlap_adjoint_20261205/square_root_terminal_pressure.md)
there is a set of relative pure mass at least

$$
               \exp[-C V(1+\log\beta)/L]                              \tag{5}
$$

with (4) on **all** links in a single periodic site frame.
Intersect also with $\beta E\le A_0V$ for a sufficiently large
fixed $A_0$. This keeps at least half of (5) by the [pure
energy estimate, §2](retained_pressure_dec12.md). No division
by a gauge orbit volume has been made.

For such original links $U$ put $X_e=\log(g_x^{-1}U_e g_y)$
using the principal fundamental logarithm. For real
$z\in I=[1-\beta^{-6},1]$ we use the actual map on the original
product of groups

$$
             U_e(z)=g_x(U)\exp(z X_e(U))g_y(U)^{-1}.                   \tag{6}
$$

The dependence of $g$ on $U$ matters for this map. Equip links
with the maximum over edges of quaternion distance. For two
input fields in the selected set with distance $D_*$, the
tree frames differ by at most $4L D_*$ by the unitary
telescoping bound. Each $V_e$ therefore has difference at most
$C L D_*$. A local path has at most $4r$ steps, so the
normalized means and $g_x$ differ by at most $C r L D_*$.
The log arguments are near identity by (4), hence the same
bound applies to $X_e$. These inequalities also hold across
different connected components of the selected set. They
do not require a path of good fields between the inputs.

Subtract $U_e$ from (6) before taking differences. The middle
factor now reads $\exp(zX_e)-\exp X_e$, with size and Lipschitz
constant on the log ball at most $C|1-z|$, by integrating its
$z$ derivative. Consequently the extrinsic displacement map
$U\mapsto U(z)-U$ has Lipschitz constant at most
$C r L |1-z|<1/2$. This gives injectivity. For a differential
at each input the same estimate follows by the product rule
on a neighborhood where the means and logarithms are regular.
Use right translation to identify the tangent spaces with
imaginary quaternions. The additional change of frame between
$U(z)$ and $U$ costs at most $C|1-z|$ because their distance
is at most that large. The real derivative in these tangent
bases thus differs from the identity by at most
$C r L |1-z|$ in the maximum norm. Every eigenvalue of the
difference has modulus at most this bound, for instance by
taking powers or complexifying the row norm. The product Haar
Jacobian in dimension $12V$ has absolute log bounded by
$C V r L\beta^{-6}$.

All links in (6) differ from the input by at most $C\beta^{-6}$.
All face arguments stay in a compact neighborhood where the
collar is positive by (4), with bounded logarithmic derivative.
The log gauge weight changes by at most $CV\beta^{-5}$.
For each $z\in I$, change variables on the selected measurable
set using injectivity and the local inverse theorem. Thus for
any nonnegative integrable density $H$ on link fields,

$$
       \int_{\rm selected} H(U(z))\,d\mu_\beta(U)
              \le e^{C V/\beta}\int H(U)\,d\mu_\beta(U).             \tag{7}
$$

This step uses all original link coordinates. Treating the
field-dependent frame as fixed during Haar dilation would
not yield the asserted Jacobian.

## 5. Paying the singular spectrum on the rays

In the frame (4) write $A(z)=\mathrm{chir}\,D(\exp(zX))$
for the Hermitian form on the real axis and use inverse hops
and the Wilson Riesz continuation on complex rays. All powers
and signs are those of [the three subtractions, §4](long_strip_dec12.md).
We check the changed parameters. For $|z|\le4$, the Wilson
stencil has operator distance $C\beta^{-1/4}$ from the free
stencil by (4) and the fixed degree. The free Wilson contour
therefore gives $\|A(z)-A(0)\|\le d=C_1\beta^{-1/4}$
with fixed $C_1$. Use $B$ obtained by raising free eigenvalue
moduli below $d$ to $d$, retaining the signs. The free
antiperiodic grid has no kernel. For $0\le s\le d$ set

$$
 \begin{aligned}
 Y_s(z)&=(A(z)-is-B)B^{-1},\\
 f_s(z)&=\det(1+Y_s(z))\exp\operatorname{Tr}
              \big(-Y_s(z)+Y_s(z)^2/2-Y_s(z)^3/3\big).
 \end{aligned}
$$

The free count at height $t$ is at most $C Vt^4$ by the
[thermal symbol estimate](thermal_mass_response_dec12.md).
Thus (6) of the strip proof gives

$$
 \begin{aligned}
 \log|f_s(z)|&\le C\|Y_s(z)\|_4^4
            \le C V d^4(1+\log(1/d))\le C V(1+\log\beta)/\beta,\\
 \log|f_0(0)|&\ge-C Vd^4 .
 \end{aligned}
$$

The fourth norm here is Schatten. The Jensen circle count
from radius four to any radius in $(2,3)$ is at most
$C V(1+\log\beta)/\beta$. The zero-free remainder in the
Blaschke division has a lower log bound of the negative of
that order on $I$ by Harnack. Each removed zero costs at
most $C+6\log\beta$ in negative **mean** log on $I$, from
the integral of the real logarithmic distance. For
$s=\beta^{-2}$ the three subtracted traces change between
$s$ and zero by at most $C V s/d$, since
$\|Y_s-Y_0\|\le s/d$ and both operator norms are at most
three. Therefore with uniform interval mean,

$$
 \mathbb E_I\big[\log|\det(A(z)-is)|-\log|\det A(z)|\big]
          \le C V(1+\log\beta)^2/\beta .                             \tag{8}
$$

Isolated zeros are allowed. The field at real $z$ has
$E\le C V/\beta$ by the shell choice and the variation in §4.
By [the transported resolvent (1)](transported_resolvent_dec12.md)
at this field,

$$
    \tfrac12\log|\det(A(z)-is)|
      \ge\log p(D(1))-C V(1+\log\beta)^2/\beta .
$$

The original orientation gives $p(D(U(z)))=|\det A(z)|^{1/2}$
by periodic gauge covariance and positivity. Combine (8) and
Jensen on $I$, then apply (7) to the nonnegative Pfaffian and
use (5). As $(1+\log\beta)/L\le C(1+\log\beta)^2/\beta$, this
gives precisely the lower bound in (1) at zero mass.

## 6. All masses and the fixed terminal top

The circle identity gives $D+D^\dagger=2D^\dagger D$ and

$$
              D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D .
$$

The oriented density is nondecreasing in $m$ since every
singular value of $D$ is at most one. For $0\le m\le\beta^{-1/2}$
the free log increase is at most
$\tfrac14 m^2\operatorname{Tr}(D(1)^*D(1))^{-1}\le C V/\beta$
by the free count. Use the massless lower bound and $Z_m\ge Z_0$.
For $\beta^{-1/2}\le m\le1$ use [the positive mass comparison
(13)](transported_resolvent_dec12.md). For every mass the
fieldwise estimate (2) there at $\max(u,\beta^{-1})$ and the
pure tail outside a sufficiently large shell give the upper
bounds in (1). The clipping lower bound is pointwise. No inverse
on an interacting kernel is used.

At mass zero, terminal width $b=N/32$, complex terminal rank
$r_{\rm term}=12\cdot32^4$, use the original
[top coefficient](../overlap_adjoint_20261205/terminal_normalization_equivalence.md)
$T_b=c_b^{r_{\rm term}/2}\operatorname{Pf}(C[D+tQ_b^\dagger Q_b])$
with $c_b=(1-b^{-1})/2$ and $t=(bc_b)^{-1}$. The [exterior
estimate of §5](long_strip_dec12.md) gives
$T_b\le c_b^{r_{\rm term}/2}(1+t\beta)^{r_{\rm term}/2} C(\beta^{-1})$.
The lower bound below uses the exact contact factor from
[the top law](../overlap_adjoint_20261205/terminal_spectral_probability.md).
Consequently

$$
 2^{-r_{\rm term}/2}\le
            \frac{\int T_b\,d\mu_\beta}{Z_0}
       \le \exp\left(C_{r_{\rm term}}+
                         C V(1+\log\beta)^2/\beta\right).            \tag{9}
$$

This still permits an extensive logarithmic loss. For
$u\to0$, $\beta u^4/(1+\log\beta)^2\to\infty$ and $m/u\to0$,
the proof of the [clipped limit (14)](transported_resolvent_dec12.md)
now applies throughout the overlap interval, including zero.
The log of the ratio in the second line of (1), divided by
$V u^4$, tends to $3/(4\pi^2)$. Neither that mesoscopic limit
nor (9) gives a cutoff-independent full source ratio.

[Finite checks](check_overlap_full_pressure_dec12.py) treat
the gauge paths, real chart, spectral subtractions and scales.
