# Relative mass response of the Wilson quotient and a uniform signed pressure estimate

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana, C14/C18 at the [#149](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/149) B08 interface.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **3e219cd4244fdb40c252ff0aa2697d4fa638cf06**.
[Complex zero estimate and common determinant comparison](wilson_ward_zero_count_dec12.md)
**f05a0c1712f3832a3db5bf1ce0579825eac6911a**.
[Simultaneous lower estimates](wilson_ward_relative_dec12.md)
**54de4b3413ed556ff37aa0e4e7877aa68f2236f1**.

## 1. A common neighborhood for both normalized determinants

Keep the [full Wilson mass polynomials](wilson_ward_zero_count_dec12.md),
$3\mid N$, $t=N/3$, $V=N^4$, $\beta=4\log N$.
Let $\beta^{-1/10}\le s\le s_0$ and $M=V s^4$, decreasing
the fixed $s_0$ when needed. In any real interval
$I\subset[-s,s]$ of length $w>0$, let $0<\alpha<1$.
There is a measurable set of centers of length at least
$(1-\alpha)w$ on which all four functions

$$
        Y=\frac{P}{Z_N^2},\quad
          \frac{\widehat\delta}{Z_N^2},\quad
          \frac{P}{\widehat\delta},\quad
          \left(\frac{P}{\widehat\delta}\right)'
$$

are nonzero, with prime the original mass derivative.
For absolute constants $c,C>0$, all sufficiently large $N$,
each such center $m$, and every complex additive mass
increment $|z|\le r=c\alpha w/M$, one has

$$
 \boxed{\begin{aligned}
 \left|\log |Y(m)|\right|&\le C M(1+\log(2s/(\alpha w))),\\
 \left|\frac{Y(m+z)}{Y(m)}-1\right|&\le\tfrac12,\\
 \frac{|Y^{(k)}(m)|}{|Y(m)|}&\le\frac{k!}{2r^k},
                                   \qquad k\ge1 .
 \end{aligned}}                                                      \tag{1}
$$

Every disk in (1) is free of the four polynomial zeros.
For example, at $I=[-s,s]$, $s=\beta^{-1/10}$ the radius
is $2c\alpha\beta^{3/10}/V$. This is a relative assertion
about the full quotient wherever the center is selected.
The set of centers is not guaranteed to meet a prescribed
critical root.

## 2. A real-line estimate without a logarithm of the degree

Take the combined list from [the relative proof §1](wilson_ward_relative_dec12.md)
and apply its covering at $h=\alpha w/(32s)$. This costs
length at most $\alpha w/4$ and proves the first line of
(1) by combining the powers in each ratio. If the list has
length $n$, its distances from a remaining real center satisfy
$d_j\ge j\alpha w/(96n)$ in increasing order. In particular

$$
 \sum_{j\ \mathrm{listed\ zeros}} |m-m_j|^{-2}
                       \le C(M/(\alpha w))^2 .                      \tag{2}
$$

The empty list costs zero. We also need, for **each** of the
four individual lists, the cancellation estimate

$$
 \left|\sum_{j\ \mathrm{its\ listed\ zeros}}(m-m_j)^{-1}\right|
                         \le C M/(\alpha w)                          \tag{3}
$$

away from further exceptional sets of total length at most
$3\alpha w/4$. Summing absolute values using the distance
bound alone could introduce an extra logarithm.

Here is an explicit proof. For any finite list of $n'$ points
$u_j+i v_j$, the imaginary part of the sum on the real line
is bounded away from poles by
$\sum_{j:\,v_j\ne0}|v_j|/((x-u_j)^2+v_j^2)$, of integral
at most $\pi n'$. For the real part put mass one at each
real point, and otherwise use the probability density
$|v_j|/[\pi((x-u_j)^2+v_j^2)]$. Let $\mu$ be the resulting
positive measure, of mass $n'$. Convolve with
$K_a(x)=x/(x^2+a^2)$, $a>0$. The result is

$$
     (K_a*\mu)(x)=
       \sum_{j\ \mathrm{points}}
          \frac{x-u_j}{(x-u_j)^2+(a+|v_j|)^2} .
$$

Indeed in the Fourier convention with phase $e^{-i x\xi}$
the normalized Poisson density at width $b$ has transform
$e^{-b|\xi|}$ and $K_a$ has transform
$-i\pi\operatorname{sgn}(\xi)e^{-a|\xi|}$. Both follow by
integrating the two decaying exponentials on the half lines
in the inverse transform. In particular convolution by $K_a$
has $L^2$ norm at most $\pi$ by Plancherel.

For $\lambda>0$ take maximal half-open dyadic intervals $J$
with $\mu(J)>\lambda |J|$. They are disjoint, their total
length is at most $n'/\lambda$, and the parent bound gives
$\mu(J)\le 2\lambda |J|$. Maximal intervals exist above
each violating interval because the total mass is finite.
Replace the measure there by its constant mean. The resulting
density $g$ has integral $n'$ and supremum at most $2\lambda$.
Indeed every atom is covered and off the union the continuous
density is bounded by $\lambda$ by taking shrinking dyadic
intervals. By the preceding $L^2$ bound the length where
$|K_a*g|>\lambda$ is at most $2\pi^2 n'/\lambda$.

Each removed difference on $J$ has integral zero and total
variation at most $2\mu(J)$. Off the tripled interval,
subtract the value of the convolution kernel at the midpoint
$y_J$. Since $|K_a'(y)|\le |y|^{-2}$, the cost is at most
$C\mu(J)|J|/|x-y_J|^2$, of integral there at most $C\mu(J)$.
Sum and apply Markov outside all tripled intervals. Thus
$|K_a*\mu|>2\lambda$ has length at most $C n'/\lambda$
uniformly in $a$. Letting $a\downarrow0$ gives the same bound
for the real part at all points except the finitely many real
poles, using Fatou on the strict superlevel sets. Together
with the imaginary-part bound and the four lists this proves
(3) with a sufficiently large common constant.

## 3. Holomorphic ratios

Apply [the local factorization (8)](wilson_ward_zero_count_dec12.md)
to each polynomial, keeping the factor $Z_{\rm g}^b L_s^b$
separate. For $|z|\le r$ each zero contributes the logarithm
of $1+z/(m-m_j)$ with the branch starting at zero. The
distance bound ensures $|z/(m-m_j)|\le1/2$ for small fixed $c$.
By (2) and (3) the log change of the entire product has
modulus at most

$$
        C|z|M/(\alpha w)+C|z|^2 M^2/(\alpha w)^2 .
$$

The change of the analytic remainder costs $C|z|M/s$,
since all intervening masses remain in $|m|\le4s$.
In each $Y$ the common factors $Z_{\rm g}^b L_s^b$ cancel,
including for the derivative where the denominator is
$\widehat\delta^2$. The resulting log change has modulus
at most $C'(c+c^2)$. Choose $c$ so this is less than
$\log(3/2)$. The second line of (1) follows by the
exponential series. Cauchy's formula applied to that
difference gives the third.

## 4. Uniform pressure at every center, even at Ward zeros

Now put $\tau=\log(1+m)$,
$p(\tau)=\log Z_N(m)$ and $f(\tau)=\log p_{\rm f}(m)$,
with $p_{\rm f}$ the free thermal Pfaffian. Uniformly for
**all** $|m|\le s$,

$$
 \boxed{\begin{aligned}
 -C V s^4(1+\log(1/s)) &\le
    p-\log Z_{\rm g}-f\le C V s^4 ,\\
 |p'-f'|&\le C V s^2\sqrt{1+\log(1/s)} .
 \end{aligned}}                                                      \tag{4}
$$

Primes in (4) are logarithmic mass derivatives. The pressure
is convex by [the positive transfer coefficients](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md).
For $|m|\le 2s$, the free comparison has
$|\log L_s(m)-f(\tau)|\le C V s^4$. Indeed only the waves
$|p_{\rm wave}|\le Ks$ differ. Their real singular values
lie between $c |p_{\rm wave}|$ and $C_K s$ by
[the free grid identity (2)](thermal_mass_response_dec12.md).
Sum $1+|\log(|p_{\rm wave}|/s)|$ by shells with at most
$CV(2^{-j} Ks)^4$ waves below $2^{-j}Ks$, $j\ge0$.
Thus (6) of the complex zero proof gives the stated upper
bound throughout this larger interval.

For the lower bound use (1) of the relative proof with
$h=s/128$. The additive real excluded length is at most
$2hs$, hence the excluded logarithmic length at most
$4hs$ on $|m|\le 2s$. For a center $x=\tau$ with
$|m|\le 3s/2$ put $d=s^2$. Choose $y$ in
$[x-d,x-d/2]$ outside that exclusion and let $u=x-2d$.
These points stay in the larger mass interval for small $s_0$.
Convexity gives

$$
 p(x)\ge p(y)+\frac{x-y}{y-u}\,[p(y)-p(u)] .
$$

Use the available lower bound at $y$ and the upper one at
$u$. The ratio lies in $[0,1]$. Replacing the secant for
$f$ by its value at $x$ costs at most $CVd^2$ by the
[thermal bound $|f''|\le CV$](wilson_sheet_mass_disk_dec12.md).
This proves the pressure lower estimate. Finally bound $p'$
by its two secants of length $s^2\sqrt{1+\log(1/s)}$ and
use the same free curvature bound. This proves (4).

In particular $s=\beta^{-1/10}$ gives pressure density
error at most $C\beta^{-2/5}(1+\log\beta)$ in this whole
signed window. On the narrower negative window and positive
masses of [the earlier resolvent comparison (13)](transported_resolvent_dec12.md)
that bound remains useful. Equation (4) uses no assumption
on the real zeros of $P$ or $\widehat\delta$.

[Finite checks](check_wilson_ward_response_dec12.py)
test the exceptional-set estimates, log variations and
the two secant directions.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
