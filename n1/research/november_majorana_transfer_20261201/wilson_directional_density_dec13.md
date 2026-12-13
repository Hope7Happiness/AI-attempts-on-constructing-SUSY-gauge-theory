# Wilson directional densities and the exact power of the cube tail

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51**.

Use the [conditional and source estimates (1)–(32)](../stage35_followup_20261124/sources/conditional_density_and_full_sources.md)
at **7861bf9c3efaf31afcb26b9bf53aa888809d4e59**,
blob **2195f5cb7f72078265f789f89a6d5d365b467ab4**,
and [the absolute law (1)–(5)](../stage35_followup_20261124/sources/negative_mass_density_boundary.md)
**85cc7f3d106b5d0128b463918045bdcca83f4cc6**.
The [directional argument of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7677597815)
gives the cap estimate below. We extend it to norms of the
whole polynomial array and use a rotation axis to save the
last density factor in its cube bound.

## 1. Full integration with one link exposed

Keep periodic gauge links, periodic spatial and antiperiodic
temporal spin, and lattice periods at least two. The measure
on links before the fermion weight is product Haar probability
times $e^{-S_W/g^2}$ with $\beta=4/g^2$ and
$S_W=2\sum_{f\ {\rm plaquettes}}(2-\operatorname{tr}_2 U_f)$.
Multiply this measure by $\|p(U)\|$ and normalize when the
integral is positive. Here $p$ takes values in any fixed
finite dimensional normed space at this cutoff, and is a
polynomial of degree at most 24 in each individual link's
four real quaternion coordinates with the exterior fixed.

This includes the original positive Wilson–Majorana law for
$0\le m\le1/2592$, using the negative exponent and division
by $\operatorname{Pf}(C)$ with the given charge matrix $C$.
It includes the absolute vacuum at any real mass with
nonzero normalizer. It also includes the joint array of
all undivided complementary minors of $-CD_W(m)$ in the
fixed coordinate basis. Each matching has at most twelve
varied entries since every such entry joins the two
endpoints with twelve field components each. The adjoint
rotation is quadratic. Taking a norm comes **after**
forming this polynomial. Gauge-dependent row weights need
their own degree check if placed inside the density.

Condition on every link but one. For a real unit color
vector $v$ fixed by the exterior, the conditional density
of $\operatorname{Ad}(U)v$ relative to uniform probability
on the unit sphere is at most

$$
              D_\beta=e\pi\,49^4\max(256,36\beta).                  \tag{1}
$$

Consequently a chord-radius $d$ cap about any exterior
unit vector has probability at most
$\min(1,D_\beta d^2/4)$. The bound holds given any
smaller collection of exterior links determining both
vectors. Null conditional normalizers have zero marginal
measure. These statements follow by integration against
nonnegative exterior tests, also at mass zero.

To prove (1), fix a target $w$, let $U_0$ send $v$ to $w$
in the adjoint, and let $H$ range over the stabilizer of
$v$ with Haar probability. Take orthonormal $e_1,e_2$
perpendicular to $w$. Continue each $U_0H$ by left
multiplication with the quaternion

$$
 q(z)=\frac{(1-|z|^2,\,2z_1e_1+2z_2e_2)}{1+|z|^2}.
$$

At $|z|\le1/8$ the sphere polar angle is $4\arctan|z|$.
The normalized area Jacobian is
$4(1-|z|^2)/[\pi(1+|z|^2)^3]\ge1/\pi$ by differentiating
that angle. This section times Haar on $H$ disintegrates
the full Haar integral on the disk, since averaging over
a coset gives the invariant fiber probability.

Six affected faces make the action affine in the varied
quaternion with linear part of norm at most 24. The chart
remainder after its constant and linear terms has length
$2|z|^2/\sqrt{1+|z|^2}\le3|z|^2$.
Take $r=\min(1/16,g/12)$. For each $H$ rotate the planar
coordinates so the action differential is a nonnegative
multiple of the first coordinate. Integrate over
$[-r,0]\times[-r,r]$, choosing the original axes for zero
differential. This is a subregion of the common disk for
each fiber, with action increase at most
$144r^2\le g^2$. The axes can be chosen after exchanging
the two integrals in the original disk coordinates.

The vector polynomial $(1+|z|^2)^{24}p(q(z)U_0H)$ has
degree at most 48 per variable. Reproduce at zero on
both intervals. On an interval of length $s$ the affine
Legendre kernel is bounded by
$s^{-1}\sum_{j=0,\ {\rm degrees}}^{48}(2j+1)=49^2/s$
by the cited (6), including at endpoints. Taking norms
in the reproduction integral proves

$$
 \int_{\rm rectangle}(1+|z|^2)^{24}\|p(q(z)U_0H)\|\,d^2z
             \ge 2r^2\|p(U_0H)\|/49^4 .
$$

Since $(1+2r^2)^{24}\le e^{48r^2}<2$, the Haar integral
of the weighted norm is at least $r^2/(e\pi49^4)$ times
its fiber average above $w$. This proves (1). Normalized
cap area is $d^2/4$ for $0\le d\le2$.

## 2. An axis chosen from the chords

Fix an $L^4$ vertex cube, $L\ge2$, and let $\lambda_L$
be the minimum eigenvalue of its real adjoint form
$\frac12\sum_{(x,y)\ {\rm internal\ edges}}
|\phi_x-\operatorname{Ad}(U_{xy})\phi_y|^2$. Define
$p_L=L^3(3L-4)$. Uniformly in the exterior, almost surely,

$$
 \boxed{\begin{aligned}
 \Pr(\lambda_L\le\epsilon\mid{\rm exterior})
   &\le\min\{1,(1024 L^6 D_\beta\epsilon)^{p_L}\},
                                                       &&\epsilon>0,\\
 \mathbb E[\lambda_L^{-k}\mid{\rm exterior}]
   &\le\frac{p_L}{p_L-k}(1024 L^6D_\beta)^k,
                                                       &&0<k<p_L .
 \end{aligned}}                                                       \tag{2}
$$

Also fix the coordinate tree of (15) in the cited source.
The $n=4(L-1)L^3-L^4+1=p_L+1$ remaining color rotations
$R_j$ in tree coordinates are the chord rotations multiplied
on each side by fixed tree rotations. Conditional cap
bounds (1) are unchanged, including when the other chords
are fixed. No independence is imposed.

For $\epsilon\le(1024 L^6)^{-1}$, (15)–(16) give a common
unit $v$ moved by at most $\delta=16 L^3\sqrt{\epsilon}$
by every $R_j$ when $\lambda_L\le\epsilon$. Indeed a unit
eigenvector has maximum site norm at least $L^{-2}$,
tree path loss at most $\sqrt{8(L-1)\epsilon}$, and
every individual chord error at most $\sqrt{2\epsilon}$.
Use the root normalized to one.

Choose an index $i$ maximizing $d=\|1-R_i\|$. If $d>0$
choose a measurable unit axis $w_i$ of this single rotation.
On the perpendicular plane $1-R_i$ is $d$ times an
isometry, so the perpendicular part of $v$ has length at
most $\delta/d$. For one of the two signs,

$$
 |v\mp w_i|^2=2(1-|v\cdot w_i|)
          \le 2(1-|v\cdot w_i|^2)\le2\delta^2/d^2.
$$

Thus for all $j\ne i$,

$$
            |(1-R_j)w_i|\le(1+\sqrt2)\delta\le3\delta .
$$

The sign drops out of this event. Assign an arbitrary
fixed axis to an identity rotation, which covers $d=0$
too. Take the union over $i$ and **drop** the maximizing
condition before conditioning on chord $i$. Its axis
is then fixed. For each other chord, the events for
the rest are measurable in its exterior. Iterating (1)
bounds the union by

$$
 (p_L+1)(9D_\beta\delta^2/4)^{p_L}
  =(p_L+1)(9/16)^{p_L}(1024 L^6D_\beta\epsilon)^{p_L}.
$$

The prefactor is below one at $p_L=16$ and decreasing
thereafter. For larger $\epsilon$ the trivial bound
suffices. Integration at the threshold
$(1024 L^6D_\beta)^k$ adds the fraction $k/(p_L-k)$ of
this threshold, proving (2).

## 3. Source rows

Return to the physical nonnegative mass law. For periods
divisible by $L$ and the deterministic cube budgets of
(22)–(24) there, $\|F|_Q\|^2\le b_Q$ and
$B_F=\sum_{Q\ {\rm cubes}}b_Q$. On the full kinetic form
$K=\operatorname{Re}D_W(0)$, the internal forms on
disjoint cubes have sum at most $K$. Unitary seam signs
can be removed on each internal tree and cube since no
cycle winds. By the accretive sandwich (20)–(22) and
weighted Jensen, for $1\le k<p_L$,

$$
 \mathbb E_m\|F D_W(m)^{-1}F^\dagger\|^k
 \le \mathbb E_m\left(\sum_{Q\ {\rm cubes}}
                      b_Q/\lambda_L(Q)\right)^k
 \le B_F^k\frac{p_L}{p_L-k}(1024 L^6 D_\beta)^k .                    \tag{3}
$$

The full-source minor bound (29)–(30) has the same last
right side multiplied by the spectator supremum at
degree $2k$ for the compatible list there. At zero mass
$K$ is invertible almost surely by (2) also with constant
polynomial. Equivalently pass undivided minors to zero
by compact continuity. In (31)–(32) each term of order
$t^{2j}$ now costs

$$
       \binom3j\left(\frac{746496 D_\beta}{bR^3}\right)^{2j}
                             \frac{135}{135-2j},
                  \qquad 1\le j\le3 ,
$$

where $b$ is the block side in sites and $R$ the physical
side. At fixed physical resolutions $B_F=O(a)$ this gives
$O((a\beta)^k)$ on logarithmic refinement. The absolute
law at negative mass gives (2) directly. The accretive
step of (3) uses $m\ge0$.

[Exact checks](check_wilson_directional_density_dec13.py)
test the chart, Legendre reproduction, chord comparison
and constants. No score change.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
