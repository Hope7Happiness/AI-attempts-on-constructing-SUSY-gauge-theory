# A nonperturbative one-sided mass bound with the full Wilson one-loop coefficient

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**e5ee1838c405d909faaca2b7bbe1d19eccd61a8a**.

## 1. Necessary displacement for light odd propagation

Use the original signed Wilson–Majorana ensemble on the
$N^4$ torus, periodic gauge links and spatial spin,
antiperiodic temporal spin, $|m|\le1/2592$,
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval. Use the [one-loop normalization](../wilson_one_loop_mass/README.md)
**8a954411ce6965136d7b3a86de3bac30eded3cf9**.
For dimensionless momentum $q\in[-\pi,\pi]^4$ let
$\hat q_\mu=2\sin(q_\mu/2)$,
$F(q)=(\hat q^2/2)^2+\sum_{\mu\ {\rm axes}}\sin^2 q_\mu$.
Put

$$
 \alpha_*=2G_0+4I_W
   =\int_{[-\pi,\pi]^4}\left(\frac{2}{\hat q^2}
                   +\frac4{F(q)}\right)\frac{d^4q}{(2\pi)^4}.
$$

This is the magnitude of the formal additive one-loop
mass coefficient. We use the [thermal transfer and
original eight outputs (1)–(3)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
Let $p_-$ be the thermal probability of odd fermion
parity, and $M(t)$ the positive matrix for the full
electric and magnetic clover–gluino outputs divided by
$g$ with spatial profile $N^{-3/2}$, both placements
and all polarizations included.

Along any sequence in the indicated cap on which

$$
       -\log p_-=o(Ng^2),
$$

one necessarily has

$$
                  \boxed{\displaystyle
                \limsup_{N\to\infty}\frac{m}{g^2}
                                  \le-\alpha_* .}                  \tag{1}
$$

The same conclusion holds if
$\|M(t)\|\ge\exp(-o(tg^2))$ with $4\le t\le N/2$
and $t g^2/\log N\to\infty$. It also holds if a
bounded odd slice operator of norm at most $N^p$,
$p$ fixed, has thermal two-point reading at least
$\exp(-o(tg^2))$ in this range. These implications
apply on subsequences separately. In particular
polynomially small nonzero signals at fixed positive
$t/N\le1/2$ suffice. We do not assume a series for
the physical critical mass or a Gaussian law on the torus.

## 2. Exponents from the compact integral

Fix any $0<c<c'<\alpha_*$. Set
$b=m+cg^2$, $a=\log(1+b)$, $d=(c'-c)g^2$.
For $b>0$ and $m\le m_1$ as in [residual winding (1)](wilson_residual_winding_dec13.md)
**fce50a0781c00b6744b5cc14fec820e9b6c51dbe**
we have, at sufficiently large $N$,

$$
       p_-\le\min(1,C N^3 e^{-aN}),\qquad
       \|M(t)\|\le C g^{-2}d^{-1}e^{-at}
                    \quad(4\le t\le N/2).                           \tag{2}
$$

In fact by [the two physical time signs §5](../wilson_local_gauge_marginal/README.md)
**8393ae439dccc08b75f87427447bc717fb9dd9af**,

$$
   2p_-=1-\frac{Z_{\rm periodic}}{Z_{\rm antiperiodic}} .
$$

Use the unnormalized vacuum difference in residual
winding (1) and [the positive lower bound (2)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**
for $N^3 e^{-aN}\le1/1000$. Otherwise take $C\ge1000$.
For the matrix bound use [exterior restoration (1)](wilson_defect_exterior_dec13.md)
**0c714bb29691da2bb622e73988fe60d271efcd0e**
with one row in each of two odd lists. The two clover
rows have norms at most $C/g$ each by the compact
clover bound and the sum of $N^3$ squared profile
weights, as in [the original exterior proof §5](wilson_exterior_edge_dec13.md)
**f3d78af4382a42ef9dcbe48d0dbc83b989024a2d**.
The full two-sheet quadratic form uses gluino rows at
distance $t$ with bounded gauge coefficients before
the field divisions. Take the supremum of the positive
form over unit polarizations.

For $m>m_1$ use [the old spin comparison (4)](wilson_shifted_winding_dec13.md)
**c8815192cf1f7bee3da09a3f96e0fa79f205287f**
and the original exterior proof (6) with fixed thresholds
$1/1280,1/640<1/320$. This gives (2) with $a$ replaced
by $\log(1+m_1)$ and enlarged constants. Thus no fixed
positive subset of the cap is omitted.

Let $T$ be the positive physical transfer, $\Pi$ fermion
parity and $B$ a bounded odd slice operator. Splitting
into $\Pi=\pm1$ and applying trace Hölder in each block,
as in the old comparison §4, gives

$$
 0\le \frac{\operatorname{Tr}(T^{N-t}B^\dagger T^tB)}
                 {\operatorname{Tr}T^N}
                         \le2\|B\|^2 p_-^{t/N},\qquad t\le N/2 .
$$

Indeed the two terms before the last bound have the
factors $p_\pm^{1-t/N}p_\mp^{t/N}$ with $p_+=1-p_-$.
If (1) fails choose $0<c_0<c<c'<\alpha_*$ and a
subsequence with $m\ge-c_0g^2$. The exponent in (2)
on this subsequence is at least
$\log(1+(c-c_0)g^2)\ge(c-c_0)g^2/2$ eventually,
including the fixed positive branch. The log costs
$O(\log N)$ are negligible in the stated regimes.
Each signal hypothesis therefore gives a contradiction.

More quantitatively, when $m/g^2\to-\alpha$ for a
finite real $\alpha$, for $4\le t\le N/2$ with
$t g^2/\log N\to\infty$,

$$
 \boxed{\begin{aligned}
 \liminf\frac{-\log p_-}{N g^2}&\ge [\alpha_*-\alpha]_+,\\
 \liminf\frac{-\log\|M(t)\|}{t g^2}&\ge [\alpha_*-\alpha]_+ .
 \end{aligned}}                                                      \tag{3}
$$

Here $[x]_+=\max(0,x)$. For $\alpha<\alpha_*$ let
$c$ increase to $\alpha_*$ **after** using (2) at
each fixed pair of thresholds and taking the lower
limits. For $\alpha\ge\alpha_*$ use $p_-\le1$ and
the uniform bound by the total two-weight mass in the
current threshold proof §2.

## 3. The physical clock and both unmodified determinants

Take [the construction family](../cliff40_20261126/15/b08_bv_current_defect_20261201/construction_manifest.json)
**a220d46f9b2b9331fda57c727d194036b121e7f4**,
$3\mid N$, $g^2=1/\log N$, $t=N/3$. Keep the two
independent full signed integrations, both clover orders,
point probe, spatial sink and unit centered difference.
Let $P,\widehat\delta,W,Z_N$ be the numerator,
determinant, positive Wronskian and thermal partition
of [the Ward secants §§1–3](wilson_ward_secants_dec13.md)
**4d4076ae3516b42ea1f5d877a5e11deb2d3a573e**.
Define the following positive sum in those same units,

$$
          \frac{|P|+|\widehat\delta|}{Z_N^2 g^4}
                   +\frac{W}{g^4} .
$$

If $m/g^2\to-\alpha$, its logarithm obeys

$$
 \boxed{\displaystyle
 \limsup\frac{1}{2 t g^2}\log\left(
             \frac{|P|+|\widehat\delta|}{Z_N^2 g^4}
                  +\frac{W}{g^4}\right)\le-[\alpha_*-\alpha]_+ .}    \tag{4}
$$

Indeed in the secant notation $F_\pm,R_\pm,W_\pm$ are
fixed full forms and differences of full and mixed
forms of $M(t),M(t-1),M(t+1)$. Thus each has modulus
at most a fixed constant times the largest of those
three norms. The three terms in (4) are bounded using

$$
 \begin{aligned}
  P/(Z_N^2g^4)&=2(R_+W_--R_-W_+),\\
  \widehat\delta/(Z_N^2g^4)&=2(F_+W_-+F_-W_+),\\
  W/g^4&=2(F_-R_++F_+R_-).
 \end{aligned}
$$

Apply (3) at the three clocks. The argument proving
(1) also shows that a lower bound $\exp(-o(tg^2))$
on the positive sum in (4) implies (1) without a
prior limit for $m/g^2$.

This replaces the necessary coefficient $1/320$ by
$\alpha_*$ for these signals. It gives neither the
opposite mass inequality nor a lower bound on any
such signal. A regular zero of $P$ can have an
exponentially small nonzero $\widehat\delta$.
The physical Ward quotient, the lower sign at
$-1/2592$, the finite prefix, and an interacting
trajectory are still open.

[Exact checks](check_wilson_one_loop_exclusion_dec13.py)
test the exponents, both parity powers, and the original
two-product bounds. No numerical estimate of the
critical mass enters (1)–(4).

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
