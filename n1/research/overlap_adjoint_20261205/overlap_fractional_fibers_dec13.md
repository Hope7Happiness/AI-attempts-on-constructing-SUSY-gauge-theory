# Fractional inverse moments on the first overlap fibers

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **160addf3f62372f35f9bef81ad3b6382faa6ed7f**.

## 1. Every physical mass coefficient

Use the thermal adjoint half overlap of
[the fourth response (1)–(3)](overlap_fourth_response_dec13.md)
**4f7fa838ded65a7e19e92a4ebf1567b3e84b1313**
with $N=32b$, $b=3^i\ge3$, $V=N^4$, periodic links
and spatial spin, antiperiodic time spin, positive
Majorana exponent, full gauge collar and all sources.
Work at finite $N$ and finite $\beta$ on the stated
family. The proof applies either in the unrestricted
integral or at **any fixed** list $W$ of straight
terminal products. Keep the [original Haar coordinates](../joint65_20261211/whole_coarse_haar_covariance_20261212.md)
**811434d856895a272c14a55992e59a220797a380**.
The shared variables $y$ are the first coarse links and
the original fine tree frames. Denote the remaining hard
variables by $h$. Use $dy\,dh$ for the reference Haar
disintegration, with the solved coarse links omitted
when $W$ is fixed.

Write $\omega$ for the entire nonnegative gauge
density in these coordinates. Put
$D_m=D+m(1-D)$ with $D$ the original half overlap
and $p_{2j}=[m^{2j}]\operatorname{Pf}(C D_m)$,
$0\le j\le3V$ using the original charge form $C$.
By [the full coefficient law §1](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
these are nonnegative and sum to one, by setting
$m=1$. Set $z_j(y)=\int\omega(y,h)p_{2j}(y,h)\,dh$.
There exists $0<\delta<1/2$ such that simultaneously
for every ordered pair of coefficient labels $j,k$,

$$
 \boxed{\displaystyle
       \int_{\{z_k>0\}}\frac{z_j^{1+\delta}}{z_k^\delta}\,dy
                                                 <\infty .}         \tag{1}
$$

The constants and $\delta$ may depend on $N$ and
the prescribed products. No cutoff-independent lower
bound on $\delta$ is claimed. In particular the
conclusion does not assume absence of charged sectors,
accidental kernels or fibers on which a coefficient
vanishes identically.

## 2. A path at fixed first coarse links

The connectedness needed here is only inside the open
set where the Hermitian Wilson kernel $H$ is invertible.
The path can leave the gauge support. The measure is
never evaluated on that path.

Take two fields on the closed gauge support with the
same first products. Rotate each by the centered site
frames of [the index proof §1](overlap_coarse_index_dec13.md)
**5403640295debda217cb7ebfa168356eec46a8d5**.
These rotations leave the roots fixed and connect to
identity by site rotations with the same property.
In the centered frames each straight three-link word
is exactly $1,C(X,\mu),1$ in order. Here $C(X,\mu)$
denotes a first coarse link. The first link is a tree
step and the last is a reverse tree step at the next
root. Thus on those links both fields agree with the
comparison $R$ of that proof.

For a rotated field $\widetilde U$, move each edge
along the shorter group arc to $R_e$, leaving matching
edges fixed. These arcs exist since the directional
chords are at most $(2\mu+1)/120$ for $\mu=1,2,3,4$.
Every intermediate link differs from its starting
value by at most this same chord. Hence along the
whole path

$$
 \|H-H(\widetilde U)\|\le
    2\sum_{\substack{1\le\mu\le4\\\mathrm{axes}}}
                      (2\mu+1)/120=2/5,\qquad
       |H|\ge(1/\sqrt2-2/5)1 .
$$

The first inequality uses the adjoint transport and
the two complementary spin projections in each axis.
The second uses the
[closed support bound §1](gauge_weight.md)
**b48862a87ad76d1e70707bb647f582671a73238f**.
The scalar thermal seam is unchanged. Concatenation
through $R$ joins the original fields at fixed coarse
products and hence fixed $W$. If desired, restore
the original fine tree frames at every interpolation
point by the unique root-fixed site transformation
to the prescribed frames. These depend continuously
on the links by the ordered tree products. At endpoints
already having the desired frames the correction is
identity. Thus the statement also holds inside the
fixed-$y$ manifold. The simultaneous frame change
does not alter the gap.

## 3. Negative powers on active components

Use the unconstrained fine Haar manifold, or its
submanifold with the chosen $W$ held fixed. This is
a compact real analytic manifold with a smooth positive
reference density. Indeed the coarse Haar coordinates
and their inverse are finite products and inverses by
[the exact blocking §1](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**.
For $W$ solve a single first coarse link per straight
terminal word, which have disjoint edge lists.

On the open subset where $H$ is invertible every
$p_{2k}$ extends real analytically by its matrix
formula. At each point a local contour separating
positive and negative real spectrum represents
$\operatorname{sign}H$ by resolvents. The resolvents
are analytic by their convergent local Neumann series,
and the Pfaffian is polynomial. Call a connected
component active for $k$ if this extension is not
identically zero there. Let $\mathcal K$ denote the
compact set satisfying the closed face bounds.
For some $\delta>0$ we have

$$
        \int_{\mathcal K\ \mathrm{in\ active\ components}}
                           |p_{2k}|^{-\delta}\,dy\,dh<\infty .       \tag{2}
$$

Here and below a zero with negative exponent has value
$+\infty$. To prove (2) cover $\mathcal K$ by finitely
many small analytic coordinate boxes inside the open
gap set. A box in an inactive component contributes
nothing to this integral. At a point of an active
component some finite directional derivative of a
real or imaginary part is nonzero. Indeed vanishing
of the entire Taylor series makes the function vanish
on a neighborhood, and the set where the whole series
vanishes is both open and closed in that component.
A nonzero homogeneous Taylor polynomial is nonzero
in some real direction. Shrink and rotate the box
so that a derivative of order $l$ in the first
coordinate is bounded away from zero throughout.
Use a box of this kind at each point before taking
the finite subcover. For $l=0$ use a positive lower
bound directly.

For $l\ge1$ on each first-coordinate interval, let
the set of modulus at most $s$ have length $L>0$.
Select $l+1$ points of the set with successive
distances at least $L/(4l)$. Indeed each chosen point
excludes length at most $L/(2l)$, so one can choose
them successively and then sort. The divided difference
of the chosen real component at these points has
absolute value at most $(l+1)s(4l/L)^l$. It equals
the $l$th derivative somewhere divided by $l!$, by
subtracting the interpolation polynomial and applying
Rolle's theorem $l$ times. Thus $L\le C s^{1/l}$.
Fubini and the bounded density on a smaller compact
chart give the same sublevel bound in volume.
Summing on dyadic levels gives (2) for every positive
$\delta$ less than all the finitely many $1/l$.
Take the minimum allowance over all coefficient
labels and decrease it below $1/2$.

For $z_k(y)>0$ there exists a field with that $y$,
positive gauge weight and $p_{2k}>0$. By §2 **every**
field on the closed support at that $y$ belongs
to the same active component in the manifold used
in (2). Consequently the $p_{2k}=0$ part on these
fibers is null in the joint measure by (2).
For almost every such $y$, Hölder in the hard
variables gives

$$
       z_j(y)^{1+\delta}\le z_k(y)^\delta
        \int\omega(y,h)\,
          \frac{p_{2j}(y,h)^{1+\delta}}{p_{2k}(y,h)^\delta}\,dh .
$$

Use $p_{2j}\le1$ and boundedness of $\omega$ at fixed
cutoff, then integrate (2). This proves (1).
Taking a negative moment over every sector at once
without the active-component step could integrate
over an open zero set.

There is also a pointwise-in-$y$ consequence. If
$z_k(y)>0$, use the fixed-$y$ path in §2 and the
same analytic argument on the hard manifold alone.
Then **at every such $y$**, $p_{2k}>0$ for almost
every hard configuration in the gauge measure.
All the other coefficient laws there are absolutely
continuous with respect to this one. For $k=0$ this
removes the absolute-continuity uncertainty in
[the repeated-mark bound §1](overlap_neutral_repeated_marks_dec13.md)
**24844734a573390f5b6d2fae893c6aac1ea18e22**.
In the notation of the fourth response, direct
Cauchy–Schwarz at zero mass gives

$$
 I\le
 \int_{\{z_0>0,\ p_0>0\}}
 \omega |f_0-h_0|^2\left(
       2p_4+\frac{p_0}4\operatorname{Tr}
       [((D^\dagger D)^{-1}-1)^2]\right)\,dh\,dy .
$$

Indeed the conditional numerator is the square
modulus of $\int\omega p_2(f_0-h_0)\,dh$.
Use the identity (2) of the repeated-mark proof
on the full-measure invertible set. This inequality
allows infinity. It does not interchange a limit
with an inverse moment and does not assert absolute
continuity on $z_0=0$ fibers.

## 4. Actual differentiability of the integrated variance

Keep a bounded probe $f_m$ analytic on a common complex
mass disk with uniform bound at this cutoff, including
the original first lift of the fourth response. Use
its coefficients $f_l$, its first-positive conditional
mean functional and $D_n$ from that proof. For the
unnormalized integrated conditional variance
$V(m^2;f_m)$, whose symbol $V$ with arguments denotes
the variance, one has for every fixed integer $l\ge0$
and sufficiently small real $m\ne0$

$$
 \boxed{\displaystyle
 \left|\partial_m^l\left[V(m^2;f_m)-D_0-mD_1-m^2D_2\right]\right|
                      \le C_l |m|^{2+2\delta-l}.}                    \tag{3}
$$

Thus the actual variance is twice continuously
differentiable with locally Hölder second derivative
of exponent $2\delta$ through zero. If $P_0=\int z_0\,dy>0$
the same holds after division by $Z_m$, using
coefficients $D_0/P_0,D_1/P_0,D_2/P_0-D_0P_2/P_0^2$
where $P_2=\int z_1\,dy$.

Here is control of derivatives without differentiating
a real error bound. Split by the first positive $z_k$,
omitting the empty fibers. In the square completion (2)
of the fourth response replace real $m$ by complex
$\zeta$ and conjugates of the probe by
$\overline{f_{\bar\zeta}}$. The first-positive
centering is fixed on the fiber. Set $r=|\zeta|$
and take $\zeta$ within angle $\pi/(24V)$ of either
real ray. All powers $\zeta^{2j}$ then have real part
at least $r^{2j}/2$. In particular

$$
       \left|\sum_{j\ \mathrm{marks}}\zeta^{2j} z_j\right|
                       \ge \tfrac12\sum_{j\ \mathrm{marks}} r^{2j}z_j .
$$

Each of the two centered first moments in the loss
starts at $j>k$. Write
$B=\sum_{j>k\ \mathrm{marks}}r^{2(j-k)}z_j$.
The absolute loss on that fiber is bounded by

$$
      C r^{2k}\frac{B^2}{z_k+B}
          \le C r^{2k} B^{1+\delta}z_k^{-\delta}.
$$

This uses $B/(z_k+B)\le(B/z_k)^\delta$. For $r\le1$
we have $B\le r^2\sum_{j>k\ \mathrm{marks}}z_j$.
Convexity of the power and (1) therefore give an
integrated bound $C r^{2k+2+2\delta}$ on that stratum.
The first term of the completion is analytic with
Taylor remainder $O(r^3)$ through order two, including
all strata. These integrable majorants justify
holomorphic integration in the two punctured sectors
by contour integration and Fubini. Cauchy's bound
on a disk of radius $c_V|m|$ proves (3).

The value and the first two derivatives extend at
zero by (3) for orders zero through two and the real
difference quotient. Integrate the third derivative
bound $C|m|^{2\delta-1}$ between real points to obtain
the Hölder estimate, splitting at zero if necessary.
The same proof gives the normalized statement by
analytic division by the nonzero partition there.

This result gives a positive exponent at each cutoff.
It does not establish the exponent one needed in (1)
for direct fourth-order control, or a uniform massless
source bound.

[Finite checks](check_overlap_fractional_fibers_dec13.py)
test fixed-product interpolation, sublevel and moment
inequalities, sector losses and differentiated remainders.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
