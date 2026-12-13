# Pressure-controlled Wilson Ward bands at a prescribed integer clock

Issue [270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
task november-majorana-source-pressure-20261201. Wilson–Majorana C14/C18,
with the unchanged B08 interface. Input main
**36ce74a7a737778b05084f694b233a6ea264ac56**.
Human operator Li Botao. Author ChatGPT GPT-6 Astra Pro,
/root/majorana_research. 13 December 2026, Los Angeles.

The [same-mass proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7667516743)
by Li Botao and ChatGPT GPT-6.2 selects an integer clock after the
pressure-controlled mass. The result below fixes the integer clock first.
It supplies a positive-measure set of masses with an explicit Ward
residual, pressure-response bounds and a complete complex source budget.
The prior [sheet mass disk](../joint65_20261211/wilson_sheet_mass_disk_dec12.md)
already proves a \(V^{-1/2}\) radius outside a controlled exceptional
mass set and bounds the original complex current rosters. This note
proves compatibility with the prescribed-clock Ward band, with an
all-increment selection and explicit full-state constants. All estimates
use the original signed integral and the complete state.

## 1. Inputs and the original quantities

Use the common even thermal family
\(N=32\cdot3^j\), \(j\ge1\), \(\beta=4\log N\), \(V=N^4\),
periodic links and spatial spin, and antiperiodic time. Keep both clover
orders, the full spatial sink, the point probe, both signed integrations,
and the original centered time difference. The fitted mass is the source's
\(\mathfrak m_t=P_t/\widehat\delta_t\). The error \(\epsilon_N\) is
exactly (5) of [the signed comparison](wilson_signed_clock_window_dec13.md),
including its \(N^{-4}\) term.

Choose the integer clock \(t=t_N\) before choosing a mass, with
\(t\longrightarrow\infty\) and \(t^7\epsilon_N\longrightarrow0\).
For sufficiently large \(N\), the reviewed expansion (4) of
[moving clocks](wilson_moving_clocks_dec13.md), on
\(-12\le t^4m\le0\), gives a constant \(C\ge1\) such that

\[
\left|\mathfrak m_t-
 \left(1+\frac9{4t^2}\right)m
 -\frac{21}{2t^4}-\frac{1347}{8t^6}\right|
 \le C\left(t^{-7}+t^3\epsilon_N\right),                         \tag{1}
\]

\[
\left|\frac{\pi^4t^9\widehat\delta_t}{Z_N^2g^4}
 -\frac{81}2-\frac{6561}{16t^2}\right|
 \le C\left(t^{-3}+t^7\epsilon_N\right).                         \tag{2}
\]

The same constant can be enlarged to cover both bounds. No derivative
in bare mass of either remainder is used. The full determinant, before
division, is the one in (1) of the signed comparison.

For logarithmic mass \(\tau=\log(1+m)\), write
\(p(\tau)=\log Z_m\), \(f(\tau)=\log p(D_m(1))\), and
\(\rho_m=T_m^N/Z_m\), as in
[thermal mass response](../joint65_20261211/thermal_mass_response_dec12.md).
On a fixed compact neighborhood of the original mass cap, its (6) and
free thermal-grid bound give constants \(A,L\ge1\), independent of
\(N\), with

\[
 |p'-f'|\le AV\beta^{-1/20},\qquad |f''|\le LV.                    \tag{3}
\]

Primes here differentiate in \(\tau\). The norm \(\|\cdot\|_1\) is
the trace norm. Use the source's complete scalar insertion
\(\Sigma=\tfrac12\sum_x\lambda_x^TC\lambda_x\); its semicolon denotes
connected expectation. Equation (1) of
[the complete state response](../joint65_20261211/wilson_even_response_20261212.md)
gives

\[
0\le\|\partial_\tau\rho_m\|_1^2\le p''(\tau)
=(1+m)^2\langle\Sigma;\Sigma\rangle_m
 -(1+m)\langle\Sigma\rangle_m.                                   \tag{4}
\]

The scalar contact remains in every bound.

## 2. A positive-measure set at the chosen integer clock

Assume \(t\ge16\), and choose a real tolerance
\(0<\eta\le1/(2t^4)\). Consider precisely the masses in

\[
 \frac{-21/(2t^4)-1347/(8t^6)-\eta}{1+9/(4t^2)}
 \ \le m\le
 \frac{-21/(2t^4)-1347/(8t^6)+\eta}{1+9/(4t^2)}.                    \tag{5}
\]

Use \(\tau_1,\tau_2\) for the logarithms of one plus these two
endpoints, and \(\Delta\tau=\tau_2-\tau_1\). This is the endpoint
notation of the thermal response input. Every mass in (5) lies in
\([-12t^{-4},0]\subset[-1/2592,0]\). Indeed

\[
12\left(1+\frac9{4t^2}\right)
 -\frac{21}2-\frac{1347}{8t^2}-\frac12
=1-\frac{1131}{8t^2}>0,
\qquad \frac{12}{16^4}<\frac1{2592}.                              \tag{6}
\]

Since both endpoints are negative, the derivative of \(\log(1+m)\)
is at least one throughout (5). Therefore

\[
 \Delta\tau\ge\frac{2\eta}{1+9/(4t^2)}.                           \tag{7}
\]

At **every** mass in (5), (1) gives

\[
 \boxed{\left|\frac{P_t}{\widehat\delta_t}\right|
 \le\eta+C\left(t^{-7}+t^3\epsilon_N\right).}                     \tag{8}
\]

There is also a measurable subset of the logarithmic interval
\([\tau_1,\tau_2]\), of Lebesgue measure at least
\(\Delta\tau/2\), on which simultaneously

\[
 \boxed{\frac{\|\partial_\tau\rho_m\|_1^2}{V}
 \le\frac{p''(\tau)}V
 \le2L+
 \frac{2A\left(1+9/(4t^2)\right)\beta^{-1/20}}{\eta}.}            \tag{9}
\]

To prove this, integrate (3) between the actual endpoints:

\[
0\le\frac1V\int_{\tau_1}^{\tau_2}p''(\tau)\,d\tau
 =\frac{p'(\tau_2)-p'(\tau_1)}V
 \le L\Delta\tau+2A\beta^{-1/20}.                                \tag{10}
\]

Nonnegativity in (4) and the elementary measure bound show that the set
where
\(p''/V>2L+4A\beta^{-1/20}/\Delta\tau\) has measure at most
\(\Delta\tau/2\). Its complement satisfies (9), by (7).
The clock in (8) and (9) is the same preselected integer for the whole
set. No root uniqueness, differentiability of a mass zero, or mass
monotonicity of the fitted quotient is required.

For sufficiently large \(N\) one has
\(C(t^{-3}+t^7\epsilon_N)\le81/4\). At every mass in (5),
(2) and \(6561/(16t^2)\le81/4\) then give the explicit margins

\[
\boxed{
 \frac{81}{4\pi^4t^9}
 \le\frac{\widehat\delta_t}{Z_N^2g^4}
 \le\frac{81}{\pi^4t^9},\qquad
 \frac{|P_t|}{Z_N^2g^4}
 \le\frac{81}{\pi^4t^9}
       \left[\eta+C(t^{-7}+t^3\epsilon_N)\right].}                \tag{11}
\]

Thus the quotient in (8) is divided by a proved positive determinant.
Every original row and both signed histories remain in (11).

## 3. Explicit slow clocks and complete bounded insertions

For any preselected clock sequence satisfying

\[
 t\longrightarrow\infty,\qquad
 t^8\epsilon_N\longrightarrow0,\qquad
 t^5\beta^{-1/20}\le1,                                            \tag{12}
\]

choose \(\eta=t^{-5}\). For sufficiently large \(N\), (8)–(11)
give a set of logarithmic masses of measure at least
\(t^{-5}/(1+9/(4t^2))\), each satisfying

\[
\boxed{
 \left|\frac{P_t}{\widehat\delta_t}\right|
 \le(1+2C)t^{-5},\qquad
 p''(\tau)\le(2L+3A)V,\qquad
 \|\partial_\tau\rho_m\|_1\le\sqrt{(2L+3A)V}.}                  \tag{13}
\]

For example the actual integers

\[
 t=\left\lfloor\min\{
          \beta^{1/200},\epsilon_N^{-1/16}\}\right\rfloor          \tag{14}
\]

diverge and satisfy
\(t^8\epsilon_N\le\epsilon_N^{1/2}\) and
\(t^5\beta^{-1/20}\le\beta^{-1/40}\).
The time selection uses only \(N,\beta,\epsilon_N\), before any
mass is chosen. It does not require a quantitative rate for
\(\epsilon_N\to0\).

For a differentiable bounded physical insertion \(B_m\) on the common
Hilbert space, the same masses obey the exact product-rule bound

\[
\left|\partial_\tau\operatorname{Tr}(\rho_m B_m)\right|
 \le\|\partial_\tau B_m\|
      +\sqrt{(2L+3A)V}\,\|B_m\|.                                 \tag{15}
\]

This follows from (13), trace duality and
\(\partial_\tau\operatorname{Tr}(\rho_mB_m)
=\operatorname{Tr}((\partial_\tau\rho_m)B_m)
 +\operatorname{Tr}(\rho_m\partial_\tau B_m)\).
The mass derivative of the source map remains explicit.
All bounded insertions satisfying their stated common-domain hypotheses
are controlled at the same selected masses by the full-state estimate.

## 4. The sharper signed pressure correction and its precise domain

Only the already proved scalar inequalities (1) and (6) of
[joint pressure](../joint65_20261211/joint_pressure_integral_dec12.md)
are used here. They retain the full signed Wilson denominator on
\(-M\beta^{-111/440}\le m\le m_1\), where \(M,m_1>0\) are fixed.
With \(C\) enlarged if necessary, they say

\[
\left|p(\tau)-f(\tau)-\log Z_{\rm g}
             -\frac V\beta a(e^\tau-1)\right|
 \le CV\beta^{-221/220},\qquad
 |a(m)-a(m')|\le C|m-m'|.                                         \tag{16}
\]

At a real center whose two logarithmic increments
\(\pm\beta^{-221/440}\) stay in this signed domain, convexity of
\(p\) puts \(p'\) between its two secants. The free secant error
is at most \(LV\beta^{-221/440}/2\). The correction secant costs
at most \(CV(1+m_1)/\beta\), by the mean value theorem for the
exponential and the Lipschitz estimate in (16). The two endpoint
errors in (16), divided by the secant length, cost at most
\(2CV\beta^{-221/440}\). Hence the exact estimate is

\[
\begin{split}
 \frac{|p'-f'|}{V}
 &\le\left(\frac L2+2C\right)\beta^{-221/440}
                 +C(1+m_1)\beta^{-1}\\
 &\le\left[\frac L2+C(3+m_1)\right]\beta^{-221/440},
       \qquad\beta\ge1.                                         \tag{17}
\end{split}
\]

No derivative of the pressure remainder or of \(a\) was taken.
Consequently (9), (10), (12) and (13) hold with
\(\beta^{-1/20}\) replaced by \(\beta^{-221/440}\) and
\(A\) replaced by the bracketed constant in (17), provided the
entire interval (5), with both secants, lies in the stated signed
domain. One sufficient condition for the mass part is

\[
 \frac{12}{t^4}\le\frac M2\beta^{-111/440}.                        \tag{18}
\]

The remaining logarithmic secant margin holds for sufficiently large
\(N\): its lower-edge distance is at least
\(M\beta^{-111/440}/2\), whereas the secant length is
\(\beta^{-221/440}\); the positive upper margin is fixed.
The sharper rate is therefore used only on its proved signed domain.
It is not imported at a fixed negative mass.

## 5. Complex mass disks at the same prescribed-clock witnesses

The earlier sheet-mass-disk proof, section 1(3)–(4), supplies the
exceptional-set radius and the same positive-coefficient complex
contraction. We give the maximal-interval version needed to control all
short increments at the same Ward-band centers.

One can strengthen the selection to control every sufficiently short
mass increment. There is a subset of the middle half of
\([\tau_1,\tau_2]\), of measure at least \(\Delta\tau/4\), such
that at each center \(\tau\) in that subset,

\[
0\le p(\tau+s)-p(\tau)-s p'(\tau)
 \le12V\left(L+\frac{2A\beta^{-1/20}}{\Delta\tau}\right)s^2,
 \qquad |s|\le\frac{\Delta\tau}{4}.                              \tag{19}
\]

Here is the selection proof with its constants. On the full interval
consider the continuous nonnegative density \(p''/V\). Its integral
is at most \(L\Delta\tau+2A\beta^{-1/20}\), by (10). Call a center
bad if some centered interval contained in the full interval has
average density greater than
\(12(L+2A\beta^{-1/20}/\Delta\tau)\). The measure of the bad set
is at most \(\Delta\tau/4\). To prove that bound, cover any compact
subset of the bad set by finitely many witnessing intervals, and select
disjoint intervals by repeatedly keeping one of greatest length and
discarding all intervals meeting it. Every discarded interval is
contained in the triple of the kept interval. Hence the covered length
is at most three times the total length of the disjoint intervals,
which is at most three times the total integral divided by the stated
threshold. Exhaust the open bad set by compact subsets.

The middle half has length \(\Delta\tau/2\), leaving the asserted
good subset. At a good center, each \(|u|\le\Delta\tau/4\) obeys

\[
 |p'(\tau+u)-p'(\tau)|
 \le24V\left(L+\frac{2A\beta^{-1/20}}{\Delta\tau}\right)|u|.
\]

Integrate this last inequality from zero to \(s\), using convexity
for the lower bound, to get (19). In particular the curvature at these
centers satisfies
\(p''(\tau)\le12V(L+2A\beta^{-1/20}/\Delta\tau)\), by continuity
and the centered average bound. This is the curvature constant for this
new subset; the half-measure subset in (9) need not be the same set.

Use \(r\) for the logarithmic mass disk radius

\[
 r=\min\left\{\frac{\Delta\tau}{4},
 \left[96V\left(L+\frac{2A\beta^{-1/20}}{\Delta\tau}\right)
                                      \right]^{-1/2}\right\}.      \tag{20}
\]

At every selected center, the full complex partition and full state obey

\[
\boxed{\begin{aligned}
 \left|\frac{Z_{e^{\tau+z}-1}}{Z_{e^\tau-1}e^{zp'(\tau)}}-1\right|
       &\le\frac2{21},\\
 |Z_{e^{\tau+z}-1}|
       &\ge\frac{19}{21}Z_{e^\tau-1}e^{\operatorname{Re}z\,p'(\tau)},\\
 \left\|\frac{T_{e^{\tau+z}-1}^{N}}{Z_{e^{\tau+z}-1}}\right\|_1
       &\le\frac{24}{19},
                    \qquad |z|\le r/4.
\end{aligned}}                                                     \tag{21}
\]

To verify the complete operator estimate, use the positive transfer
polynomial (5) of the even-response input. For \(s=\operatorname{Re}z\),
it gives the bounded contraction

\[
 T_{e^{\tau+s}-1}^{-1/2}
 T_{e^{\tau+z}-1}
 T_{e^{\tau+s}-1}^{-1/2}.
\]

Indeed its finitely many positive coefficient operators sum to the
identity before multiplication by the phases. For two vectors, the
absolute value of the resulting matrix element is bounded first by the
sum of the positive-coefficient Cauchy–Schwarz bounds and then by the
product of the two vector norms. The dense-range expression therefore
extends to a contraction, without assuming a spectral gap. Applying
Schatten Hölder to the \(2N\) real half-transfer factors and the
contractions gives

\[
 \|T_{e^{\tau+z}-1}^{N}\|_1\le Z_{e^{\tau+s}-1},\qquad
 |Z_{e^{\tau+z}-1}|\le Z_{e^{\tau+s}-1}.                           \tag{22}
\]

The centered entire partition on the first line of (21) before
subtracting one has value one and first derivative zero at \(z=0\).
Equations (19), (20) and (22) bound its modulus on \(|z|\le r\)
by \(e^{1/8}\le8/7\). Its Cauchy coefficient estimates therefore give,
on \(|z|\le r/4\),

\[
 \left|\frac{Z_{e^{\tau+z}-1}}{Z_{e^\tau-1}e^{zp'(\tau)}}-1\right|
 \le\frac87\sum_{k=2}^{\infty}4^{-k}
 =\frac2{21}.                                                     \tag{23}
\]

The partition lower bound follows. Dividing (22) by that lower bound
gives \((8/7)/(19/21)=24/19\), proving the state estimate in (21).
The full normalized complex state is holomorphic in trace norm there.
For every nonnegative integer \(k\), Cauchy's formula at the center
then yields

\[
\left\|\partial_\tau^k\rho_{e^\tau-1}\right\|_1
 \le\frac{24}{19}k!\left(\frac4r\right)^k.                       \tag{24}
\]

For the extensive-response clock regime (12) and \(\eta=t^{-5}\),
\(L+2A\beta^{-1/20}/\Delta\tau\le L+3A/2\), by (7).
Also \(t^5\le\beta^{1/20}\) and \(\beta=4\log N\), so for
sufficiently large \(N\) the first term in (20) exceeds
\([96V(L+3A/2)]^{-1/2}\). Consequently

\[
 \boxed{r\ge\frac{1}{N^2\sqrt{96(L+3A/2)}}.}                      \tag{25}
\]

Every center in this quarter-measure set still obeys the original
prescribed-clock residual (8) and determinant margin (11), since both
hold throughout the full mass band. Equations (21)–(25) are complete
state and vacuum bounds at those same masses. The derivative of an
inserted mass-dependent source still requires the product-rule identity
used in (15), now with
\(\sqrt{12V(L+2A\beta^{-1/20}/\Delta\tau)}\) as its state-response
constant. The smaller constant in (15) is not imported to this new set.
The sharper pressure rate (17) can replace the rate in (19)–(25) under
the full signed-domain condition of section 4.

The actual unbounded current placements covered by section 3(7) of
the sheet-mass-disk input also carry over at these same centers. Use
its exact ordered original coefficient \(A_z(t_1,\ldots,t_k)\), with
fixed roster size \(k\), spatial profiles \(f_i\) of squared norms
at most one, on the source's compact mass interval \(J\),
all its declared shifts, electric derivatives and coincident contacts.
For every fixed \(\epsilon>0\), that proof bounds the undivided
coefficient by
\(C_{J,k,\epsilon}\beta^{k/2+\epsilon}Z(\tau+\operatorname{Re}z)\).
It uses the original complex coherent rows, real half transfers and
fixed contact sums. These are unchanged here. Equations (19)–(23)
give the denominator comparison \(Z(\tau+\operatorname{Re}z)/
|Z(\tau+z)|\le24/19\) on the same disk. Thus, after absorbing this
fixed factor into the source's constant,

\[
\boxed{\begin{aligned}
 \sup_{|z|\le r/4,\,t_i,\,f_i}|A_z(t_1,\ldots,t_k)|
       &\le C_{J,k,\epsilon}\beta^{k/2+\epsilon},\\
 \sup_{t_i,\,f_i}|\partial_\tau^\ell A_0(t_1,\ldots,t_k)|
       &\le\ell!\left(\frac4r\right)^\ell
                  C_{J,k,\epsilon}\beta^{k/2+\epsilon}
                  \qquad(\ell=0,1,2,\ldots).
\end{aligned}}                                                     \tag{25a}
\]

These derivatives act on the complete original coefficient, including
its mass-dependent coherent source map. The row normalization and fixed
roster hypotheses are exactly the source's. Physical engineering and
wavefunction factors require their actual additional norms.

## 6. Physical and donor scope

This theorem fixes an actual integer separation first, then proves a
positive-measure set of masses with both stated properties. The earlier
selectable-clock result can use a wider mass interval. Neither selection
proves an extensive curvature bound at an exact prescribed Ward zero.

The physical B08 clock remains \(t=N/3\). The current scalar-comparison
input cannot reach it, since its declared error obeys exactly

\[
 \left(\frac N3\right)^7\epsilon_N
 \ge\frac{N^3}{3^7}.                                               \tag{26}
\]

For the unconditional clocks (14), the proved residual bound in (13)
also does not establish \(N|P_t/\widehat\delta_t|\to0\).
Their masses have a further exact limitation: every mass in (5) has
\(|m|\ge10/t^4\), since \(1347/8>10\cdot9/4\). Hence (14) gives
\(\beta^{1/4}|m|\ge10\beta^{23/100}\).
Under the separated-word, dense-domain and nonzero-translation
hypotheses of [onsite propagation (10)](wilson_onsite_propagation_dec13.md),
a nontrivial charge limit requires \(\beta^{1/4}|m_N|\to0\).
These unconditional slow-clock witnesses do not satisfy that necessary
condition. The complex budget is therefore a proved finite-cutoff
supplier at those witnesses, with the physical critical selection still
unresolved.
There is no new physical negative-endpoint sign, critical trajectory,
growing-current source bound or complete next-scale admission.

The November source is
`YM.Massive.Pressure.Ray.Budget`, `jointFit` and `pressure` in
`proof/YM/Massive/Pressure/Runs.lean`, lines 87–135, at
`53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`.
Its exact copied declarations and proof in
`signed_pressure_dec12_inputs/Runs.lean`, lines 74–138, were read.
The source requires a nonvanishing extracted scalar, a complete
complex upper budget, a common real lower budget and a common selected
ray point. Equations (8)–(25) give real response and a full complex
vacuum/state budget at the stated slow-clock witnesses. They do not
supply a common extracted source hierarchy or those donor hypotheses
at the physical Ward root.
No grade, status or criterion change follows.

## 7. Reproduction and immutable inputs

Run the accompanying exact checker from the repository root:

```sh
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_prescribed_clock_response_dec13.py
```

The executed checker passed **62,270 exact rational assertions**.
It checks the full affine band, cap inclusion, determinant margins,
secant powers, exact tradeoff constants and complex-disk margins with
rational arithmetic.
The analytic integration and exceptional-set argument are (7)–(10).
The finite checks do not evaluate a physical gauge integral or certify
an interacting uniformity statement.

| Input at the stated main commit | Git blob |
|---|---|
| `wilson_moving_clocks_dec13.md` | `d8839aafac0c89d7cc28ad2a99c71d3a32375bea` |
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../joint65_20261211/wilson_even_response_20261212.md` | `96e3f7ff648fa64aa359c17fa783981ee4423575` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |
| `../joint65_20261211/wilson_sheet_mass_disk_dec12.md` | `57ac94649b166c73ce2be4c51da5bffcf5a27361` |
| `wilson_onsite_propagation_dec13.md` | `53926e898560127caa892216830ed95bde90a012` |
| `signed_pressure_dec12_inputs/Runs.lean` | `b12a6b350499b95c4c2f7d7b79d8650ce16da347` |

## Appendix: an exact discrepancy bound at the physical clock

The preceding clock restriction does not imply that a global cumulative
error with the source's added \(N^{-4}\) floor is necessary at the
physical clock. The following integration-by-parts bound isolates a
local-in-energy supplier while retaining the full thermal multiplier.

Let \(\mu,\nu\) be the finite signed or complex energy measures for one
original current reading and a proposed reference reading, in units of
\(g^2\). These are the physical signed linear combinations of the
eight-output measures used in section 2 of the signed comparison. Their
cumulative difference is used directly below, with no change of field,
state or reading. At \(t=N/3\), \(3\mid N\), \(N\ge12\), put

\[
 f_{N/3}(E)=\frac{e^{-NE/3}}{1+e^{-NE}}.
\]

Both measures are integrated against exactly this function. For the
centered time difference use exactly \(\sinh(E)f_{N/3}(E)\).
Then

\[
\boxed{\begin{aligned}
\left|\int_{\mathbb R}f_{N/3}(E)\,d(\mu-\nu)(E)\right|
 &\le\frac23 N\int_{\mathbb R}e^{-N|E|/6}
                |(\mu-\nu)((-\infty,E])|\,dE,\\
N\left|\int_{\mathbb R}\sinh(E)f_{N/3}(E)\,d(\mu-\nu)(E)\right|
 &\le8N\int_{\mathbb R}e^{-N|E|/6}
                |(\mu-\nu)((-\infty,E])|\,dE.
\end{aligned}}                                                     \tag{27}
\]

Indeed the exact derivative and elementary bounds are

\[
\begin{split}
 f_{N/3}'(E)
 &=N\left(\frac1{1+e^{NE}}-\frac13\right)f_{N/3}(E),\\
 |f_{N/3}'(E)|
 &\le\frac{2N}3e^{-N|E|/3},\\
 |(\sinh E\,f_{N/3}(E))'|
 &\le\left(1+\frac{2N|E|}3\right)e^{-(N/3-1)|E|}
 \le8e^{-N|E|/6}.                                                 \tag{28}
\end{split}
\]

For the last inequality use \(N/3-1\ge N/4\), then
\((1+8u)e^{-u}\le8\) for \(u=N|E|/12\ge0\). This last bound follows
from \(1+8u\le8(1+u)\) and \(e^u\ge1+u\).
The multipliers vanish at both ends of the energy line. The cumulative
difference is bounded because the measures are finite. Stieltjes
integration by parts therefore has zero boundary term; (28) proves
(27). This proof includes atoms and nonzero total difference of the two
measures.

For every real \(\ell>0\), the part of the weighted integral outside
\(|E|\le\ell/N\) obeys the exact tail bound

\[
 N\int_{|E|>\ell/N}e^{-N|E|/6}
          |(\mu-\nu)((-\infty,E])|\,dE
 \le12e^{-\ell/6}
          \sup_E |(\mu-\nu)((-\infty,E])|.                        \tag{29}
\]

Thus this supplier asks for quantitative signed agreement at energies
near zero, with a controlled tail. No backward or thermal image has
been removed, and (27) has no additive \(N^{-4}\) term.

For clarity, the exact error powers needed for the original Ward
determinants can also be read off. Use \(C_i,L_i,U_i,V_i\) for the
reference full/electric readings and their negative centered
differences, as in section 4 of the signed comparison, but evaluated
with the full multiplier just displayed. Suppose a fully specified
reference satisfies, for some \(C\ge1\),

\[
\begin{array}{c|cc}
 &\text{scalar readings}&\text{vector readings}\\ \hline
\text{values}&|C_1|,|L_1|\le CN^{-7}&|C_2|,|L_2|\le CN^{-4}\\
\text{negative time differences}&|U_1|,|V_1|\le CN^{-8}
                               &|U_2|,|V_2|\le CN^{-5}.
\end{array}                                                        \tag{30}
\]

Here each reference reading has been divided by \(g^2\). Suppose
further that the weighted integral on the right of (27), including
its leading \(N\) but excluding its numerical constant, is at most
\(\eta N^{-7}\) for each scalar reading and \(\eta N^{-4}\) for
each vector reading, where \(0<\eta\le1\). Equations (27) then bound
the actual value errors by \(2\eta N^{-7}/3\) and
\(2\eta N^{-4}/3\), and their time-difference errors by
\(8\eta N^{-8}\) and \(8\eta N^{-5}\), respectively.
Expanding the two original products, with every integration retained,
gives

\[
\boxed{\begin{aligned}
\left|\frac{\widehat\delta_{N/3}}{Z_N^2g^4}
                    -(C_2V_2-C_1V_1)\right|
 &\le28C\eta N^{-9},\\
\left|\frac{P_{N/3}}{Z_N^2g^4}
                    -(U_1V_2-U_2V_1)\right|
 &\le160C\eta N^{-13}.
\end{aligned}}                                                     \tag{31}
\]

For the first line each product costs
\((26C\eta/3+16\eta^2/3)\) times its indicated power, namely
\(N^{-9}\) and \(N^{-15}\); their sum is at most
\(28C\eta N^{-9}\). In the second line the two products have the
same power \(N^{-13}\); their sum costs
\(32C\eta+128\eta^2\le160C\eta\).

For instance, if this reference also had
\(C_2V_2-C_1V_1\ge cN^{-9}\) and
\(|U_1V_2-U_2V_1|\le CN^{-13}\), with \(c>0\), then
\(\eta\le c/(56C)\) would prove a positive actual mixed determinant
and the exact residual comparison

\[
\left|\frac{P_{N/3}}{\widehat\delta_{N/3}}
 -\frac{U_1V_2-U_2V_1}{C_2V_2-C_1V_1}\right|
 \le\left(\frac{320C}{c}+\frac{56C^2}{c^2}\right)\eta N^{-4}.
                                                                        \tag{32}
\]

Equations (30), the two weighted-discrepancy hypotheses and the
reference determinant/sign at this physical clock are **unpaid
inputs**. In particular a forward infinite-volume integral does not
supply them on a finite physical-fraction time. Equations (27)–(32)
identify the exact next estimates; they assert no reference sign or
new actual physical Ward zero.

Signed: ChatGPT GPT-6 Astra Pro, /root/majorana_research, under Li Botao.
