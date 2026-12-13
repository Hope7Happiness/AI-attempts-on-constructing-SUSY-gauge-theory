# Simultaneous signed Ward brackets, pressure curvature and physical regularity

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
13 December 2026, Los Angeles.
Input main **36ce74a7a737778b05084f694b233a6ea264ac56**.

Li Botao and ChatGPT GPT-6.2 proposed
[selecting a pressure center and rounding a clock](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7667516743).
Their [shared finite test](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7667520950)
was counted in [PR 550](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/550).
Here the integer clock is prescribed in advance.
We select masses of both signs of the actual residual,
and impose regularity at the separate physical time
on those same masses.

## 1. Result

Let $N=32\cdot3^j$ with $j\to\infty$,
$\beta=4/g^2=4\log N$, $V=N^4$. Keep periodic gauge
links and spatial spin with antiperiodic spin in time,
negative Majorana exponent, division by $\operatorname{Pf}(C)$,
the point probe, complete spatial sink, both clover
orders, all contacts and the two independent signed
integrations. Use the original thermal $Z_N$ and,
at integer time $t$, the numerator $P_t$, mixed
determinant $\widehat\delta_t$ and cumulative
spectral error $\epsilon_N$ of
[the signed window (1), (5)](wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a**.
Thus $\epsilon_N\ge N^{-4}$ and $\epsilon_N\to0$.
Take any integers $t=t_N$ with

$$
        t\to\infty,\qquad t^7\epsilon_N\to0,\qquad
                          t^4\beta^{-2/3}\to0 .                     \tag{1}
$$

Let $q=\beta^{-1/3}$ and set

$$
 \begin{aligned}
 d&=\begin{cases}
    (1+\log\beta)/\beta+q^4 t^4,&t^4\le\sqrt\beta/\log\beta,\\
    q^2,&t^4>\sqrt\beta/\log\beta,
 \end{cases}
 &w&=d+t^3\epsilon_N .
 \end{aligned}
$$

Thus $t^4 w\to0$. One unconditional choice in (1) is
$t=\lfloor\min(\beta^{1/12},\epsilon_N^{-1/14})\rfloor$.
Write $\tau=\log(1+m)$, $p(\tau)=\log Z_N(m)$ and
$\rho_m=T_m^N/Z_N(m)$ for the full kinetic-centered
thermal state.

For all large $N$ there exist two bare masses
$m_-<m_+$ with $t^4m_\pm\to-21/2$ satisfying
simultaneously

$$
 \boxed{\begin{aligned}
 c w\le m_+-m_-&\le C w,\\
 c w\le \pm\frac{P_t(m_\pm)}{\widehat\delta_t(m_\pm)}
             &\le C w,\qquad
 c t^{-9}\le
       \frac{\widehat\delta_t(m_\pm)}{Z_N(m_\pm)^2 g^4}
             \le C t^{-9},\\
  \|\partial_\tau\rho_{m_\pm}\|_1^2
             &\le p''(\log(1+m_\pm))\le CV .
 \end{aligned}}                                                       \tag{2}
$$

The signs correspond, so the lower bare mass gives
a negative ratio. On the whole intervening interval
the determinant bounds persist and the absolute
residual is at most $C w$. It contains an actual
zero. We do not require extensive curvature at that
zero. At the two selected centers we also obtain the
complex state, sheet and physical-time conclusions
of §4. The time $t$ in (2) does not equal $N/3$.

## 2. Locating a narrow bracket without a truncation error

Let $C_i,L_i$ be the forward integrals (6) of the signed
window and $U_i,V_i$ their negative unit central time
differences. Use the same order of the two readouts
as in that proof. With $\mu=t^4m$, define the **reference**
ratio by

$$
     F_t(\mu)=t^4\frac{U_1V_2-U_2V_1}{C_2V_2-C_1V_1}
                          \quad\text{at }m=\mu/t^4 .
$$

Throughout $|\mu+21/2|\le2$, the forward table of
[the root calculation (6)–(7)](wilson_signed_clock_roots_dec13.md)
**4b2d1a8a98464eb35baac35a75947aeca4881e90**
with the integrated remainder of
[the moving-clock calculation §2](wilson_moving_clocks_dec13.md)
**d8839aafac0c89d7cc28ad2a99c71d3a32375bea**
gives before the spectral replacement

$$
 F_t(\mu)=\mu+21/2+t^{-2}(9\mu/4+1347/8)+O(t^{-3}).
                                                                         \tag{3}
$$

The determinant in its denominator is between
$c t^{-9}$ and $C t^{-9}$. The actual signed value
at the same mass satisfies

$$
 \begin{aligned}
  c t^{-9}\le\widehat\delta_t/(Z_N^2g^4)&\le C t^{-9},\\
  |P_t/\widehat\delta_t-t^{-4}F_t(\mu)|&\le C_0 t^3\epsilon_N .
 \end{aligned}                                                       \tag{4}
$$

Indeed §2 of the signed window costs $C\epsilon_N$
in each normalized value and $C\epsilon_N/t$ in
each difference. Since values and differences are
bounded by $C t^{-4}$ and $C t^{-5}$ respectively,
the two determinant errors in the displayed units
are at most $C t^{-5}\epsilon_N$ for the denominator
and $C t^{-6}\epsilon_N$ for the numerator.
The unscaled forward quotient costs at most $C/t$.
This proves (4) without differentiating a signed
replacement error.

We need a derivative of the forward ratio alone.
For $0\le j\le2$, in additive mass,

$$
 \begin{aligned}
  |\partial_m^j C_i|+|\partial_m^j L_i|&\le C_j t^{j-4},\\
  |\partial_m^j U_i|+|\partial_m^j V_i|&\le C_j t^{j-5}.
 \end{aligned}                                                       \tag{5}
$$

Use $v=|k|$ for momentum and the dispersion notation
of the signed window. There
$s_f=\sinh E_f\ge c(|m|+v)$, $s_g=\sinh E_g\ge cv$,
$b=1+m+H/2$ stays bounded above and away from zero,
$A_f=b-\cosh E_f$, $|A_f|\le s_f$. Differentiating
$\cosh E_f=(b^2+1+S^2)/(2b)$ gives

$$
  \partial_m E_f=A_f/(b s_f),\qquad
  |\partial_m E_f|\le C,\quad
  |\partial_m A_f|+|\partial_m s_f|\le C,\quad
  |\partial_m^2 E_f|+|\partial_m^2 s_f|+
  |\partial_m^2 A_f|\le C/v .
$$

The electric and magnetic polynomials are independent
of the mass and bounded by $Cv^2$. Every numerator of
(6) there is a sum of such polynomials times $A_f$,
$s_f$ or $s_g$. After division by $b s_g s_f$ its
$j$th derivative costs $C v^{1-j}$ for $v>0$,
by the product rule. The difference multiplier
$\sinh(E_g+E_f)$ and its derivatives cost
$C(v+|m|)v^{-j}$. Including the exponential bounds
the absolute integrands by

$$
  C v(t+1/v)^j e^{-ctv}
       \begin{cases}
           1&\text{values},\\
           v+|m|&\text{differences}.
       \end{cases}
$$

The radial volume supplies $v^2\,dv$. These bounds
justify differentiation and give (5) since $|m|\le C/t$.
Consequently the forward numerator and determinant
have $j$th derivative bounded by $C t^{j-10}$ and
$C t^{j-9}$ respectively. Differentiating the quotient
twice and using its denominator lower bound gives
$C t$ before rescaling. Thus $|F_t''(\mu)|\le C t^{-3}$.
Taking a secant of unit length in (3) now yields

$$
              F_t'(\mu)=1+9/(4t^2)+O(t^{-3})
                      \quad (|\mu+21/2|\le1).
$$

In particular the reference has a unique zero in this
last interval. Write $m_t^\circ$ for its additive
mass, so $t^4 m_t^\circ=-21/2-579/(4t^2)+O(t^{-3})$.
**Use the zero itself**, retaining the whole integral.
All actual zeros in this window lie within
$2 C_0 t^3\epsilon_N$ of it, by (4) and the lower
derivative bound $1/2$.

Choose fixed $K>4(1+C_0)$ and take the two intervals
of length $w$ specified by

$$
      K w\le \pm(m-m_t^\circ)\le (K+1)w .
$$

They are contained in the last window by $t^4w\to0$.
The mean value theorem with $1/2\le F_t'\le2$ and
(4) gives the claimed signs and two-sided residual
bounds everywhere on the respective intervals.
The upper bound persists between them. This proves
the bracket before selecting any exceptional sets.

## 3. Extensive response on both sides

In either interval of §2 let $I$ be its image in
$\tau$. Its length is between $w/2$ and $2w$.
On its enlargement by $w$ at both ends, the
[pressure slopes (1)–(2)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/de376605897a5095b8678daaaafe5329297200ce/n1/research/november_majorana_transfer_20261201/wilson_cap_slopes_dec13.md)
**9f092de01a8e055852fca9d999021e825214418d**
give, with $f(\tau)=\log P_m(1)$ for the free log,

$$
      |p'-f'|\le C Vd,\qquad
      0\le\int_{I+[-w,w]}p''(y)\,dy\le C V w .                       \tag{6}
$$

Indeed $8\le t^4|m|\le13$ there eventually. When
$t^4\le\sqrt\beta/\log\beta$, the second slope bound
applies, and otherwise we use the first. In both
cases $|f''|\le C V$. The full curvature includes
the scalar contact.

Take $r=c_1/\sqrt V$ with fixed $c_1>0$ sufficiently
small. Then $r\le w$ eventually since $w\ge1/\beta$.
Omit in $I$ the centers with $p''>C_1 V$ and those
with $r[p'(\tau+r)-p'(\tau-r)]>1/2$. The combined
excluded logarithmic length is at most

$$
      C w/C_1 +4 r^2\int_{I+[-w,w]}p''(y)\,dy
                       \le C w/C_1+C' c_1^2 w .
$$

This is Fubini for the nonnegative curvature.
Choose $C_1$ large and $c_1$ small so this is at
most $w/16$. The additive mass length discarded
is at most $w/8$. At the remaining centers use
[the full even-state response (1), (11)](../joint65_20261211/wilson_even_response_20261212.md)
**96e3f7ff648fa64aa359c17fa783981ee4423575**
by ChatGPT GPT-6 Astra Pro. The even period is used
here. It gives exactly the state bound in (2).

## 4. The same centers, including the physical clock

At every center retained in §3 the centered real
exponent obeys

$$
 0\le p(\tau+s)-p(\tau)-s p'(\tau)\le1/2,\qquad |s|\le r .
$$

By [the centered disk argument (4)–(7)](../joint65_20261211/wilson_sheet_mass_disk_dec12.md)
**57ac94649b166c73ce2be4c51da5bffcf5a27361**
for $|z|\le r/4$, $s=\operatorname{Re}z$,
$m_z=e^{\tau+z}-1$,

$$
 \begin{aligned}
 |Z_N(m_z)|&\ge(5/6)Z_N(m)e^{s p'(\tau)},\\
 \|\rho_{m_z}\|_1
    &\le \frac{Z_N(m_s)}{|Z_N(m_z)|}
                             \le (6/5)e^{1/2}.
 \end{aligned}                                                       \tag{7}
$$

For the second line factor each transfer as the two
real square roots at $m_s$ around a contraction by
the positive operator coefficients, and apply Schatten
Hölder to all $2N$ square roots with exponent $2N$.
The complex powers are trace-class holomorphic,
also by their finite polynomial in $e^{\tau+z}$
with trace-class coefficients obtained by interpolation
at positive real arguments. Thus for every integer
$l\ge0$ the logarithmic state derivative has trace
norm at most $(6/5)e^{1/2} l! (4/r)^l$.
A bounded differentiable mass-dependent observable
$B_m$ has at the real center the derivative bound

$$
       |\partial_\tau\operatorname{Tr}(\rho_m B_m)|
                \le \|\partial_\tau B_m\|+\sqrt{C_1 V}\,\|B_m\|.
$$

This includes the variation of the source map.
For the actual ordered $k$-sheet coefficients of
the centered disk proof with spatial profile norms
at most one, its (7) gives the complex bound
$C_{k,\eta}\beta^{k/2+\eta}$ for every fixed $\eta>0$.
The [joint sheet and time derivative estimate (1)](../joint65_20261211/wilson_sheet_derivatives_dec12.md)
**571fd6af9db001545c2d8da494238f3e82836e0f**
applies with $R=r/[128(1+\log\beta)]$, retaining
its restrictions on moments, profiles and orders.
Indeed those proofs use the centered exponent, the
real time estimates over the full diameter and the
complex denominator bound, all available here.

Finally take $s_0'=\max(\beta^{-1/5},16t^{-4})$
as the search radius in
[the physical zero count (2)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/989566ca87608fd94b544f00b5bc3540cbbcd8e9/n1/research/november_majorana_transfer_20261201/wilson_physical_zeros_dec13.md)
**a6127a132fae6b6387bef27eb4f6926b3a3332fa**.
It tends to zero and contains both additive intervals.
Discard there at most another $w/4$ in each interval.
At every remaining mass and specifically at $v=N/3$
all four quantities

$$
       P_v/Z_N^2,\quad \widehat\delta_v/Z_N^2,\quad
       P_v/\widehat\delta_v,\quad
                     \partial_m(P_v/\widehat\delta_v)
$$

are nonzero. For each such $Y$, with the additive
increment $z$,

$$
 \left|Y(m+z)/Y(m)-1\right|\le1/2,\qquad
           |z|\le c w/[V(s_0')^4] .                                \tag{8}
$$

The total retained length in each interval is at
least $5w/8$, giving (2), (7) and (8) on both sides.
The physical signs and smallness of $N P_v/\widehat\delta_v$
are not determined by (8).

## 5. Rates and scope

For the unconditional example in §1,
$t^5w\le C t^5[(1+\log\beta)/\beta+q^4 t^4]
+t^8\epsilon_N\to0$ since $t\le\beta^{1/12}$
and $t\le\epsilon_N^{-1/14}$. Thus one gets
$o(t^{-5})$ at that very integer time with extensive
curvature. This refines the $O(t^{-5})$ rounding
bound. In contrast the guaranteed width has
$Nw\ge N/\beta\to\infty$. The two selected endpoints
are not proposed as tuned masses.

For any mass with $t^4m\to-21/2$, the hypotheses
of [signed propagation (4)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b71bfd2d32bc36065b619bd3b7a50c8078ce64bb/n1/research/november_majorana_transfer_20261201/wilson_deeper_propagation_dec13.md)
**d9906e3a7afa5788e8807e6c9afec55beefe91f6**
would require $t/b_N\to\infty$ with
$b_N=\beta^{1/12}/(1+\log\beta)^{25/12}$.
An integer sequence with (1) and this necessary growth
exists if and only if

$$
                \frac{\beta^{7/12}}{(1+\log\beta)^{175/12}}
                              \epsilon_N\longrightarrow0 .
$$

Necessity follows by multiplication. For sufficiency
round the geometric mean of $b_N$ and
$\min(\epsilon_N^{-1/7},\beta^{1/6})$, whose ratio
to $b_N$ tends to infinity. The stated rate of
$\epsilon_N$ is open. Even if obtained it would
supply only this compatibility of scales. Neither
selection of an actual critical trajectory nor the
physical numerator sign is proved here.

[Finite diagnostics](check_wilson_joint_brackets_dec13.py)
test the mass derivative bounds, bracket costs, secants
and the simultaneous selection.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
