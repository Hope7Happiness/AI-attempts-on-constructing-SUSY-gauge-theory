# Angular mean of the physical Wilson Ward polynomials in the hopping disk

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
12 December 2026, Los Angeles.
Input main **36ce74a7a737778b05084f694b233a6ea264ac56**.

## 1. Four original polynomials at the physical separation

Use [the physical Ward polynomials §§1–3](../joint65_20261211/wilson_ward_zero_count_dec12.md)
**989b89e4a3f325ea80894641fa856504b4780cf9** and
[their leading terms (1)–(2)](../joint65_20261211/wilson_leading_pressure_dec12.md)
**eb1b7d0b5a1bfb6837f438c7bf87ab340066fe82**.
Thus $3\mid N$, $V=N^4$, $t=N/3$, $\beta=4/g^2=4\log N$.
Keep the original Wilson gauge weight $d\mu_\beta$ with
integral $Z_{\rm g}$, periodic links and spatial spin,
antiperiodic temporal spin, full adjoint Majorana field,
negative exponent and division by $\operatorname{Pf}(C)$.
Keep the point probe, whole spatial sink, both clover
orders and the two independent signed histories.
Let $Q$ be each polynomial below, $d$ its degree in
the additive mass $m$, $b$ its number of vacuum factors.
The prime is additive mass differentiation.

| $Q$ | $d$ | $b$ |
|---|---:|---:|
| $Z_N$ | $6V$ | 1 |
| $P$ | $12V-2t$ | 2 |
| $\widehat\delta$ | $12V-2t-1$ | 2 |
| $P'\widehat\delta-P\widehat\delta'$ | $24V-4t-2$ | 4 |

For the free thermal Pfaffian $p_{\rm f}$ keep the
original reversal at $z=4/(4+m)$,

$$
 F_Q(z)=(4/z)^{6bV-d}\,
   \frac{Q(4/z-4)}{Z_{\rm g}^b\,p_{\rm f}(4/z-4)^b}.
$$

It is holomorphic on $|z|<1$. The removable value
at zero is the leading coefficient divided by $Z_{\rm g}^b$,
so $\log |F_Q(0)|\ge-CN$ by the cited estimates.
For the last row the two degrees differ by one and
the leading coefficient is their product.

To integrate the boundary log use the holomorphic map

$$
 \zeta(w)= w+\tfrac14\big[(1-w)^{9/8}-(1-w)\big],
                 \qquad |w|<1 ,
$$

using the branch real at zero. It changes only the path
of complex mass evaluation. For $\beta^{-1/5}\le s\le s_0$
with fixed sufficiently small $s_0>0$ set $\rho=1-s/4$.
For all sufficiently large $N$ we prove

$$
 \boxed{\begin{aligned}
 &\int_{-\pi}^{\pi}
   |\log |F_Q(\zeta(\rho e^{i\theta}))||\,\frac{d\theta}{2\pi}
 +\sum_{\substack{|w_j|<\rho\\{\rm zeros\ with\ multiplicity}}}
       \log(\rho/|w_j|)\le C V/\beta ,\\
 &\text{at some } |m_0-s|\le s/2,\quad
   \log\left|\frac{Q(m_0)}{Z_{\rm g}^b p_{\rm f}(m_0)^b}\right|
                                       \ge -C V/(\beta s).
 \end{aligned}}                                                       \tag{1}
$$

Here $w_j$ are the zeros of $F_Q\circ\zeta$.
The mass $m_0$ may be complex and may differ for each
polynomial. In particular $V/(\beta s)\le V s^4$.
The earlier circular comparison needed $s\ge\beta^{-1/10}$
to obtain this last order.

## 2. Free kernels at complex hopping

Write $D_W(m)=(4+m)1-H$ with hopping matrix $H$.
In each direction the shift and its adjoint multiply
complementary spin projections. Each such pair is
unitary, so $\|H/4\|\le1$ for every gauge field.
Use $G=(1-z H/4)^{-1}$, $d_z=1-|z|$ and
$\phi=|\arg z|\le\pi$ along a fixed ray.
Thus $\|G\|\le1/d_z$.
Let $G_{\rm f}$ be the same inverse at identity links,
and let $a$ range over centered periodic displacements.
Write $|a|_1$ for their shortest lattice distance.
For the free spin kernel in a fixed column, with the
scalar seam included, we claim

$$
 \sum_{a\ {\rm displacements}}(1+|a|_1)^2
          \|G_{\rm f}(y+a,y)\|_{\rm HS}^2
 \le C\left(1+\log(1/d_z)+(\phi/d_z)^4\right)
                 \quad(d_z\ge 1/N).                                \tag{2}
$$

Indeed the free symbol is normal with hopping eigenvalues
$\sum_{\mu\ {\rm axes}}\cos p_\mu
\pm i(\sum_{\mu\ {\rm axes}}\sin^2 p_\mu)^{1/2}$.
At real hopping parameter $|z|$ its inverse norm is
at most $C/(d_z+|p|)$ on the principal cube.
For $|z|\ge1/2$ use the imaginary part near zero and
the real-part gap elsewhere, and use the norm bound
for smaller $|z|$. Complex rotation changes the matrix
by at most $\phi$. Hence for $|p|\ge C_0\phi$ the
same inverse bound holds with doubled constant.
Elsewhere use $1/d_z$.

On the thermal grid a momentum step $2\pi/N$ in an axis
multiplies the kernel difference transform by a factor of
modulus $2|\sin(\pi a_\mu/N)|\ge4|a_\mu|/N$.
The inverse identity bounds this momentum difference by
$C/N$ times the product of the two inverse norms.
Parseval and twice the product bounded by the sum of
squares therefore bound the left of (2) by

$$
       C+\frac C V\sum_{p\ {\rm thermal\ waves}}
                                  \|G_{\rm f}(p)\|^4 .
$$

There are at most $C V h^4$ waves through radius $h$
since the temporal minimum is $\pi/N$. Sum dyadically
from $d_z$ outside the small ball of radius $C_0\phi$,
and use its volume inside. This proves (2) on both
period parities. It holds also for the adjoint inverse.

## 3. Comparing the logarithms before integration

Let $E$ be the sum of the fundamental half-trace deficits.
In this section $d_z\ge c\beta^{-1/5}$ with any fixed
$c>0$. Use the column frames $g_y(x)$ of
[the transported resolvent (4)](../joint65_20261211/transported_resolvent_dec12.md)
**29b4b06c515540e9473371e487e814a2859debd6**.
They carry adjoint color from $x$ to $y$ by the
increasing-coordinate path with centered displacements.
Use them on the full column without a cutoff, fixing
ties once. Put

$$
 K(x,y)=g_y(x)^*G_{\rm f}(x,y),\qquad L=(1-zH/4)K-1 .
$$

Use $\widetilde K,\widetilde L$ with precisely the
same frames for the adjoint problem with
$1-\bar z H^*/4$. The identities $K=G(1+L)$ and
$\widetilde K^*=(1+\widetilde L^*)G$ give

$$
                  G=K-\widetilde K^* L+\widetilde L^* G L .           \tag{3}
$$

This two-sided placement as in
[the real trace comparison (3)](../joint65_20261211/joint_two_sided_trace_dec12.md)
**be27dd1d34698ed9d6bf8ee6f4358e87922b3ace**
keeps a common column base in the linear trace.

At fixed $a=x-y$ with $|a|_1\le N/3$ rotate the output
of column $y$ by $g_y(x)$. Each residual term is one
hop with factor $-z/4$, the original spin projection and
seam, a free kernel at the neighboring displacement,
and color factor $B_y$ equal to the framed adjoint
hop minus identity. Appending that step and commuting
it through the ordered path uses at most $1+|a|_1$
face swaps. Squaring their sum and then summing its
translates gives

$$
       \sum_{y\ {\rm sites}}\|B_y\|_{\rm HS}^2
                            \le C (1+|a|_1)^2 E .
$$

This proof of the cited word bound is unchanged for
odd periods. In the trace of $\widetilde K^*L$ the
other color matrix is now identity in that frame.
Thus $\operatorname{tr} B_y=-\|B_y\|_{\rm HS}^2/2$
by real orthogonality. Apply (2) to both free kernels
and use Cauchy–Schwarz, allowing a unit shift of $a$.

For larger displacements the Neumann series bounds
each free kernel at distance at least $N/3-1$ by
$|z|^{\lfloor N/3\rfloor-1}/d_z$ since earlier powers
have insufficient range. Even a factor $C V^2/d_z^2$
times the squared exponential is bounded for the
present $d_z$. Use the bounded color difference there.
Together these estimates give, for $z\ne0$,

$$
 \frac{\|L\|_{\rm HS}^2+\|\widetilde L\|_{\rm HS}^2}{|z|^2}
 +\frac{|\operatorname{Tr}\widetilde K^* L|}{|z|}
 \le C(1+E)\left(1+\log(1/d_z)+(\phi/d_z)^4\right).
$$

The diagonal trace of $K$ equals the free one.
Use (3) and the operator norm of $G$ for the remaining
term. If $P_m$ denotes the original fixed-field Pfaffian
including its charge normalization, the modulus of the
logarithmic derivative in $z$ of $P_m/p_{\rm f}(m)$
is $|\operatorname{Tr}(G-G_{\rm f})|/(2|z|)$ by the square
identity. The ratio has value one at zero and no zero
in the disk. Integrating radially therefore gives

$$
 \boxed{\displaystyle
   \left|\log\left|\frac{P_m}{p_{\rm f}(m)}\right|\right|
     \le C(1+E)\left[(1+\log(1/d_z))^2+(\phi/d_z)^4\right].}         \tag{4}
$$

In fact the last radial integral is bounded by
$\phi^4\int_{d_z}^1 u^{-5}\,du$.
No interacting sign was assigned at a complex mass.

## 4. A contour with integrable angular loss

The power series of $\zeta$ has zero constant,
linear coefficient $31/32$ and all higher coefficients
positive with sum $1/32$, by the binomial recurrence.
Thus on $|w|=\rho$, $15\rho/16\le|\zeta(w)|\le\rho$.
Also $|\zeta(\rho e^{i\theta})-\zeta(\rho)|\le C|\theta|$
by the bounded derivative. For $z=\zeta(\rho e^{i\theta})$,

$$
              \phi\le C|\theta|,\qquad
              d_z\ge c(s+|\theta|^{9/8}).                            \tag{5}
$$

For small $\theta$ first put $\rho=1$. Write
$1-\zeta(w)=5(1-w)/4-(1-w)^{9/8}/4$.
The real part of $(1-e^{i\theta})^{9/8}$ divided by
$|\theta|^{9/8}$ tends to $\cos(9\pi/16)<0$.
Hence $1-|\zeta(e^{i\theta})|^2$ has a positive
leading term of order $|\theta|^{9/8}$, as the
squared displacement from one is $O(\theta^2)$.
Off this neighborhood, strict triangle inequality
for the linear and quadratic coefficients gives a
positive minimum deficit on the remaining compact arc.
Changing $\rho$ back costs at most $Cs$ by the derivative
bound. Combine with $d_z\ge s/4$ to obtain (5).

The bracket in (4) is now bounded by $C(1+s^{-1/2})$
and has uniformly bounded angular integral, by the
integrable majorant
$C[(1+|\log|\theta||)^2+|\theta|^{-1/2}]$ for $\theta\ne0$.
For the pointwise bound split at $|\theta|=s^{8/9}$,
giving $(\phi/d_z)^4\le C s^{-4/9}$.
Denote the bracket by $B$. For fixed $C_1$ and large
$N$, $C_1 B\le\beta/2$. The pure half-coupling bound
in §2 of the physical polynomial reference and concavity
give

$$
     \log\mathbb E_{\rm g} e^{C_1 B E}
                \le 18 C_1(\log 2) V B/\beta .
$$

A fixed-field term with $2k$ unit rows costs at most
$|P_m|(4d_z)^{-k}$, since
$D_W(m)^{-1}=zG/4$ and the complementary skew singular
product gives the bound. The complete readouts use two
bounded rows by the spatial profiles and clover calculation
in the same reference. A mass derivative before integration
adds one pair by differentiating the exponent, with total
absolute coefficient at most $C V$ since the charge matrix
is fixed per site. The readouts in undivided units have
mass-independent rows. This treats the last polynomial
by the product rule at the same complex mass.

Use (4) under each original integral and take absolute
values for this upper estimate only. The reversal powers
cost $\exp(CN)$ since $|\zeta|\ge15\rho/16$.
All fixed powers of $V$ and $1/d_z$ have log cost
at most $C\log N$. Thus

$$
 \log^+ |F_Q(\zeta(\rho e^{i\theta}))|
                         \le C N+C V B/\beta .
$$

Jensen's formula at zero bounds the integral of the
negative log part plus the weighted zero sum by the
integral of the positive part plus $C N$. Zeros on
the circle have integrable logarithm and zero Jensen
weight, as follows also by factoring the finitely many
zeros near this closed disk. This gives the first
line of (1).

At $\theta=0$, $(4/\zeta(\rho)-4)/s\to5/4$ as $s\to0$.
On $|\theta|\le c_0s$ with sufficiently small fixed
$c_0>0$, bounded derivatives give $|4/z-4-s|\le s/2$
after decreasing $s_0$. The mean negative log on this
arc is at most $CV/(\beta s)$ by (1). At a point with
no larger loss remove the reversal power, at cost $C N$.
This proves the second line. No real mass sign follows.

[Finite tests](check_wilson_hopping_arc_dec13.py) cover
the contour coefficients, both spin blocks, transport
and the linear trace cancellation, including wraps and
noncommuting links.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
