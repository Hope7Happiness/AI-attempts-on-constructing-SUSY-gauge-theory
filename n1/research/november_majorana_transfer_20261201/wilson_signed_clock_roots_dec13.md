# All Wilson mass zeros in the growing time interval and their displacement in one step

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6 /root, derivation. 12 December 2026, Los Angeles.
Input main **5a30a25aeb748d2d64b7ccd8c702c519a2b53093**.
[Signed comparison (1)–(9)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e53bc5692af5a17fee15bd617fdbdc802e6574c7/n1/research/november_majorana_transfer_20261201/wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a**.
[Original fit (2.1)–(3.3)](../team_20261124/b08/README.md)
**d816ea77ee0583dfcd8c400ff978b31adf7b27d1**.

## 1. Same signed measure at consecutive times

Keep $\beta=4\log N$, $3\mid N$, the original gauge and spin
boundaries, $|m|\le1/2592$ and all the sources of the signed
comparison. Write $\mathfrak m_t=P/\widehat\delta$ for the
original fitted mass at integer separation $t$, and $A$ for
the mixing in $s_i+A\tau_i+\mathfrak m_t c_i=0$.
The time interval (3) of that proof tends to infinity.
For **every** choice $t=t_N\to\infty$ in it, the zero set of
$\mathfrak m_t$ on the cap is nonempty, with
$\widehat\delta>0$ throughout the cap. Uniformly over **all**
these zeros,

$$
 \boxed{\displaystyle
 m=-\frac{21}{2t^4}-\frac{579}{4t^6}+o(t^{-6}),
                    \qquad t^2 A\longrightarrow\frac32 .}           \tag{1}
$$

Renko6626 and OpenAI Codex obtained the first coefficient
in [the earlier fixed-clock calibration F1–F4](../november_d06_rotation_recovery_20261203/fixed_clock_ward.md)
**6d64708b5d924e24cd1836aa1c80dfab4a67ff4d**
for the point-split prescription at
$0<g\le\exp[-\exp(N^5)]$. Here both the coupling and the
electric readout are those of the full mixed determinant in
the signed comparison. We use the angular calculation of F4
and the [clover and energy expansion (8)](../stage45_ordered_physical_ward_20261128/ordered_ward_next_coefficient.md)
**e1043e7926bb2a200acf7243ac2fe1d208772019**.

When $t+1$ also belongs to (3), the next clock evaluated
at **the same bare mass** in (1) gives

$$
 \boxed{\displaystyle
 \mathfrak m_{t+1}(m)=-42t^{-5}+105t^{-6}+o(t^{-6}).}               \tag{2}
$$

More generally the best simultaneous residual at consecutive
times, even allowing separate mixing fits, obeys

$$
 \boxed{\displaystyle
 \min_{|m|\le1/2592}\max\{|\mathfrak m_t(m)|,|\mathfrak m_{t+1}(m)|\}
                  =21t^{-5}-\tfrac{105}{2}t^{-6}+o(t^{-6}).}        \tag{3}
$$

Its product with $N$ tends to infinity, since (5) of the
comparison gives $t\le4\log N$. These short separations
cannot be freely interchanged in a calibration at precision
$o(1/N)$. No such pair of times is required by the physical
prescription at $N/3$.

## 2. Two terms of the mixed determinant

Let $\mu=t^4m$ be in a fixed compact interval, $h=1/t$,
$y=h^2$. Use the signed comparison's $\epsilon_N$ in (5).
In this section the larger time range

$$
            t\to\infty,\qquad t^9\epsilon_N\longrightarrow0           \tag{4}
$$

suffices. Then

$$
 \boxed{\begin{aligned}
 t^4\mathfrak m_t
       &=\mu+\frac{21}2+y\left(\frac94\mu+\frac{1347}8\right)+o(y),\\
 \frac{\pi^4 t^9\widehat\delta}{Z_N^2g^4}
       &=\frac{81}2+\frac{6561}{16}y+o(y),\\
 A&=\frac32 y+o(y) .
 \end{aligned}}                                                       \tag{5}
$$

All errors here are uniform on the compact interval.
In particular for (4) a zero exists in every such interval
containing $-21/2$ in its interior. All zeros there satisfy (1).
The wider conclusion about the **whole cap** uses the outer
estimate of the signed comparison on its interval (3).

Use $C_i,L_i,U_i,V_i$ of the forward integral (6) and its
negative central differences in that comparison. The table
gives the coefficients through order $y$, with the weight
of each row in the first column.

$$
 \begin{array}{c|rr}
 &1&y\\ \hline
 \pi^2 t^7 C_1 &0&-9\mu/10-153/8\\
 \pi^2 t^7 L_1 &-3\mu/4-27/8&-87\mu/80-855/32\\
 \pi^2 t^4 C_2 &9/2&63/8\\
 \pi^2 t^4 L_2 &9/4&81/16\\
 \pi^2 t^8 U_1 &0&-9\mu/2-1377/8\\
 \pi^2 t^8 V_1 &-9\mu/4-189/8&-207\mu/16-16767/32\\
 \pi^2 t^5 U_2 &18&549/4\\
 \pi^2 t^5 V_2 &9&603/8
 \end{array}                                                          \tag{6}
$$

To compute the table set $x=tk$, $r=|x|$, $Q=r^2$,
$Q_j=\sum_{i\ \mathrm{spatial\ axes}}x_i^j$.
Use $\epsilon_g=-(Q^2+Q_4)/(24r)$,
$\omega=(Q^2+Q_4)/8$ and
$\eta=-Q_6/48-QQ_4/12-Q^3/16$. The following expressions
give the two terms used in products, discarding powers
$y^2$ and higher only for this coefficient calculation.

$$
 \begin{array}{c|l}
 h^{-4}A_f &\mu+\omega+y\eta\\
 h^{-2}\mathrm E&2Q+y(Q^2/4+Q_4/12)\\
 h^{-2}\mathrm B&2Q-y(Q^2/4+5Q_4/12)\\
 h^{-1}s_g&r+y(\epsilon_g+r^3/6)\\
 h^{-1}s_f&r+y(4\epsilon_g+r^3/6)\\
 h^{-1}\sinh(E_g+E_f)&2r+y(5\epsilon_g+4r^3/3)\\
 \displaystyle\frac{h^2 Q\, e^{2r-t(E_g+E_f)}}{b s_g s_f}
    &1+y(-5\epsilon_g-5Q/6-5\epsilon_g/r)
 \end{array}                                                          \tag{7}
$$

Indeed the first row follows from (8) of the signed comparison,
using $H=h^2Q-h^4 Q_4/12+O(h^6 r^6)$ and
$\sum_{i\ \mathrm{spatial\ axes}}(1-\cos k_i)^2
=h^4 Q_4/4-h^6 Q_6/24+O(h^8 r^8)$.
The two energies divided by $h$ have first corrections
$\epsilon_g y,4\epsilon_g y$ respectively by expanding
their coshes. The cross term $s_g+s_f$ alone would give
a different central difference in the sixth row.

Use the four numerators of (6) in the comparison, replacing
each symbol by its row in (7). For the last four rows of
(6) above also multiply by the sixth row of (7). In every
case multiply by the last row and integrate with
$\tfrac32 e^{-2r}\,dr$ times the uniform spherical probability.
Indeed $r^2$ from the radial measure cancels $Q$ in the
denominator and $3\pi^2(4\pi)/(2\pi)^3=3/2$. The needed
spherical averages are

$$
 \left\langle Q_4\right\rangle=\tfrac35 r^4,\qquad
 \left\langle Q_6\right\rangle=\tfrac37 r^6,\qquad
 \left\langle Q_4^2\right\rangle=\tfrac{41}{105}r^8.
$$

For the last use $3/9+6/105$, since two distinct fourth
powers have mean product $3^2/(1\cdot3\cdot5\cdot7\cdot9)$
on the unit sphere by separating the radial factor in three
independent standard normals. Each $r^j$ gives $j!/2^{j+1}$.
For example $\pi^2t^8V_1$ at order one gives
$-6(\mu\,3!/2^4+7!/(5\cdot2^8))$.

## 3. Remainders and the signed law

On $h\le r\le c/h$ with small fixed $c$, Taylor remainders
in the first six rows of (7) are bounded by
$C h^4(1+r)^j$ for some fixed $j$. For the energy estimates
divide $2(\cosh E_f-1)$ by $h^2r^2$ before taking its
square root. The contribution from $m^2$ after division
costs $O(h^6/r^2)=O(h^4)$, and the ratio of the other
terms is bounded above and away from zero. More explicitly
for $w_i=1-\cos k_i$ the numerator $2b(\cosh E_f-1)$ is

$$
        m^2+(1+m)H+2\sum_{i<j\ \mathrm{spatial\ planes}}w_iw_j .
$$

Expansion of the square root and $2\operatorname{arsinh}$
therefore gives the same remainder bound even in
$E_f/(hr)$, and the gauge estimate follows from $H$.
Both $s_g/(hr)$ and $s_f/(hr)$ are bounded above and away
from zero. Expand their reciprocals and $1/b$ there.
For the last row with $e^{-2r}$ restored use Taylor's
theorem between $2r$ and $t(E_g+E_f)$, both at least
$c' r$ for some $c'>0$. Its error is bounded by
$C h^4(1+r)^j e^{-c'r}$ after increasing $j$.
The same integrable bound holds for each resulting
product. On $r>c/h$ the original and expanded tails
are smaller than any fixed power of $h$ by the gauge
exponential.

On $0<r<h$ use $s_g\ge c'hr$, $s_f\ge c'h(r+h^3|\mu|)$,
$|A_f|\le C h^4(1+r^4)$ and
$|\mathrm E|+|\mathrm B|\le C h^2 r^2$.
After the radial measure and table powers all eight
integrands are bounded by $C r^2$ there. For instance
in $t^7L_1$ the bound is $C r^3/(r+h^3|\mu|)$.
The extra factor for a difference is bounded by
$C(r+h^3|\mu|)$. The expanded expressions satisfy the
same $Cr^2$ bound. This costs $O(h^3)=o(y)$, without
expanding through a singular momentum.

By §2 of the signed comparison one may now replace the
eight forward entries by the actual $c_i/g^2,e_i/g^2$
and their negative central differences. After the displayed
powers the largest error is $C t^7\epsilon_N=o(y)$.
Thus (6) holds for the signed coefficients themselves.
The term $C_1 V_1$ in the determinant with its $t^9$
factor costs $O(t^{-6})$ or less, and (6) gives

$$
 \begin{aligned}
 \pi^4 t^9(C_2 V_2-C_1V_1)
   &=\tfrac{81}2+\tfrac{6561}{16}y+o(y),\\
 t^4\frac{U_1V_2-U_2V_1}{C_2V_2-C_1V_1}
   &=\mu+\tfrac{21}2+(\tfrac94\mu+\tfrac{1347}8)y+o(y).
 \end{aligned}
$$

The same algebra holds for the actual replacements.
For $A$ use $s_1/g^2=2V_2-U_2$, $\tau_1/g^2=-V_2$
after that replacement. The mass contribution to the
first equation after division by $V_2$ is $O(t^{-6})$.
The ratio $2-U_2/V_2$ gives the last line of (5).
All statements so far concern values, with no differentiation
of a small uniform remainder in the mass.

## 4. Locating the zero sets and optimizing two clocks

On (3) of the comparison, (4) there confines every zero
to a fixed compact $\mu$ interval. At a zero, (5) first
gives $\mu\to-21/2$ and then

$$
 t^2(\mu+21/2)\longrightarrow
             \frac94\frac{21}2-\frac{1347}8=-\frac{579}4.
$$

For the same bare mass with bounded $t^4 m$, subtract (5)
at $t$ from its version at $t+1$, undoing the $t^4$ and
$(t+1)^4$ first. The two correction terms $9m/(4t^2)$
and $1347/(8t^6)$ change by $O(t^{-7})$. Consequently

$$
 \mathfrak m_{t+1}(m)-\mathfrak m_t(m)
   =\frac{21}2\big[(t+1)^{-4}-t^{-4}\big]+o(t^{-6})
   =-42 t^{-5}+105 t^{-6}+o(t^{-6}).
$$

This gives (2). Every zero at $t+1$ is strictly larger
than every zero at $t$ by the same displacement with reversed
sign, by (1). A mass with
$\mathfrak m_t(m)+\mathfrak m_{t+1}(m)=0$ exists between
$-11t^{-4}$ and $-10t^{-4}$ by (5) and continuity.
At this mass half the absolute difference gives the upper
bound in (3). A minimizer exists on the compact cap.
Outside $|m|\le K t^{-4}$ the comparison gives
$|\mathfrak m_t|\ge c|m|$, too large for a minimizer.
Inside, half the absolute difference supplies the matching
lower bound. This proves (3).

[Exact diagnostics](check_wilson_signed_clock_roots_dec13.py)
evaluate the angular and radial integrals, both central
differences, the fitted quotient and the adjacent-time
displacement. There is no transfer of the intermediate zeros
to the time $N/3$, or to a compatible interacting trajectory.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
