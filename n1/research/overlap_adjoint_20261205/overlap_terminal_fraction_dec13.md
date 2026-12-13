# Recovering the terminal logarithm from positive masses at fixed fraction of the mean

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **a6bd444ca3bf59537b5a3920684ddb84b9fa277e**.

## 1. A unique positive mass for every terminal argument

Keep the [area coordinates (1)–(3)](overlap_response_area_dec13.md)
**5a593b80b9fe02eac7a2d5f97d40ba3247a0db12**,
$N=32b$, $b=3^j\ge3$, $\beta/\log N$ in a compact
positive interval, original thermal adjoint half overlap
with positive exponent, smooth gauge collar, periodic
links and space and antiperiodic time spin. Use the
actual transported projection with rank $2R=12\cdot32^4$,
$x_b=2/(b+1)$, $s_b=(1+b^{-1})/2$.
The full nonnegative mass polynomial $H_b(s,t)$
has terminal and complementary arguments $x_b s,x_b t$.
Its respective counts $0\le A\le R$, $B\ge0$ have
even total. Use the complete gauge and monomial means
$a=\mathbb E_{s,t}A$, $c=\mathbb E_{s,t}B$ and put

$$
 \begin{aligned}
  z&=\frac a{a+c},\qquad
  J=\operatorname{Var}_{s,t}((1-z)A-z B),\\
  f&=\log\frac{H_b(s,t)}{Z_0},\qquad
  L_0=\log\frac{H_b(1,0)}{Z_0},\qquad Z_0=H_b(0,0).
 \end{aligned}
$$

The normalization needed for [the complete terminal
source algebra](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**
is $s_b^R e^{L_0}$. For $0<\xi<1$ prescribe

$$
           z=1-\xi/R,\qquad 0<s\le1 .                               \tag{1}
$$

For all sufficiently large $N$, simultaneously for
all such $\xi,s$, this equation has a unique solution
$t=t(s)$ with $0<t<s$. All its inputs use positive
masses. In fact the means are ratios of expectations
under the homogeneous law at $x_b t$ with common
weight $(s/t)^A$, of degree at most $R$ in the ratio.

To prove the assertion use $z_*=1-\xi/R$ and
$D_*=(1-z_*)A-z_*B$. At every $B\ge1$ one has
$A\le(R-1)B$, since $B=1$ forces $A$ odd, and
$R\le2(R-1)$. Therefore

$$
               (1-\xi)B\le-D_*\le z_* B\qquad (B>0).                 \tag{2}
$$

At $B=0$ the score $D_*=(\xi/R)A$ lies in $[0,\xi]$.
The equation is the vanishing of the **undivided**
mean of $D_*$. Its positive terms occur at $B=0$
with $A\ge2$ and have a strictly positive sum by
the three support points in [fixed complement §3](overlap_fixed_complement_dec13.md)
**1adbec367f964786ffc487a36fb5c5c07582f67e**.
The magnitude of the negative sum is strictly increasing
in $t>0$ from zero. At $t=s$,
[susceptibility gain (1)](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**
averaged over the total count gives
$z(s,s)\le C_r 32^4\beta^{-1/220}(\log\beta)^4<1/2$
eventually, uniformly in $s$. Since $z_*\ge1/2$ this
proves existence and uniqueness. The nonzero derivative
gives smooth dependence at positive arguments. In
particular $t(s)\to0$ as $s\downarrow0$.

## 2. A nonnegative one-dimensional integral in vacuum units

On the solution curve, with $z=z_*$ fixed, set

$$
  \mathcal I_\xi=
  \int_0^1\frac{(a+c)J}{\mathbb E_{s,t(s)}[-BD_*]}\,
                                     \frac{ds}{s}.
$$

Then

$$
 \boxed{\begin{aligned}
  0&\le\mathcal I_\xi-L_0\le-\log(1-\xi),\\
  1-\xi&\le
     \frac{J}{\mathbb E_{s,t(s)}[-BD_*]}\le z_*+\xi .
 \end{aligned}}                                                       \tag{3}
$$

In particular $\xi$ can be taken to zero with an
absolute error independent of $L_0,N$.
At any one fixed $\xi$ uniform terminal normalization
is equivalent to a uniform bound for

$$
                 \int_0^1(a+c)(s,t(s))\,\frac{ds}{s}.
$$

The integrand in this last test is at most $R/z_*$
and involves first moments only. At no point is a
gauge configuration selected or a vacuum cofactor
divided by a vanishing vacuum weight.

For the proof work in $x=\log s$, $y=\log t$.
At (1), $\mathbb E D_*=0$, so
$z_y=\mathbb E[B D_*]/(a+c)<0$ by (2).
Using the identity $c z_x-a z_y=J$ from the area
calculation gives

$$
      \frac{df}{dx}\bigg|_{z=z_*}
        =a-c\,\frac{z_x}{z_y}
        =\frac{(a+c)J}{\mathbb E[-BD_*]}>0 .
$$

The lower endpoint gives $f=0$ by continuity.
At any point of the curve, if $p=\Pr(B=0)$,
the positive sum of $D_*$ is at most $\xi p$ and
the magnitude of the negative sum at least
$(1-\xi)(1-p)$. Equality of those sums yields
$p\ge1-\xi$. Since $p=H_b(s,0)/H_b(s,t(s))$,

$$
        \mathcal I_\xi=f(1,t(1))=L_0-\log p(1).
$$

This proves the absolute error. For the second line
of (3), on $B>0$ one has
$(1-\xi)(-B D_*)\le D_*^2\le z_*(-B D_*)$.
On $B=0$ the second moment costs at most $\xi$
times the positive first moment. That moment equals
$\mathbb E[-D_*\,\mathbf1_{\{B>0\}}]\le\mathbb E[-BD_*]$.
Since $J=\mathbb E D_*^2$, this proves both bounds.

The mass curve itself has controlled logarithmic slope,

$$
          2-R\le\frac{d\log t(s)}{d\log s}\le R .                    \tag{4}
$$

Differentiate the equality of positive and negative
sums from §1. Divide by their common value. The result
is the difference of their two weighted means of $A$,
positive side first, divided by the negative side's
weighted mean of $B$. On the positive side $2\le A\le R$.
On the negative side $0\le A\le R$ and $B\ge1$.
This proves (4). After eliminating $J$ the first-moment
test can thus be used even when a bound on the second
moment of $B$ is unavailable.

## 3. A two-dimensional version with one variance

On $\mathcal T=\{0<t\le s\le1\}$, for $0<\xi\le1$,

$$
 \boxed{\displaystyle
  0\le\frac{R}{\xi}\iint_{\substack{\mathcal T\\z>1-\xi/R}}
          J\,\frac{ds}{s}\frac{dt}{t}-L_0
      \le 1+\frac{1-\xi}{\xi}\log(1-\xi)\le\xi.}                    \tag{5}
$$

At $\xi=1$ the product with the logarithm means its
continuous limit zero. In the area coordinates, every
fraction $z=1-v/R$ with $0<v<\xi$ sweeps the interval
from zero to $\mathcal I_v$ by strict increase in §2.
Thus the normalized integral equals
$\xi^{-1}\int_0^\xi\mathcal I_v\,dv$.
Integrate the absolute error in (3) and use
$\log(1-\xi)\le-\xi$. This proves (5).
For example the width $1/R$ gives error at most one,
without taking a limit or using the pressure as a
multiplicative cost.

The constants in (3)–(5) control reconstruction.
They do not assert boundedness of the test integral
or that a small homogeneous pressure error implies a
small error for these differently tilted expectations.

[Exact checks](check_overlap_terminal_fraction_dec13.py)
test the fraction, graph derivative, parity gap,
endpoint error and direction of the mass curve.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
