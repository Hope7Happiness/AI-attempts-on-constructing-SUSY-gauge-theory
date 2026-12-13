# Exact integrability threshold of the massless Wilson inverse

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51**.

## 1. Finite-cutoff statement

Use the [original thermal minor conventions §§1–2](../joint65_20261211/wilson_clipped_rows_dec12.md)
at **a3692eb1715cd1563bf41fe4c18118a5ec70b7e3**,
blob **f734425ee6883558e5ac8af931435d0f700ccf2d**.
Fix an integer side $N\ge4$, $V=N^4$, and $\beta=4/g^2>0$.
Keep periodic gauge links and spatial spin, antiperiodic time
spin, the negative Majorana exponent and $\operatorname{Pf}(C)$
division. Write $d\mu_\beta=e^{-S_W/g^2}dU$ with product
Haar probability $dU$. For $0\le m\le1/2592$, $I_m(H)$
is the ordered undivided coefficient with rows $H$,
$P_m=I_m(\varnothing)$, $Z_m=\int P_m\,d\mu_\beta$ and
$\mathbb E_m$ uses the probability $P_m\,d\mu_\beta/Z_m$.
The Hermitian part $K=\operatorname{Re}D_W(0)$ is the
positive kinetic form. Denote its minimum by $\lambda$.

**All constants in this note may depend on $N,\beta$.**
For each $0\le h\le6V$, taking the supremum over lists of
$2h$ complex unit rows at each field, we have uniformly for
$0<t<t_0$ and every mass in the stated interval,

$$
 \boxed{\begin{aligned}
 c\,t^{3V}(m+t)^{\max(2-h,0)}
 &\le \frac1{Z_m}\int_{\lambda\le t}
               \sup_H |I_m(H)|\,d\mu_\beta\\
 &\le C_1\,t^{3V}(m+t)^{\max(2-h,0)} .
 \end{aligned}}                                                       \tag{1}
$$

Thus the low kinetic event has power $3V+2$ at zero mass
under the physical probability, $3V+1$ with a pair saturated
and $3V$ from two pairs on. In particular, for $k>0$,

$$
 \boxed{\displaystyle
 \mathbb E_0\|D_W(0)^{-1}\|^k<\infty\quad\Longleftrightarrow
                      \quad k<3V+2.}                                \tag{2}
$$

The norm is the full operator norm. The corresponding
$\mathbb E_m\|D_W(m)^{-1}\|^k$ for small $m>0$ is bounded
above and below by positive constants times

$$
 \begin{cases}
  1&k<3V+2,\\
  \log(1/m)&k=3V+2,\\
  m^{3V+2-k}&k>3V+2 .
 \end{cases}                                                         \tag{3}
$$

No inverse moment assertion here concerns negative mass.

## 2. A thermal parallel direction

The form $K$ repeats four times a real color form with
the spin signs included in its real shifts. In a spanning
tree of the nonwrapping grid, transport the color frames
to the root. These frames are fixed when the tree is
fixed. Under Haar the $4V-(V-1)=3V+1$ chords then have
independent uniform rotations, each multiplied by its
prescribed seam sign. Call these signed rotations $R_j$.

We need the following two Haar bounds, with $\lambda_2$
here denoting the **second eigenvalue of the full real
color form** before spin repetition. There is a fixed
$\delta>0$ such that

$$
 c_2 t^{3V}\le
   \Pr_{\rm Haar}(\lambda\le t,\ \lambda_2\ge\delta)
 \le \Pr_{\rm Haar}(\lambda\le t)\le C_2 t^{3V}.                      \tag{4}
$$

For the upper bound the root argument of
[directional density §2](wilson_directional_density_dec13.md)
**b574f516b343ed9c6510fe7e71ab0f5848de77fd** with a coordinate tree gives
a unit $v$ moved by each $R_j$ by at most
$d=16N^3\sqrt t$ for sufficiently small $t$. This uses
only orthogonality, including on wrapping links. Use a
$d$-net of size at most $16/d^2$ by packing disjoint
chord caps of radius $d/2$. The nearest point moves
by at most $3d$ on each chord. Even with the minus
sign a fixed point is sent to the uniform sphere.
The union bound is $(16/d^2)(9d^2/4)^{3V+1}$.

For the lower bound choose a nonwrapping chord. Such a
chord exists since $4(N-1)N^3>V-1$. Require its rotation
angle in $[\pi/3,2\pi/3]$, of positive constant Haar
probability. Use a measurable unit axis $v$ of this
rotation. On the other $3V$ chords require

$$
                         |R_j v-v|\le\sqrt{t/2}.
$$

Each costs exactly $t/8$ independently, also for a minus
sign. The constant vector $v/\sqrt V$ in tree frames
has energy at most $3t/4$. On the exact alignment set
every null vector is constant on the tree and parallel
to $v$ by the chosen chord. Thus the color kernel has
dimension exactly one. The compact set of chord choices
and unit axes at exact alignment has strictly positive
minimum second eigenvalue. By compactness and continuity
half this minimum still works at all sufficiently small
$t$. This proves (4).

The same lower bound with a smaller constant holds on
$\theta t<\lambda\le t,\ \lambda_2\ge\delta$ by subtracting
the upper bound at $\theta t$, with $0<\theta<1$ fixed
so $C_2\theta^{3V}<c_2/2$.

## 3. Two powers from the Majorana vacuum

For a real unit eigenvector $v$ at $\lambda$, let $P$
project onto its four spin copies. Each signed shift
$T_\mu$ is real orthogonal on color and position. In the
[Wilson shift identity §2](wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**,
the central difference has zero compression since
$v^T(T_\mu-T_\mu^T)v=0$. Consequently

$$
 \begin{aligned}
  P D_W(m)P&=(m+\lambda)P,\\
 \|(1-P)D_W(m)P\|+\|P D_W(m)(1-P)\|&\le C_3\sqrt\lambda .
 \end{aligned}                                                        \tag{5}
$$

Indeed $\sum_{\mu\ {\rm axes}}\|(T_\mu-1)v\|^2=2\lambda$,
with equal individual norms for the adjoint shifts.
The kinetic part has zero off-diagonal blocks.

Choose real orthonormal color-position coordinates starting
with $v$ and keep the spin coordinates. The unitary charge
matrix preserves the resulting split. In the ordered
Berezin integral for $I_m(H)$ at most $2h$ of the first
four coordinates are supplied by rows. For each remaining
one a pair staying inside the first four costs $m+\lambda$
per two coordinates. A pair crossing the split costs
$C_3\sqrt{\lambda}$ per such coordinate. All other entries
and every unit row entry are bounded. Expansion gives

$$
             \sup_H |I_m(H)|\le C_4 (m+\lambda)^{\max(2-h,0)}
                              \qquad(\lambda\le t_0),                \tag{6}
$$

taking $m+t_0<1$. This also treats multiple low directions.

For the lower bound write $\sigma_j$ for the singular
values of $CD_W(m)$ in increasing order **once per skew
pair**. By the unitary skew congruence in the cited
minor proof one can saturate precisely the first $h$
blocks with orthonormal rows. The modulus left over is

$$
             \prod_{j=h+1,\ {\rm skew\ pairs}}^{6V}\sigma_j .
$$

This statement also holds for zero blocks, without any
division. The variational comparison with $K+m$ in
[kinetic tails §1](wilson_kinetic_tail_dec13.md)
**7805887369a9c3aa8cce1a53365c825073241d02** gives $\sigma_1,\sigma_2\ge m+\lambda$,
and $\sigma_j\ge\delta$ for $j\ge3$ on the lower event
of (4). Use its annulus to get the required lower power
of $m+t$. Finally $e^{-S_W/g^2}$ has positive minimum
at the fixed cutoff and $Z_m$ is continuous and positive
on this compact interval by nonnegative orientation and
the open neighborhood of the thermal free field. This
proves (1).

## 4. Inverse and borderline logarithm

Everywhere $\sigma_1\ge m+\lambda$. Conversely on the
lower event in (4), (6) with $h=0$ and
$P_m=\prod_{j\ {\rm skew\ pairs}}\sigma_j$ imply
$\sigma_1^2\delta^{6V-2}\le C_4(m+\lambda)^2$.
Hence for some $b>0$ and all sufficiently small $t>0$,

$$
 \begin{aligned}
 \Pr_m(\sigma_1\le t)&\le C_5 t^{3V+2} &&(0\le m\le1/2592),\\
 \Pr_m(\sigma_1\le t)&\ge c_5 t^{3V+2} &&(0\le m\le b t).
 \end{aligned}                                                        \tag{7}
$$

The upper event needs $m\le t$ and $\lambda\le t$.
For the lower bound use the annulus at $b t$ with $b$
sufficiently small and the $h=0$ lower calculation.
By (4) the singular set at zero mass is Haar null.
Integrate (7) against $k t^{-k-1}dt$ to a fixed small
threshold. The upper integral starts at $m$ and the
lower at $m/b$, both at zero if $m=0$. The remaining
large-$t$ part is bounded and the inverse has a fixed
positive lower bound from the stencil norm. This gives
(2)–(3), including logarithmic divergence at equality.

The [earlier angular estimate (1)](wilson_angular_moment_dec13.md)
**8c61d191f92e930d7d02bc487107a062a5aeb294**
already supplies a smaller asymptotic directional constant
for degree-four coordinate minors. The two-sided calculation
here uses small-$t$ Haar geometry at **fixed** cutoff.
Its constants cannot be used as a physical-resolution
estimate on refinement. The [exact checks](check_wilson_massless_threshold_dec13.py)
test signed trees, low blocks, saturation and powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
