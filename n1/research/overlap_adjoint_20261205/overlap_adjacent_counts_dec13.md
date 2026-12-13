# Adjacent mass coefficients in the physical overlap measure

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
diagnostics. 13 December 2026, Los Angeles. The common operator
estimates come from the [Wilson workstream](../november_majorana_transfer_20261201/wilson_smoothed_transport_dec13.md)
by /root/wilson and its [iteration](../november_majorana_transfer_20261201/wilson_iterated_transport_dec13.md)
by /root/wilson_review. Only their adjoint overlap assertions are
used. No Wilson density or sign is transferred.
OpenAI Codex GPT-6 /root/overlap suggested the two-mass
cancellation in §4 during review.

## 1. Physical input and results

Use the full [quartet and coefficient laws (1)–(3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**. Keep the original
thermal adjoint half overlap $D$, periodic gauge and spatial
boundary data, antiperiodic gluino time, positive Majorana exponent
and smooth gauge collar at $N=32\cdot3^i$, $V=N^4$, with
$\beta/\log N$ in a fixed compact positive interval. Write
$D_m=D+m(1-D)$. At each field $U$ let $v_i$ be the squared
singular values of $D$ counted once per quartet. Thus

$$
 p(m)=\operatorname{Pf}(CD_m)=\prod_{i=1}^{3V}(v_i+m^2(1-v_i))
     =\sum_{j=0}^{3V}p_{2j}m^{2j},\qquad
 Z_m=\int p(m)d\mu_\beta,\qquad P_{2j}=\int p_{2j}d\mu_\beta .
$$

Use $\mathbb P_m$ for the probability of density $p(m)/Z_m$,
$\mathbb P^{(j)}$ for $p_{2j}/P_{2j}$ against $d\mu_\beta$,
and $\mathbb P_{\rm g}$ for the pure gauge probability.
Conditionally on $U$ at $m>0$ the count $J$ is a sum of independent
Bernoulli variables with probabilities
$r_m(v)=m^2(1-v)/(v+m^2(1-v))$. Denote its conditional mean
by $\mu(m,U)$, its free value by $j_{\rm f}(m)$ and the free
limit of $j_{\rm f}(m)/(Vm^2)$ as $m\downarrow0$ by $\alpha_N$.
A zero quartet always contributes a mark.

Fix $p=2$ with $q=\beta^{-2/5}$ from smoothed transport (1)–(2),
or any fixed integer $p\ge3$ with $q=\beta^{-p/(2p+1)}$
from the iteration (1). Constants may depend on $p$. Then:

* For every $0<m\le1/2$, in the physical probability at **any**
  real sea mass $0\le m'\le1$ or in any coefficient law through
  $j_{\rm f}(1/2)$, the full inverse-square trace satisfies

$$
 \frac1V\mathbb E\left|
     \operatorname{Tr}|D_m|^{-2}
       -\operatorname{Tr}|D_{m,\rm f}|^{-2}\right|
       \le C_p\left(\frac1{\beta m}+\frac{q^4}{m^2}\right).           \tag{1}
$$

* If $1\le j$, $j+1\le j_{\rm f}(1/2)$, let $j_{\rm f}(m)=j$,
  and put $e_j=(\beta m)^{-1}+q^4/m^2+j^{-1/2}$.
  Whenever $e_j$ is sufficiently small,

$$
 \boxed{\displaystyle
 \left|\log\frac{m^2 P_{2j+2}}{P_{2j}}\right|
       +\|\mathbb P^{(j+1)}-\mathbb P^{(j)}\|_{\rm TV}
         \le C_p e_j,\qquad
 \Pr_m(J=j)\ge\frac{\exp(-C_p j e_j^2)}{72V^2}.}                     \tag{2}
$$

  Total variation distance is half the integrated absolute density
  difference. The count probability includes the gauge mixture.
  The ratio and distance errors go to zero whenever
  $j/(Vq^4)\to\infty$ in this range. For any fixed $0<\eta<1$ one
  may first choose $p$ with $2/(2p+1)<\eta$ and take
  $j\ge V\beta^{-2+\eta}$. In (1) one can similarly take
  $m\ge\beta^{-1+\eta}$ with fixed $p$ chosen sufficiently large.

* There is also a **one-sided** estimate right down to zero marks.
  For $0\le j\le j_{\rm f}(1/2)$ and
  $\beta^{-1/3}\le h\le 1/2$,

$$
 \boxed{\displaystyle
 \frac{(j+1)P_{2j+2}}{VP_{2j}}\ \ge\
 \alpha_N-C_p\left[h^2
            +\frac1{\beta h}+\frac{q^4}{h^2}+\frac{j}{Vh^2}\right].} \tag{3}
$$

  In particular $P_2/(VP_0)\ge
  \alpha_N-C\beta^{-2/3}$. Taking
  $h=\max(\beta^{-1/3},(j/V)^{1/4})$ gives a vanishing loss
  for every sequence $j/V\to0$. This does not give the missing
  **upper** bound on the massless susceptibility.

## 2. Trace comparison on a common event

The November [Safe.polar_square, Safe.polar_star and WilsonFrame.gw,
lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
use a self-adjoint safe kernel with spectrum bounded away from
zero. Its sign is a self-adjoint involution by spectral calculus.
The adjoint extension has the same properties on the collar, so
$2D-1$ is unitary. On an eigenvalue $z$ of $D$ this gives
$\operatorname{Re}z=|z|^2=v$. Consequently
$|z+m(1-z)|^2=v+m^2(1-v)$ and
$\operatorname{Re}[(1-z)/(z+m(1-z))]=r_m(v)/m$.
Summing with the full multiplicities gives

$$
 \operatorname{Re}\operatorname{Tr}(D_m^{-1}-1)
    =4(1-m)\mu(m,U)/m,\qquad
 \operatorname{Tr}|D_m|^{-2}=12V+4(1-m^2)\mu(m,U)/m^2.
$$

Use the common pure event of the cited operator proof with
$A=\mathrm{chir}\,D_m$, gap at least $m$ and trace test
$\mathrm{chir}$, since $D_m^{-1}=A^{-1}\mathrm{chir}$.
The event has pure failure probability at most $e^{-Vq^2}$.
The fieldwise consequence, simultaneously for $0<m\le 3/4$, is

$$
        |\mu(m,U)-j_{\rm f}(m)|\le C_p V(m/\beta+q^4).              \tag{4}
$$

The probability of failure in **each** law of (1) is at most
$e^{-Vq^2/3}$ eventually by Cauchy–Schwarz. Indeed (2) at zero
shift and (3) of the coefficient laws bound the second moments
of their densities relative to pure gauge by
$\exp(CV\beta^{-221/220})$ and $\beta^{-221/220}/q^2\to0$.
The same event works for all masses and all counts in question.
On its complement $0\le\mu\le3V$. This contribution divided by
$Vm^2$ costs at most $3e^{-Vq^2/3}/m^2$. This proves (1).
In particular at $m'=m$ this is a bound with the responding
physical measure, without differentiation of a pressure remainder.

## 3. Pinning adjacent probabilities before the gauge average

The coefficient-law input gives $cVm^2\le j\le CVm^2$ for the
matching $m$. On $|\tau|\le1/2$ the free mean at $m e^{\tau/2}$
has derivative between $cj$ and $Cj$. Indeed each derivative
is $r(1-r)$, the free reciprocal-square sum bounds their sum
above by $C V m^2$, and a fixed positive fraction of quartets
in a compact interior interval gives the lower bound. These
are precisely the free grid estimates of the coefficient proof.
As $e^{1/4}/2<3/4$, (4) applies on the same interval.

Take $\lambda=C_* e_j$ with $C_*$ large enough depending only
on the preceding constants and then require $e_j$ small enough.
At masses $m e^{\pm\lambda/2}$ the conditional means on the
good event satisfy

$$
  j/2\le\mu_-\le j-20\sqrt j,\qquad
        j+20\sqrt j\le\mu_+\le 2j .
$$

Indeed the displacement of the free mean is at least $cj\lambda$,
while (4) costs at most $Cj e_j$ and $j e_j\ge\sqrt j$.
Both means approach $j$ in relative error as $e_j$ tends to zero.
The probability sequence at either mass has consecutive support
and is log concave by the Bernoulli convolution argument in
[coefficient laws §3](overlap_coefficient_laws_dec13.md). The support
is common to all positive masses at fixed $U$. It includes
$j,j+1$ by the two mean bounds, even in the presence of forced marks.

Here is a direct comparison at the two integers. At either tilted
mass, the variance is at most its mean, at most $2j$. The integer
interval of radius $4\sqrt j$ about the mean therefore carries
at least $7/8$ of the probability. At the plus mass, if the
probability at $j+1$ were at most that at $j$, the probabilities
would be nonincreasing from $j$ onward. Translate the interval
left by its number of integers, at most $8\sqrt j+1$. The copy
is disjoint, remains above $j$ and has at least the original
probability, a contradiction. At the minus mass the reversed
argument translates right, staying below $j$, if the probability
at $j+1$ were at least that at $j$. Thus on the good event

$$
              e^{-\lambda}\le
              m^2 p_{2j+2}/p_{2j}\le e^\lambda .                    \tag{5}
$$

On the exceptional event **do not** divide by $p_{2j}$.
Both exceptional masses are at most $e^{-Vq^2/3}$ in their
respective normalized laws. Integrating (5) on the good set
therefore bounds the absolute log of the integrated ratio by
$\lambda+2e^{-Vq^2/3}$. Dividing (5) by this integrated ratio
controls the density ratio there between
$\exp(\pm(2\lambda+2e^{-Vq^2/3}))$. Integrate the absolute
difference there and add the two exceptional masses. This
proves the first assertion of (2) since the exponential error
is smaller than $j^{-1/2}$. In particular this transports
expectations of arbitrary bounded gauge spectators between
adjacent coefficient laws, with twice the total variation cost
times their supremum norm.

By continuity of the mean there is also a tilt
$|\tau_*|\le\lambda$ at which it equals $j$. At this tilt the
probability at $j$ is at least $1/(36V^2)$ by the integer-mean
argument of coefficient laws §3. In detail, if its mass is below
$1/2$, one strict side has probability at least $1/4$. Equality
of the two first absolute moments about $j$ on either side
places probability at least $1/(12V)$ on the other. There are
at most $3V$ atoms per strict side and log concavity bounds
the central probability below by the lesser of two such
individual masses. For $L(\tau)=\log\mathbb E_m[e^{\tau J}\mid U]$,
undoing the tilt costs the factor
$\exp(L(\tau_*)-j\tau_*)\ge\exp(-\lambda|\mu(m,U)-j|)$ by convexity.
Use (4) and good-set probability at least $1/2$ under $\mathbb P_m$.
This proves the second assertion of (2).

## 4. Lower bound through the first coefficient

Write $w_i(u)=(1-v_i)/(v_i+u^2(1-v_i))$ and
$w_i=2w_i(h)-w_i(\sqrt2 h)$. Then $0\le w_i\le2/h^2$ and
$v_iw_i\le1-v_i$. Indeed when $v_i>0$, with $a=(1-v_i)/v_i$,

$$
       a-w_i=\frac{2h^4 a^3}{(1+h^2 a)(1+2h^2 a)}
                  \le\min(a,2h^4a^3).
$$

At $v_i=0$ the combination is $3/(2h^2)$.
A term in $p_{2j}$ with
selected set $S$ uses $1-v_i$ on $S$ and $v_i$ elsewhere.
Replacing $v_i$ by $1-v_i$ at any $i$ outside $S$ produces at
least the old term times $w_i$, also when $v_i=0$.
Each new term is obtained $j+1$ times. Thus

$$
          (j+1)p_{2j+2}\ge p_{2j}
                     \left[\frac{2\mu(h,U)}{h^2}-\frac{\mu(\sqrt2 h,U)}{2h^2}-\frac{2j}{h^2}\right].
$$

Integrate and apply (4) in the coefficient law as in §2.
Both arguments are at most $3/4$. The absolute error after taking
the indicated difference and dividing by $V$ is bounded by
$C_p(1/(\beta h)+q^4/h^2)$.
The free thermal count of singular values at most $t$ is
bounded by $C Vt^4$, including below the first grid point.
Sum on dyadic shells below $h$ using $a\le1/v$, giving
$C Vh^2$. Above $h$ the shell from $t$ to $2t$ costs $C Vh^4/t^2$
by the cubic bound, summing to $C V h^2$. This gives
(3), including the stated choice at $j=0$ since $q^4\le\beta^{-8/5}$.

For clarity, the whole argument also works if a trace estimate has
the form $C(a+q^4/m)$ instead of $C_p(\beta^{-1}+q^4/m)$ and the
common event still has failure probability $e^{-Vq^2}$ with
$\beta^{-221/220}=o(q^2)$. In (1)–(5) replace $\beta^{-1}$
in the trace costs and in $e_j$ by $a$, provided $a\to0$, $q\to0$.
This follows directly from (4) with $am$ in place of $m/\beta$.
The first-coefficient rate quoted after (3) uses the fixed-$p$ input.

The comparison in (2) does not include the first few marks
at growing cutoff. Neither (2) nor (3) bounds the terminal
fraction at all orders or completes massless source control.
[Exact diagnostics](check_overlap_adjacent_counts_dec13.py)
test the identities, tilts, exceptional fields and shell powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
