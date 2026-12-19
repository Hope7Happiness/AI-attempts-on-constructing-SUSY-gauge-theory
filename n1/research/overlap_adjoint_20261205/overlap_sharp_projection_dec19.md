# Sharp spectral projections of the massless interacting overlap

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, proof and checks.
19 December 2026 UTC. Input main
**bf84abdb04f781929272a6f6b8461dcd51b94dcb**.

Keep the twelve complex slots per site, the positive Majorana
exponent, periodic links and spatial spin, antiperiodic temporal
spin, the full [gauge collar](gauge_weight.md) and
$N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact
positive interval. Use the November half overlap $D$ of
[the polar calculation §1](overlap_rectangle_dec19.md).
Use the Hermitian $A=\mathrm{chir}\,D$ and the free counterpart
$A_{\rm f}$ at the identical spin seam. For $t\ge0$ let
$P=\mathbf1_{[0,t]}(|A|)$, $P_{\rm f}=\mathbf1_{[0,t]}(|A_{\rm f}|)$.
These count **every** complex slot including the exact kernel.

## 1. Local and global bounds

Write $\ell=1+\log\beta$, $q_0=\ell^2/\sqrt\beta$,
$q=\ell^4/\sqrt\beta$ and $T=1/q$. Use the translated
$Q_y(x),\chi_y(x)$ of
[plane spectrum §§2–3](../november_majorana_transfer_20261201/wilson_plane_spectrum_dec19.md).
For a thermal free Fourier multiplier $F$ scalar in color, write
$$
 K(F)(x,y)=\chi_y(x)Q_y(x)F(x,y),\qquad
 R(F)=A K(F)-K(A_{\rm f}F).
$$
In particular $K(1)=1$. The transport is an auxiliary comparison
of kernels. No physical source is transported by this map.

For every fixed $B>0$ on the same event as
[plane scale §1](../november_majorana_transfer_20261201/wilson_plane_scale_dec19.md),
simultaneously for $q\le t\le t_*$, with $t_*>0$ sufficiently
small and fixed, we prove
$$
 \boxed{\begin{aligned}
 \|P-K(P_{\rm f})\|_{\rm HS}^2 &\le C_B V q t^3,\\
 \sum_{y\ {\rm sites}}\|P(y,y)-P_{\rm f}(y,y)\|_1
             &\le C_B V q t^3\big[1+\log(t/q)\big].
 \end{aligned}}                                                     \tag{1}
$$
The norms are the Hilbert–Schmidt norm and the trace norm,
respectively. In particular for the complete counting function,
$$
 \boxed{\displaystyle
 \left|\operatorname{Tr}P-\frac{6}{\pi^2} V t^4\right|
       \le C_B V\big(t^6+qt^3[1+\log(t/q)]\big).}                   \tag{2}
$$
The second line of (1) permits a different bounded spin and color
test at **each site**, chosen after seeing the links. A bound
only on the scalar trace would not give this assertion.

The exception has probability at most $e^{-BVq_0^2}$ in the
pure gauge probability and in the full massless vacuum and
each original terminal-strength law, including mixtures of origins,
after increasing the pure allowance as in plane scale §1. The
same two inequalities hold in expectation for these laws with
a change of constants. Below we prove the deterministic estimates
on the event.

## 2. Arbitrary Fourier columns

Throughout the proof $C$ may depend on $B$. The free kernel has
the same block norms at every translation of a fixed displacement,
since moving the antiperiodic seam costs just a scalar sign.
We use
$$
 \|K(F)\|_{\rm HS}\le\|F\|_{\rm HS},\qquad
 \|R(F)\|_{\rm HS}\le C q\|F\|_{\rm HS}.                             \tag{3}
$$
The first follows by contraction in each block. For the second,
in column $y$ take the multiplier $M_y(x)=\chi_y(x)Q_y(x)$ acting
on the left of the free column. For $x,x'$ neighbors the
$L^2$ mean over $y$, at fixed $x-y,x'-x$, of
$\|O(x,x') M_y(x')-M_y(x)\|$ is at most $Cq$. Here $O$ is the
adjoint link. Indeed use the Lipschitz cost $1/T$ and (3) of
plane spectrum at threshold one, with
$r=1+\operatorname{dist}(x,y)\le 2T+2$ and $r q_0$ bounded.
Outside that range both multipliers vanish.

For clarity, let $H$ be the Hermitian Wilson kernel at height
one and let $\zeta$ run on the fixed contour of
[smoothed transport (5)](../november_majorana_transfer_20261201/wilson_smoothed_transport_dec13.md).
Then
$$
 (\zeta-H)^{-1}M_y-M_y(\zeta-H_{\rm f})^{-1}
 =(\zeta-H)^{-1}(H M_y-M_y H_{\rm f})(\zeta-H_{\rm f})^{-1}.
$$
The two resolvents have uniformly exponentially decreasing
blocks by the fixed Wilson gap, including on the closed support.
The middle stencil has just the hopping errors above, with
unit spin seam factors. The local chirality term commutes with
$M_y$. Taking the norm in translations first, the contour
integral therefore bounds the root mean square output block
at displacement $z$ by
$$
 C q\sum_{u\ {\rm displacements}} e^{-c\,\operatorname{dist}(z,u)}
                                          \|F(u,0)\|_{\rm HS}.
$$
Indeed the two exponential factors convolve to another
exponential with reduced decay rate. The triangle inequality
in the square sum over $z$ gives (3). This step needs **no**
smoothness of the multiplier at the edge of a band.

We also need two estimates with a different dependence on rank.
The inherited count gives $\operatorname{rank}P\le CVt^4$ in
the range of (1). Hence
$$
 \|P R(A_{\rm f}^{-1})\|_{\rm HS}\le C\sqrt V q t,\qquad
 \|R((A_{\rm f}^2+t^2)^{-1})\|_{\rm HS}\le C\sqrt V q .              \tag{4}
$$
The first is plane spectrum (5) at zero height with rank
parameter $C't$ and the threshold of plane scale §1. Decrease
$t_*$ if needed, or use the full space at parameter four.
For the second, subtract the two residuals in
[vertical trace (3)](overlap_vertical_trace_dec19.md) and
divide by $2\mathrm i t$. The identity
$R((A_{\rm f}\mp\mathrm i t)^{-1})=L_{\pm t}$ follows from
$K(1)=1$. Only the **free** inverse is used at zero height.

## 3. Thin free bands and the loss from the two path averages

Write $\sigma(p)=\sqrt{v(p)}$ for
[the thermal symbol (2)–(4)](overlap_compensated_free_dec19.md).
By the formula there $A_{\rm f}^2=v(p)1_{12}$. At small $|p|$,
$$
 v(p)=|p|^2/4+O(|p|^4),\qquad
 \partial_{|p|}v(p)=|p|/2+O(|p|^3)
$$
uniformly in direction, by analyticity and the even Taylor
expansion. Thus $\sigma$ is Lipschitz there with radial derivative
bounded below by a positive constant off the origin. Outside
a fixed small ball $\sigma$ is bounded away from zero.
For any interval $I$ in $[0,2t]$ of width $w$, let
$F_I=\mathbf1_I(|A_{\rm f}|)$. Either endpoint can be included
or excluded. Center momentum cubes of side $2\pi/N$ on the
thermal grid, including the shifted fourth coordinate. Each
cube at a counted center lies in the band enlarged by $C/N$.
Radial integration gives
$$
    \operatorname{Tr}F_I\le C V t^3(w+1/N),\qquad
    \operatorname{Tr}P_{\rm f}
          =\frac{6}{\pi^2}V t^4+O(Vt^6+Vt^3/N).                      \tag{5}
$$
For the second estimate the continuous boundary radius in
each direction is $2t+O(t^3)$ and the volume multiplier is
$12V/(2\pi)^4$. In particular
$12(\pi^2/2)2^4/(2\pi)^4=6/\pi^2$.

For a positive site-diagonal contraction $\Gamma$, use
$\langle X,Y\rangle_\Gamma=\operatorname{Tr}\Gamma X^*Y$.
The next bound holds for any two such intervals $I,J$,
including a common interval:
$$
 \left|\langle K(F_I),K(F_J)\rangle_\Gamma
         -\langle F_I,F_J\rangle_\Gamma\right|\le C V q t^3 .         \tag{6}
$$
To prove this, put $M=M_y(x)$ at displacement $z=x-y$.
Then $0\le1-M^*M\le1$ and
$$
 V^{-1}\sum_{y\ {\rm sites}}\|1-M^*M\|
     \le C\min(1,q^2\operatorname{dist}(z,0)^2).                     \tag{7}
$$
At zero $M=1$. For nonzero displacement with $r\le T$,
average two independent paths of the definition of $Q_y(x)$.
The color trace of $1-Q_y(x)^*Q_y(x)$ is half their mean
squared Hilbert–Schmidt distance. For any pair of fixed
offsets the paths differ by at most $C\ell^2$ run interchanges
of sides at most $Cr$ as in plane spectrum §2. Each costs
at most $C(r+r^2 q_0)/\sqrt\beta$ in root mean square by
[rectangles (3)](../november_majorana_transfer_20261201/wilson_plane_rectangles_dec19.md).
Positive trace dominates the norm. Squaring after summing
gives $C\ell^4 r^2/\beta\le Cq^2\operatorname{dist}(z,0)^2$.
At $r>T$ the bound follows from contraction.

For the scalar convolution block of $F_I$ we have
$$
 \sum_{z\ {\rm displacements}}\min(1,q^2\operatorname{dist}(z,0)^2)
                            \|F_I(z,0)\|_{\rm HS}^2
                                        \le C q t^3 .               \tag{8}
$$
Indeed shift the thermal grid by $2\pi k/N$ in one direction $i$
and use Parseval on the difference of the two indicators.
Only grid points within $Cq$ of the two spectral endpoints can
contribute for $1\le k\le L=\lceil Nq\rceil$. The enlarged
version of (5), with $2t$ replaced by a fixed multiple of $t$,
bounds the normalized squared difference by $Cqt^3$.
On the kernel side the multiplier is
$|1-\exp(2\pi\mathrm i k z_i/N)|^2$. For the centered coordinate
$|z_i|\le N/2$, its mean over those $k$ is at least
$c\min(1,q^2|z_i|^2)$. For $|z_i|\le N/L$ use
$1\le k\le\lfloor L/2\rfloor$ and the lower chord bound
$4k|z_i|/N$. Otherwise the geometric sum divided by $L$ has
modulus at most $N/(2L|z_i|)\le1/2$. Sum the four directions
to obtain (8). These frequency shifts preserve the temporal
half shift. Equation (7), the fixed-displacement norms and (8)
give
$\operatorname{Tr}\Gamma(F_I^*F_I-K(F_I)^*K(F_I))\le CVqt^3$
for the weighted diagonal trace. Its expression is a sum of
squared blocks with $(1-M^*M)^{1/2}$ on the left and
$\Gamma(y)^{1/2}$ on the right. Cauchy–Schwarz gives (6).
The argument requires only a contraction on each block,
not an operator-norm bound on $K(F_I)$.

## 4. Projection across a sharp edge

For a free interval $I$ of width at most $w$ contained in
$[0,t-w]$, or in $[t+w,2t]$, where $q\le w\le t$, we claim,
respectively,
$$
 \|(1-P)K(F_I)\|_{\rm HS},\quad \|P K(F_I)\|_{\rm HS}
                  \ \le\ C\sqrt{Vt^3}\,q/\sqrt w .                  \tag{9}
$$
For the first case, $A$ on $1-P$ has inverse norm at most
$1/t$. Iterate the identity defining $R$ on that space:
$$
 (1-P)K(F_I)=
 \sum_{k\ge0\ {\rm powers}}
 (A|_{1-P})^{-k-1}(1-P) R(A_{\rm f}^k F_I).
$$
Using (3), the norm sum is at most
$Cq\|F_I\|_{\rm HS}\sum_{k\ge0\ {\rm powers}}(t-w)^k/t^{k+1}
=Cq\|F_I\|_{\rm HS}/w$. The remainder tends to zero by
contraction of $K$ in (3). In the second case,
$$
 P K(F_I)=-
 \sum_{k\ge0\ {\rm powers}} A^k P R(A_{\rm f}^{-k-1} F_I).
                                                                    \tag{10}
$$
Here the norm factors are $t^k/(t+w)^{k+1}$, again summing
to $1/w$. By (5) and $Nq\to\infty$ this proves (9).

For the remaining outer part $F=\mathbf1_{(2t,\infty)}(|A_{\rm f}|)$,
$$
                 \|P K(F)\|_{\rm HS}\le C\sqrt V q t .              \tag{11}
$$
Use (10) again. In its first term use the first bound of (4)
and subtract the low part by (3), since
$\|A_{\rm f}^{-1}(1-F)\|_{\rm HS}^2\le CVt^2$.
For this last inequality use shells from the free lower edge
$c/N$ to $2t$ with count $CVu^4$ through $u\ge c/N$ by the
same cube argument as (5). For the next term use the second
bound of (4) and
$$
 \|A_{\rm f}^{-2}F-(A_{\rm f}^2+t^2)^{-1}\|_{\rm HS}^2\le CV .
$$
Below or at $2t$ the scalar difference costs at most $t^{-2}$
on $CVt^4$ slots. On a dyadic band above $2t$ of lower edge
$u$ it costs at most $t^2/u^4$ on $CVu^4$ slots. The resulting
squared costs sum to $CV$. The extra left factor $A P$ costs
$t$. Finally $\|A_{\rm f}^{-3}F\|_{\rm HS}^2\le CV/t^2$ by
summing $CVu^{-2}$ above $2t$. For $k\ge2$ in (10) the norm
is thus at most
$C\sqrt V q t\,2^{-(k-2)}$ by (3). This proves (11).
The first two terms are the ones for which the unrestricted
use of (3) would lose powers or a logarithm.

Partition the inner and outer intervals $[0,t]$, $(t,2t]$
by the distance $|\sigma-t|$ from their common edge. Use the
strip $[0,q)$ and then $[w,2w)$ for $w=2^j q\le t$, including
the last endpoint if needed by intersecting with $[0,t]$.
For the first strip use (3) and (5) alone. For every other
strip use (9). Summing the geometric series and (11) gives
$$
 \|(1-P)K(P_{\rm f})\|_{\rm HS}+
 \|P K(1-P_{\rm f})\|_{\rm HS}\le C\sqrt{V q t^3}.                    \tag{12}
$$
Moreover each side restricted to strips of distance at least
a dyadic $w\ge q$ has bound $C\sqrt{Vt^3}\,q/\sqrt w$.
This also holds at $w=q$ with the first strip added.
The equality $K(1)=1$ gives the first line of (1).

## 5. The diagonal in each spin and color space

Set $X=K(P_{\rm f})$, $Y=K(1-P_{\rm f})$, so $X+Y=1$.
Write $\|X\|_\Gamma^2=\langle X,X\rangle_\Gamma$.
Then
$$
 \operatorname{Tr}\Gamma(P-P_{\rm f})=
 (\|X\|_\Gamma^2-\|P_{\rm f}\|_\Gamma^2)
 -\|(1-P)X\|_\Gamma^2+\|PY\|_\Gamma^2+
                       2\operatorname{Re}\langle PX,PY\rangle_\Gamma .
$$
The first three terms cost $CVqt^3$ by (6) and (12).
For the outer part above $2t$ the pairing costs at most
$C\sqrt{Vt^4}\sqrt V q t$ by (5) and (11).

For the other pairings group the strips in §4 by the nearer
of the two strips to the edge, assigning ties to the inner one.
The partners form one interval on the other side or the empty
set. For a nearer inner strip of width at most $w$, use
$\|K(F_I)\|_{\rm HS}\le C\sqrt{Vt^3w}$ and the outer tail
bound after (12). The product is at most $CVqt^3$.
For a nearer outer strip $J$ use, with $I$ the inner partners,
$$
 \begin{aligned}
 \langle P K(F_I),P K(F_J)\rangle_\Gamma
   &=\langle K(F_I),K(F_J)\rangle_\Gamma\\
   &\quad-\langle(1-P)K(F_I),(1-P)K(F_J)\rangle_\Gamma .
 \end{aligned}
$$
The free pairing is zero since $I,J$ are disjoint. Thus (6)
bounds the first term, and the inner tail bound times the
outer strip norm bounds the second by $CVqt^3$. For the first
strip take $w=q$ in both arguments. There are at most
$C[1+\log(t/q)]$ groups. This proves the claimed trace estimate
for every positive diagonal contraction. Taking separately
the positive and negative spectral projections of the Hermitian
blocks $P(y,y)-P_{\rm f}(y,y)$ gives the second line of (1).
Use (5) and $1/N\le q$ for (2).

On the exceptional set all left sides have the trivial bound
$CV$ by contraction in Hilbert–Schmidt norm and positivity of
the diagonal blocks of the projections. Since
$e^{-BVq_0^2}\le q^4$ eventually this proves the expectation
statements. The comparison resolves bands with $t/q\to\infty$
and $t\to0$. It includes the count **through** the bottom edge,
without resolving the distribution of its lowest slots on the
scale $1/N$.

[Exact tests](check_overlap_sharp_projection_dec19.py) check the
finite weighted identities, thermal-grid translation, two power
expansions and the grouping including boundary ties.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
