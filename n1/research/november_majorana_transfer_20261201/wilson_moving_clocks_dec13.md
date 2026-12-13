# Ward mass variation across a growing interval of Wilson separations

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
12 December 2026, Los Angeles. Input main
**46949282b1886f485cb50bfdb0db12561ae2159f**.

Li Botao and ChatGPT GPT-6.2 proposed the
[moving mass interval](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7665984522)
and [clock tests](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7666005874).
We verify the confinement and strengthen the comparison
by controlling time derivatives of the signed errors.
This gives the optimal joint residual on each full
interval, including a single step, without estimating
any derivative in bare mass.

## 1. Moving mass interval

Use [the signed comparison (1)–(6)](wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a**
and [the two-term calculation (4)–(7)](wilson_signed_clock_roots_dec13.md)
**4b2d1a8a98464eb35baac35a75947aeca4881e90**.
Thus $3\mid N$, $\beta=4\log N$, periodic links and
spatial spin, antiperiodic time, both full signed
integrations, both clover orders, point probe and
spatial sum are retained. Write $\mathfrak m_t=P/\widehat\delta$
for the fitted mass at separation $t$, with the original
centered difference. The error $\epsilon_N$ is exactly
(5) of the comparison, the uniform cumulative discrepancy
of the actual and reference sheet measures plus $N^{-4}$.

Fix $B>1$. Take integers $t=t_N\to\infty$ such that

$$
                             t^7\epsilon_N\to0 .                     \tag{1}
$$

Then $Bt<N/2$ eventually by $\epsilon_N\ge N^{-4}$.
Let $J_t=[-b_t,b_t]$ be any bare mass interval with

$$
     M/t\le b_t\le1/2592,\qquad
              t^4(1-b_t)^{-Bt}\epsilon_N\to0                        \tag{2}
$$

for some fixed $M>0$. This includes $b_t=M/t$ and,
for example, $b_t=\min(1/2592,\log(1/(t^4\epsilon_N))/(4Bt))$
eventually. At every integer $t\le v\le Bt$,
the mixed determinant is strictly positive throughout
$J_t$. There is at least one zero there, and uniformly
over all these times and all such zeros,

$$
                            v^4 m=-21/2+o(1).                        \tag{3}
$$

In fact $E_*=|\log(1+m)|\le-\log(1-b_t)$. The lower
bound in (2) of the comparison is
$c (|m|+v^{-1})v^{-8}e^{-2vE_*} Z_N^2 g^4$.
For $|m|\ge M/t$ its quotient error divided by $|m|$
is $o(1)$ by (2). For $|m|\le M/t$ the quotient error
is at most

$$
               C_{B,M}(|m|/t+t^{-4}+t^3\epsilon_N).
$$

Since the derivative of $\sinh(\log(1+m))$ equals
$(1+(1+m)^{-2})/2$, for sufficiently large fixed $K$
one has the sign of $m$ and modulus at least $c|m|$
throughout $K t^{-4}\le |m|\le b_t$. Continuity of the
finite integrals gives existence. The remaining compact
range of $\mu=t^4m$ is treated below.

## 2. Uniform variation in time

For complex $z$ near the real segment $[1,B]$ evaluate
the transfer multipliers at time $tz$, keeping the unit
step of the central differences. Denote the quotient
of the resulting determinants by $\mathfrak m_{tz}$.
This interpolation agrees with the actual integer
readouts. For fixed bounded real $\mu=t^4 m$ and every
fixed number of $z$ derivatives,

$$
 \boxed{\displaystyle
 t^4\mathfrak m_{tz}
  =\mu+\frac{21}{2z^4}
      +t^{-2}\left(\frac{9\mu}{4z^2}+\frac{1347}{8z^6}\right)
      +O(t^{-3}+t^7\epsilon_N).}                                    \tag{4}
$$

Here differentiation applies to the displayed functions
of $z$, keeping $t,m$ fixed. The remainder and its
stated derivatives are bounded on $[1,B]$.

To justify this assertion take a bounded complex
neighborhood of the segment with $\operatorname{Re}z>1/2$.
The actual signed energy $E$ uses the transfer ratio
$e^{-E}$. Write $f_{tz}(E)=e^{-tzE}/(1+e^{-NE})$.
The multipliers $f_{tz}$ and $t\sinh(E) f_{tz}$ have
uniformly bounded total variation in $E$ there.
Indeed at $\operatorname{Re}z$ the real multipliers
have the bounds from §2 of the signed comparison since
$t\operatorname{Re}z\le N/2$ eventually. Differentiating
the extra phase costs at most a constant times

$$
          t\int_{\mathbb R}
             (1+t|\sinh E|)e^{-t|E|/2}\,dE\le C .
$$

This follows by $|\sinh E|\le |E|e^{|E|}$ for large
$t$. Thus integration by parts against the cumulative
error and polarization work on the whole neighborhood.
The reference backward and thermal errors are $O(N^{-4})$
by the same real majorants as in that proof. Each
integral is holomorphic there by the exponential bounds,
and the replacement error in each scaled table row
of (6) of the two-term calculation is at most
$C t^7\epsilon_N$.

For the forward integral use $h=1/t$, radial variable
$r=|tk|$ for spatial momentum $k$, and table (7) of
the two-term calculation. The exponential now reads
$e^{-tz(E_g+E_f)}$. In that table replace $e^{-2r}$
by $e^{-2zr}$ and replace the exponent correction
$-5\epsilon_g$ by $-5z\epsilon_g$, with $\epsilon_g$
the gauge energy coefficient there. The denominators
and the centered-difference factor $\sinh(E_g+E_f)$
are unchanged. The integrated error in each scaled
row is $O(h^3)$. In detail, on $h\le r\le c/h$ the
six real expansions of that calculation retain the
same polynomial remainder bounds. In the exponential,
the interpolation between $2r$ and $t(E_g+E_f)$
has real part after multiplication by $z$ at least
$c' r$, so the product errors are bounded by
$C h^4(1+r)^j e^{-c' r}$ for some fixed $j$.
The large tail is exponential. At $0<r<h$ the
$C r^2$ bounds there remain valid since the new
exponential is bounded by one, and integrate to
$O(h^3)$.

Consequently the scaled forward coefficients through
order $h^2$ are holomorphic in $z$. On the real segment
they are those of the same table at time $tz$ with
mass variable $(tz)^4m=z^4\mu$, by real rescaling of
the radial integral. The coefficient identities extend
through the neighborhood by analytic uniqueness.
In particular

$$
   \frac{\pi^4 t^9\widehat\delta_{tz}}{Z_N^2 g^4}
       =\frac{81}{2z^9}+\frac{6561}{16t^2 z^{11}}
                              +O(t^{-3}+t^7\epsilon_N).
$$

The leading term is bounded away from zero on the
closure of a smaller neighborhood. Form the quotient
there using the same table algebra and apply the
Cauchy estimates on discs of fixed radius about
$[1,B]$. This proves (4), including the derivatives.
Equation (3) follows. For bounded $\mu$ the fitted
mass is strictly decreasing in this time variable
eventually, since the leading derivative after scaling
is $-42/z^5$.

## 3. Best common bare mass

For an integer $1\le j\le(B-1)t$ put $r=1+j/t$ and
$\mu_r=-21(1+r^{-4})/4$. For the maximum over **all**
integer clocks from $t$ through $t+j$ one has

$$
 \boxed{\begin{aligned}
 &t^4\min_{m\in J_t}
     \max_{\substack{t\le v\le t+j\\\mathrm{integer\ clocks}}}
                     |\mathfrak m_v(m)|\\
 &=\frac{21}4(1-r^{-4})
       +t^{-2}\left[
        \frac{9\mu_r}8(1-r^{-2})+\frac{1347}{16}(1-r^{-6})
                       \right]
       +O\left(\frac jt(t^{-3}+t^7\epsilon_N)\right).
 \end{aligned}}                                                       \tag{5}
$$

A minimizer exists by compactness and nonvanishing
of the determinants. In the compact $\mu$ range the
maximum is attained at an endpoint by monotonicity.
There exists a balancing mass with
$\mathfrak m_t+\mathfrak m_{t+j}=0$ between
$-12t^{-4}$ and zero, by (4). Its scaled value of
$\mu$ is $\mu_r+O(t^{-2}+t^7\epsilon_N)$. Increase
$K$ in §1 so that $cK$ exceeds the upper bound at
this test mass. All minimizers lie in $|\mu|\le K$.
On this compact set the maximum of the two leading
absolute values equals exactly

$$
           \frac{21}4(1-r^{-4})+|\mu-\mu_r| .
$$

Comparison with the test mass using (4) therefore
forces $\mu=\mu_r+O(t^{-2}+t^7\epsilon_N)$ at any
minimizer too. Half the endpoint difference is a lower
bound at the minimizer and gives equality at the
balancing mass. In each case the difference of the
remainders in (4) is
$O((r-1)(t^{-3}+t^7\epsilon_N))$ by the derivative
estimate. In the second-order term the replacement of
$\mu$ by $\mu_r$ costs at most
$C(r-1)t^{-2}(t^{-2}+t^7\epsilon_N)$. This proves (5)
uniformly down to one step. No monotonicity in bare
mass has been assumed.

At $j=1$ this yields

$$
 \boxed{\displaystyle
 \min_{m\in J_t}\max\{|\mathfrak m_t|,|\mathfrak m_{t+1}|\}
 =21t^{-5}-\frac{105}{2}t^{-6}
                    +\frac{1173}{2}t^{-7}+O(t^{-8}+t^2\epsilon_N).}   \tag{6}
$$

Indeed the $t^{-7}$ coefficient is
$105+(9/4)(-21/2)+6\cdot1347/16=1173/2$.
At every zero at $t$ the same subtraction gives

$$
        \mathfrak m_{t+1}=-42t^{-5}+105t^{-6}-1173t^{-7}
                                     +O(t^{-8}+t^2\epsilon_N).
$$

The leading order follows under (1). The second and
third terms are resolved when $t^8\epsilon_N\to0$ and
$t^9\epsilon_N\to0$ respectively. In particular the
last statement applies on the original logarithmic
interval whenever both times lie in it. Smallness
of $t^7\epsilon_N$ alone does not resolve the
$t^{-7}$ coefficient.

## 4. Physical scale

Since $1-r^{-4}$ lies between $4B^{-5}j/t$ and
$4j/t$, under (1) and (2) a simultaneous residual
of size $o(1/N)$ on the moving interval exists
exactly when $Nj/t^5\to0$. For instance at one step
the necessary lower scale is $t/N^{1/5}\to\infty$.
This is a statement about these clocks and these
mass intervals only.

For the hypotheses of
[the signed propagation result (10)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/7436ee56824b2ede8a3e233b7d04b3f77b7170eb/n1/research/november_majorana_transfer_20261201/wilson_onsite_propagation_dec13.md)
**53926e898560127caa892216830ed95bde90a012**,
a nontrivial charge limit along any zeros at clock
$t$ in (3) requires $t/\beta^{\alpha/4}\to\infty$
for every $0<\alpha<221/880$. For a fixed such
$\alpha$ there exist times obeying (1) and this
last inequality exactly when

$$
                            \beta^{7\alpha/4}\epsilon_N\to0 .
$$

Necessity follows by multiplication. For sufficiency
round the geometric mean of $\beta^{\alpha/4}$ and
$\epsilon_N^{-1/7}$ and use (2) with $b_t=M/t$.
In particular at $\alpha=1/4$ the exponent is $7/16$.
This is a compatibility condition. No rate of the
actual $\epsilon_N$ sufficient for it has been proved.
The physical sign and tuning at $t=N/3$ remain open.

[Exact checks](check_wilson_moving_clocks_dec13.py)
verify the polynomial quotient, derivative, balance,
integer-time expansions and power comparisons.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
