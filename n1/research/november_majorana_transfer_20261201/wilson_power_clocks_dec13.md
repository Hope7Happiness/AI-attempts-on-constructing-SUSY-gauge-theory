# Full-cap Wilson Ward signs and regular zeros through a power of inverse spectral error

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**35acdbb7e3b8adbaa034f16573adc366e185650c**.

## 1. A longer common interval of integer times

Use the [signed Ward comparison (1), (5)–(9)](wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a**.
Thus $3\mid N$, $\beta=4\log N$, $g^2=4/\beta$,
$|m|\le1/2592$, gauge links and spatial spin periodic,
temporal spin antiperiodic. Retain both clover orders,
all spinor outputs, the complete spatial sink and the
point probe, the centered unit difference $\partial_0^c$,
the original thermal partition $Z_N$ and both independent
signed integrations in $P_t,\widehat\delta_t$.
Only the separation $t$ varies.

Let $\epsilon_N$ be exactly (5) there, $N^{-4}$ plus the
uniform cumulative discrepancy between actual and reference
adjoint two-weight spectra on unit lists, over the full
cap and all signed energy cuts. It tends to zero. Take
$X=\beta^{1/64}$ and define the last integer

$$
 T_N=\left\lfloor\min\left\{\epsilon_N^{-1/8},
                 \frac{X}{32}\log(1/\epsilon_N)\right\}\right\rfloor .
$$

For all sufficiently large $N$,

$$
 \boxed{\displaystyle
       T_N\ge\left\lfloor\frac{\epsilon_N^{-1/256}}{64}
                                    \log(1/\epsilon_N)\right\rfloor .} \tag{1}
$$

On **every** integer $t_0\le t\le T_N$ for some fixed
$t_0$, uniformly on the **entire** mass cap, write
$E_*=|\log(1+m)|$, $A=t^{-4}e^{-tE_*}$, $D=|m|+1/t$.
There are fixed positive constants $c,C,K$ with

$$
 \boxed{\begin{aligned}
 c A^2 D&\le\widehat\delta_t/(Z_N^2 g^4)\le C A^2 D,\\
 \left|\frac{P_t}{\widehat\delta_t}-\sinh(\log(1+m))\right|
 &\le C\left[\frac{|m|}{t}+t^{-4}
            +D t^4\epsilon_N e^{t\min(E_*,4/X)}\right],\\
 \operatorname{sgn}(m)\frac{P_t}{Z_N^2g^4}
 &\ge c |m| A^2 D
                      \qquad (K t^{-4}\le |m|\le1/2592).
 \end{aligned}}                                                       \tag{2}
$$

Consequently every such time has at least one actual
regular Ward zero. For $t\to\infty$ in the indicated
range, uniformly over **all** its zeros on the cap,

$$
                 t^4m=-21/2+O(t^{-2}+t^7\epsilon_N).                 \tag{3}
$$

The previous full-cap comparison pays $e^{tE_*}$ on
the discrepancy. The shorter mass intervals already
allowed by the moving-clock argument do not suffice for
uniformly controlling both fixed endpoints at these times.
We prove (2) by suppressing the part of the spectral
integral far below the free threshold before comparing
the cumulative functions.

## 2. The actual low-energy error

Take $T=\lfloor N/2\rfloor$ and
$f_t(E)=e^{-tE}/(1+e^{-NE})$ with $E$ the signed transfer
energy. For one unit list let $\mu,\nu$ be the positive
actual and reference measures of signed comparison (5).
Write $a_0=\max(0,E_*-4/X)$. For all $4\le t\le N/3$,

$$
 \boxed{\begin{aligned}
 \left|\int f_t\,d(\mu-\nu)\right|
      &\le C\epsilon_N e^{-t a_0},\\
 \left|\int\sinh E\,f_t\,d(\mu-\nu)\right|
      &\le C D\epsilon_N e^{-t a_0}.
 \end{aligned}}                                                       \tag{4}
$$

If $a_0=0$ use the original variation argument.
The two multipliers have variations bounded by $C$ and
$C/t$ respectively. Indeed the first is log concave,
and the absolute second is log concave on each half-line,
bounded by $|E|e^{-(t-1)|E|}$ since $t\le N/2$.
The same argument on $[a_0,\infty)$ for positive $a_0$
gives variations including the left cutoff bounded by
$C e^{-t a_0}$ and $C(a_0+1/t)e^{-t a_0}$. For the latter
write $E=a_0+y$ and use
$(a_0+y)e^{-(t-1)y}\le a_0+C/t$. Thus integration by parts
against the cumulative error handles that half-line,
using the left limit if a cutoff atom is present.
Here $a_0\le C|m|$.

Suppose $a_0>0$, so $|m|\ge2/X$ eventually by
$E_*\le 2|m|$. The [restored-law bound (2)](wilson_power_propagation_dec13.md)
**0a4574d3e67749cd1001a4acce7f64757e2f7bab**
gives $\int f_T\,d\mu\le C\beta^3e^{-T(E_*-1/X)}$.
On $E<0$ one has
$(1+|\sinh E|)f_t(E)\le2e^{(T-t-1)E} f_T(E)\le2 f_T(E)$.
On $0\le E<a_0$ one has instead
$(1+|\sinh E|) f_t(E)\le C e^{(T-t)a_0}f_T(E)$.
Combining the two estimates,

$$
 \int_{E<a_0}(1+|\sinh E|)f_t(E)\,d\mu
       \le C\beta^3 e^{-t a_0-3T/X}
       \le C D\epsilon_N e^{-t a_0}.
$$

The last step uses $D\ge N^{-1}$, $\epsilon_N\ge N^{-4}$
and $T/X$ growing faster than $\log N$.
The reference is supported on $|E|\ge E_*$. Its
negative branch costs at most $C e^{-(N-t)E_*}$,
with either multiplier, by bounded support and total
mass. Since $(N-t)E_*-t a_0\ge N E_*/3\ge4N/(3X)$,
this proves (4).

## 3. Errors in the actual integrated determinants

For the free positive branch write $E=E_g+E_f$
as in signed comparison (6), and $v=|k|$ for the norm
of the spatial momentum. The multiplier $f_t(E)$
can be replaced by $e^{-tE}$ there, dropping the negative
branch as well, with joint size errors at most

$$
         C N^{-4}e^{-tE_*},\qquad C D N^{-4}e^{-tE_*} .              \tag{5}
$$

Indeed both errors cost at most $e^{-(N-t)E}$ per
branch before the derivative. Use $E\ge E_*+cv$,
$N-t\ge2N/3$, the density bound $Cv$ in three momenta
and $\sinh E\le C(|m|+v)$ on the positive sheet.
The radial integrals have powers $v^3$ and $v^4$.
This remains valid at zero bare mass.

Polarization on the eight outputs uses only a fixed
number of lists of bounded norm. Thus in $g^2$ units,
all full and electric readouts against the full probe
differ from their forward integrals by at most $C A q$,
and their negative time differences by at most $C A D q$,
where

$$
          q=t^4\epsilon_N \exp\{t\min(E_*,4/X)\}.
$$

For $t\le T_N$, $T_N\le N^{1/2}$ since
$\epsilon_N\ge N^{-4}$, and

$$
         e^{4t/X}\le\epsilon_N^{-1/8},\qquad
         q\le\epsilon_N^{3/8},\qquad
         t^7\epsilon_N\le\epsilon_N^{1/8}.                           \tag{6}
$$

For clarity the forward inputs $C_i,L_i$ are the two
full and electric readings of signed comparison §4.
Use $U_i=-\partial_0^c C_i$, $V_i=-\partial_0^c L_i$.
That proof gives

$$
 \begin{aligned}
 |C_i|+|L_i|&\le C A,\qquad |U_i|+|V_i|\le C A D,\\
 c A^2 D&\le C_2 V_2-C_1 V_1\le C A^2 D,\\
 \left|\frac{U_1V_2-U_2V_1}{C_2 V_2-C_1 V_1}
                -\sinh(\log(1+m))\right|&\le C(|m|/t+t^{-4}).
 \end{aligned}
$$

Telescope the two products in the original determinant
and numerator. In units of $Z_N^2g^4$ the changes are at
most $C A^2 D (q+q^2)$ and $C A^2 D^2(q+q^2)$ respectively.
By (6) the resulting determinant remains bounded below by
$c A^2 D/2$. Subtract the quotients and use the forward
quotient bound $C D$. This proves the first two lines
of (2), with constants adjusted.

For $|m|\ge1/t$ use $D\le2|m|$ and (6). For
$|m|<1/t$ use $e^{t\min(E_*,4/X)}\le e^2$ so
$D q\le C t^3\epsilon_N\le C t^{-4}\epsilon_N^{1/8}$.
Since the derivative of $\sinh(\log(1+m))$ exceeds
$1/2$ throughout the cap, first choose $t_0$ large and
$K$ large, then enlarge $t_0$ so $K t_0^{-4}<1/2592$.
These estimates give the sign and final margin in (2).
Continuity of the original polynomials yields a zero
between the opposite signs, and the determinant bound
makes every zero regular.

All zeros now satisfy $|t^4m|\le K$. At such mass the
[local expansion (4)](wilson_moving_clocks_dec13.md)
**d8839aafac0c89d7cc28ad2a99c71d3a32375bea**
at unit time ratio applies by (6). Its local estimate
uses only bounded $t^4m$ and $t^7\epsilon_N\to0$.
Equivalently take its mass interval of radius $1/t$
and fixed time ratio bound two, for which
$t^4(1-1/t)^{-2t}\epsilon_N\to0$.
The scaled quotient is then
$t^4m+21/2+O_K(t^{-2}+t^7\epsilon_N)$, proving (3).

## 4. Size of the new range and the physical endpoint problem

The [cumulative obstruction (9)](wilson_thermal_discrepancy_dec13.md)
**94bf1cf37b86a1dd1815054983c4fd7a0edc0ebe**
gives $\liminf\epsilon_N/g^8\ge3/(128\pi^2\,320^4)$.
Here $g^8=4^4/\beta^4$, so eventually
$\epsilon_N\ge 2^{-40}\beta^{-4}$ using $\pi<4$, $320<512$.
Hence $X\ge\epsilon_N^{-1/256}/2$.
Also $\epsilon_N^{-1/8}$ exceeds the expression inside
the floor on the right of (1) eventually. This proves
(1), including growth faster than $\log(1/\epsilon_N)$.
At the same time $T_N\le C\sqrt\beta$, so this argument
cannot reach $N/3$.

At the prescribed clock a distinct use of (3) of the
restored-law bound makes the lower edge in
[the necessary reversal (1)–(2)](wilson_endpoint_reversal_dec13.md)
**a863c2667f8f8a18aac9e63a5c8532ca2d284e87**
explicit. There use $l=12(h+4/X)$ with its original
$h$ and $\theta$. In fact $M(T)$ is Hermitian positive,
so its norm is the supremum over the unit lists in the
threshold estimate. At the lower endpoint $a=-\log(1+m)$
we have $\log\|M(T)\|\le T(-a+4/X)$.
In the proof of its (5) the two diagonal terms on
$E<0$ are bounded by $4\|M(T)\|$ in total by the
negative-sheet estimate in §2 here. On $0\le E\le a-l$
they cost at most $C e^{(T-t)(a-l)}\|M(T)\|$.
This gives the same discarded-tail bound since
$(T-t)l-4T/X\ge4th$.

Moreover the [uniform threshold derivative (4)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**
at this mass and $t=N/3$ gives
$-\partial_0^c M(t)\ge(\sinh a)M(t)/2$ in Hermitian
order for sufficiently large $N$. The two full lists
in each spin half have positive $M(t)$ form by threshold
(3), so their sum in this derivative is $R_s>0$ for
both signs. The margin (8) of the reversal proof would
beat a volume-exponential tail **if** its two cumulative
ordering hypotheses hold. Their proof and the actual
lower-endpoint sign at $N/3$ remain open.

[Exact checks](check_wilson_power_clocks_dec13.py) test
the shifted low-energy cut, forward replacement, product
budgets, power window and endpoint tail.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
