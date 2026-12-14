# When the Wilson determinant loses its forward value

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact checks.
14 December 2026, Los Angeles. Input main
**1a0a748d3c970f62291a0e917bde8c9b18f16e15**.

## 1. Comparison at a fixed bare mass

Use [signed window (1), (5)–(9)](wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a**.
Thus $3\mid N$, $N\ge36$, $\beta=4/g^2=4\log N$,
$|m|\le1/2592$, periodic gauge and spatial spin,
antiperiodic time spin. Keep the negative-exponent
signed Majorana measure, charge divisor and thermal
partition $Z_N$. Keep both placements of every clover,
all eight outputs, the point probe and the spatial sink
with the exact translation identity in
[parity clock §3](wilson_parity_clock_dec14.md)
**8575d52db047ec1696a67c9d4a96e16cda331acc**.

At integer separation $t$ put $E_*=|\log(1+m)|$,
$A=t^{-4}e^{-tE_*}$ and $D=|m|+1/t$. Write $c_i,e_i$
for the full and electric readings, $\partial_0^c$ for
the centered unit difference. In the two independent
physical integrations the determinant and numerator are

$$
 \begin{aligned}
 \frac{\widehat\delta_t}{Z_N^2 g^4}
  &=(c_1\partial_0^c e_1-c_2\partial_0^c e_2)/g^4,\\
 \frac{P_t}{Z_N^2 g^4}
  &=((\partial_0^c c_1)(\partial_0^c e_2)
                   -(\partial_0^c c_2)(\partial_0^c e_1))/g^4 .
 \end{aligned}
$$

Use $C_i,L_i$ for the forward reference integrals (6)
of signed window in the units $c_i/g^2,e_i/g^2$, and
$U_i,V_i$ for their respective negative centered differences.
That source proves, uniformly for $t$ above a fixed $t_0$,

$$
       c A^2D\le C_2V_2-C_1V_1\le C A^2D .
$$

Let $\epsilon_N(m)$ be the cumulative error in signed
window (5) with mass held at $m$, including its $N^{-4}$.
It uses the adjoint two-weight spectra, with supremum
over all cuts in signed energy and unit polarizations.
Its supremum over the cap is the existing $\epsilon_N\to0$.
Keep $\alpha_*=2G_0+4I_W$ of
[one-loop exclusion (1)–(2)](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**.
Fix $0<\theta<\alpha_*/2$. For all sufficiently large
periods and **each** $-\theta g^2\le m\le1/2592$,

$$
 \boxed{\displaystyle
   \epsilon_N(m)\ge c_\theta g^8,\qquad
   \frac{|\widehat\delta_t|+|P_t|/D}{Z_N^2g^4 A^2 D}
          \le C_\theta e^{-c_\theta t g^2}
                    (1+t^4\epsilon_N(m))^2
                       \quad(t_0\le t\le N/3).}                    \tag{1}
$$

Define $T(m)$ to be the **first** integer in this
range with
$|\widehat\delta_t|/(Z_N^2g^4)\le (C_2V_2-C_1V_1)/2$.
The set is nonempty and

$$
 \boxed{\displaystyle
 c_\theta\epsilon_N(m)^{-1/4}\le T(m)
 \le \frac{C_\theta}{g^2}
           \big[1+\log(1+\epsilon_N(m)/g^8)\big].}                 \tag{2}
$$

No monotonicity is required. In particular the second
inequality in (1) makes the actual determinant negligible
in the forward units throughout $t g^2/\log\beta\to\infty$
through $N/3$ in this mass range. Its sign there does
not follow from this upper bound.

## 2. Absence of weight below a shifted threshold

Write $p_-$ for the odd thermal probability. For some
$\gamma>0$ depending only on $\theta$, eventually

$$
                   p_-\le e^{-N(E_*+3\gamma g^2)}.                  \tag{3}
$$

On $m\ge0$, [shifted winding (4)](wilson_shifted_winding_dec13.md)
**c8815192cf1f7bee3da09a3f96e0fa79f205287f**
gives the upper bound $1000 N^3(1+m+c g^2)^{-N}$
for fixed $0<c<1/320$. The gain in its logarithmic
rate over $E_*$ is at least $c g^2/2$ eventually.
On $-\theta g^2\le m<0$ take fixed
$2\theta<c<c'<\alpha_*$ in one-loop exclusion (2).
It gives $C N^3(1+m+c g^2)^{-N}$ here and

$$
 \log(1+m+c g^2)-E_*=
          \log(1+m+c g^2)+\log(1+m)
                 \ge(c-2\theta)g^2-C g^4 .
$$

Use $\log N=o(Ng^2)$ on both intervals to get (3).
This uses the signed vacuum differences of the cited
proofs, including their exceptional sectors.

For an adjoint unit row write $\mu$ for its actual
measure and $\nu$ for its reference in signed window (5).
Each transition at signed energy $E$ uses the weight
$w_i+w_j$ of its two states, including exactly one odd
state. The weight is at most $2e^{N|E|}$ times the odd
weight. The sum of the odd weights times the squared
entries is at most $C p_-$ by parity clock (4), with
both orders. Consequently for any nonnegative Borel
function $f$ and $r=E_*+\gamma g^2$,

$$
    \int_{|E|\le r} f(E)\,d\mu(E)
              \le C p_-\sup_{|E|\le r} e^{N|E|}f(E).               \tag{4}
$$

With $f=1$ this costs $C e^{-2\gamma Ng^2}$.
The positive branch of the reference, maximized over
the unit rows, has mass at least $c(\gamma g^2)^4$
through $r$ by [balanced derivatives (3)](wilson_balanced_derivatives_dec14.md)
**f41a57a5a74ffc8eea959369157cdefe5a646198**.
Indeed the positive branch for the adjoint two-weight
measure is the forward direct branch for the original
row by exchanging the states. The two cuts at $\pm r$
cost at most $2\epsilon_N(m)$. This proves the first
bound in (1).

## 3. Delay before loss and suppression afterwards

Write $f_t(E)=e^{-tE}/(1+e^{-NE})$ as in signed
window. For $j=0,1$ use the multipliers
$(\sinh E)^j f_t(E)$ for the readings and their
negative differences. Their absolute values are
bounded by $|\sinh E|^j e^{-t|E|}$ for $t\le N/3$.
On $|E|\le r$, (3)–(4) bound the contribution by

$$
      C e^{-t E_*-2\gamma N g^2}
         \le C D^j e^{-tE_*-\gamma t g^2/4}N^{-4}.                  \tag{5}
$$

On the rest let $s=|E|-E_*\ge\gamma g^2$. By the
upper bound of balanced derivatives (3) on both
reference branches and the two cumulative errors,

$$
              \mu(|E|\le E_*+u)\le C(u^4+\epsilon_N(m))
                                                    \quad(u\ge0).
$$

The upper bound extends to large $u$ by bounded total
mass. For $t\ge8$ use $|\sinh E|\le |E|e^{|E|}$
and $(E_*+s)e^{-ts/4}\le C D$. The multiplier is
bounded by $C D^j e^{-tE_*-\gamma t g^2/4}e^{-ts/4}$.
Integrating the last exponential by the cumulative
bound gives $C(t^{-4}+\epsilon_N(m))$.
Polarization on the eight outputs thus bounds every
actual entry in these units by
$C A D^j e^{-\gamma t g^2/4}(1+t^4\epsilon_N(m))$.
Taking the products proves (1).

We also need a signed comparison at earlier times.
On $|E|\ge E_*$ the total variation of each multiplier
including cut jumps is at most $C D^j e^{-tE_*}$.
Indeed $f_t$ is log concave and $|\sinh E|$ is log
concave on either open half-line. The supremum bound
follows by putting $|E|=E_*+s$, $s\ge0$, as above.
Apply integration by parts on the two half-lines,
assigning any common endpoint once. For $|E|<E_*$
the reference is zero and (5) bounds the actual
mass with its multiplier. Finally the error replacing
the reference by the forward integrals is at most
$C D^j e^{-tE_*}N^{-4}$ by
[power clocks (5)](wilson_power_clocks_dec13.md)
**1bfdf9718860d7a855370e2c22abe80be90548b1**.
Thus the four entry errors in units of $g^2$ and
their difference errors are bounded by

$$
                    C D^j e^{-tE_*}\epsilon_N(m).                  \tag{6}
$$

Here and below the bounds on errors of differences
use $j=1$. For $|m|\le B/t$ with any fixed $B>0$,
(6) holds as well with constant depending on $B$,
without (3). In fact the whole-line variation costs
$C t^{-j}$ by the same argument with lower cut zero,
and $e^{tE_*}\le e^{2B}$.

Put $q=t^4\epsilon_N(m)$. Telescope both products
using forward bounds $C A D^j$. The errors in the
determinant and numerator in units of $Z_N^2g^4$
are at most $C A^2 D(q+q^2)$ and $C A^2 D^2(q+q^2)$,
respectively. Thus for $q$ sufficiently small the
signed determinant exceeds half its forward value.
Conversely set $y=t g^2$, $G=\epsilon_N(m)/g^8$.
The right side of (1) is $C_\theta e^{-c_\theta y}
(1+G y^4)^2$. For $y\ge C'_\theta[1+\log(1+G)]$
this is smaller than half the lower constant for
the forward determinant, by absorbing $(1+y^4)^2$
into half the exponential. The first integer meeting
this bound is at most $C_\theta g^{-2}(1+\log\beta)$
and hence below $N/3$ eventually. This proves (2).

## 4. A larger interval of actual regular zeros

For any fixed $B>0$ take $t_0$ sufficiently large
and $c_0>0$ sufficiently small. At **every** integer

$$
                t_0\le t\le c_0\epsilon_N^{-1/4}
$$

there is a regular zero of the original quotient in
$[-B/t,B/t]$. Throughout the union of this interval
and $[-\theta g^2,1/2592]$, the signed determinant
is at least $c A^2 D Z_N^2g^4$ and

$$
 \boxed{\displaystyle
 \left|\frac{P_t}{\widehat\delta_t}-\sinh(\log(1+m))\right|
 \le C_{B,\theta}\big[|m|/t+t^{-4}
                                +D t^4\epsilon_N(m)\big].}         \tag{7}
$$

In fact $B/t$ lies inside the cap by choice of $t_0$.
By (1) the time range lies below $N/3$ eventually.
The determinant bound follows from (6) and $q\le c_0^4$.
The reference quotient differs from $\sinh(\log(1+m))$
by at most $C(|m|/t+t^{-4})$ by signed window (9)
and its quotient calculation. Its modulus is at most
$C D$. Subtracting the two quotients therefore gives
(7). At $m=\pm B/t$ the leading term has the sign of
$m$ and magnitude at least $B/(2t)$. Choose $c_0$
and $t_0$ to make the error at most $B/(4t)$ there.
The original finite products are continuous in bare
mass, so these two strict signs give the asserted
zero with positive denominator. All zeros on the
indicated union obey

$$
             |m|\le C_{B,\theta}(t^{-4}+t^3\epsilon_N(m))
$$

by absorbing the terms containing $|m|$ in (7).
If also $t\to\infty$ and $t^7\epsilon_N\to0$,
then $t^4m\to-21/2$ by the local expansion in
[moving clocks (4)](wilson_moving_clocks_dec13.md)
**d8839aafac0c89d7cc28ad2a99c71d3a32375bea**.

The guaranteed upper clock here grows faster than
the earlier $\epsilon_N^{-1/8}$ ceiling of power
clocks (1), with the stated restriction on the
negative side. It is still at most $C\beta$.
[Exact checks](check_wilson_determinant_comparison_dec14.py)
test the low-band thermal comparison, both multiplier
orders, signed determinant perturbations and clock
powers. Neither the sign at the physical lower endpoint
nor a regular residual at $N/3$ follows.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
