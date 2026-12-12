# Low spectral projections at all displacements in the two gauge theories

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Input main **9cc248044e78044d4f25d7c2b365d0b67b80a875**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.
[Projected residual and event (1)–(7)](joint_projected_residual_dec12.md)
**4c2e1fa2ab6ae98d240138b217c1178c38273a70**.
[Two-sided inverse estimates](joint_two_sided_trace_dec12.md)
**d5050662939f9eae94e5ea8c3ac930bc74ee2f63**.

## 1. A local limit in the original color frames

Use the [families and exceptional set](joint_projected_residual_dec12.md)
there. Take $q=\beta^{-1/3}$, $t>0$, $t\to0$, $q/t\to0$
and $m/t\to\alpha$ finite, allowing either sign of
the Wilson mass. Write $\Pi_t=\mathbf1_{\{|A|\le t\}}$
for $A=\mathrm{chir}\,D_m$ and $\Pi_{t,\mathrm f}$
for its free counterpart on the same thermal grid.
Use the column transport $g_y(x)$ and cutoff $\chi(x,y)$
of that proof. Uniformly on the event where (2) there
holds and over every periodic displacement $a$,

$$
 \boxed{
 \frac1{Vt^4}\sum_{y\ \mathrm{sites}}
 \left\|\Pi_t(y+a,y)-
    g_y(y+a)^*\chi(y+a,y)\Pi_{t,\mathrm f}(y+a,y)\right\|_1
        \longrightarrow0 .}                                         \tag{1}
$$

The norm is the trace norm of the complete twelve-slot block.
The sum of norms permits a separate spin-color test at
each translated pair, chosen after seeing the field.
In particular for the positive part $x_+=\max(x,0)$,

$$
 \boxed{
 \lim\frac{\operatorname{Tr}\Pi_t}{Vt^4}
       =(1-\alpha^2)_+^2
       \begin{cases}
       3/(8\pi^2)&\text{Wilson},\\
       6/\pi^2&\text{adjoint overlap}.
       \end{cases}}                                                  \tag{2}
$$

This is stronger than an integrated count. The cutoff
$t$ in (1) still lies above the physical inverse side.

## 2. Three distinct imaginary heights

For fixed distinct positive $v_1,v_2,v_3$, put
$s_j=t\sqrt{v_j}$ and
$c_j=\prod_{l\ne j}(v_l-v_j)^{-1}$, the product over
the remaining two heights. Use the scalar test
$h(x)=\prod_{j=1}^3(x+v_j)^{-1}$ on squared eigenvalues.
With $G_s=(A-is)^{-1}$, partial fractions give

$$
 h(A^2/t^2)=
 \frac{t}{2i}\sum_{j\ \mathrm{heights}}\frac{c_j}{\sqrt{v_j}}
                         (G_{s_j}-G_{-s_j}),\qquad
       \sum_{j\ \mathrm{heights}}c_j=0.                              \tag{3}
$$

In the [two-sided identity (3)](joint_two_sided_trace_dec12.md)
the $K_s$ terms in this combination yield the indicated
transport of the free test exactly. For the quadratic
terms use its trace norm estimate (5), at total cost

$$
                        C_B V(t/\beta+q^4)=o(Vt^4).                  \tag{4}
$$

A sum of block trace norms at fixed displacement costs
at most the whole trace norm. Indeed the partial polar
isometries can be placed on the reverse displacement to
form one contraction. Thus (4) applies without restricting
to diagonal color traces. It remains to bound the first
residual terms $K_{-s}^* L_s$ in (3).

## 3. The first residual at displaced endpoints

In this section an order $j$ derivative means differentiation
in the imaginary-shift parameter $s$ along the real axis.
For $j=0,1,2$ and $|s|\le1$ one has the free bound

$$
       \|\partial_s^j G_{{\rm f},s}(x,y)\|
          \le C r^{j-3},\qquad r=1+d(x,y).                           \tag{5}
$$

In the [free Fourier proof (3)](transported_resolvent_dec12.md)
the differentiated multiplier is
$i^j j!(A_{\rm f}-is)^{-j-1}$. A momentum piece of
radius $h'$ there therefore costs at most
$C_l(h')^{3-j}(1+h'd)^{-l}$ after $l$ differences,
using the last cutoff at the thermal grid size when needed.
Both ranges of the dyadic sum converge since $3-j>0$.
The bound applies also to $K_s$, pointwise in the links.

In $L_s$ remove the free cutoff commutator and exponentially
small tails as in [the projected proof, §3](joint_projected_residual_dec12.md).
Their combined norm in Hilbert–Schmidt units is bounded,
so the sum of block trace norms of their product with
$K_{-s}^*$ costs at most $C\sqrt V$ at each sign by
the trace ideal inequality. After the factor $t$ in
(3) this is $o(V t^4)$ since $\beta/\log N$ is bounded.
Call the remaining term $L_s^{\rm int}$. For a fixed
displacement $b=x-y$, (6) there, with (5) here replacing
the free kernel estimate, gives

$$
 \frac1V\sum_{y\ \mathrm{sites}}\|
       \partial_s^j L_s^{\rm int}(y+b,y)\|
 \le C_B r^{j-3}
       \left(\sqrt{r/\beta}+r\beta^{-5/6}\right).                   \tag{6}
$$

Indeed the changed operator in the column frame does
not depend on $s$. The contour sum is exponential.
Apply Cauchy–Schwarz to each translated hop reading
in (3) of the projected proof with threshold one.
All fixed distance powers from (5) are absorbed by
the exponential. In (6) the offset $b$ is held fixed
throughout the average.

For a target pair $y+a,y$ and intermediate site $z$ put
$r_1=1+d(z,y+a)$, $r_2=1+d(z,y)$. Fix $z-y$ when
summing in $y$. For each sign the product is
$K_{-s}(z,y+a)^*L_s^{\rm int}(z,y)$. The bound
(5) at order zero and (6) give a bound per site
$C_B r_1^{-3}r_2^{-3}
(\sqrt{r_2/\beta}+r_2\beta^{-5/6})$.
There is an additional factor
$\min(1,t^2\max(r_1,r_2)^2)$ after the signed combination
inside the sum in (3). To see this, expand the product
to first order at $s=0$. The constant cancels between
opposite signs. The linear term cancels because
$s_j/\sqrt{v_j}=t$ and the $c_j$ sum to zero.
The second derivative of each product in translated
mean norm costs at most the displayed bound times
$C\max(r_1,r_2)^2$ by the product rule and (5)–(6).
Use the integral remainder, or the original bound if
smaller. Constants can depend on the three fixed heights.

Group offsets by $R\le\max(r_1,r_2)<2R$ for dyadic $R$.
If $r_1\ge R$ use $r_1^{-3}\le R^{-3}$ and sum $r_2^{-3}$
up to $2R$ at cost $C R$. If $r_2\ge R$ exchange the two.
The square-root and linear factors can use $2R$ in
both cases. Including the factor $t$, the per-site
cost is bounded by

$$
 C_B t\sum_{R\ \mathrm{dyadic}}
       \left(\beta^{-1/2}R^{-3/2}+\beta^{-5/6}R^{-1}\right)
                    \min(1,t^2R^2)
 \le C'_B\left(\beta^{-1/2}t^{5/2}+\beta^{-5/6}t^2\right)
      =o(t^4).                                                       \tag{7}
$$

The two sums split at $R=1/t$. No assumption on the
displacement was needed. This proves (1) with the test
$h$ from (3) in place of the sharp projection.

## 4. Removing the spectral smoothing

Write $w=(1+x)^{-1}$ for $x\ge0$. By the count (1)
of the projected proof,

$$
        \operatorname{Tr}(1+A^2/t^2)^{-3}\le C_B V t^4 .             \tag{8}
$$

Indeed dyadic heights $2^j t$ in the count cost a
factor $2^{4j}$, while the weight decays as $2^{-6j}$.
The same bound holds at the free field directly. For
any scalar spectral test $F$, the sum of displaced
block trace norms is bounded by $\operatorname{Tr}|F(A^2/t^2)|$,
and the same is true of the transported free test since
each block is multiplied by a unitary and a scalar of
modulus at most one. Thus we may pass by uniform
approximation of $F(x)/w^3$ on $0\le w\le1$.

In particular coincident heights in (3) are allowed by
taking distinct heights tending to one common $v>0$
in the test functions after proving convergence.
Dividing by $w^3$ gives $(1+(v-1)w)^{-3}$. Finite
differences in $v$ at one converge uniformly to each
derivative, a nonzero constant times the corresponding
power of $w$. Polynomial approximation therefore gives
(1) for every continuous $F$ with compact support on
$[0,\infty)$.

The normalized free trace against such an $F$ tends to

$$
 12\int_{\mathbb R^4} F(\alpha^2+c|p|^2)
                  \frac{d^4p}{(2\pi)^4},\qquad
             c=1\ \text{on Wilson},\quad c=1/4\ \text{on overlap}.
                                                                         \tag{9}
$$

Indeed at thermal momentum $tp$ the free squared singular
values divided by $t^2$ tend uniformly on bounded sets to
the displayed argument by [the Wilson and half-overlap
symbols](thermal_mass_response_dec12.md). On overlap the
massless expansion is $D_{\rm f}(tp)=i t\gamma\cdot p/2+O(t^2)$
in its spin basis, and the massive square is
$m^2+(1-m^2)|D_{\rm f}|^2$. The uniform lower bound by
a constant times squared momentum localizes the rescaled
support. The shifted mesh size $2\pi/(Nt)$ tends to zero.
Taking $a=0$ in the continuous result gives the same
trace limit for $A$. The limiting measure has no atom
at one, including for $|\alpha|=1$. Approximate
$\mathbf1_{[0,1]}$ on both sides by continuous tests
differing only on $[1-\epsilon,1+\epsilon]$. The trace
norm cost of the difference is bounded by the trace
of their nonnegative difference, both for the interacting
blocks and the transported free ones. Take $N\to\infty$
and then $\epsilon\downarrow0$. This proves (1). Integrate
(9) on the ball of squared radius $(1-\alpha^2)_+/c$
using unit volume $\pi^2/2$ to obtain (2).

The limit is on the stated pure-probability event.
The estimates do not integrate an absolute difference
against a signed density using cancellation.

[Finite checks](check_joint_spectral_kernel_dec12.py)
exercise the rational filters, the Taylor cancellation
at distinct endpoints, the shell bounds and projection
of the displaced blocks.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
