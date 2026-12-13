# A gain on the physical terminal susceptibility and the absolute mixed response

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **2082233b05a2929de465b934b5455ffeccfe7989**.

## 1. Terminal fraction at every homogeneous count

Use the [mass-mark law (1)–(8)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**.
Keep $N=32b$, $b$ a power of three, $V=N^4$,
$r=12\cdot32^4$, $R=r/2$, $x_b=2/(b+1)$, and
$\beta/\log N$ in a fixed compact positive interval.
Retain the actual transported terminal frame $Q_b$,
the thermal spin and the original overlap gauge collar.
Here $A$ and $B$ are the degrees of a mass monomial
on and off the terminal blocks, respectively. Thus
$S=A+B$ is even and $A\le R$. Set

$$
    \delta=32^4\beta^{-1/220}(\log\beta)^4,\qquad
    L=\log\frac{Z_{x_b}}{Z_0},\qquad
    M=V\beta^{-221/220}.
$$

For all sufficiently large $N$, with constants independent
of the cutoff and all positive $t\le1$,

$$
 \boxed{\displaystyle
    \mathbb E_{t,t}[A\mid S=2j]\le\min(R,C\delta\,2j)
              \qquad(0\le j\le3V).}                                 \tag{1}
$$

Only conditioning events of positive probability are
used. In particular this includes the far lower tail of
the homogeneous mark count. The upper bound on the mean
has no additive exceptional probability.

To prove it, fix $j>0$ and take the coefficient
$p_{2j}$ of $m^{2j}$ in the full fine homogeneous
mass polynomial at fixed gauge field. The gauge law
given $S=2j$ is precisely the law with density
$p_{2j}/\int p_{2j}\,d\mu_\beta$ against the original
gauge weight. The conditional mean **fraction** of
terminal marks given the links and this count is

$$
 \frac1{2j p_{2j}}[m^{2j}]
       \left.\frac{d}{dh}p\big(m(1+hQ_b^T Q_b)\big)\right|_{h=0}
                  =\operatorname{Tr}(A_j Q_b^T Q_b).
$$

Here $A_j$ is the trace-one positive matrix of the
[exterior formula (5)–(8)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**.
It depends on the entire fine overlap, independently
of the terminal frame, and includes every exact
kernel by polynomial coefficient extraction.
Assign zero on the coefficient null set.

By signed translation covariance of $A_j$ and
translation invariance of the coefficient law, its
mean pairing with $Q_b^TQ_b$ equals that with
$\overline P_b$, the average over all fine origins.
The seam signs at output roots cancel. Thus for
$j\le j_{\rm f}(1/2)$ of the [homogeneous coefficient
law (1)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**,
the [translated square estimate (1)](overlap_translated_slices_dec13.md)
**657578a2cabe486a8636ac620ef87b9526c7b781**
bounds the mean fraction by $C\delta$, since
$\operatorname{Tr}(A_j\overline P_b)\le\|\overline P_b\|$.
For larger $j$, the intermediate free quartet count
in §2 of the coefficient proof gives
$j_{\rm f}(1/2)\ge cV$. Thus $R/(2j)\le C_r/V\le\delta$
eventually. The case $j=0$ is exact. This proves (1)
using only the original homogeneous laws.

## 2. Physical mass integration including the endpoint

For the integral $I(y)$ in mass-mark (2), the diagonal
quantity $I(1)$ is exactly the physically integrated
trace there in (4). We obtain

$$
 \boxed{\displaystyle
   I(1)\le\inf_{0<u\le1}
   \left[C\delta\log\frac{Z_{x_b u}}{Z_0}
                      +R\log(1/u)\right]
      \le C\delta L\le C_r V\beta^{-222/220}(\log\beta)^4 .}          \tag{2}
$$

Indeed $t\partial_t\log Z_{x_b t}=\mathbb E_{t,t}S$.
Integrate (1) up to $u$ and the rank bound afterwards.
The uniform pressure estimate (3) of the coefficient
proof gives, for $0\le m\le 2x_b$ at large $N$,

$$
 0\le\log(Z_m/Z_0)
   \le C V(m^2+m/\beta+\beta^{-221/220})\le C M .                    \tag{3}
$$

For the free term use $\log(1+v)\le v$ at the odds
times $m^2$, and the free inverse-square sum there.
The first pressure correction is Lipschitz in the
mass and the zero-mass term uses the same coupling.
No pressure remainder has been differentiated.
In particular if $L>0$, the fraction $I(1)/L$ tends
to zero even without a rate on $L$.

For arbitrary $y\ge1$, set $a_{s,t}=\mathbb E_{s,t} A$.
On $0<t\le1/y$ the whole law at $(yt,t)$ is the
tilt of the homogeneous law by $y^A$. It follows that

$$
 a_{yt,t}\le y^R a_{t,t},\qquad
 I(y)\le C\delta y^R\log\frac{Z_{x_b/y}}{Z_0}.
                                                                         \tag{4}
$$

Equivalently $I(y)$ can be read using only the physical
homogeneous gauges and their monomials through
$\mathbb E_{t,t}(A y^A)/\mathbb E_{t,t} y^A$. The
division comes **after** gauge integration.

## 3. Absolute covariance on a growing range of mass ratios

Let the covariance below always include the gauge
mixture. For all $Y\ge1$ one has

$$
 \boxed{\begin{aligned}
 &\int_0^1\frac{dt}{t}
     \int_t^{\min(1,Yt)}
          |\operatorname{Cov}_{s,t}(A,B)|\,\frac{ds}{s}\\
 &\hspace{7mm}\le C_r\left[
 \sqrt{\delta LM}\,(Y^{R/2}-1)
               +\delta L(Y^R-1)\right].
 \end{aligned}}                                                       \tag{5}
$$

The same bound holds with the integrand replaced by the
sum of the absolute covariance of the conditional means
in the tilted gauge law and the mean absolute conditional
covariance. Thus it also bounds the negative part without
assuming a sign. For the conditional part by itself the
second term suffices.

In fact along the ray $(yt,t)$ one has
$t(d/dt)\mathbb E_{yt,t}S=\operatorname{Var}_{yt,t}S$.
At its upper end, Jensen and coefficient positivity give

$$
 \begin{aligned}
  \int_0^{1/y}\operatorname{Var}_{yt,t}S\,\frac{dt}{t}
   &=\mathbb E_{1,1/y} S\\
   &\le\frac{\log[H_b(2,2/y)/H_b(1,1/y)]}{\log2}
    \le\frac{\log(Z_{2x_b}/Z_0)}{\log2}\le C M .
 \end{aligned}
$$

Only the polynomial moment at twice the arguments is
used for this estimate. The lower endpoint contributes
zero since $H_b(0,0)>0$. The terminal variance integrates
to at most $R I(y)$ by $A^2\le R A$. Write $a_U,b_U$
for the two conditional means at fixed field. Then

$$
 \begin{aligned}
 |\operatorname{Cov}_{\rm g}(a_U,b_U)|
 &\le\sqrt{\operatorname{Var}_{s,t} A\,
                    \operatorname{Var}_{s,t}S}+\operatorname{Var}_{s,t} A,\\
 \mathbb E_{s,t}|\operatorname{Cov}_U(A,B)|&\le2 a_{s,t}.
 \end{aligned}
$$

The first follows by substituting $b_U=(a_U+b_U)-a_U$
and using total variance twice. The second is mass-mark
(5). Cauchy–Schwarz in $dt/t$ thus bounds the integral
of the sum on the ray by
$\sqrt{C R I(y)M}+(R+2)I(y)$. Use (4) and integrate
$dy/y$ from one to $Y$. By $s=yt$ this is exactly
the region in (5).

In particular take any $0<\theta<1$ and
$Y=\delta^{-\theta/R}$, which tends to infinity.
The absolute bound in (5) is at most
$C_r M\delta^{(1-\theta)/2}$. On the same region
the **signed** integral equals $I(1)-I(Y)$ by
mass-mark (2), and its modulus is at most
$C_r L\delta^{1-\theta}$. Consequently the original
terminal normalization obeys

$$
 \left|\log\frac{H_b(1,0)}{Z_0}
     +\int_0^{1/Y}\frac{dt}{t}
                   \int_{Yt}^{1}\operatorname{Cov}_{s,t}(A,B)
                                      \,\frac{ds}{s}\right|
               = I(Y)\le C_r L\delta^{1-\theta}.                    \tag{6}
$$

The exact scalar for the top is still $s_b^{r/2}$
multiplying $H_b(1,0)$, with $s_b=(1+b^{-1})/2$.
The new bounds are small compared with the pressure
error scale $M$. They need not be bounded in physical
vacuum units. In particular the unrestricted tail of
(5) and the order-one top ratio are unresolved.

[Exact tests](check_overlap_susceptibility_gain_dec13.py)
check the conditional fraction, tilted derivative and
variance algebra and the ratio integration constants.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
