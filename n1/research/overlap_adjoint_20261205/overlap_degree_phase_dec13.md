# Phase stability in each ordinary overlap degree

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

## 1. The relative vector in a prescribed degree

Use [weighted phase §§1–4](overlap_weighted_phase_dec13.md)
**ffd95467b92ed25d5cc8d2b91951e63679ef0f14** at unit site weights
and [saturated rows (1)](overlap_saturated_rows_dec13.md)
**f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1**. Keep the full thermal
adjoint half overlap $D$, $N=32\cdot3^i$, periodic
gauge and spatial spin, antiperiodic time spin,
original smooth gauge collar, positive Majorana
exponent and auxiliary division. Let $2R$ be the
number of prescribed tested coordinates of $Q$
at width $b\le N/32$, $x_b=2/(b+1)$, $0<h\le1$,
and $F(t)$ the low polynomial with the high
quadratic restored to fraction $t$, $0\le t\le1$.
The contact with $s_b=(1+b^{-1})/2$ and the
complete vacuum product are retained.

Fix $0\le a\le R$. Use the Hilbert coefficient
norm $\|\cdot\|_1$ and put

$$
          u_a(t)=\frac{[F(t)]_{2a}}{\|[F(t)]_{2a}\|_1}
$$

when nonzero, zero otherwise. The numerator
denotes the degree $2a$ exterior vector. At every
field the zero case is independent of $t$.
It applies at deficient kernel image rank, or
at $a<r$ where $2r=\dim\ker D$. At full image
rank and $r\le a\le R$ the vector is nonzero
by saturated rows (1), since $1+L+tE$ has every
singular value at least one. Here $L,E$ are its
low and high matrices compressed to $(Q\ker D)^\perp$,
including the factor $x_b$. At $a=r,R$ the unit
vector does not move. For $r<a<R$,

$$
 \boxed{\displaystyle
    \|u_a(1)-u_a(0)\|_1
      \le \sqrt{\frac{a-r}{2(R-r)}}\|E\|_{\rm HS}
      \le x_b\sqrt{a(h^{-2}-1)} .}                                   \tag{1}
$$

The last estimate uses the squared Hilbert–Schmidt
bound of [quadratic restoration §1](overlap_quadratic_restoration_dec13.md)
**3884d7539f9c773d7aea2d245f5d59cf9ec483e9**. Every common positive site weight
gives the same unit vector in a given degree.
The full-exterior estimate alone does not imply
(1), since a particular degree may have small
relative norm. Here no dilated argument or
low-count moment enters.

## 2. The exact tangent at fixed degree

Write $n=R-r$, $m=a-r$. By the kernel calculation
the fixed image drops out of the speed. On the
complement the unit vector comes from degree $2m$
of a skew Gaussian with matrix $(1+L+tE)C^{-1}$
for the compressed charge $C$. We have divided
the degree by the common positive $s_b^m$.
By weighted phase §4 its inner product with the
unnormalized derivative before unit normalization
is real. Thus the squared speed is the squared
relative derivative norm minus the squared
modulus of the relative parallel term.

At the point of differentiation only, apply a
fixed unitary skew congruence to put that matrix
in positive pairs of sizes $d_i\ge1$. Put
$w_i=d_i^2$ for $1\le i\le n$. Use $B$ for the
matrix of $E C^{-1}$ under this same congruence
and $b_i$ for its upper entry in pair $i$.
For $i<j$ let $B_{ij}$ be its two by two block
with rows in $i$ and columns in $j$. Choose a
size-$m$ subset $S$ of the pairs with probability
$\prod_{i\in S}w_i/e_m(w)$ where $e_m$ is the
elementary symmetric polynomial, taken zero at
negative orders and at orders exceeding the list
length. Then

$$
 \boxed{\begin{aligned}
   \|u_a'(t)\|_1^2
    ={}&\operatorname{Var}\!\left(
                   \sum_{i\in S\ {\rm pairs}} b_i/d_i\right)\\
      &+\sum_{i<j\ {\rm pairs}}
          \|B_{ij}\|_{\rm HS}^2
          \frac{e_{m-1}(w_{\widehat i,\widehat j})}{e_m(w)} .
 \end{aligned}}                                                       \tag{2}
$$

The hats remove the two indicated pairs. Variance
means the expected squared modulus after subtracting
the mean. Indeed a coefficient on $m$ complete pairs
is their product of $d_i$. Its derivative there is
that coefficient times the sum in (2). Only these
coefficients contribute to the parallel inner
product. Every other nonzero derivative has exactly
two single slots, in distinct pairs $i,j$, with
$m-1$ complete pairs elsewhere. The entry of
$B_{ij}$ is then fixed up to the exterior order
sign. Squaring and summing proves (2). At $m=0,n$
both contributions vanish, also when $n=0$.

## 3. A variance bound without a dimension loss

For $1\le m<n$ write $p_i=\Pr(i\in S)$.
For arbitrary complex coefficients $v_i$,

$$
           \operatorname{Var}\!\left(\sum_{i\in S\ {\rm pairs}}v_i\right)
                      \le\sum_{i\ {\rm pairs}} p_i |v_i|^2.          \tag{3}
$$

We give the calculation. For any real list $y$
the polynomial $e_m(y+zw)$ in $z$ has real roots
only. Indeed when $\operatorname{Im}z>0$ the roots
in $u$ of $\prod_{i\ {\rm pairs}}(u+y_i+z w_i)$
are strictly below the real axis. Every derivative
of positive degree in $u$ has the same property,
since the logarithmic derivative has negative
imaginary part in the closed upper half plane
by partial fractions. The derivative of order
$n-m$ at zero is $(n-m)!\,e_m(y+zw)$ and cannot
vanish there. Conjugation proves the assertion.
By reciprocation $e_m(w+t y)$ also has only
real roots, allowing degree loss. Since it is
positive at $t=0$, the second logarithmic
derivative there is nonpositive by factoring
into linear terms.

For real $v$ take $y_i=w_i v_i$. Dividing the
polynomial by $e_m(w)$ gives the expectation of
$\prod_{i\in S}(1+t v_i)$. The second logarithmic
derivative at zero is exactly the variance on
the left of (3) minus its right side. Apply the
real result separately to real and imaginary
parts to obtain (3).

Furthermore

$$
 \frac{e_{m-1}(w_{\widehat i,\widehat j})}{e_m(w)}
    \le\frac{p_i}{w_i}
     =\frac{e_{m-1}(w_{\widehat i})}{e_m(w)}
    \le\frac1{w_i+(n-m)/m}\le\frac mn .
$$

Indeed adding one unused pair within the list
without $i$ costs at least $n-m$ in total weight
on every size-$(m-1)$ product and counts each
size-$m$ product $m$ times. Insert these bounds
in (2) with $v_i=b_i/d_i$. Skewness gives

$$
 \|u_a'(t)\|_1^2\le\frac mn\left(
       \sum_{i\ {\rm pairs}}|b_i|^2+
       \sum_{i<j\ {\rm pairs}}\|B_{ij}\|_{\rm HS}^2\right)
           =\frac{m}{2n}\|E\|_{\rm HS}^2.
$$

Integration proves (1).

## 4. Separating the change in size

Let $N_a$ use the contact divisor
$s_b^a\sqrt{\binom R a}$. Without any sign or
phase optimization,

$$
 \begin{aligned}
 N_a(F-F_h)^2
    ={}&[N_a(F)-N_a(F_h)]^2\\
       &+N_a(F)N_a(F_h)\|u_a(1)-u_a(0)\|_1^2 .
 \end{aligned}                                                       \tag{4}
$$

Use $F=F(1)$, $F_h=F(0)$ and expand the norm.
Write $\mathcal N_a$ for the integral of $N_a$
against $d\mu_\beta/Z_0$ at the original massless
partition $Z_0$. Thus

$$
 0\le \mathcal N_a(F-F_h)
       -\frac1{Z_0}\int |N_a(F)-N_a(F_h)|\,d\mu_\beta
   \le x_b\sqrt{a(h^{-2}-1)\mathcal N_a(F)\mathcal N_a(F_h)}
$$

by (1) and Cauchy–Schwarz. At bounded integrals
of both sizes and $a x_b^2(h^{-2}-1)\to0$, absolute
convergence of the exterior difference is equivalent
to convergence in integrated absolute size difference.
The latter requires control before integrating the
two sizes separately. At the top this is the exact
absolute difference of the scalar insertions.

[Exact checks](check_overlap_degree_phase_dec13.py)
test the fixed-degree tangents, complex subset
variance, both inclusions, and the zero endpoint speeds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
