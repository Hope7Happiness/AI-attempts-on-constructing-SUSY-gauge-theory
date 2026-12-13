# Removing the negative response below a moving complementary mass

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **a6bd444ca3bf59537b5a3920684ddb84b9fa277e**.

## 1. The full negative part at complementary mean below one

Keep the [mass pressure and area (1)–(4)](overlap_response_area_dec13.md)
**5a593b80b9fe02eac7a2d5f97d40ba3247a0db12**.
The thermal adjoint half overlap has periodic links and
space, antiperiodic time spin, positive Berezin exponent
and the original smooth gauge collar. Use $N=32b$,
$b=3^j\ge3$, $\beta/\log N$ in a compact positive
interval, $R=6\cdot32^4$, $x_b=2/(b+1)$,
$s_b=(1+b^{-1})/2$. In the original transported terminal
and complementary masses $x_b s,x_b t$ put

$$
 f=\log\frac{H_b(s,t)}{Z_0},\qquad
 f_0(s)=\log\frac{H_b(s,0)}{Z_0},\qquad L=f_0(1),\qquad
       a=\mathbb E_{s,t} A,\quad c=\mathbb E_{s,t} B .
$$

These are the full exponent counts $A,B$ after gauge
integration, with $0\le A\le R$, $B\ge0$, $A+B$ even.
Write $C=\operatorname{Cov}_{s,t}(A,B)$,
$C_-=\max(-C,0)$, and $G_-$ for the negative part
of the covariance of conditional means. The nonnegative
$W_+$ is the sum of the matching-chirality terminal to
complementary cross weights, with the tilted gauge
expectation included. Thus $W_++G_-$ counts both
negative contributions before cancellation.
All double integrals below use $ds/s$ and $dt/t$
on the indicated subsets of $0<s,t\le1$.

For each $s$ use any upper complementary argument
$T(s)>0$ at most one, measurable in $s$, with
$c(s,T(s))\le1$. Then

$$
 \boxed{\displaystyle
  \int_0^{T(s)} C_-\,\frac{dt}{t}
       \le s f_0'(s)\Pr_{s,T(s)}(B>0)
       \le s f_0'(s)c(s,T(s)).}                                     \tag{1}
$$

Indeed $c$ is increasing in $t$ and
$C=\mathbb E_{s,t}[A(B-c)]$. At $c\le1$ only $B=0$
can contribute negatively. The conditional law
given $B=0$ is exactly the law at $(s,0)$. Therefore

$$
 \begin{aligned}
 C_-&\le s f_0'(s)c\,\Pr_{s,t}(B=0),\\
 c\,\Pr_{s,t}(B=0)&=-t\partial_t
                   \frac{H_b(s,0)}{H_b(s,t)} .
 \end{aligned}
$$

Integrating gives (1). There is no factor from the
number of monomials.

For $0<\lambda<1$ let $\mathcal D_\lambda$ be the region
$c\le\lambda$. At every $s$ it extends up to the unique
solution $t_\lambda(s)$ of $c=\lambda$, by
[fixed complement (4) and §3](overlap_fixed_complement_dec13.md)
**1adbec367f964786ffc487a36fb5c5c07582f67e**.
The strictly positive variance and lower bound at one
used there hold for the whole range $0<\lambda<1$
at sufficiently large $N$. Integrating (1) in $ds/s$
gives

$$
        \iint_{\mathcal D_\lambda} C_-\le\lambda L .                 \tag{2}
$$

Thus even without knowing $L$ this part can be absorbed.
In fact [the original triangle identity (3)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**
with $I(1)=\int_0^1\mathbb E_{t,t} A\,dt/t$ gives

$$
   (1-\lambda)L
         \le I(1)+\iint_{\{t\le s,\ c>\lambda\}} C_- .
$$

The exact terminal top in vacuum units is $s_b^R e^L$.

## 2. Absolute gauge and fermion losses on the moving region

For $0<\lambda<1$ one has

$$
 \boxed{\displaystyle
  \iint_{\mathcal D_\lambda}(W_++G_-)
    \le\frac{3\lambda}2 L
       +\frac{\lambda}2
          \left[1+\log(2/\lambda)-\log(1-\lambda)\right].}            \tag{3}
$$

For the fraction of means $z=a/(a+c)$, integrality
and even parity imply

$$
     a+c\ge 2(1-e^{-f}),\qquad
     1-z\le\frac{c}{2(1-e^{-f})} .
$$

Here $e^{-f}$ is the probability of zero total count.
Also $\Pr(B=0)\ge1-\lambda$ on the indicated region,
so $f\le L-\log(1-\lambda)$. By the area formula
the integral of $J=\operatorname{Var}((1-z)A-zB)$
is bounded by the area in $(f,z)$. Up to $f=\lambda/2$
use the whole width one. From $\lambda/2$ to
$F=L-\log(1-\lambda)>\lambda/2$ the area is at most

$$
   \frac{\lambda}{2}\int_{\lambda/2}^F\frac{df}{1-e^{-f}}
      =\frac{\lambda}{2}\log\frac{e^F-1}{e^{\lambda/2}-1}
      \le\frac{\lambda}{2}[F+\log(2/\lambda)] .
$$

Since $W_++G_-\le C_-+J$, (2) proves (3).
At fixed $\lambda<2/3$ even this separated upper
estimate has coefficient of $L$ strictly below one.

## 3. A region with absolute cutoff-independent cost

One can use only positive masses to specify a varying
threshold with no $L$ on the right. Take the
[homogeneous calibration (1)–(4)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**.
It fixes $m_0=x_b u$ by mean total one and gives
$Z_0\le Z_{m_0}=H_b(u,u)\le2Z_0$. Define

$$
   g=\log\frac{2H_b(s,t)}{Z_{m_0}},\qquad
    \mathcal E_\lambda=\{c(1+g)^2\le\lambda\}.
$$

Here $f\le g\le f+\log 2$. The region is again an
interval in $t$ at each $s$ by strict monotonicity.
All its inputs can be read at homogeneous masses
$x_b t$ and $m_0$, since
$H_b(s,t)=Z_{x_b t}\mathbb E_{t,t}[(s/t)^A]$
and the complementary mean uses the same tilt.

Uniformly in the cutoff and $0<\lambda<1$,

$$
 \boxed{\begin{aligned}
     \iint_{\mathcal E_\lambda} C_-&\le \lambda,\\
     \iint_{\mathcal E_\lambda}(W_++G_-)
          &\le\frac{\lambda}2[3+\log(1+2/\lambda)] .
 \end{aligned}}                                                       \tag{4}
$$

Indeed on the upper boundary
$c\le\lambda/(1+f_0(s))^2$. Integrating (1) now
costs at most $\lambda\int_0^L(1+h)^{-2}dh\le\lambda$.
The width in $z$ is bounded by one and also by

$$
    \frac{\lambda}{2(1-e^{-f})(1+f)^2}
                  \le\frac{\lambda}{2 f(1+f)}
$$

using $e^f\ge1+f$. Thus the area is at most

$$
    \frac{\lambda}2+
        \frac{\lambda}2\int_{\lambda/2}^\infty
                                  \frac{df}{f(1+f)}
      =\frac{\lambda}2[1+\log(1+2/\lambda)] .
$$

This proves (4) in the full two-mass law. It applies also
with the conditional negative part taken at each field
before gauge integration in place of $W_+$. The estimate
uses no common lower bound for all the masses in the
moving boundary and no bound on the terminal top.

For example $\mathcal E_\lambda$ includes every point
with $t\partial_t H_b(s,t)\le\lambda Z_0/4$, since for
$f\ge0$ one has $(1+g)^2e^{-f}\le(2+f)^2 e^{-f}\le4$.
In particular it includes all $s\le u$, $t\le\lambda u/8$.
Indeed in the first moment at $(u,u)$ the powers of $t$
are at least one, and its undivided value is at most
$H_b(u,u)\le2Z_0$.

The fixed and moving thresholds control negative
contributions, the sign increasing $L$ in the triangle.
They do not give an absolute bound for the positive
response on those regions. They leave open the diagonal
term and the response above the moving boundary at
intermediate mass ratios.

[Exact checks](check_overlap_moving_complement_dec13.py)
test the vacuum-boundary derivative, the area width,
the sign restriction and the homogeneous inclusion.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
