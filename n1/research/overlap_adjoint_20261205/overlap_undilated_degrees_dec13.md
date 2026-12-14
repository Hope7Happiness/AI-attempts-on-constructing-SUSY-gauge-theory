# Restoring an overlap degree at its original low mass argument

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

## 1. The number of low pairs in a degree

Keep [complex high modes (1)–(4)](overlap_complex_high_modes_dec13.md)
**f5c19c9ef952e0bb5233e985da59fb36862a0991** and [saturated rows (1)](overlap_saturated_rows_dec13.md)
**f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1**. Use the thermal adjoint
half overlap $D$, $N=32\cdot3^i$, periodic gauge
and spatial spin, antiperiodic time, positive
Majorana exponent, original doubled auxiliary
division and smooth collar $d\mu_\beta$. At
ternary width $b\le N/32$ use the $2R$ prescribed
rows $Q$, $s_b=(1+b^{-1})/2$, $x_b=2/(b+1)$
and split at $0<h\le1$.

At fixed links set $2r=\dim\ker D$. Take the
degree $2a$ of the ordinary full and low sources
$F,F_h$ with the same high vacuum product and
contact. Denote the Hilbert norm in units
$s_b^a\sqrt{\binom R a}$ by $N_a$.
If the image of $\ker D$ under $Q$ has dimension
less than $2r$, or $a<r$, both degrees vanish.
At $a=r$ they coincide. Otherwise assume full
image rank and $r<a\le R$. Put $n=R-r$, $m=a-r$.
Let $\ell_i^2$ be the eigenvalues of $L^\dagger L$
once per pair, where $L,E$ are the compressed
low and high matrices including $x_b$.

For the elementary symmetric polynomials $e_j$
on these $n$ coordinates introduce the polynomial

$$
 \begin{aligned}
  \Phi(y)&= e_m(1+y\ell_1^2,\ldots,1+y\ell_n^2)\\
         &=\sum_{\substack{0\le j\le m\\{\rm low\ pair\ counts}}}
                       \binom{n-j}{m-j}e_j(\ell^2)y^j .
 \end{aligned}                                                        \tag{1}
$$

Each prescribed set of $j$ low factors extends
to $\binom{n-j}{m-j}$ choices of $m$ slots.
Divide the coefficients by $\Phi(1)>0$ to obtain
a probability on $j$. Its mean
$M_a=\Phi'(1)/\Phi(1)$ counts unforced low pairs
in this squared norm. In particular $0\le M_a\le m$.
The following expression uses only the original
positive mass coefficients $u_{i,h}$ of
$p_h(t x_b)=\sum_{i\ {\rm mass\ orders}}u_{i,h}t^{2i}$,

$$
 M_a=
 \frac{\displaystyle
      \sum_{i,k\ {\rm mass\ orders}}
               (i+k-r)D_{i+k}(a)u_{i,h}u_{k,h}}
      {\displaystyle
      \sum_{i,k\ {\rm mass\ orders}}
                       D_{i+k}(a)u_{i,h}u_{k,h}},
 \qquad D_j(a)=\binom a j/\binom R j.                               \tag{2}
$$

Here $0\le i,k\le R/2$ and $\binom a j=0$ for
$j>a$. Indeed use $\sqrt t$ on the doubled odd
argument of the low source, leaving the contact
unchanged. The ratio of its squared norm to the
original low squared norm is
$t^{2r}\Phi(t^2)/\Phi(1)$ by saturated rows (1).
By [ordinary degrees (1)](overlap_ordinary_degrees_dec13.md)
**267cf8fcbc8ae51faf3076381eb5244caede2cf7**
the same ratio weights the terms in the denominator
of (2) by $t^{2i+2k}$. Differentiate in $t^2$ at one.
This uses a positive degree norm even if $p_0=0$.

## 2. A product on the same field

Let $g(u)=\prod_{i\ {\rm pairs}}(u+\ell_i^2)$.
The coefficient of $v^{n-m}$ in $g(u+v)$ gives

$$
      \Phi(y)=y^m g^{(n-m)}(1/y)/(n-m)! .
$$

The derivative has only real nonpositive roots by
Rolle's theorem including repeated roots. Writing
them as $-\theta_i$, $1\le i\le m$, gives

$$
 \frac{\Phi(y)}{\Phi(1)}
     =\prod_{\substack{1\le i\le m\\{\rm derivative\ roots}}}
               \frac{1+y\theta_i}{1+\theta_i},\qquad
 M_a=\sum_{\substack{1\le i\le m\\{\rm derivative\ roots}}}
                     \frac{\theta_i}{1+\theta_i}.
$$

The low count thus has the law of a sum of independent
zero-one variables on this fixed field. For $\delta>0$,

$$
 \frac{\Phi(1+\delta)}{\Phi(1)}\le e^{\delta M_a},\qquad
 \frac{\Phi(1/(1+\delta))}{\Phi(1)}\ge e^{-\delta M_a}.               \tag{3}
$$

Use $\log(1+x)\le x$ for the first estimate and
Jensen's inequality on $(1+\delta)^{-j}$ for the second.

## 3. Comparison at the undilated argument

Put
$c=(a-r)\operatorname{Tr}(E^\dagger E)/(4(R-r))$.
On the stated field and degree,

$$
 \boxed{\begin{aligned}
   -\sqrt{2 c M_a}
       &\le \log\frac{N_a(F)}{N_a(F_h)}
                        \le c+\sqrt{2 c M_a},\\
   N_a(F-F_h)&\le \sqrt{2 e c(1+M_a)}
                 \exp\!\left(\tfrac12+c(1+M_a)\right)N_a(F_h).
 \end{aligned}}                                                       \tag{4}
$$

Indeed complex high modes (1) gives the upper
bound with $c+c/\delta+\delta M_a/2$ by (3).
For the lower bound apply that result to the
scaled full centered matrix $(L+E)/d$ and the
increment $-E/d$, where $d=\sqrt{1+\delta}$.
For this application scale **both** doubled
arguments by $1/\sqrt d$ and leave the contact
and high vacuum fixed. The full matrix on the
right is restored to its original size. Thus

$$
     N_a(F_h(1/d))\le e^{c/\delta}d^{-r}N_a(F).
$$

The left side is
$d^{-r}\sqrt{\Phi(1/(1+\delta))/\Phi(1)}N_a(F_h)$.
Use (3) and minimize $c/\delta+\delta M_a/2$
over $\delta>0$, with the endpoint infimum if
$cM_a=0$. The norms inside the logarithm are
positive by saturation and anti-Hermiticity.
For the vector error use complex high modes (1)
with $\delta=1/M_a$, taking $\delta\to\infty$
at $M_a=0$. This yields (4).

## 4. A criterion in the low probability

Fix a degree with positive low integral and
write $\mathbb E_{a,h}$ for expectation at density
$N_a(F_h)/\int N_a(F_h)\,d\mu_\beta$ against
$d\mu_\beta$. Use $c=M_a=0$ at $a=r$ or zero
norm. For the massless partition $Z_0$ let
$\mathcal N_a(F_h)=\int N_a(F_h)\,d\mu_\beta/Z_0$,
and likewise for the other sources. Then

$$
 \boxed{\displaystyle
  \frac{\mathcal N_a(F-F_h)}{\mathcal N_a(F_h)}
      \le e\sqrt{\mathbb E_{a,h}
                 [\exp(4c(1+M_a))-1]} .}                            \tag{5}
$$

Indeed by Cauchy–Schwarz the squared ratio is at
most $e^2\mathbb E_{a,h}[2X\exp(2X)]$ for $X=c(1+M_a)$.
Use $2X\exp(2X)\le\exp(4X)-1$ at $X\ge0$.
Thus convergence of this single exponential
moment to one suffices for relative norm convergence,
and bounded $\mathcal N_a(F_h)$ then gives absolute
convergence in massless units. The degree norm
itself and the expectation in (5) are at the
original mass argument. For example the condition
holds if $a x_b^2(h^{-2}-1)\to0$ and $M_a$ has a
bounded exponential moment at some fixed positive
argument in this probability. Indeed
$4c\le2a x_b^2(h^{-2}-1)$ by compression and
convexity interpolates the moment to zero argument.

The fieldwise product in §2 does not imply
independence after gauge integration. Neither a
uniform low moment nor a bound on the physical
low integral is assumed in the proof.

[Exact checks](check_overlap_undilated_degrees_dec13.py)
test the derivative polynomial, the two count
formulas with saturated sectors and the moment
bounds before exponentiation.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
