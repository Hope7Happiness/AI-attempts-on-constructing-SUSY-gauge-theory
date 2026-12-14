# Parity-conditioned Wilson time differences with the exact thermal weights

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact checks.
14 December 2026, Los Angeles. Input main
**1a0a748d3c970f62291a0e917bde8c9b18f16e15**.

The [derivative proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7698241852)
combines translation and a complex time disk. Its exponent
12 already follows from [parity clock (2), §3](wilson_parity_clock_dec14.md)
**8575d52db047ec1696a67c9d4a96e16cda331acc**.
We keep the two conditional spectral laws separately.
This gives a vanishing prefactor even after removing
the actual thermal exponential and scaling each
remaining time difference by the separation.

## 1. Exact balance

Use [physical threshold (1)–(2), (8)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
Keep the full signed Wilson–Majorana measure with negative
exponent, original charge divisor, periodic gauge and
spatial spin, antiperiodic time, $\beta=4/g^2$ with
$\beta/\log N$ in a fixed compact positive interval,
$|m|\le1/2592$ and $E_*=|\log(1+m)|$. Keep all eight
electric and magnetic outputs divided by $g$, both
temporal placements and the constant spatial profile
$N^{-3/2}$. The equality with the original spatial sink
and point probe in the normalized two-current readings
follows by translating the probe and averaging over all
$N^3$ positions, as in parity clock §3.

In the parity basis of the positive transfer $T'$
let $\lambda_i>0$ be its eigenvalues,
$w_i=\lambda_i^N/Z_N$ the original thermal weights and
$p_\sigma$ their sum at parity $\sigma=+,-$ for even,
odd respectively. Both are positive for sufficiently
large periods by [charged orders §2](wilson_charged_orders_dec13.md)
**c767084bce627318464c6d635c9e4ca95cdbe3b5**.
For $R=R(z)$ the centered row with a unit coefficient
list $z$, define the conditional transition measure
and the parity energy by

$$
 \begin{aligned}
 d\mu_{\sigma,R}(E)
 &=\sum_{\substack{i,j\ {\rm transfer\ states}\\
                     i\ {\rm of\ parity}\ \sigma}}
   \frac{w_i}{p_\sigma}|R_{ji}|^2
                 \,d\delta_{\log(\lambda_i/\lambda_j)}(E),\\
 a_\sigma&=\frac1N\log(p_\sigma/p_{-\sigma}),\qquad
 a=|a_\sigma|.
 \end{aligned}
$$

Here $\delta$ is unit point mass. Every transition changes
parity. Reflect the energy and exchange the two states.
Since $w_j/w_i=e^{-NE}$ we have exactly

$$
           d\mu_{-\sigma,R^\dagger}(-E)
           =e^{-N(E-a_\sigma)}d\mu_{\sigma,R}(E).                    \tag{1}
$$

For the real time interpolation of the physical matrix
$M(t)$ write $M_\sigma(t)$ for its part with input
parity $\sigma$, so $M=M_++M_-$. Then

$$
 \frac{z^\dagger M_\sigma(t)z}
             {p_\sigma^{1-t/N}p_{-\sigma}^{t/N}}
           =\int e^{-t(E-a_\sigma)}\,d\mu_{\sigma,R}(E).
                                                                         \tag{2}
$$

Division here is by strictly positive sector weights.
The mixed Ward determinant has not been divided out.

## 2. Precision of the separate spectra

Use [second current (2)–(3)](wilson_charged_spectrum_dec13.md)
**2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9**
on the parity column with energy zero and successor order
zero, then charged orders (1). Denote its direct free
branch $r>1$ in energy $E=\log r$ by $\nu_R^+$.
Let $\eta_N(m)$ be the supremum over signs, unit lists
and real cuts $y$ of

$$
          |\mu_{\sigma,R}((-\infty,y])-\nu_R^+((-\infty,y])|.
$$

Then $\sup_m\eta_N(m)\to0$. Indeed the compactified
convergence applies to any sequence of the polarizations
and masses. The reference along a convergent subsequence
has an atomless limit by the dispersion and level set
argument of [signed window §2](wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a**.
Its branch contains no zero atom even at mass zero.
Partition the limiting energy interval into finitely
many subintervals of arbitrarily small mass and use
monotonicity between successive cuts. This also controls
left limits. The adjoint row is again a unit list by
physical threshold §2.

For $0<s\le s_0$ with fixed small $s_0$, the free
measure is supported above $E_*$ and satisfies

$$
 c s^4\le \sup_{\|z\|=1}\nu_R^+([E_*,E_*+s])\le C s^4 .             \tag{3}
$$

The upper bound is charged orders §3. For the lower
bound use the full $c_2$ density of signed window (6),
a fixed sum of the positive diagonal readings on this
branch. Indeed its energy is $E_g(k)+E_f(-k)$ for
spatial momentum $k$ and its density against
$d^3k/(2\pi)^3$ is
$3[(\mathrm E+\mathrm B)s_f+2\mathrm B s_g]/(b s_g s_f)$
in the electric and magnetic weights and hyperbolic
sines of that formula. It is at least $c|k|$ near
zero by $\mathrm E\ge c |k|^2$, $s_g\le C|k|$ and
bounded $b$. The energy is at most $E_*+C|k|$ there:
the two fermion hyperbolic cosines at $k,0$ differ
by at most $C|k|^2$, and
$2|\cosh u-\cosh v|\ge(u-v)^2$ for nonnegative $u,v$.
Integrate on the ball of radius $s/C$ and use the
bounded norms of the full lists. This proves (3).

Choose $\sigma$ with $a_\sigma=a$. On $0<E\le a$
the reflected weight in (1) is at least the original.
The reflected conditional measure there has mass at
most $\eta_N(m)$ because the opposite direct reference
is supported on nonnegative energies. Thus
$\nu_R^+((0,a])\le 3\eta_N(m)$. By (3), eventually

$$
 \boxed{\displaystyle
    a\le E_*+C\eta_N(m)^{1/4},\qquad
    \mu_{\sigma,R}(|E-a_\sigma|\le u)
                   \le C[u^4+\eta_N(m)]\quad (u\ge0).}              \tag{4}
$$

For the second assertion use either sign, bound the
upper cut by $a+u$, apply the first bound and then (3).
For large $u$ the total mass is bounded. This controls
the location of the thermal exponential by the same
conditional error that bounds its amplitude.

## 3. Arbitrary differences before and after removing the exponential

Let $d=\min(t,N-t)$, $j$ any fixed nonnegative integer
and $\partial_0^c$ the original centered unit time
difference. For $d\ge2j+4$,

$$
 \boxed{\displaystyle
 \frac{d^j\|(\partial_0^c+\sinh a_\sigma)^j M_\sigma(t)\|}
               {p_\sigma^{1-t/N}p_{-\sigma}^{t/N}}
                         \le C_j(d^{-4}+\eta_N(m)).}                 \tag{5}
$$

The operator on the left acts on the original entries
**before** division by the time-dependent factor.
In (2) it inserts $(\sinh a_\sigma-\sinh E)^j$.
With $u=|E-a_\sigma|$ the magnitude before the power
is at most $Cu e^u$ by (4). On $E\ge a_\sigma$ use
the given conditional measure. On $E<a_\sigma$ change
by (1) to the opposite adjoint measure, with multiplier
$e^{-(N-t)u}$. The reflected distance to $a_{-\sigma}$
is exactly $u$. Both integrals after scaling have
weight at most $C_j e^{-du/4}$, by
$(d u)^j e^{-(d-j)u}\le C_j e^{-du/4}$. Integrating
(4) against $(d/4)e^{-du/4}\,du$ gives (5), including
any atom at the splitting point. Hermiticity passes
the form bound to the matrix.

Write $p=\min(p_+,p_-)$ and $X=\log((1-p)/p)=Na$.
For $2j+4\le t\le N/2$ the binomial expansion yields

$$
 \|(\partial_0^c)^j M(t)\|\le
      C_j(a+1/t)^j e^{-at}(t^{-4}+\eta_N(m)).                       \tag{6}
$$

Indeed the two weight factors are $(1-p)e^{-at}$
and $(1-p)e^{-a(N-t)}$. If $t\le N/3$, the stronger
bound with $\partial_0^c+\sinh a$ on the full matrix
holds with $t^{-j}$ replacing $(a+1/t)^j$ on the
right. On the smaller term expand around its own
shift $-\sinh a$, using
$(1+ta)^j e^{-(N-2t)a}\le C_j$. In particular after
the exact compensation and scaling the relative bound
tends to zero at every diverging time through $N/3$.

For the proposed complex time step, (2) converges
holomorphically on $0<\operatorname{Re}t<N$. On compact
substrips (1) supplies exponential domination on each
side of the splitting point, also after differentiating
a fixed number of times. Thus real differences at
separated integer clocks can also be recovered by
integrating the complex derivative on the real segment.
Already (6) implies the proposed first derivative bound
without the factor $\beta^{1+\delta}$. Indeed if
$p_-\le e^{-bN}$ with $0\le b\le1$, then
$a\ge b-(\log 2)/N$ since $1-p\ge1/2$. The function
$(v+1/t)e^{-tv}$ decreases for $v\ge0$, so
$(a+1/t)e^{-at}\le2(b+1/t)e^{-bt}$. This argument
uses the full two-sheet measure on every period.

## 4. The physical products

Set $3\mid N$, $t=N/3$, $\beta=4\log N$.
The November QCD [Apollo, backs and destiny, lines 19–62](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Affina/Pearls.lean#L19-L62)
**4249771c8b2369ed69cfdbdb041cf0beffdb3243**
use nonzero fields and positive distinct flavor masses
in the divisions after the divergence identities.
For the single adjoint we keep the original full and
electric readings $c_i,e_i$ in signed window (1),

$$
 \begin{aligned}
 \widehat\delta/Z_N^2&=c_1\partial_0^c e_1-c_2\partial_0^c e_2,\\
 P/Z_N^2&=(\partial_0^c c_1)(\partial_0^c e_2)
                 -(\partial_0^c c_2)(\partial_0^c e_1).
 \end{aligned}
$$

Each reading divided by $g^2$ is a bounded linear
combination of entries of $M$. Both independent
integrations remain in each product. By (6),

$$
 \frac{1}{Z_N^2g^4}
 \left(\frac{N|\widehat\delta|}{1+X}
        +\frac{N^2|P|}{(1+X)^2}\right)
 \le C p^{2/3}\big[N^{-4}+\eta_N(m)\big]^2 .                         \tag{7}
$$

In particular a fixed floor $|\widehat\delta|/(Z_N^2g^4)
\ge\kappa N^{-9}$ forces

$$
 \boxed{\displaystyle
 p\big[N^{-4}+\eta_N(m)\big]^3
       \ge c_\kappa N^{-12}(1+X)^{-3/2},\qquad
 X\le12\log N+\tfrac32\log\log N+C_\kappa .}                        \tag{8}
$$

The first bound follows by raising to power $3/2$.
Use $p\le e^{-X}$ and bounded discrepancy to get
$X\le12\log N+\tfrac32\log(1+X)+C_\kappa$. Absorb
half of $X$ first, then substitute the resulting
$O_\kappa(\log N)$ bound. The numerator floor
$|P|/(Z_N^2g^4)\ge\kappa N^{-10}$ gives the same
two conclusions with both exponents $3/2$ replaced
by $3$.

Suppose additionally the two diagonal signals of
[Ward Wronskian (1), §3](wilson_ward_gram_dec14.md)
**1075468f60b03889e0ea8332514c6aca279911af**
at $\lfloor N/6\rfloor$ are at most $C_0N^{-4}$.
Under either floor we get

$$
       \boxed{\displaystyle
           p[N^{-4}+\eta_N(m)]\ge c_{\kappa,C_0}N^{-4}.}             \tag{9}
$$

Indeed that proof gives full two-weight mass at least
$c N^{-4}$ on $|NE|\le L$ for fixed $L$. On this
interval $w_i+w_j\le(1+e^L)$ times the weight at
the less probable parity. Use that parity as input
in the conditional measure, allowing the adjoint
for the reversed entries. Its mass there is at most
$C_L N^{-4}+\eta_N(m)$ by the upper cut $L/N$
and (3) since $E_*\ge0$. Multiply by $p$ and sum
the fixed lists. This proves (9) and quantifies the
divergence of $N^4p$ in terms of the actual conditional
discrepancy.

[Exact checks](check_wilson_balanced_derivatives_dec14.py)
test the reflected measures, shifted time differences,
spatial translation, the product powers and the
two orientations. No rate of convergence of the
conditional discrepancy has been assumed. Its rate,
the actual physical floor, the negative sign and the
common regular trajectory remain open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
