# The untruncated singular logarithm under the actual terminal deformation

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **eaca3d64be76d40d22a4b2b896387c53ae7ffec1**.

Use [thermal descent (1)–(5)](overlap_thermal_descent_dec20.md)
at **edc6c9b6a8df260fc2d737639b9685c337a19af3**.
Keep $N=32b$, $b=3^i\ge3$, $V=N^4$, $T=1+\log N$ and
$\beta/\log N$ in a fixed compact positive interval. Use all
original gauge variables, periodic space and antiperiodic time,
one adjoint Majorana power and the original $Z_m$ for
$D_m=m+(1-m)D$, $0\le m\le1$.

## 1. A simultaneous estimate for finite rank changes

Fix $r$ and $B\ge1$ independent of $N$. In this proof allow
every complex addition $E$ with rank at most $r$ and
$\|E\|\le B$. Define
$$
 A=D_m+E,\qquad p(A)=|\det A|^{1/2},\qquad
          x_i(A)=\log^+(1/\sigma_i(A)).
$$
Here $\sigma_i$ are the increasing complex singular values
and $\log^+ a=\max(\log a,0)$. The following weighted tests
are evaluated as zero at $p(A)=0$. This does not remove any
zero of $D_m$ lifted by $E$.

For $1\le p<2$ and $z\ge0$, call an invertible $A$ exceptional
if for some $u\ge 2$,
$$
 \sum_{\substack{i\ \mathrm{singular\ slots}\\x_i(A)>u}} x_i(A)^p
      > C_{p,r,B}
         \left[V u^{p-2}(1+\log u)^2+(N^3 T+z)^p\right].            \tag{1}
$$
Then for all large $N$, uniformly in the original mass,
$$
 \boxed{\displaystyle
    \frac1{Z_m}\int\sup_E
         [p(A)\mathbf1_{\{A\ {\rm exceptional}\}}]\,d\mu_\beta
                         \le e^{-z}.}                               \tag{2}
$$
In particular the exception is charged in original vacuum
units, before normalization by any deformed partition.
The supremum is measurable by strict inequalities, continuity
on the invertible set and a countable dense subset of the
compact matrix domain. For the threshold in (1) one may
use a countable dense set including 2, by right continuity
of the strict count.

For $s\ge1$ put $L_s(A)=\sum_{i\ \mathrm{singular\ slots}}
(x_i(A)-s)_+$ and $m'=\max(m,e^{-s})$.
The circle identity and the rank inequality
$\sigma_i(A)\le\sigma_{i+r}(D_m)$ for $i\le12V-r$
give
$$
 \begin{aligned}
 p(A)e^{L_s(A)/2}
     &=\prod_{\substack{i\\\mathrm{singular\ slots}}}
                  \max(\sigma_i(A),e^{-s})^{1/2}\\
     &\le (1+B)^{r/2} e^{rs/2}p_{m'} .
 \end{aligned}                                                       \tag{3}
$$
Use this only for invertible $A$ or define the left side by
its product on a kernel. The last $r$ slots cost at most
$(1+B)^{r/2}$. For the others compare to the corresponding
slots of $D_{m'}$, restoring the omitted first $r$ at cost
$e^{rs/2}$. The singular inequality follows by intersecting
the low subspace of $D_m$ with $\ker E$. Thus (3) does not
require normality or any commutation for $A$.

Uniformly for $s\ge1$ we have
$$
           \log(Z_{m'}/Z_m)
                \le C\left[N^3 T+V(1+\log s)^2/s\right].             \tag{4}
$$
If $m'=m$ there is nothing to prove. Otherwise enlarge
the difference to the one from zero. For $s\ge\beta$ use
thermal descent (3). For $s<\beta$,
[corner pressure (2)](overlap_corner_pressure_dec19.md) gives
$C V[e^{-2s}+(1+\log\beta)^{33}/\beta^{3/2}]\le C' V/s$,
since $(1+\log\beta)^{33}/\sqrt\beta$ is bounded for
$\beta\ge1$. This is where the physical coupling range
enters the uniform small-$s$ assertion.

Use the dyadic $s=1,2,4,\ldots,2^J$ up to the first
$2^J\ge N T$. On these tests $rs\le2rNT$.
Apply (3)–(4) and exponential Markov to the supremum
on $L_s>C_{r,B}[N^3T+z+V(1+\log s)^2/s]$.
The bound before division by $Z_m$ is at most
$e^{-z} Z_m/(J+1)$ by increasing $C_{r,B}$,
as $\log(J+1)\le C N^3T$. Taking the sum bounds the
supremum over the union. On the remaining readings
$$
 L_s\le C_{r,B}[N^3T+z+V(1+\log s)^2/s]\quad(s\ge1),
 \qquad \max_i x_i\le C_{r,B}(N^3T+z).
$$
Use the preceding dyadic value, then for larger $s$ the
last value and monotonicity. At $s=2^J$ the volume term
is at most $C N^3 T$ and $\max_i x_i\le 2^J+L_{2^J}$.
For $v\ge2$ the count above $v$ is at most $2L_{v/2}/v$.
Multiply the count at $u$ by $u^p$ and add its integral
against $p v^{p-1}dv$ from $u$ to the maximum.
For $1<p<2$ the constant part gives at most
$C_p(N^3T+z)^p$ and the volume integral uses
$$
 \int_u^\infty v^{p-3}(1+\log v)^2\,dv
                 \le C_p u^{p-2}(1+\log u)^2 .
$$
At $p=1$ simply use $x\mathbf1_{\{x>u\}}\le2(x-u/2)_+$.
This proves (1)–(2).

## 2. A limit at the full one-Majorana power

For $1\le p<4/3$ define the following two quantities:
$$
 \begin{aligned}
 H_p(A)&=\frac1V\sum_{\substack{i\\\mathrm{singular\ slots}}}
                                      |\log\sigma_i(A)|^p,\\
 h_p(m)&=12\int_{[-\pi,\pi]^4}
                         |\log q_m(k)|^p\,\frac{d^4 k}{(2\pi)^4}.
 \end{aligned}
$$
Here $q_m(k)^2=m^2+(1-m^2)q_0(k)^2$ and $q_0(k)$ is the
positive square root of the scalar in [free anchor §1](free_anchor.md)
away from $k=0$. A value at the one point $k=0$ is immaterial
in the integral. The factor twelve counts every spin and color
slot. At each $\epsilon>0$ there are $c_\epsilon>0,N_\epsilon$
independent of $m$ such that
$$
 \boxed{\displaystyle
 \frac1{Z_m}\int\sup_E
       [p(A)\mathbf1_{\{|H_p(A)-h_p(m)|>\epsilon\}}]\,d\mu_\beta
                   \le e^{-c_\epsilon V^{1/p}}
                             \qquad(N\ge N_\epsilon).}             \tag{5}
$$
Constants may depend on $r,B,p$ and the coupling interval.

First truncate $|\log x|^p$ at $u^p$ continuously on
$[0,1+B]$, extending it by $u^p$ at zero. Choose $u$ large
compared to $\log(1+B)$. Uniformly in $m$ the lost free
integral tends to zero by the [thermal grid §2](../joint65_20261211/thermal_mass_response_dec12.md)
lower bound $q_m(k)\ge c|k|$. On the finite field the lost
term is bounded by (1) divided by $V$, except for (2).
Choose $u$ sufficiently large, then take $z=c V^{1/p}$
with sufficiently small $c>0$. The loss is less than
$\epsilon/4$ eventually since
$(N^3T)^p/V=N^{3p-4}T^p\to0$. The change of the truncated
average on replacing $A$ by $D_m$ is at most
$C r u^p/V$ by the two rank inequalities for the two
counting functions and bounded variation of the truncation.

For completeness, on the closed gauge support the truncated
average for $D_m$ differs from its truncated free integral
by at most
$$
       \epsilon/4+
       C_{u,\epsilon}\left(\frac1V
          \sum_{\substack{f\\\mathrm{faces}}} E_f\right)^{1/2},
       \qquad E_f=1-\operatorname{Tr}(U_f)/2                         \tag{6}
$$
for sufficiently large $N$. Indeed approximate the continuous
truncation as a function of the squared singular value by a
real polynomial uniformly on $[0,1]$. Approximate
$\mathrm{sign}(H)$ on $1/2\le H^2\le49$ by $H$ times a
polynomial in $H^2$ using uniform approximation to $v^{-1/2}$
on $[1/2,49]$. For a fixed outer polynomial the error is at
most a constant times the second approximation error by
telescoping every power using bounded norms. Choose both
errors so the two comparisons, including twelve slots
per site, cost less than $\epsilon/4$ in total. All
coefficients of the resulting finite sum of shift words
are bounded uniformly in $m$. For $N$ greater than twice
the largest word length the trace retains only paths of
zero net displacement. Every such word reduces to identity
by commuting adjacent axes, cancelling successive reverse
steps and using finitely many translated elementary faces.
The spin seam cancels. Each adjoint face differs from identity
by at most $2\sqrt{2E_f}$ in norm, also after conjugation.
Average the telescoping difference over the starting sites,
using Cauchy–Schwarz for each translated face. The constant
word coefficient on free links is exactly the Brillouin
integral, since every nonzero displacement integrates to
zero. This proves (6).

The exception where the last term in (6) exceeds any
fixed positive tolerance has integral at most
$e^{C_{r,B} V-c_{u,\epsilon}\beta V}Z_m$ with the supremum
weight, since $p(A)\le (1+B)^{r/2}$ by rank comparison
and [thermal masks (1)](overlap_thermal_masks_dec20.md)
allows the common positive tilt on all faces. This is
absorbed by (5) since $\beta\to\infty$. Taking the free
tail, rank error and the last term of (6) together smaller
than $\epsilon/2$ proves (5).

## 3. The physical probabilities

The following choices give convergence of $H_p(A)-h_p(m)$
to zero in every finite positive absolute moment, and
almost surely along the ternary sequence under any common
coupling of their probability spaces.

* Take $E=0$ in the actual thermal law at any masses $m=m_N$.
* Set the smallest $r$ singular values of $D_m$ to one in
  singular frames, allowing a measurable choice at ties.
  This gives $p(A)=p_m^{[r]}$ and the logarithm on all
  remaining slots. Use its normalized probability, whose
  denominator is at least $Z_m$.
* Take $m=0$, $r=12\cdot32^4$, $E=(bc_b)^{-1}Q_b^TQ_b$,
  $c_b=(1-b^{-1})/2$, on the full thermal tree.
  Here $c_b^{r/2}p(A)=T_b$ by [the top coefficient](terminal_normalization_equivalence.md).
  Use the true top probability, whose denominator is at least
  $2^{-r/2}Z_0$ by [terminal spectral probability](terminal_spectral_probability.md).
  The matrix being measured is the shifted **fine** operator,
  including its values on every saturated sector.

Indeed (5) gives summable probabilities for each fixed
positive tolerance. By (1) at $u=2$ and bounded positive
logarithms, outside an event of probability at most
$C_r e^{-z}$ one has $H_p(A)\le C_{p,r,B}(1+z^p)$, uniformly
in $N$. Integration yields uniform higher moments and hence
the stated moment convergence. The assertion on a common
probability space uses the first Borel–Cantelli lemma.

In the top case the integrated bound (5) holds also with
the absolute undivided coefficient of any fixed ordered
terminal word of unit rows on the exceptional set, including
bounded gauge spectators. This follows directly from
$|I|\le C_r T_b$ in the terminal criterion. If $T_b=0$
every such coefficient vanishes. The estimate concerns
the empirical singular logarithm. It does not bound
$\|(D+(bc_b)^{-1}Q_b^TQ_b)^{-1}\|$ uniformly or control the
least singular value of the terminal Schur operator.

The [exact checks](check_overlap_logarithm_tail_dec20.py)
include nonsymmetric updates at a zero, the clipped product,
the power boundary, the dyadic tail and closed shift words.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
