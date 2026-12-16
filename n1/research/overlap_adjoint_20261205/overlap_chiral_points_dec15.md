# Pressure shared by prescribed chiral point insertions on each terminal fiber

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**b3da1888b995c2c71798c42c49218e4749b12270**.

## 1. Point coefficients and their common support

Use [simultaneous point evaluation (1)–(5)](overlap_chiral_evaluation_dec15.md)
**109590366e03b0fe106646852df3e1573f597307**
at **d86502bad3331b8e5ec7e9b2aca9520d67b41b5b**
and [the ordered source (1)–(3)](overlap_chiral_positions_dec15.md)
**c480bc750f47d20342d9b38fca2e3aedcc6e1d87**.
Use $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in
a compact positive interval. Retain the original overlap
collar, periodic gauge and spatial spin, antiperiodic
time, positive adjoint Majorana exponent and
undivided centered sources. Fix a Weyl chirality,
$k\ge1$ and $d=2k$. Keep the original massless
partition $Z_0$ and the pure gauge partition $Z_{\rm g}$.

Let $X$ run through the ordered fine-grid $d$-tuples
in a compact set $K$ of physical tuples containing
no fourfold coincidence. Assume the grid list nonempty.
Write $B_X$ for the coefficient with the $d$ individual
site indicators as profiles. Let $P$ equal $p_{\rm red}$
on fields with exactly $4k$ complex kernel coordinates
all of the chosen chirality, and zero elsewhere.
Then $0\le B_X\le d!\,P$. Keep all fundamental terminal
transports $W$ fixed and use the unnormalized
$d\mu_{\beta,W}$ of [the prescribed pressure §§1–2](overlap_prescribed_pressure_dec13.md)
**005ec3d17102bb872084e78e511a3a28a1c0748e**,
solving one last link per edge in the original order.
Integrating over $W$ in product probability Haar restores
the original $d\mu_\beta$.

For **any** probability vector $\lambda$ on the list,
on the common set where every $B_X>0$ form

$$
      B_\lambda=P\exp\left[
       \sum_{X\ {\rm tuples}}\lambda_X\log\frac{B_X}{d!\,P}\right],
      \qquad s=\beta^{-221/220}.
$$

Set $B_\lambda=0$ off that set even at boundary weights.
This is an auxiliary comparison. The individual $B_X$
remain unchanged. We prove for every $W$, uniformly
in the weights and list size, for sufficiently large $N$,

$$
 \boxed{\displaystyle
 e^{-C Vs}\le
    \frac{\int B_\lambda\,d\mu_{\beta,W}}{Z_0}
 \le\frac{\int P\,d\mu_{\beta,W}}{Z_0}
 \le e^{C Vs}.}                                                      \tag{1}
$$

In particular each original point coefficient
$\int B_X\,d\mu_{\beta,W}/Z_0$ obeys the same two-sided
estimate with enlarged $C$. This includes two
coincident insertions when $k=1$. At fixed $d$ the
bound allows any polynomial rescaling in $N$ in
either direction and does not determine that rescaling.

Use the increasing singular values $\sigma_i$ of the
massless half overlap once per skew pair and put
$u=\beta^{-1}$. With $U_f$ a fundamental face let
$X_f=\beta(1-\operatorname{tr}_{\mathbf2}U_f/2)$.
As in the prescribed pressure set

$$
 C_0(u)=\prod_{i\ {\rm pairs}}\max(u,\sigma_i),\qquad
 H_h=\sum_{f\ {\rm faces}}X_f\mathbf1_{\{X_f\ge h\}},\qquad
 L_d=\sum_{\substack{i>d\\{\rm pairs}}}\log^+(u/\sigma_i).
$$

Here $\log^+$ is the positive part, infinite at
a vanishing denominator in the last expression.
For any of $B_X,B_\lambda,P$ denoted by $B$ and the
probability with weight $B\,d\mu_{\beta,W}$,

$$
            \log\mathbb E_{B,W}e^{H_h/16+L_d}
                            \le C V(s+e^{-h/8}),\qquad h\ge0 .       \tag{2}
$$

In fact $P\,e^{L_d}\le u^{-d} C_0(u)$ by the exact
kernel count, using increasing truncations at zeros.
Thus the upper bound in (1) and the numerator in
(2) follow directly from prescribed pressure (2)
at moment one since $d\log(1/u)+\log(d!)\le C Vs$.
For (1) take $h>2\beta$. The lower bound is the issue.

## 2. Finding one seed for all the fine tuples

A separate lower bound for each $B_X$ would not
suffice for (1). We prove that in the compact smooth
families of the point evaluation argument, enlarged
by finite convex interpolations of the small interior
variations, there is a single seed in each fiber with

$$
       \min_{X\ {\rm tuples}}\frac{B_X}{d!\,P}
                   \ge\exp[-C(1+\log N)^2],\qquad P>0 .             \tag{3}
$$

Here the seed can depend on $N,W$. Start with one
connection of §2 of point evaluation at a fixed $W$.
The variations used in §3 there can be made arbitrarily
small in smooth norm and supported off the terminal
graph. In particular first fix an upper bound $\delta$
on their maximum norm, as small as needed below.
For each tuple choose such a witnessing perturbation
and the detecting colors. The full rank persists on
a neighborhood. By compactness in $K$ take finitely
many perturbations $b_1,\ldots,b_l$, covering $K$,
and include $b_0=0$. The additional smooth middle-edge
corrections to the base connection in §6 there realize
all nearby $W$ while preserving these margins after
shrinking the neighborhood. A finite subcover in
$W$ suffices. This order of choices uses only the gap
of the unperturbed smooth connection to choose $\delta$,
before the number of tuples or witnesses is considered.

Give the real simplex of weights on the $l+1$
perturbations normalized volume in dimension $l$.
At parameter $\theta$ use the base plus the convex
combination of the $b_i$. In each simplex all fields
have the same fixed $W$. Fix a tuple and take a
witness vertex, denoted by $v$. On the parameter
segment $(1-z)v+z\theta$, continue the smooth
transports and their algebraic inverses to complex
$|z|\le4$. In common site frames every edge matrix
and its inverse moves by at most $C\delta/N$ from
the base, by integrating the parallel transport
equation on an edge of length $1/N$.
Indeed the coefficient difference has maximum norm
at most $(1+2|z|)\delta$ and the ordered series in
the interaction frame is bounded term by term by
the corresponding exponential series. Use also the
fixed thermal spin transition. The same bound holds
for the displacement of the half overlap by the
finite stencil and the gapped sign contour. More
explicitly the base Hermitian Wilson kernel has
spectrum in $[-7,-1/\sqrt2]\cup[1/\sqrt2,7]$.
Use two fixed contours at positive distance around
the two intervals. The resolvent identity on them
bounds the change of the two sign projections by
$C\delta/N$. The extension uses inverse hops
throughout, as in prescribed pressure §4.

For the base Hermitian matrix $\mathrm{chir}\,D$
the positive singular gap is at least $c_0/N$ by
point evaluation, with $4k$ exact zero modes.
For nearby $W$ the same bound holds with $c_0$
decreased in advance. On the circle of radius
$c_0/(2N)$ around zero, choosing $C\delta<c_0/4$
therefore gives resolvent norm at most $4N/c_0$
for the continued matrix. Write $\Pi(z)$ for the
spectral projection by the circle integral. It is
holomorphic with norm at most two. On the real
segment the index is unchanged and the projection
has rank $4k$, so it projects orthogonally onto
the entire kernel of the specified chirality.

Take the witness's paired orthonormal kernel columns
$E_v$ and the chosen $2d$ line rows $I$ in its
site frames. The scalar

$$
                   F(z)=\det_{\mathbb C}(\Pi(z) E_v)_I
$$

has $|F(0)|\ge cN^{-4d}$ by point evaluation and
$|F(z)|\le2^{2d}$ on the disk. For real $z$ its
absolute value is at most $B_X(z)/P(z)$ since
$\Pi(z) E_v=E(z)E(z)^*E_v$ with the last change
of frame a contraction. The paired minor of $E(z)$
contributes to the specified ordered tuple by §3
of the ordered source, also when labels coincide.

Here are the uniform small-value estimates.
Jensen at radius four bounds the number of zeros
through radius three by $C(1+\log N)$. In a disk of
radius between two and three with zero-free boundary,
divide them out inside that disk by Blaschke factors
of boundary modulus one. The resulting log modulus
is harmonic, bounded above by $2d\log2$ and bounded
below at zero by $\log(c N^{-4d})$. Harnack on the
nonnegative difference from the upper bound gives
a lower bound $-C(1+\log N)$ on $[1/2,1]$.
Each removed factor is at least $c|z-z_0|$ there
for its zero $z_0$. Excluding intervals of radius
$N^{-4d-4}$ around the real parts of those zeros
proves (3) for this tuple along the segment outside
a relative length at most $C(1+\log N)N^{-4d-4}$,
including the fixed factorial.

This is a volume estimate on the **same simplex**
despite the different vertices. For a set of bad
parameters on the simplex, decompose by rays from
$v$ to the opposite facet. The normalized radial
density is $l z^{l-1}\,dz$ on $[0,1]$. The same
Blaschke argument holds on $[0,1]$ by the identical
Harnack and distance bounds, so the bad volume is
at most $C_l(1+\log N)N^{-4d-4}$. If the simplex
is a singleton use its witness directly. Union over
at most $V^d=N^{4d}$ tuples costs less than one.
This proves (3). The continuous family is compact
in smooth norms since the lists are fixed. All faces
have chord at most $C/N^2$ and the next gap is at
least $c/N$ throughout.


## 3. Return to the original pressure before averaging over labels

Use (3) with the ray of prescribed pressure §§3–4.
We detail why its estimates are uniform for this new
seed and how to avoid any factor of $V^d$ in the
pressure error. Work in the common units there,
dividing every gauge measure by the same value of
the gauge weight at the identity. The
[plaquette count (1)](plaquette_low_mode_count.md)
**eabdc56e95619b72c8ac73711bea90fe9a2a365f**
bounds the number of positive singular values through
$r>0$ by $CV(r^2+N^{-2})^2$ from the uniform
$C/N^2$ face chords. It is zero for $r<c/N$,
so it is at most $CVr^4$ at every threshold.

In a frame on the cut-open cube the smooth seed
links $S_e$ are within $C/N$ of identity off wraps
and links touching terminal roots. Indeed the fixed
smooth bundle pulled back to the closed cube admits
a smooth frame by radial transport. All connection
coefficients there are uniformly bounded over the
compact families. At terminal roots restore the
prescribed frames separately. Use
[the large box construction §§2–4](../joint65_20261211/overlap_large_frames_dec12.md)
**2329ed4ed2b03197588092f2a03a57d37b38b7fb**
and [the transport bounds (1)–(3)](../joint65_20261211/overlap_transverse_transport_dec12.md)
**c8fe8cd4573bc29961c4aade5e47efafc16ccd54**
with the largest ternary power $q\le\beta^{103/100}$.
Reserve all boxes of side $q$ meeting the straight
terminal lines. In the notation of prescribed pressure,
$g$ is the ordinary box frame extended by identity
in reserved boxes, $X_e=\log(g_x^{-1}U_e g_y)$ for
a free bond from $y$ to $x$. Write $d\Lambda$ for
its reference integral (5), with the ordinary
interior bins, crossing balls and $N^{-4}$ balls at
free links incident to reserved vertices. This
integral is independent of the tuple weights.

Use $U'_e(z)=g_x S_e\exp(zX_e)g_y^{-1}$ on free
links, solving the others from $W$. Since all
terminal roots are reserved and wraps are crossings,
the ordinary interior displacement and derivative
bounds in prescribed pressure §3 apply unchanged.
They only require the $C/N$ seed bound there. The
exceptional faces still number at most $C(N^3+Nq^3)$.
All real rays for $0\le z\le1$ are admitted and have
fixed index, since the seed face chord tends to
zero uniformly and on $|z|\le4$ the link and inverse
displacements in the $g$ frame are at most
$C\beta^{-27/100}$, including $C N^{-3}$ on solved
bonds. Thus (5)–(6) there give, for each fixed
$z\in I=[1-\beta^{-6},1]$, an injective map with

$$
 \int d\Lambda\ge Z_{\rm g} e^{-C V\beta^{-51/50}},
 \qquad
 w_\beta(U'(z))J_z\,dU\ge e^{-C V\beta^{-51/50}}\,d\Lambda .         \tag{4}
$$

Here $J_z$ is its absolute Haar Jacobian on free
coordinates $dU$ and $w_\beta$ is the full gauge
weight in these units. In particular $q$ is between
$\beta^{103/100}/3$ and $\beta^{103/100}$ and the
open boundary loss $CV(1+\log\beta)/q$ fits (4).

In the $g$ frame set $A(z)=\mathrm{chir}\,D(U'(z))$.
Use the same analytic extension as in §2. The sign
contour gives $\|A(z)-A(0)\|\le D_0=C_*\beta^{-27/100}$
on $|z|\le4$. Raise each eigenvalue modulus of $A(0)$
below $D_0$ to $D_0$, preserving sign with positive
choice at zero. Call the result $B_*$. For $0\le t\le D_0$
use the Schatten fourth norm and write

$$
 \begin{aligned}
 Y_t&=(A(z)-it-B_*)B_*^{-1},\qquad
 \mathcal T(Y)=-Y+Y^2/2-Y^3/3,\\
 \|Y_t\|&\le3,\qquad
 \|Y_t\|_4^4\le(3D_0)^4\operatorname{Tr}|B_*|^{-4}
        \le C(1+VD_0^4(1+\log\beta)).
 \end{aligned}
$$

The last estimate sums the positive count in dyadic
shells and includes $4k$ zero slots. With sufficiently
large $H=CVD_0^4(1+\log\beta)$, for every tuple

$$
 \begin{aligned}
 F_X(z)&=\frac{(B_X(z)/d!)^2}{|\det B_*|}
                   \exp\operatorname{Tr}\mathcal T(Y_0),\\
 \log|F_X(z)|&\le H,\qquad \log|F_X(0)|\ge-H .                       \tag{5}
 \end{aligned}
$$

Use the actual centered polynomial for $B_X(z)$,
which is holomorphic even when the rank changes.
Each coefficient consists of a bounded number
depending only on $d$ of complementary Pfaffians
deleting at most $2d$ coordinates in a charge-paired
site basis. Indeed assign each ordered label to
one of the three lines at its site with no repeated
line. From each selected factor take either its
quadratic or its constant $-1$. The quadratics
fix the deleted pairs with scalars of modulus one.
For $j$ deleted coordinates, the squared modulus of
the complementary Pfaffian is at most
$\|\wedge^{12V-j} A(z)\|$, by the determinant and
the unitary left factors on the real spin and color
basis, which stay fixed in the continuation.
Factor $A(z)=(1+Y_0)B_*$ and use
[the exterior estimate (3)](../joint65_20261211/overlap_saturation_dec12.md)
**18644d0a58b77a88735fb0717ff143724e6e7bf5**.
It costs $Cj+C\|Y_0\|_4^4$ after the indicated trace
subtraction, plus $j\log(1/D_0)$ to delete from $B_*$.
The triangle inequality proves the upper half of (5).

At the seed (3) costs $C(1+\log N)^2$ in negative
log. The squared $P$ is the positive singular product
and clipping it costs at most
$\int_0^{D_0}CVr^4\,dr/r$. Each clipped zero contributes
$D_0$ in the denominator. At zero $Y_0$ is supported
on the clipped slots so the trace costs at most
$C(1+V D_0^4)$. These are all bounded by $H$
with the stated choice of constant, proving (5).

Use uniform interval mean $\mathbb E_I$.
The Jensen and Blaschke argument of §2 now has
at most $CH$ removed zeros and harmonic lower
bound $-CH$ on $I$. Each removed factor costs at
most $C+6\log\beta$ in mean negative log. Indeed
rescale $I$ to $[0,1]$ and use
$\int_0^1\log^+(1/|x-y|)\,dx\le2$ for any real $y$.
This gives $\mathbb E_I\log|F_X|\ge-CH(1+\log\beta)$.

For $t=\beta^{-2}$ the same exterior estimate with
$j=0$ gives the upper bound $H$ for
$\log|\det(A(z)-it)|-\log|\det B_*|
+\operatorname{Re}\operatorname{Tr}\mathcal T(Y_t)$.
The trace change from $Y_0$ costs $CVt/D_0$ by
telescoping the three powers. On $I$, replacing
$\sqrt{\sigma_i^2+t^2}$ in the determinant by
$\max(u,\sigma_i)$ increases its log by at most
$\log(u/t)$ per complex slot below $u$ and by zero
or less elsewhere. There are at most $4k+CV(u+D_0)^4$
such slots by singular perturbation. Thus

$$
 2\log\frac{C_0(u)}{B_X(z)/d!}
 \le H+C Vt/D_0+C(1+V D_0^4)\log\beta-\log|F_X(z)|.
$$

The right side is nonnegative by (5). Consequently

$$
 \mathbb E_I\log^+\frac{C_0(u)}{B_X(z)/d!}
                  \le C V\beta^{-27/25}(1+\log\beta)^2.             \tag{6}
$$

On each ray the union of the real zero sets is
finite since the tuple list is finite and (5) holds.
Off those zeros $P$ is positive and the log of
$C_0(u)/B_\lambda$ is the weighted sum of the
individual logs. Multiply (6) by $\lambda_X$ and
sum **before** applying Markov. For each reference
field at least half of $I$ therefore satisfies

$$
                 B_\lambda\ge C_0(u)e^{-C V\beta^{-51/50}}.
$$

No continuation of a fractional power and no deletion
of gauge configurations from the definition of an
original point coefficient was used. Integrate this
indicator using (4) at each fixed $z$, then average
over $I$. Its fiber gauge mass is at least
$Z_{\rm g}e^{-C' V\beta^{-51/50}}$. Intersect with
prescribed pressure (3), losing at most
$Z_{\rm g}e^{-c V\beta^{-99/100}}$. On the intersection
$C_0(u)\ge (Z_0/Z_{\rm g})e^{-C Vs}$. Since
$51/50>221/220>99/100$, at least half the gauge mass
lower bound remains for large $N$, proving (1).
For an original $B_X$ use $d!B_\lambda\le B_X$
at the corresponding vertex of the simplex. The
upper bound and (2) now follow as stated in §1.

## 4. One probability with finite entropy against every insertion

Fix a fiber. For a density $B$ write $Z_B(W)$ for
its integral there and $\mathbb P_{B,W}$ for its
normalized law. Relative entropy is
$D(Q\Vert R)=\int\log(dQ/dR)\,dQ$ for probabilities
with $Q$ absolutely continuous with respect to $R$,
infinite otherwise. There exists a single probability
$\mathbb P_\star$ on this fiber with

$$
 \boxed{\displaystyle
 D(\mathbb P_\star\Vert\mathbb P_{P,W})
   +\max_{X\ {\rm tuples}}
      D(\mathbb P_\star\Vert\mathbb P_{B_X,W})\le C V s .}           \tag{7}
$$

To see this, on the common positive set use the
nonnegative losses $h_X=-\log(B_X/(d!\,P))$ and
$h_\lambda=\sum_{X\ {\rm tuples}}\lambda_Xh_X$.
Minimize $J(\lambda)=Z_{B_\lambda}(W)$ on the
simplex. Continuity including its boundary follows
by dominated convergence against $P$ because the
common set stays fixed. Use a minimizer $\lambda$
and its normalized tilt $\mathbb P_\star=\mathbb P_{B_\lambda,W}$.
By (1) and the entropy inequality,

$$
 0\le D(\mathbb P_\star\Vert\mathbb P_{P,W})
      =\log\frac{Z_P(W)}{J(\lambda)}
                       -\mathbb E_\star h_\lambda,\qquad
 \log\frac{Z_P(W)}{J(\lambda)}\le C V s.
$$

Here $h_\lambda e^{-h_\lambda}$ is bounded and
nonnegativity follows from $x\log x\ge x-1$.
Move a fraction $t$ of the way toward the vertex
at $X$. Minimality gives

$$
 \mathbb E_\star\frac{\exp[t(h_\lambda-h_X)]-1}{t}
                  \ge0,\qquad 0<t\le1/2 .
$$

The positive part is dominated by
$h_\lambda e^{h_\lambda/2}$, integrable against the
tilt. Fatou for the negative part now gives
$\mathbb E_\star h_X\le\mathbb E_\star h_\lambda$
for every tuple, including vertices with zero
minimizing weight. Thus

$$
 \begin{aligned}
 D(\mathbb P_\star\Vert\mathbb P_{B_X,W})
 &=\log\frac{Z_{B_X}(W)}{d!\,J(\lambda)}
                      +\mathbb E_\star(h_X-h_\lambda)\\
 &\le\log\frac{Z_P(W)}{J(\lambda)} .
 \end{aligned}
$$

This proves (7). It compares charged laws with
one another through a common probability. The
massless vacuum density vanishes on their support.

For $B_X,P$ or a common choice of weights across
fibers, (1)–(2) also hold after integrating over
$W$ against any probability, in particular product
Haar. With the free Pfaffian $p_0(1)$ and the
overlap momentum integral $a(0)$ of
[joint pressure (1)](../joint65_20261211/joint_pressure_integral_dec12.md)
**06912f0508a715ed4c2645317eab7a615b5f79be**
we obtain in each case, including at every fixed $W$,

$$
 \left|\frac{\beta}{V}\log
       \frac{Z_B(W)}{Z_{\rm g}p_0(1)}-a(0)\right|
                              \le C\beta^{-1/220}.
$$

The logarithmic error in (1) diverges with volume.
A uniform physical lower bound for separated chiral
correlations and their dependence on separation remain open.

[Exact diagnostics](check_overlap_chiral_points_dec15.py)
check the simplex estimate, weighted logarithmic comparison,
scale exponents, boundary support and entropy minimization.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
