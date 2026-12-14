# The complete Wilson current series with all collision orders

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14
and C18 at D01 and E07. Human operator Li Botao. OpenAI Codex
GPT-6 /root, proof and exact diagnostics. 14 December 2026,
Los Angeles. Input main **dce5cbed193068201e59df987be8b00d3a56507c**.

## 1. An estimate simultaneous in the number of currents

Li Botao and ChatGPT GPT-6.2 proposed a
[Hilbert matrix bound on separated orders](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7693588094).
We prove it with smaller constants, include arbitrarily many
collision groups and sum the **complete** factorial majorant.
The result is for the original bare currents divided by $g$.

Use [two-sided time §§1–3](../joint65_20261211/wilson_two_sided_time_dec12_second.md)
**1eb269bd52c98777aa073a07a9537a12ea0fdc54**
by ChatGPT GPT-6 Astra Pro /root/wilson_supplier2, and
[static multiplicity (1),(4)](wilson_static_multiplicity_dec14.md)
**73ac4a4f1886bb37da757ee6214bab6a91dc2544** at
**ab6c7aa9d7e9af54a6dfea600fcffc23b73d12e7**.
Keep $N=32\cdot3^j$, $\beta=4/g^2\ge4$ with $\beta/\log N$
in a fixed compact positive interval, real $m\in J\Subset(-1,\infty)$,
periodic gauge and spatial spin, antiperiodic time spin, negative
Majorana exponent and original signed partition. Use any $k\ge2$
ordered components $O_i$ of the full clover–gluino probe or
supercurrent divided by $g$, with fixed bounded readouts.
Write $A$ for their signed normalized point expectation. Let
$d$ be the least cyclic time distance of distinct labels, zero
for a coincidence. For a time event $E$ use

$$
 M_k(E)=\frac1{N^k}
  \sum_{\substack{0\le t_1,\ldots,t_k<N\\{\rm center\ times}}}
       {\bf1}_E\,\sup_{m\in J,\ {\rm spatial\ locations}}|A|^2.
$$

The common constants below can be used for every choice of
the components, also with the supremum over a fixed finite
set of readouts. For any fixed $\delta>0$,

$$
 \boxed{\begin{aligned}
 M_k(d\le2)&\le k! C_\delta^k\,\frac{\beta^{2+\delta}}{N},\\
 M_k(\mathrm{all})&\le k! C_\delta^k,\\
 M_k(d\le\epsilon N)
     &\le k! C_{\delta,\theta}^k
          \left(\epsilon^{1-2\theta}
                 +\frac{\beta^{2+\delta}}N\right)
 \quad(0<\theta<1/2,\quad 0<\epsilon<1).
 \end{aligned}}                                                       \tag{1}
$$

All constants are independent of $k,N$.
For the separated part alone one may take the following
explicit bounds with $C$ from the two-sided row estimates,
including the finite placement sums,

$$
 \begin{aligned}
 M_k(d\ge3)&\le k!C^{2k}(3k)^2(3\pi)^{k-2},\\
 M_k(3\le d\le\epsilon N)
   &\le k!C^{2k}(3k)^2\frac{(k-1)\epsilon^{1-2\theta}}{1-2\theta}
                   \left(\frac{3\pi}{\sin(\pi\theta)}\right)^{k-2}.
 \end{aligned}                                                       \tag{2}
$$

In particular $\theta=1/4$ gives the proposed square-root
power, with $3\pi\sqrt2<16$. Also $3\pi<12$.
For the proposal with a fixed contact constant one can
add its original $5k(k-1)C_{J,k,\mathrm{contact}}^2\beta^{5k}/(2N)$
to each bound by two-sided time §4. We derive the first
line of (1) to obtain an estimate summable over $k$.

## 2. Placing isolated and colliding rows in one trace

Choose a cyclic order with nonnegative integer forward
gaps $d_i$, totaling $N$, using zero gaps at ties. Start
after a largest gap so $d_k\ge N/k$. At complete coincidence
take $d_k=N$. Call a gap short when $d_i\le2$.
An isolated center has both adjacent gaps at least
three. Write $a$ for the number of nonisolated centers,
counting labels.

Use the full relative slice maps of static multiplicity §4
on the union of the three-slice intervals around the
nonisolated centers. Each such interval includes its two
possible temporal plaquette transitions. Their union avoids
the three-slice intervals around the isolated centers.
It can wrap around the origin or fill the circle. Take
all shared temporal links by the joint Haar rule and
all coincident rows by the joint Berezin rule. At the
two ends of each proper component the kinetic cuts are
neutral. Normalized by the neutral half-factor norms as
in that theorem, these intervals cost
$(C_\delta\beta^{1/2+\delta/4})^a$ in Schatten Hölder.
A component of $s$ slices uses total reciprocal exponent
$s/N$ from its $2s$ half factors. A full circle needs
no exterior cut. The case of more than twelve rows at
one spacetime site already vanishes.

On each isolated center use its exact individual
[temporal placements §§5–6](../joint65_20261211/wilson_temporal_products_dec12.md)
**a969bf6b875f832b55075eabd00533b7b8161232**.
These operate on the single center step with offsets
$\xi=0,1/2,1$ and neutral transfer on the intervening
blank slices. The differentiated temporal bond on a
leaf is private on that transition. Its adjacent half
convolutions and its center slice lie outside all the
nonisolated intervals. No derivative crosses one of
their relative matrices. The original cyclic permutation
and seam signs multiply these traces with modulus one.

To check the available powers, locate the start of the
center step at its integer time. Between two isolated
placements the physical transfer gap is
$d_i+\xi_{i+1}-\xi_i\ge d_i-1$. Between an isolated
placement and the first slice of a nonisolated interval
it is $d_i-1-\xi_i\ge d_i-2$. In the reverse order
it is $d_i-2+\xi_{i+1}\ge d_i-2$. Reserve $d_i/3$
on each isolated end of that gap. There is enough since
$2d_i/3\le d_i-1$ and $d_i/3\le d_i-2$ when $d_i\ge3$.
In particular each reserved side has length at least one.

With $\rho=T_1^N/\operatorname{Tr}T_1^N$ on the neutral
space, the two powers of $\rho$ at an isolated row are
$d_{i-1}/(3N),d_i/(3N)$. Their sum is $1/q_i$ with
$q_i=3N/(d_{i-1}+d_i)\ge3$. For $q_i\le\beta$ use
two-sided time (8)–(9). Otherwise spend $1/N$ on the
right with its (6) and keep all unused powers. Each
remaining $\rho^v$ of positive exponent has norm one in
Schatten index $1/v$. Thus the sum of inverse indices
is one, including the nonisolated intervals. This proves

$$
 |A|\le (C_\delta\beta^{1/2+\delta/4})^a C^{k-a}
     \prod_{i\ {\rm isolated}}
        \min\left\{\sqrt\beta,\sqrt{\frac{3N}{d_{i-1}+d_i}}\right\}.
                                                                         \tag{3}
$$

There is no factorial cost in (3). At a fixed tuple
one ordering suffices and all choices in an individual
current are bounded in number. For two isolated rows
the two neighboring gaps are the two distinct cyclic
arcs, including when $k=2$.

## 3. The chain bound

On $x=d/N$, $1\le d\le N$, let the scalar kernel
$1/(x+y)$ act by normalized counting. Its matrix
in ordinary coordinates is the Hilbert matrix
$H_{de}=1/(d+e)$. For $0<\theta<1$ positivity and
the decreasing right sum give

$$
 (H x^{-\theta})(x)
 \le\int_0^1\frac{y^{-\theta}}{x+y}\,dy
 \le x^{-\theta}\int_0^\infty\frac{u^{-\theta}}{1+u}\,du
 =\frac{\pi}{\sin(\pi\theta)}x^{-\theta}.
$$

The last identity is Euler's beta integral and reflection
formula. At $\theta=1/2$, Cauchy–Schwarz on each row
weighted by $x^{-1/2}$ and summation using symmetry give
$\|H\|_{2\to2}\le\pi$. A run of $r\ge1$ consecutive
variables with one kernel on each adjacent pair therefore
costs $\langle1,H^{r-1}1\rangle\le\pi^{r-1}$ in normalized
counting inner product. Restricting variable $j$ of
the run to $x\le\epsilon$ gives the bound

$$
 \frac1N\sum_{\substack{1\le d\le\epsilon N\\{\rm time\ gaps}}}
 (H^{j-1}1)(d/N)(H^{r-j}1)(d/N)
 \le \left(\frac{\pi}{\sin(\pi\theta)}\right)^{r-1}
          \frac{\epsilon^{1-2\theta}}{1-2\theta},
              \qquad 0<\theta<1/2.                                  \tag{4}
$$

Indeed $1\le x^{-\theta}$ and the last normalized
sum of $x^{-2\theta}$ is bounded by its integral.

## 4. The full collision count

There are at most $k!$ orders starting after a largest
gap, counting the choices at ties. The first time has
$N$ choices. After its normalized sum there remain
$k-1$ free gaps, each with measure $1/N$. Their sum
determines $d_k$. Enlarge only the positive majorant
by dropping the total and largest-gap constraints
after bounding the factors involving $d_k$.

On $d\ge3$ the two end factors in the square of (3)
cost at most $(3k)^2$. The $k-1$ other gaps form a
single run with $k-2$ kernels, each with coefficient
three. A close pair forces a gap among the first $k-1$
to be at most $\epsilon N$, also when the largest gap
ties the smallest. The unrestricted chain bound and
the union of (4) at its $k-1$ positions prove (2).

On $d\le2$ fix the subset of short gaps among
$d_1,\ldots,d_{k-1}$ and let its size be $h$.
Then $1\le h\le k-1$ and $a\le2h$. Indeed each
short gap accounts for two incident labels. If $d_k$
is itself short, all gaps are short and
$a=k\le2(k-1)$. Therefore
$\beta^{(1+\delta/2)a}\le\beta^{(2+\delta)h}$.
At most two isolated factors involve $d_k$, again
costing at most $(3k)^2$ together after squaring.
Each other isolated factor corresponds to exactly
one neighboring pair within a run of long gaps.
A run of length $r\ge1$ costs at most $(3\pi)^{r-1}$,
and an empty run costs one. Each short gap costs
$3/N$ for its three possible values. Thus

$$
 \begin{aligned}
 M_k(d\le2)
 &\le k!C_\delta^k(3k)^2
 \sum_{\substack{1\le h\le k-1\\{\rm short\ gap\ counts}}}
 \binom{k-1}{h}
 \left(\frac{3\beta^{2+\delta}}{N}\right)^h
                   (3\pi)^{k-1-h}.
 \end{aligned}                                                        \tag{5}
$$

For $b=3\beta^{2+\delta}/N$ the sum is at most
$(k-1)b(3\pi+b)^{k-2}$. Since
$b\le3[B_0(2+\delta)/\mathrm e]^{2+\delta}$,
we can absorb the polynomial in $k$ and the remaining
exponential in $C_\delta^k$. This proves (1) also
when $k>N$. The count has kept all tuples with zero
gaps, adjacent short gaps and winding intervals.

## 5. Summing the original orders

For a row profile $f$ use the norm in two-sided
time (20),

$$
 \left[\frac1N\sum_{\substack{0\le t<N\\{\rm center\ times}}}
           \left(\sum_{x\ {\rm spatial\ sites}}|f(t,x)|\right)^2
 \right]^{1/2}.
$$

The absolute pairing of the ordered coefficient on
$E$ with a product of row profiles is at most
$\sqrt{M_k(E)}$ times the product of their norms,
by the spatial triangle inequality and Cauchy–Schwarz
in all times. For a joint profile take the square
mean of its spatial absolute sum on the product
instead. For a family of coefficients the same argument
uses a common supremum over its bounded readouts.
The normalized sum over times is the one in $M_k$.

For a complex scalar $z$ the factorial series of
these bounds at unit profile norms satisfies

$$
 \begin{aligned}
 \sum_{\substack{k\ge2\\{\rm current\ orders}}}
       \frac{|z|^k}{k!}\sqrt{M_k(\mathrm{all})}
 &\le \left(\sum_{\substack{k\ge0\\{\rm series\ orders}}}
                         2^{-k}\right)^{1/2}
       \left(\sum_{\substack{k\ge0\\{\rm series\ orders}}}
                \frac{(2C_\delta|z|^2)^k}{k!}\right)^{1/2}
 =\sqrt2\,\exp(C_\delta|z|^2).
 \end{aligned}                                                        \tag{6}
$$

At $d\le2$ multiply the right side by
$\beta^{1+\delta/2}/\sqrt N$. At $d\le\epsilon N$
use $C_{\delta,\theta}$ and multiply by
$\epsilon^{1/2-\theta}+\beta^{1+\delta/2}/\sqrt N$.
These estimates apply to the full ordered series
with the factorial weights, including the contact
coefficients. No permutation cancellation is used.

For each fixed $k$, [sheet rosters (1)](../joint65_20261211/wilson_sheet_rosters_dec12.md)
**d30581f9540a39c22c960c63ff601bb0b2b3c38a**
at difference order zero and power two includes
point masses in its spatial supremum. Hence
$M_k(\mathrm{all})\to0$ as $N\to\infty$ along the
stated sequence. For a finite list of components
one may sum their fixed-order estimates. By (6)
the tails are uniformly summable on every bounded
disk, so the entire **nonconstant majorant** tends
to zero there. The first and every odd coefficient
vanish by Berezin parity. In particular the normalized
ordered generating series with vacuum coefficient
one tends locally uniformly to one at bounded profile
norms. This is a bound on the bare coefficients.
The physical $a^{-7/2}$ rescaling with lattice spacing
$a$, the tuned Ward sign and the continuum hierarchy
remain open.

[Exact checks](check_wilson_current_series_dec14.py)
cover the gap budget, chain, collision and series estimates.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
