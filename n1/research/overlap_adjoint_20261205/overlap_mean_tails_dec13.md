# Localization of a pressure-size response to bounded nonzero mean counts

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **a6bd444ca3bf59537b5a3920684ddb84b9fa277e**.

## 1. The two tails of the complementary mean

Use the [full mass triangle (1)–(5)](overlap_full_triangle_dec13.md)
**375f272a7ec3f204a90e17d1b9d1e003fd9f6ebc**
and [area formula (1)–(3)](overlap_response_area_dec13.md)
**5a593b80b9fe02eac7a2d5f97d40ba3247a0db12**.
Keep the complete thermal adjoint half overlap, smooth
gauge collar, positive Majorana exponent, periodic
links and spatial spin, antiperiodic time spin,
$N=32b$, $b=3^j\ge3$, $\beta/\log N$ in a compact
positive interval. The original transported terminal
rank is $2R=12\cdot32^4$. Use the two masses $x_b s,x_b t$,
$x_b=2/(b+1)$, on and off the projection. Put

$$
 \begin{aligned}
 \mathcal T&=\{0<t\le s\le1\},\qquad
 f=\log(H_b(s,t)/Z_0),\qquad L=\log(Z_{x_b}/Z_0),\\
 a&=\mathbb E_{s,t} A,\qquad c=\mathbb E_{s,t} B,\qquad
 z=\frac{a}{a+c},\qquad
 J=\operatorname{Var}_{s,t}((1-z)A-z B).
 \end{aligned}
$$

Here $A,B$ are the terminal and complementary counts
and $I(1)=\int_0^1 a(t,t)\,dt/t$. The signed
covariance is $C=G+W_--W_+$, with $G$ the covariance
of the fixed-field means and $W_\pm$ the averaged
nonnegative sums over the two types of cross pairs.
Use $ds/s$ and $dt/t$ in double integrals.

For any $0<\lambda<1$ put $h=-\log(1-\lambda)$.
Write $\log_+ y=\max(0,\log y)$ for $y>0$. Then

$$
 \boxed{\displaystyle
 \iint_{\mathcal T,\ c\le\lambda} (|G|+W_++W_-)
 \ \le\ \frac{(R+1)h}{2}
               \left[1+\log_+\frac{e^L-1}{h}\right].}               \tag{1}
$$

Indeed the two terms of $G$ before subtraction belong
to $[0,R c]$. The sum of the cross weights at fixed
links is at most the mean number of complementary
mismatches by [the occupation bound §1](overlap_separate_tail_dec13.md)
**64e00d9cb4c1fb57081b515068e503d7b33caff8**.
Hence the integrand is at most $(R+1)c$.

For fixed $s$ the selected $t$ form an interval
from zero to some $T\le s$ by monotonicity of $c$.
At the upper end $\Pr(B=0)\ge1-\lambda$, so

$$
 \int_0^T c\,\frac{dt}{t}=\log[H_b(s,T)/H_b(s,0)]
                \le\min\{h,s^2(e^L-1)\}.
$$

For the second bound use the nonnegative monomials
of positive total degree, all at least two, and
$H_b(s,0)\ge Z_0$. Integrate the minimum against
$ds/s$ by splitting at $s^2=h/(e^L-1)$ if this
number is below one. This proves (1), including
both signs on the whole moving region. Unlike the
[negative-part absorption (2)](overlap_moving_complement_dec13.md)
**d7e08c74253ebcc4eee27728598d2e889fccb28c**,
the pressure here is the homogeneous one and can be
large even for bounded terminal normalization.

At the other end, for $0<\epsilon<1$,

$$
 \boxed{\displaystyle
  \iint_{\mathcal T,\ z\le\epsilon} (|G|+W_++W_-)
  \le\frac{\sqrt{\epsilon L[L-I(1)]}+\epsilon[L-I(1)]}
              {1-\epsilon}.}                                        \tag{2}
$$

This includes the entire region $c\ge R(1-\epsilon)/\epsilon$.
To see this, first prove the pointwise inequality

$$
 (1-z)(|G|+W_++W_-)
       \le\sqrt{J\operatorname{Var}_{s,t}B}
                                  +z\operatorname{Var}_{s,t} B .     \tag{3}
$$

With $a_U,b_U$ the fixed-field means, the gauge
contribution follows by adding and subtracting
$z\operatorname{Var}_{\rm g} b_U$ in $(1-z)G$ and
applying Cauchy–Schwarz to the covariance of
$(1-z)a_U-z b_U$ with $b_U$. At each field let $v$
denote the unsigned sum of the cross weights.
The variance of $(1-z)A-z B$ there is at least
$(1-2z)^2 v$ by the squared pair differences in area
(3), and the conditional variance of $B$ is at least
$v$. Thus the square root of their product plus
$z\operatorname{Var}_U B$ is at least
$(|1-2z|+z)v\ge(1-z)v$.
Average, use Cauchy–Schwarz, then combine the gauge
and conditional terms using total variance. This proves
(3) without a sign choice on any line pair.

Since $0<f\le L$, the area formula gives
$\iint_{\mathcal T,\ z\le\epsilon} J\le\epsilon L$.
Now $\iint_{\mathcal T}\operatorname{Var}B=L-I(1)$
by full triangle (1). Another application of
Cauchy–Schwarz proves (2).

## 2. Necessary simultaneous restrictions for a large terminal logarithm

Use $0<\alpha\le1$ fixed. Suppose that at arbitrarily
large cutoffs the original terminal logarithm satisfies

$$
                  \log[H_b(1,0)/Z_0]\ge\alpha L .
$$

At each such sufficiently large cutoff define

$$
 \lambda=\frac{\alpha}{32(R+1)},\qquad
 \epsilon=(\alpha/64)^2,\qquad
 \delta=32^4\beta^{-1/220}(\log\beta)^4,\qquad Y=\delta^{-1/(2R)} .
$$

Then at least $\alpha L/2$ of the **full negative part**
$\max(-C,0)$ in logarithmic mass area must occur where
all the following inequalities hold simultaneously,

$$
 \boxed{\begin{aligned}
   &s/t>Y,\qquad t<\exp[-\alpha^2 L/(256R)],\qquad
              \mathbb E_{t,t}(A+B)<256R/\alpha^2,\\
   &\lambda<c<R(1-\epsilon)/\epsilon,\qquad
             \epsilon\lambda/(1-\epsilon)<a\le R .
 \end{aligned}}                                                       \tag{4}
$$

These bounds concern full means, not a restriction
of the measure to bounded counts. No trajectories or
topological sectors have been deleted.

Indeed [susceptibility gain (2), (4), (6)](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**
gives directly on $\mathcal T$ beyond $s/t>Y$,

$$
      -\iint_{\mathcal T,\ s/t>Y} C
       =\log[H_b(1,0)/Z_0]-I(Y),\qquad
              I(Y)\le C_r\sqrt{\delta}\, L\le\alpha L/8
$$

eventually. The ray $s/t=Y$ itself has zero area.
Thus the negative part there costs at least
$7\alpha L/8$. Remove $c\le\lambda$ by (1) at
cost at most $\alpha L/16$ eventually, since
$h\le2\lambda$, $L\to\infty$ and $\lambda$ is fixed.
Remove $z\le\epsilon$ by (2) at cost at most
$\alpha L/16$, since
$(\sqrt{\epsilon}+\epsilon)/(1-\epsilon)\le\alpha/16$.
The two complementary restrictions from full triangle
(4) and (5), one on $t$ and one on the homogeneous
mean, each cost at most $\alpha L/16$ with the
displayed constants. All these costs are bounds on
the absolute integrands. This leaves at least
$5\alpha L/8$. From $z>\epsilon$ and $a\le R$
one gets the two remaining mean bounds. This proves
(4), with room in its stated lower bound.

The actual terminal top has the extra factor
$[(1+b^{-1})/2]^R$ and differs in log by at most
$R\log 2$. The argument shows where any nonvanishing
fraction of the measured mass pressure would have
to be supplied. It does not exclude such a fraction,
nor does excluding it alone prove an order-one top.

[Exact checks](check_overlap_mean_tails_dec13.py)
test the variance inequalities, cut conditions and
simultaneous constants.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
