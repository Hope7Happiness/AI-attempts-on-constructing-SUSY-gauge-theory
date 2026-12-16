# A necessary soft scale and Poisson counts in the full overlap integral

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
task `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at B08.
16 December 2026. Human operator Li Botao (李博滔). Proof and diagnostics
by OpenAI Codex GPT-6 /root/overlap. Input main
`26b129885a391399e506eb9781f6badb5f4d6e26`.

The [thermal logarithm](../../chiral_flow_20261216/thermal/README.md)
in #596 holds on a restricted tube. On the **unrestricted** gauge integral
we prove that the quadratic comparison of that PR diverges at every fixed
positive strength. We determine the logarithm and the finite part of a
smooth portion of it by a quotient of four positive-mass Pfaffians.
We also bound the error made by treating the number of marks in that
portion as Poisson and independent of the remaining marks and gauge field.
No upper bound on the remaining integral is used.

## 1. Unrestricted lower bounds

Use [quadratic (1)](../../chiral_flow_20261216/quadratic.md) throughout.
The thermal adjoint half overlap $D$ has periodic links and spatial spin,
antiperiodic time, the original smooth collar $d\mu_\beta$ and positive
Majorana exponent. Keep $N=32\cdot3^i$, $V=N^4$, $d=1/N$,
$\beta/\log N$ in a fixed compact positive interval.
In [November Overlap.lean, lines 14–20, 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63),
the safe Hermitian Wilson kernel has polarity given by spectral
diagonalization with real signs squaring to one. Multiplication by
chirality gives a unitary $2D-1$, so $D+D^*=2D^*D$ and
$[D+m(1-D)]^*[D+m(1-D)]=D^*D+m^2(1-D^*D)$ at real $m$.
The [collar gap](../../overlap_adjoint_20261205/gauge_weight.md)
and [Majorana and untwisted index inputs](../../overlap_adjoint_20261205/overlap_weighted_marks_dec16.md)
give $3V$ squared singular values $v$ counted once per quartet,
including zeros, and $p_m=\operatorname{Pf}(C[D+m(1-D)])=\prod_v(v+m^2w)$,
$w=1-v$, $Z_0=\int p_0\,d\mu_\beta>0$.

For $y=z^2$ write the quadratic comparison as
$$
 b_v=\frac{d^4w^2}{v+d^2w},\qquad
 P(y)=\prod_v(v+y b_v),\qquad
 \mathcal Q(\sqrt y)=Z_0^{-1}\int P(y)\,d\mu_\beta .
$$
This polynomial continues the product definition to $y\ge0$.
The two real masses of #596 require $0\le y\le1/4$.
Each zero contributes $yd^2$ without division. Let
$u_0=\sqrt{\log\beta/\beta}$ and $\sigma=1/[\beta(\log\beta)^2]$.
For every fixed $R>0$, uniformly on $0\le y\le R$ at large $N$,
$$
 \boxed{\displaystyle
 y\partial_y\log\mathcal Q(\sqrt y)\ \ge\
 y\left[\frac3{\pi^2}(\log\beta-\log\log\beta)-C_R\right],\qquad
 \log\mathcal Q(\sqrt y)\ \ge\
 y\left[\frac3{\pi^2}(\log\beta-\log\log\beta)-C_R\right].}       \tag{1}
$$
In particular a bounded ratio requires $z^2\log\beta$ bounded.
This is a necessary restriction on a positive **upper comparison**.
It implies no divergence of the original words.

## 2. Smooth split with only positive masses

For a small fixed $h_0$ take $u_0\le h\le h_0$ and set
$$
 a_v=\frac{d^4 w^2}{(v+h^2w)(v+2h^2w)},\qquad
 H_h(y)=\prod_v(1+y a_v),\qquad
 h_\pm^2=\frac{3h^2\pm\sqrt{h^4-4yd^4}}2.
$$
For large $N$ the masses are positive on the entire indicated interval.
Their sum of squares is $3h^2$ and product of squares is $2h^4+yd^4$.
Thus on each field
$$
 H_h(y)=\frac{p_{h_+}p_{h_-}}{p_h p_{\sqrt2 h}}.                    \tag{2}
$$
The product in the denominator stays on that same field.
The elementary inequality $v(v+d^2 w)\le(v+h^2w)(v+2h^2w)$
gives $0\le v a_v\le b_v$. In particular for $y>0$
$$
 y\partial_y\log P(y)
   =\sum_v\frac{y b_v}{v+y b_v}
   \ge\sum_v\frac{y a_v}{1+y a_v}
   \ge y\sum_v a_v-y^2\sum_v a_v^2 .                                \tag{3}
$$
Only the middle expression uses smoothing. The left sum retains one
per zero quartet.

Use the common event in
[spectral windows §1](../../overlap_adjoint_20261205/overlap_spectral_windows_dec13.md)
and [threshold erasure §2](../../overlap_adjoint_20261205/overlap_threshold_erasure_dec13.md).
There are at most $CV(t^4+u_0^4)$ quartets with $\sqrt v\le t$.
On its complement the integral of $P(y)/Z_0$ for $0\le y\le R$ is
at most $e^{-V\sigma/2}$. Indeed $b_v\le d^2 w$, so one can use
$p_{\sqrt R d}$ there. Its exceptional probability is at most
$e^{-V\sigma}$ and its partition in massless units at most
$\exp[CV(Rd^2+\sqrt R d/\beta+\beta^{-221/220})]$ by
[weighted tail §3](../../overlap_adjoint_20261205/overlap_weighted_tail_dec16.md).
The positive exponent is $o(V\sigma)$. As $\mathcal Q\ge1$ the event
has probability at least $1-e^{-V\sigma/2}$ also in the normalized
$P(y)$ law.

On the event we have
$$
 \begin{aligned}
 \left|\sum_v a_v-\lambda_h\right|&\le C E_h,\qquad
 \sum_v a_v^2\le C(d/h)^4,\\
 E_h&=(u_0/h)^2+h^2\log(2/h)+(Nh)^{-1},\\
 \lambda_h&=\frac6{\pi^2}\log(1/h)+3B(0)
                  -\frac3{\pi^2}(\gamma+2\log 2-1),                 \tag{4}
 \end{aligned}
$$
where $\gamma$ is Euler's constant and $B(0)$ is exactly
[finite part (1)](../../overlap_adjoint_20261205/overlap_logarithmic_finite_part_dec13.md).
Choose $h_0$ so $\lambda_h>0$. For the square estimate use
$a_v\le d^4/(2h^4)$ up to $h$ and $a_v\le d^4/t^4$
on $t<\sqrt v\le 2t$ above $h$. The costs are $CVd^8/h^4$
and $CVd^8/t^4$ respectively, a geometric sum.

For the first sum the original normalized trace
$R_2(x)=(4V)^{-1}\operatorname{Tr}\big([(1-D^*D)(D^*D+x(1-D^*D))^{-1}]^2\big)$
obeys
$$
 \int_1^2 R_2(th^2)\,dt
 =\frac1V\sum_v\int_1^2\frac{w^2\,dt}{(v+th^2w)^2}
 =\frac1V\sum_v\frac{w^2}{(v+h^2w)(v+2h^2w)}
 =\sum_v a_v .
$$
The trace here means the trace of the square.
Apply [sharp response (1)](../../overlap_adjoint_20261205/overlap_sharp_response_dec13.md)
with $r=2$, $m=h\sqrt t$. Its trace error relative to the free grid is
at most $C[(u_0/h)^2+(u_0/h)^4]\le 2C(u_0/h)^2$.
By the free calculation in §§2–3 of the cited finite part proof the
free trace differs from
$$
 3B(0)+\frac3{\pi^2}\int_{1}^{\infty} e^{-th^2 s}\frac{ds}{s}
$$
by at most $C[h^2\log(2/h)+(Nh)^{-1}]$.
The factor three is $12/4$ in the original units.
The integral equals $-\gamma-\log(th^2)+\int_0^{th^2}(1-e^{-s})ds/s$,
the last term between zero and $th^2$. Integrate in $t$ using
$\int_1^2\log t\,dt=2\log 2-1$ to obtain (4).

Average (3) in the normalized $P(y)$ law and take $h=u_0$.
Then $E_h$ is bounded, $6\log(1/u_0)=3(\log\beta-\log\log\beta)$
and the exceptional loss times $\lambda_h$ tends to zero. This proves
the derivative in (1), extended to zero by continuity. Divide by $y$
and integrate from zero to get the other bound.

At finite cutoff $y\partial_y\log\mathcal Q(\sqrt y)$ is the mean
mark count in the positive polynomial, with derivative in $\log y$
equal to its variance. The constant and linear terms are strictly
positive by the free thermal neighborhood. Thus the equation for
mean $1/2$ has a unique solution $y_N>0$ since the limiting mean at
infinite strength is the polynomial degree. By (1) at $y=1/4$
the solution is eventually in the two-real-mass interval, with
$$
 \limsup_{N\to\infty} y_N\log\beta\le\pi^2/6 .
$$

## 3. All counts with the low marks left visible

At a marked label divide its weight $b_v$ into two nonnegative
contributions $b_v-v a_v$ (low) and $v a_v$ (high). This is a smooth
division of each mark. A zero quartet is necessarily a low mark.
Keep a variable $x_v$ for every low mark and one variable $s$
for the number of high marks. Set
$$
 P(x,s)=\prod_v [v+x_v(b_v-v a_v)+s v a_v],\qquad
 L_h(x)=P(x,0),\qquad
 \mathcal L_h(y)=Z_0^{-1}\int L_h(y)\,d\mu_\beta .
$$
A scalar in place of $x$ assigns it to all labels. Then
$P(y,y)=P(y)$. Order spectral labels measurably, with ties arbitrary.
For a series in $x,s$ let $\|\cdot\|_y$ be the sum of absolute
coefficients times $y$ to total degree. Products obey the triangle
bound by convolution. Uniformly on $0\le y\le R$,
$$
 \boxed{\displaystyle
 \frac{\int\| P(x,s)-L_h(x)e^{s\lambda_h}\|_y\,d\mu_\beta}
      {Z_0\mathcal Q(\sqrt y)}
       \le C_R y E_h .}                                               \tag{5}
$$

To prove this, first compare with $L_h(x)H_h(s)$.
It adds the nonnegative cross term $x_vs(b_v-v a_v)a_v$
to each label. For $y>0$ the relative cost of the product at $x_v=s=y$
is between one and $\exp T$, where
$$
 T=\sum_v\frac{y^2(b_v-v a_v)a_v}{v+y b_v}
    \le\sum_v y a_v \frac{y b_v}{v+y b_v}.
$$
On the event of §2, $\sqrt v\le u_0$ costs at most
$C y (u_0/h)^4$ by the count and the uniform bound on $a_v$.
On the doubled bands $t<\sqrt v\le 2t$ starting at $t=u_0$ use
$b_v/v\le d^4/t^4$ and $a_v\le d^4/(2h^4)$.
Each costs $C y^2(d/h)^4$. There are at most $C\log(2/u_0)$ bands.
Thus $T\le C_R y E_h$, since
$(d/h)^4\log(2/u_0)\le (Nh)^{-1}$ eventually.
By positivity the norm of this difference is exactly its value
at the common strength, at most $C_R y E_h P(y)$ since $E_h$ is bounded.

Write $A=\sum_v a_v$. Coefficientwise $H_h(s)\le e^{s A}$
because ordered powers include repetitions. On the same event
$$
 \begin{aligned}
 \|H_h(s)-e^{s A}\|_y
    &= e^{y A}-H_h(y)
     \le H_h(y)\big[\exp(\tfrac12 y^2\textstyle\sum_v a_v^2)-1\big],\\
 \|e^{s A}-e^{s\lambda_h}\|_y
    &=|e^{y A}-e^{y\lambda_h}|
     \le e^{y A}(\exp(y|A-\lambda_h|)-1).
 \end{aligned}
$$
The first inequality uses $r-\log(1+r)\le r^2/2$.
Equations (4) and $L_h(y)H_h(y)\le P(y)\exp T$
give (5) on this event.

Off the event, the difference has zero constant coefficient.
Its norm at $y$ is at most $y/R$ times the norm at $R$,
bounded there by $(1+e^{R\lambda_h})P(R)$ since $L_h(R)\le P(R)$.
The exceptional integral in §2 absorbs $e^{R\lambda_h}\le C_R u_0^{-6R/\pi^2}$.
After division by $Z_0$ the cost is at most $y e^{-V\sigma/3}$
for sufficiently large $N$, absorbed by the right side of (5).
This also gives the statement at zero.

Consequently when $h\to0$ and $u_0/h\to0$,
$$
 |\log\mathcal Q(\sqrt y)-\log\mathcal L_h(y)-y\lambda_h|
       \le C_R' y E_h.                                                \tag{6}
$$
Indeed (5) bounds the relative error by less than $1/2$ eventually,
so taking the logarithm costs at most twice that error.
One may replace $\mathcal L_h(y)$ in (6) by the all-positive-mass test
$Z_0^{-1}\int P(y)/H_h(y)\,d\mu_\beta$ for $0<y\le1/4$.
On the good event the integrand is between $e^{-T}L_h(y)$ and
$L_h(y)$. Off it the difference is nonnegative, at most $T P(y)$,
and $T\le y\sum_v a_v\le3y/(2h^4)$ on every field.
The same exceptional estimate applies since $\mathcal L_h\ge1$.
Thus all Pfaffians for the numerator of this residual test may
be evaluated at strictly positive masses, including in the presence
of a kernel. The divisor stays $Z_0$.

For instance at $h=\log\beta/\sqrt\beta$ the extracted term is
$$
 y\lambda_h
 =y\left[\frac3{\pi^2}(\log\beta-2\log\log\beta)
          +3B(0)-\frac3{\pi^2}(\gamma+2\log 2-1)\right],
 \qquad E_h\le C/\log\beta .
$$
The same split at $h$ and $3h$ yields a step in the residual integral
$$
 \left|\log\frac{\mathcal L_{3h}(y)}{\mathcal L_h(y)}
               -\frac6{\pi^2}y\log 3\right|
 \le C_R y(E_h+E_{3h}).
$$
Both resolutions are compared on **one** gauge measure.
This does not identify the coupling history at different cutoffs.

Finally sample a field, its low subset and the high count using
the coefficients of $P(x,s)$ times $y$ to total degree and the gauge
measure, normalized by $Z_0\mathcal Q(\sqrt y)$. The total variation
distance to the product of the normalized $L_h(x)$ law and an independent
Poisson count of mean $y\lambda_h$ is at most $C_R yE_h$.
In fact (5) bounds their unnormalized absolute difference in the first
law's units. Replacing the second normalizer costs at most the same
difference and total variation includes $1/2$.
This keeps arbitrary bounded spectators of the gauge field and low
subset. For $y=c/\log\beta$ at the example scale, the high count tends
to Poisson of mean $3c/\pi^2$. A running strength $z$ of order
$1/\log N$ instead makes $y\lambda_h$ tend to zero. The remaining
$\mathcal L_h$ still needs an unrestricted low-spectrum estimate at
those strengths. The statements here concern the comparison in #596,
without identifying the soft probe with the original transported
elementary fields or awarding credit.

For the conditional distribution when $h=u_0$, see
[the endpoint argument](poisson.md).

## Checks

Run `python3 -I -B check.py` from this directory. Python 3.14.3 passed
1,134 exact rational cases of the mark expansion, including forced
zeros, positive-mass algebra, derivative bounds and the cross term.
Six smaller flat thermal boxes of sides two and four, with temporal
adjoint phases $0,\pi/2,\pi$, tested 2,448 spin blocks in all.
Their full Fourier determinants at positive masses, with the positive
Majorana square root, reproduce the two logarithms in (2) and in
the quadratic comparison to absolute error below $10^{-10}$.
The $\pi$ backgrounds have exact zero quartets at zero mass.
These checks do not evaluate a gauge integral or its limiting error.
