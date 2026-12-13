# A second-order trace estimate at each thermal momentum

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. The comparison at one momentum

Use [color resolution (1)–(5)](overlap_color_resolution_dec13.md)
**9e1b00a10c0d3b3d6d1eb0931b0969a01174264d** on the common rectangle event. Keep
$N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed
compact positive interval and $u_0=\sqrt{\log\beta/\beta}$.
Use the original smooth gauge collar, periodic links and
spatial spin, antiperiodic time and positive Majorana
exponent. With the Wilson kernel $H_0$ of
[kinetic comparison §1](overlap_kinetic_comparison_dec13.md)
**417f44a575b99d9b7207110224651a93f045e8c1** put $H=\mathrm{chir}\,H_0$ in this note.
The original half overlap, its massive deformation,
the Hermitian operator and its square are

$$
 \begin{aligned}
 D&=\tfrac12(1+\mathrm{chir}\,\operatorname{sign}H),
 &D_m&=D+m(1-D),\\
 A&=\mathrm{chir}\,D_m,
 &B_m&=A^2=m^2+(1-m^2)(D+D^\dagger)/2,\qquad 0\le m\le1.
 \end{aligned}                                                       \tag{1}
$$

Indeed $H^2=H_0^\dagger H_0$ and $2D-1$ is unitary.
The mass in (1) need not be the mass of the law.
Use the real multiplication map $F$ tensored by spin
identity with $FF^\dagger=1$. Put

$$
                 R=AF-FA_{\rm f},
$$

where subscript $\mathrm f$ means the same operator
at free links on each copy. Let $P_p$ project onto
a single thermal momentum $p$ on every copy with
all twelve spin-color coordinates. Denote by
$\operatorname{Tr}$ the trace on the appropriate
space, including copies on the free side. We prove

$$
 \boxed{\begin{aligned}
 &\operatorname{Tr}(P_p F^\dagger F)=12,\qquad
           \|R P_p\|_{\rm HS}^2\le C u_0^2,\\
 &\left|\operatorname{Tr}\big[P_p F^\dagger(B_m F-F B_{m,\rm f})\big]\right|
                                      \le C u_0^2,\\
 &RR^\dagger\le M,\qquad M\ge0\ \text{scalar multiplication},
                \qquad V^{-1}\sum_{x\ {\rm sites}} M(x)\le C u_0^2 .
 \end{aligned}}                                                       \tag{2}
$$

The constants are independent of the number of copies.
The middle line is after summing the complete color and
spin trace. In particular a **single** difference in the
trace costs as little as a squared error in the first line.

## 2. Hops and the gapped sign

At momentum $p$ the diagonal site block of $P_p$ is
$1/V$ times the identity, so the first equality follows
from the row square. Write $Q=HF-FH_{\rm f}$. Its
on-site part vanishes and its block on a hop to $x$
from a neighbor $x'$ has a fixed bounded spin factor
times the seam sign and

$$
             O(x,x')F(x')-F(x)
$$

on color and copies. In expressions for a single site,
$F(x)$ here means the color row only. Put
$b(x)^2=\sum_{x'\ {\rm neighbor\ of}\ x}
 \|O(x,x')F(x')-F(x)\|_{\rm HS}^2$. Direct summation
in a plane-wave basis gives

$$
        \|Q P_p\|_{\rm HS}^2\le
        (C/V)\sum_{x\ {\rm sites}} b(x)^2\le C u_0^2 .               \tag{3}
$$

Indeed there are eight terms per site with phase of
modulus one, and the sum over all columns at that site
uses exactly the squared block norms divided by $V$.

On the original support, $1/2\le H^2\le49$ and likewise
in the free case by [plaquette comparison (2)–(3)](plaquette_low_mode_count.md)
**eabdc56e95619b72c8ac73711bea90fe9a2a365f**.
Use $Z=(\zeta-H)^{-1}$ and $Z_{\rm f}=(\zeta-H_{\rm f})^{-1}$
on the counterclockwise boundary of
$[1/4,8]+\mathrm i[-1,1]$. Norms are bounded by a
fixed constant and both resolvents have exponentially
decaying blocks by [the contour estimate §3](../joint65_20261211/transported_resolvent_dec12.md)
**29b4b06c515540e9473371e487e814a2859debd6**.
On the free side these are block norms with identical
diagonal copies, so their operator norm is unchanged.
By the spectral theorem the sign is twice the contour
integral of $Z$ with measure $d\zeta/(2\pi\mathrm i)$,
minus identity. The exact difference

$$
                 ZF-F Z_{\rm f}= Z Q Z_{\rm f}
$$

and commutation of $P_p$ with $Z_{\rm f}$ now give
the first inequality of (2) by (3), since
$A=(1+m)\mathrm{chir}/2+(1-m)\operatorname{sign}H/2$.

## 3. Cancellation after taking the color trace

There is an exact second expansion even with the
rectangular map. Using
$F^\dagger Z-Z_{\rm f}F^\dagger=Z_{\rm f}Q^\dagger Z$,

$$
 F^\dagger(ZF-F Z_{\rm f})
   =Z_{\rm f}F^\dagger Q Z_{\rm f}
      +Z_{\rm f}Q^\dagger Z Q Z_{\rm f}.                            \tag{4}
$$

Consider a trace against $P_p$ and any spin matrix
of norm at most one acting on each copy. The second
term of (4) costs $C\|Q P_p\|_{\rm HS}^2$ by placing
$P_p$ on both sides and using Hilbert–Schmidt
Cauchy–Schwarz. On the first term cycle the two free
resolvents to the test. They give another bounded spin
matrix on this momentum, independent of color and copy.
The remaining trace is a sum over the eight oriented
hops of a bounded spin trace times a phase and the
site mean of the color trace

$$
 \operatorname{tr}\!\left[(O(x,x')F(x')-F(x))F(x)^\dagger\right]
             =-\tfrac12\|O(x,x')F(x')-F(x)\|_{\rm HS}^2 .
$$

Indeed the momentum projection pairs a hop with its
plane-wave phase divided by $V$, the temporal seam
canceling the extra sign at a wrap. The equality is
color resolution (5). Thus both terms of (4) cost
$C u_0^2$. Integration proves the same estimate for
the sign difference in that trace. In (1), $D+D^\dagger$
uses the sign multiplied on the left and on the right
by chirality. Either factor can be put into the spin
test since $F$ commutes with spin. This proves the
middle line of (2).

## 4. A multiplication bound on the output side

From the same contour and hop formula, with $d$ the
periodic graph distance, we have for the input block
from site $y$ including all copies

$$
 \begin{aligned}
 \|R(x,y)\|_{\rm op}
 &\le C\sum_{z\ {\rm sites}}
        e^{-c d(x,z)}b(z)e^{-c d(z,y)}\\
 &\le C e^{-c d(x,y)/2}
              \sum_{z\ {\rm sites}}e^{-c d(x,z)/2} b(z).
 \end{aligned}
$$

The bounded neighbor displacement was absorbed in the
constant. Put
$M(x)=C_1\sum_{z\ {\rm sites}}e^{-c d(x,z)/2} b(z)^2$.
Then for every spin-color vector $v$,

$$
 \|(R^\dagger v)(y)\|^2
 \le (C_2/C_1)\sum_{x\ {\rm sites}}
                      e^{-c d(x,y)/2} M(x)\|v(x)\|^2
$$

by Cauchy–Schwarz twice. The exponential has bounded
row and column sums. Summing in $y$ with $C_1$ large
enough gives (2), including the bound on the mean by
(3)'s hopping input. This multiplication bound uses
the whole output, also when $D$ has exact zeros.

[Exact checks](check_overlap_momentum_trace_dec13.py)
test (4) with noncommuting operators and rectangular
rows, the momentum trace, seam, and the multiplication
estimate. No inverse at zero has been used.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
