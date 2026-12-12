# Two-sided transport, the local scalar response and the imaginary resolvent trace

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Input main **9cc248044e78044d4f25d7c2b365d0b67b80a875**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.
[Projected residual and event (1)–(7)](joint_projected_residual_dec12.md)
**4c2e1fa2ab6ae98d240138b217c1178c38273a70**.

## 1. The two estimates

Keep precisely the indicated Wilson and overlap families
and the large-cutoff event of that proof, $q=\beta^{-1/3}$.
Write $G_s=(A-is)^{-1}$ with $A=\mathrm{chir}\,D_m$.
Let $J_0$ be any site-diagonal contraction acting only
on spin at each site, with the color identity. It can
depend on the field. For $0\le s\le1$ put
$d=\max(s,m,0)$. When $d>0$, uniformly over this class,

$$
 \boxed{\begin{aligned}
 V^{-1}|\operatorname{Tr}J_0(G_s-G_{{\rm f},s})|
      &\le C_B[\beta^{-1}(1+\log\beta)+q^4/d],\\
 V^{-1}\left|\operatorname{Tr}J_0
     (G_s-G_{-s}-G_{{\rm f},s}+G_{{\rm f},-s})\right|
      &\le C_B[\beta^{-1}+q^4/d].
 \end{aligned}}                                                       \tag{1}
$$

Here $\mathrm f$ keeps the same mass and seam at identity
links. The point $s=0$ in (1) uses $m>0$. Wilson accretivity
and the half-overlap circle give $\sigma_{\min}(D_m)\ge m$
there and for all other nonnegative masses.

For example at $s=0$, $J_0=\mathrm{chir}$, cyclicity gives
the full difference of $\operatorname{Tr} D_m^{-1}$ from
free. More generally the first line bounds the sum over
sites of trace norms of the color-traced diagonal block
differences. This follows by the independent spin polar
decompositions at each site. For either route put
$F(s)=\tfrac14\operatorname{Tr}\log(A^2+s^2)$. Since
$F'(s)=\tfrac12\operatorname{ImTr}G_s$, for $0<u<t\le1$

$$
 \left|F(t)-F_{\rm f}(t)-F(u)+F_{\rm f}(u)\right|
       \le C_B V[(t-u)/\beta+q^4\log(t/u)] .                          \tag{2}
$$

In particular (2) subtracts down to polynomially small
shifts. The term involving $\log(t/u)$ cannot be dropped
at a kernel by taking $u$ to zero.

## 2. The left residual in the same column frame

With $K_s,L_s$ as in the [projected proof §3](joint_projected_residual_dec12.md)
the right and left identities are
$K_s=G_s(1+L_s)$ and
$K_{-s}^*=(1+L_{-s}^*)G_s$. Hence exactly

$$
 G_s=K_s-K_{-s}^*L_s+L_{-s}^*G_s L_s .                               \tag{3}
$$

The first term on the diagonal is free. We show for
either sign that

$$
       |\operatorname{Tr} J_0 K_{-s}^* L_s|\le C_B V/\beta .          \tag{4}
$$

Indeed the columns paired in this trace have the same
base $y$. Rotate their common output at $x$ back to
the frame of $y$. The color matrix from $K_{-s}$ is
now identity. The commutator of the free operator with
the cutoff has Hilbert–Schmidt norm at most $C$ and
$\|K_{-s}\|_{\rm HS}\le C\sqrt V$ by (5) of the projected
proof. Its cost fits (4).

For the other part use the [one-hop expansion (6)–(7)](transported_resolvent_dec12.md).
For a single changed hop, including the term linear
in the change of the overlap Wilson kernel, the only
color trace is $\operatorname{tr}(O-1)$ for the real
orthogonal adjoint transport $O$ in this frame.
It equals $-\|O-1\|_{\rm HS}^2/2$. In particular there
is no return loop between the two frames. The remaining
overlap term has two changed hops with an interacting
contour resolvent between them. Bound their product
of norms by the mean of their squares. The contour
resolvents on both sides and in the middle decay
exponentially by the gap. Using (4) in the projected
proof, the cost for the pair $x,y$, $r=1+d(x,y)$, is
bounded by

$$
        C r^{-6}\sum_{z\ \mathrm{sites}} e^{-c d(x,z)} b_y(z)^2 .
$$

For the term with two hops, the two distances from
$x$ to the first hop and from that hop to the second
absorb any fixed powers from comparing free kernels
at the displaced sites. Summing the unused hop leaves
the displayed exponential with a reduced constant.
The cutoff of $K_{-s}$ ensures $d(x,y)\le N/5$, so
$d(z,y)>N/3$ costs an exponentially small error.

At fixed $x-y$ sum in $y$ by (3) in the projected proof,
with the exponential in the strip threshold replaced
by one. One can also use the trivial bound $C V$.
Thus the total divided by $V$ costs at most

$$
 C_B\sum_{\substack{1\le r\le 2N+1\\\mathrm{distance\ shells}}}
  r^{-3}\min\{1,r/\beta+r^2\beta^{-5/3}\}
       +C e^{-c'N}\le C'_B/\beta .
$$

Use the second entry through $\beta$ and the first beyond.
This proves (4).

## 3. The quadratic error in trace norm

Write $\|\cdot\|_1$ for the sum of singular values,
$T_s=L_{-s}^*G_s L_s$. Without taking any color trace,

$$
 \boxed{\begin{aligned}
 V^{-1}\|T_s\|_1&\le C_B[\beta^{-1}(1+\log\beta)+q^4/d],\\
 V^{-1}\|T_s-T_{-s}\|_1&\le C_B[\beta^{-1}+q^4/d].
 \end{aligned}}                                                       \tag{5}
$$

Take $P=\mathbf1_{\{|A|\le q\}}$. By the [count (1) and
bounds (5)](joint_projected_residual_dec12.md),
$\|P L_{\pm s}\|_{\rm HS}^2\le C_B V q/\beta=C_B Vq^4$.
Here and below a projection of rank at most $C_B V v^4$ can
use those bounds with a fixed enlarged $v$, or with $4$
if the enlarged value exceeds $4$ since the full rank is
$12V$. With $\|G_{\pm s}\|\le1/d$ the two low contributions
therefore fit the last term in (5).

Use dyadic bands $v<|A|\le2v$ for $v=q,2q,4q,\ldots$
up to the fixed operator bound, writing $P_v$ for their
projections. Each contributes to $T_s$ at cost at most

$$
 \|P_v L_{-s}\|_{\rm HS}\|P_v L_s\|_{\rm HS}
                       \min(1/v,1/s)\le C_B V/\beta ,
$$

omitting $1/s$ when $s=0$. Summing proves the first
line. For the difference, the bands $v\le s$ sum at
cost at most $C_B V/\beta$ by the factor $v/s$.
On $v>s$ the resolvent difference has norm at most
$2s/v^2$. With the two Hilbert–Schmidt factors its sum
has the same bound by the geometric series in $s/v$.
For a change of sign in either outer factor use the
last line of (5) in the projected proof. By telescoping,
the two outer changes together in that band cost at most

$$
         \frac{C_B V}{\beta}\left[
                \sqrt{s/v}+\frac{(1+\log\beta)\beta^{-1/3}}{\sqrt v}
                             \right] .
$$

The first sum is bounded and the second costs in brackets
at most $C(1+\log\beta)\beta^{-1/3}/\sqrt q\le C'$.
This proves the second line including $s=0$.
Equations (3)–(5) give (1) and integration gives (2).
In (5) the trace norm is essential when the later test
can depend on both endpoints.

## 4. Uniform local mass derivative at positive Wilson mass

Here take Wilson only, $0<m\le1$. The trace estimate at
$m\ge q^2$ has error per site bounded by $C_B q^2$.
We extend this to **every** $0<m<q^2$ up to a finite-period
term. For each field let $P_m$ be its oriented vacuum
coefficient, $p_{m,\rm f}$ its free value. With additive
mass derivatives,

$$
 \boxed{\frac1V\left|\partial_m\log P_m
           -\partial_m\log p_{m,\rm f}\right|
             \le C_B\left(q^2+\frac1{V m}\right).}                   \tag{6}
$$

The same bound holds with the absolute differences of
the individual site derivatives summed before division
by $V$. For these derivatives change all twelve mass slots
at the specified site. At $m>0$ the vacuum is positive
and the local derivative is one half the site trace
of the inverse.

For $a>0$, the real part $W+a$ gives
$\sigma_i(D_W(a))\ge\lambda_i(W)+a$ in increasing order:
on the spectral subspace of $W$ above the indicated
eigenvalue use $\|D_W(a)v\|\|v\|\ge v^*(W+a)v$ and
min–max. The heat trace of $W$ at time $r\ge1$ is
at most $C(1+V/r^2)$. Indeed expand
$e^{-4r}\exp[(r/2)\sum_{\mu\ \mathrm{axes}}(T_\mu+T_\mu^*)]$
over closed walks. The absolute trace of each transport,
including spin signs, costs at most twelve. Bound by
twelve times the scalar periodic heat trace using
$\sum_{\mu\ \mathrm{axes}}(1-\cos p_\mu)\ge c |p|^2$
in the principal cube and the product Gaussian sum.
At the time $r=1/t$ this gives a count through $0<t\le1$
of at most $C(1+Vt^2)$. Combine with (1) of the projected
proof. The count for $D_W(a)$ vanishes below $a$, and
through $t$ is at most

$$
        C_B[1+V\min(t^2,t^4+q^4)] .
$$

Thus for $0<a<q^2$,

$$
 \|D_W(a)^{-1}\|_{\rm HS}^2
     \le C_B\left[a^{-2}+V(1+\log(q^2/a))\right].
$$

Indeed integrate the count against $2t^{-3}dt$ using
$t^2$ up to $q^2$ and $t^4+q^4$ from there to one,
adding $12V$ for the remaining bound. Differentiate
the inverse in $a$ to get $-D_W(a)^{-2}$. Its trace
norm is at most the preceding squared norm. In particular
this controls the sum of absolute site traces by testing
with diagonal phases. Integrate from $m$ up to $q^2$,
using $\int_0^{q^2}\log(q^2/a)\,da=q^2$. The free second
derivative costs at most $CV$ by [the thermal grid](thermal_mass_response_dec12.md).
The spin test in (1) at $q^2$ may include all site phases.
This proves (6) without a logarithm on $q^2$. No positive
mass bound at $a=0$ on an individual field is inferred.

[Finite checks](check_joint_two_sided_trace_dec12.py)
cover the opposite shifts in the exact residual identity,
the two dyadic sums and the small-mass integration.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
