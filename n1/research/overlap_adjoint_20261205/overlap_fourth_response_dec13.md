# Fourth-order physical response of the first conditional variance

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, extensions
and diagnostics. 12 December 2026, Los Angeles.
Input main **8df77dd2545b8dd2a37a0cc63685adc439a09f75**.
Li Botao and ChatGPT GPT-6.2 supplied the
[second sea coefficient for a fixed reading](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7667508708)
and [joint diagnostic](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7667520950).
We allow the **same real mass** in the physical law and
the reading, identify the contributing index, and bound
all orders for the coarser terminal conditioning.

## 1. An expansion with a possibly infinite fourth coefficient

Use the first coarse links and the original fine tree
frames as shared variables $y$. Keep the complete
[physical mixture and first lift (1)–(8)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/970937313f7d0401520e0fe964faa7b081dba314/n1/research/overlap_adjoint_20261205/overlap_conditional_increments_dec13.md)
**a1c7d9dfc1d88bc553c9f32d2aa44aa825510781**,
including the original gauge measure, thermal seam and
positive Majorana exponent. Work at finite cutoff with
$N=32b$, $b=3^i\ge3$, $V=N^4$, $r=12\cdot32^4$,
$\beta/\log N$ in a fixed compact positive interval.
One may also prescribe all straight terminal products
$W$, which are functions of $y$. Use $dy$ for the
corresponding common reference marginal and $\int_y$
for the integral over the remaining hard variables with
the original gauge weight. At $x=m^2$ the physical density
is $\sum_{j\ {\rm mass\ marks}}x^j p_{2j}$, $0\le j\le3V$.
Put $z_j(y)=\int_y p_{2j}$, $P_{2j}=\int z_j\,dy$,
$z(x)=\sum_{j\ {\rm mass\ marks}}x^j z_j$ and
$Z_m=\int z(x)\,dy$. Thus $P_0=Z_0$ in the chosen integral.

Let $f_m$ be bounded and analytic in a common neighborhood
of zero with uniform bound there at this cutoff. In particular
take the original reading with fixed unit rows $F_i,F_j$,

$$
 f_m=b^{-1} F_i Q_b (D+m(1-D)+Q_3^TQ_3)^{-1} C^{-1}Q_b^T F_j^T
    =\sum_{\substack{l\ge0\\{\rm probe\ orders}}}m^l f_l .
$$

The rows can depend measurably on $y$ but are held fixed
in the mass. For any bounded reading $f$ write
$h_j(f)=\int_y p_{2j}f/z_j$ where $z_j>0$ and zero
otherwise. Let $h(f)$ use the **first** positive $z_j$
in that fiber, and zero on the empty fiber. This is a
linear functional of norm at most one independent of $m$.
Use the sesquilinear form

$$
 d_j(f,g)=\int_y p_{2j}\,
            \overline{(f-h(f))}(g-h(g)).
$$

Write $V(x;f)$ for the integral in $dy$ of the unnormalized
conditional variance of $f$. The complete coefficients
through order four are as follows. Define, for $0\le n\le4$,

$$
 D_n=\int
      \sum_{\substack{2j+l+t=n\\{\rm mark\ and\ probe\ orders}}}
                  d_j(f_l,f_t)\,dy,\qquad
 I=\int_{\{z_0>0,\ z_1>0\}}
        \frac{z_1^2}{z_0}|h_1(f_0)-h_0(f_0)|^2\,dy .
$$

All orders in the sum are nonnegative. The conjugate pairs
make $D_n$ real. Then for real $m$,

$$
 \boxed{\displaystyle
 \lim_{m\to0}
 \frac{V(m^2;f_m)-D_0-mD_1-m^2D_2-m^3D_3}{m^4}
                 =D_4-I\ \in[-\infty,\infty).}                      \tag{1}
$$

The coefficients through order three exist even for
$I=\infty$ **provided the loss is of order smaller than**
$|m|^3$. We give the precise lower-order statement below.
Equation (1) uses the displayed polynomial subtraction
whether or not it is a third-order expansion.

At fixed $y$ use
$u=\sum_{j\ {\rm mass\ marks}}x^j\int_y p_{2j}(f_m-h(f_m))$.
The variance minimum, by completing the complex square, is

$$
       \sum_{j\ {\rm mass\ marks}}x^j d_j(f_m,f_m)
                                  -\frac{|u|^2}{z(x)} .             \tag{2}
$$

A zero denominator contributes zero. The first term
integrates to the polynomial through order four with
coefficients $D_n$ and remainder bounded by $C_N |m|^5$
by the uniform series and finite total masses. The term
with $j=0$ in $u$ always vanishes. For $m\ne0$ separate

$$
 \frac{u}{m^2}=A+B_m+T_m,\qquad
 A=\int_y p_2(f_0-h(f_0)),\qquad
 B_m=\int_y p_2(f_m-f_0-h(f_m-f_0)).
$$

Here $T_m$ contains the terms $j\ge2$ after division by
$m^2$. With $M$ a uniform bound for $f_m$ near zero
and $\|f_m-f_0\|_\infty\le M'|m|$,

$$
 \frac{|B_m|^2}{z(x)}
          \le 4(M')^2\frac{x z_1^2}{z(x)}\le4(M')^2z_1,\qquad
 \frac{|T_m|^2}{z(x)}
          \le 4M^2\sum_{\substack{j\ge2\\{\rm mass\ marks}}}
                                              x^{j-2} z_j .
$$

The first quotient tends pointwise to zero when $z_0>0$
and its numerator vanishes identically when $z_0=0$.
The second tends to zero if $z_0+z_1>0$, by
$T_m=O_y(x)$ and the lower bound $z(x)\ge z_0+xz_1$.
If the first positive coefficient occurs at $j\ge2$,
that term in $T_m$ cancels and $T_m=O_y(x^j)$ while
$z(x)\ge x^j z_j$. Hence both squared norms integrate
to zero in the limit by dominated convergence.

Finally $A=0$ if $z_0z_1=0$ and otherwise
$A=z_1(h_1(f_0)-h_0(f_0))$. Monotone convergence of
$|A|^2/z(x)$ as $x\downarrow0$ gives integral limit $I$.
The direct and reverse triangle inequalities in $L^2(dy)$
prove (1) including $I=\infty$. In particular **no**
extra inverse moment of $f_1$ or of a higher probe
coefficient is needed for a finite fourth coefficient.

For clarity, $x|A|^2/z(x)$ tends to zero and is bounded
by $4M^2 z_1$. Thus the entire loss in (2) integrates
to $o(m^2)$ in all cases. It is $o(|m|^3)$ exactly when

$$
      |m|\int \frac{|A|^2}{z(m^2)}\,dy\longrightarrow0.
$$

Indeed multiply the preceding three normalized vectors
by $\sqrt{|m|}$ and use the same triangle inequalities.
For $I<\infty$ this condition follows immediately.
For example in the auxiliary two-atom laws on $0<y<1$
with $z_0=y^a$, $z_1=1$, all higher coefficients zero,
and deterministic readings zero and one respectively,
the integrated variance for $a=1$ equals
$x-x^2\log((1+x)/x)$. For $a=2$ it equals
$x-x^{3/2}\arctan(1/\sqrt x)$.
Both have infinite $I$. The latter has a $|m|^3$
term and has no two-sided cubic Taylor expansion.
These examples are not asserted to be gauge realizations.

For $P_0>0$ the normalized fourth coefficient after the
corresponding polynomial subtraction through degree three is

$$
 \boxed{\displaystyle
  \frac{D_4-I}{P_0}-\frac{P_2D_2}{P_0^2}
       +\left(\frac{P_2^2}{P_0^3}-\frac{P_4}{P_0^2}\right)D_0 .}        \tag{3}
$$

Indeed the coefficient subtracted at degree $n\le3$ is
$D_n/P_0-P_2D_{n-2}/P_0^2$ with negative subscripts zero.
Use $Z_m=P_0+m^2P_2+m^4P_4+O_N(m^6)$ in (1).
A finite fourth-order expansion is equivalent to $I<\infty$.

## 2. Which fibers pay the loss

By [the first coarse index (1)–(2)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c9dacb18898c6993c034909f3ce3bc4a09be67b7/n1/research/overlap_adjoint_20261205/overlap_coarse_index_dec13.md)
**5403640295debda217cb7ebfa168356eec46a8d5**,
the fine index $\nu$ is fixed by the first coarse links.
Every fiber entering $I$ has **index zero**. For the
$|\nu|=4$ fibers $z_0=0$. If $z_1>0$, the $j=2$
term $d_2(f_0,f_0)$ in $D_4$ there equals

$$
 \int_y p_4|f_0-h_2(f_0)|^2+
                    z_2 |h_2(f_0)-h_1(f_0)|^2 .
$$

When $z_1=0$ too, it is just the unnormalized variance
under $p_4$. This latter case includes every fiber of
$|\nu|=8$. All higher charged sectors vanish through
order four. The same zero-mass rules hold on any neutral
fiber with missing coefficients. In particular an upper
bound on the leading charged variances cannot settle $I$.

## 3. All orders when only terminal products are shared

Use instead the original unrestricted law and let $y=W$
consist **only** of the straight terminal products, with
rows now depending at most on $W$. Write $s=\beta^{-221/220}$
and $Z_0$ for the unrestricted vacuum. For sufficiently
large $N$ the normalized integrated variance of the
displayed first-lift reading has a real analytic extension
at zero. More precisely there is a constant $A_r>0$ such
that its Taylor coefficient of degree $n\ge0$ has modulus
at most

$$
 \boxed{\displaystyle
     C_r b^{-2}(b^{-1}+\beta^{-1/5})^2
                                     \exp(n A_r V s).}             \tag{4}
$$

To see this, the unnormalized mass $z_0(W)$ is at least
$Z_0 e^{-C_r Vs}$ by the prescribed pressure result
cited in the coarse index proof. For **all**
$j=1,\ldots,3V$, the deletion bound there before the
binomial estimate gives, without any index restriction,

$$
           z_j(W)\le Z_0 e^{C_r Vs}\binom{3V}{j}\beta^{2j}.
$$

At $\rho=e^{-A_r Vs}$, enlarge $A_r$ so that

$$
 e^{2 C_r Vs}\big((1+\rho^2\beta^2)^{3V}-1\big)\le\beta^{-1}.
$$

This is possible since $\log(V\beta^3)/(Vs)\to0$.
Consequently for $|m|\le\rho$ the absolute weight of
all nonconstant terms on every $W$ is at most
$\beta^{-1}z_0(W)$, and likewise after integration.
The same estimate keeps each complex denominator
$z(m^2)$ and $Z_m$ away from zero relative to its vacuum.

Subtract the fiber-constant reading
$b^{-1}(1+m)^{-1}F_i C^{-1} F_j^T$ from $f_m$ throughout.
For real $m$ this leaves the variance invariant. Continue
the complex conjugate of the difference by conjugating
its value at $\bar m$. Each difference on the disk is
at most $C/b$, and under the normalized vacuum on **each**
$W$ the second norm of its supremum is at most
$C_r b^{-1}(b^{-1}+\beta^{-1/5})$ by
[the lifted terminal bound (2)–(3)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2c35fa7f1411d8bf4e9380a478899a41c8c83760/n1/research/overlap_adjoint_20261205/overlap_terminal_variances_dec13.md)
**8dc33359c75c13511a22747db4a6ea6c7457131b**.
Use the positive absolute majorant with coefficients
$|m|^{2j}p_{2j}$. Its second moment integral of either
difference on that fiber is at most

$$
 C_r z_0(W)b^{-2}\big((b^{-1}+\beta^{-1/5})^2+\beta^{-1}\big).
$$

This bounds the integral of the product. By Cauchy–Schwarz
it bounds also the product of the two first moments
divided by $z(m^2)$ up to a factor
$(1+\beta^{-1})/(1-\beta^{-1})$. Integrate over $W$
and divide by $Z_m$. The bounds justify analytic integration
and Cauchy's estimate on the disk, giving (4).

The guaranteed radius tends to zero. Neither uniform
physical analyticity nor finiteness of $I$ at the finer
conditioning is asserted.

[Finite diagnostics](check_overlap_fourth_response_dec13.py)
compare complex probe coefficients to independent series
division on all tested strata, including the physical
normalization and vanishing lower coefficients.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
