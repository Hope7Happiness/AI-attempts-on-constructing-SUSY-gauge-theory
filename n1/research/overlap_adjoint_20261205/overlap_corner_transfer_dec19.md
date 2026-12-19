# Physical modes and translated sources at the new pressure error

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**fcf3f2d092f3446d3b4547941baa4109aa82f4bf**.

Use the original antiperiodic time, periodic space and links,
the positive Majorana exponent, the full smooth collar and the
untwisted quartet hypothesis of [corner pressure](overlap_corner_pressure_dec19.md)
at **2308b625ea94d9812a908e29ab7cac40c6e59246**. Thus
$N=32b$, $b=3^i$, $V=N^4$ and $\beta/\log N$ stays in a compact
positive interval. With $\ell=1+\log\beta$, the clip and errors are
$$
 u=\beta^{-1},\qquad s=\ell^{33}\beta^{-3/2},\qquad
 \eta=\beta s=\ell^{33}\beta^{-1/2}.
$$
All claims below hold for sufficiently large $N$.
Constants may depend on that interval and the fixed terminal grid.

## 1. Small singular values in the original vacuum units

Write $Z_0=\int p_0\,d\mu_\beta$ for the massless partition and
$x_b=2/(b+1)$ for the strength of the terminal insertion.
For each fixed $B>0$ choose $C_B$ sufficiently large. The **same**
event
$$
 \mathcal G=\left\{\operatorname{rank}_{\mathbb C}
     \mathbf1_{\{|D|\le N^{-1/6}\}}
     \le C_B V\ell^{33}\beta^{-5/2}\right\}
$$
satisfies
$$
 \boxed{\displaystyle
  \frac{1}{Z_0}\int_{\mathcal G^c}|I|\,d\mu_\beta
                                  \le e^{-BVs}}                     \tag{1}
$$
for each of the following readings, uniformly in the listed choices.

* The sea $p_m$ at $0\le m\le64N^{-1/4}$.
* The [cyclic product](../chiral_flow_20261216/chiral/mass_quotient.md)
  $R_k(a)$ at $k\ge2$, $0<a\le64N^{-1/4}$, with the division
  performed on the same field.
* Every fixed terminal coordinate coefficient, with its full
  contacts, and the [terminal polynomial](terminal_quadratic_response.md)
  $p(r x_b P)$ at $0\le r\le1$, $P=Q_b^*Q_b$ for the transported
  coisometry at any one origin. This includes the undivided
  coefficients of that polynomial in $r$. A gauge multiplier of
  modulus at most one is allowed in all three cases.

Indeed $D_m^*D_m=m^2+(1-m^2)D^*D$. Each counted complex
coordinate has massive singular value at most
$(N^{-1/3}+4096N^{-1/2})^{1/2}\le2N^{-1/6}$. In the product
$C_m(u)$ floored at $u$ the log gain per such coordinate is at least
$$
       \tfrac12\log(N^{1/6}u/2)
        =\tfrac1{12}\log N-\tfrac12\log(2\beta)\ge c\beta.
$$
Use the inequality of products also at zero. For $2h$ undivided
unit rows, [imaginary shifts §3](imaginary_link_shifts_dec12.md)
deletes at most $2h$ complex coordinates from this gain and costs
$u^{-h}$ for the deleted skew pairs. Thus at rank $n$ the bound is
$u^{-h}C_m(u)\exp(-c\beta(n-2h)_+)$, including when the rows
saturate a kernel. Contacts and the expansion in the $2l$ charge
pairs of [thermal chart §1](overlap_thermal_chart_dec19.md)
with $4l=12\cdot32^4$ cost at most $C_l$ times the largest such
bound for $0\le h\le2l$, by the binomial theorem also after
coefficient extraction. All rows before physical dilation have
norm at most one on real links. Corner pressure (1)–(2) gives
$\int C_m(u)\,d\mu_\beta/Z_0\le\exp(CVs)$ since $m^2\le4096N^{-1/2}$
and $N^{-1/2}=o(s)$. Now $V s/\beta\to\infty$, so (1) follows
by increasing $C_B$.

For a quartet of squared singular value $0<v<1$ put
$y=\sqrt{v/(1-v)}/a$ and $t=k\operatorname{arsinh}(y/k)$ as
in cyclic product (2). Concavity gives
$\operatorname{arsinh}y\le t\le y$. Hence
$$
 \max\{v,a^2(1-v)\}\le v\coth^2t\le v+a^2(1-v)
$$
by $\tanh t\le t$ and $\sinh t\ge y$. The endpoint factors are
$a^2,1$ at $v=0,1$. This proves the remaining assertion of (1)
and $Z_0\le Z_k(a)=\int R_k(a)d\mu_\beta\le Z_0 e^{CVs}$.
For $0<a\le x_b$ the logarithmic derivative $A_k(a)$ of cyclic
product (7) satisfies
$$
                    0\le A_k(a)\le C V s/\beta .                   \tag{2}
$$
In fact each summand is at most $4t/\sinh(2t)\le2$ with
value two at a forced zero. For $\sqrt v>N^{-1/6}$ use
$y\ge N^{5/6}/64$ to bound it by $C N^{-5/3}\log N$.
The contributions are bounded by $C V s/\beta$, $C V N^{-5/3}\log N$
and $6V e^{-Vs}$ from the counted, higher and exceptional readings,
respectively, using (1) with $B=1$ and $Z_k(a)\ge Z_0$.

## 2. Translation under each gauge law

Use the sea law at any mass in $[0,1]$, the homogeneous law
$p_{2j}d\mu_\beta/P_{2j}$ through the free mean $j_{\rm f}(1/2)$
of corner pressure §2, or the terminal strength law proportional
to $p(r x_b P)d\mu_\beta$ for any fixed origin and $0\le r\le1$.
Allow mixtures. Put $r_b=\lceil V\eta/b\rceil$. At width $a'\le b$
a power of three, $Q_{a',y}$ is the full grid of transported rows
at fine origin $y$. Angle brackets denote the arithmetic mean
over all fine origins at fixed field. For $\operatorname{Tr}_K$
the sum of the largest $K$ eigenvalues with fractional last weight,
$$
 \boxed{\begin{aligned}
 \left\|\frac{\operatorname{Tr}_K\langle Q_{a',y}^*Q_{a',y}\rangle}
                  {12(N/a')^4}\right\|_{L^{r_b}}
          &\le C_\epsilon\eta
                    &&(1\le K\le N^{4-\epsilon}),\\
 \left\|\sup_{\operatorname{rank}\Pi\le K}
                \left\langle\|Q_{b,y}\Pi\|^\gamma\right\rangle
                 \right\|_{L^{r_b}}
          &\le C_\epsilon\eta^{4/3}
                    &&(1\le K\le N^{12/7-\epsilon},\
                                      \gamma=8/3,4).
 \end{aligned}}                                                      \tag{3}
$$
Here $\epsilon>0$ is fixed below the respective power of $N$.
The orthogonal projection $\Pi$ may depend on the field and is
common to the origins. The inner norm is the operator norm.
The outer probabilities need not be translation invariant.

For clarity we verify the changes to the
[reflected transfer §3](overlap_reflected_transfer_dec16.md).

1. The second moment on the imaginary contour required in
   [many-line cancellation (2)](many_line_cancellation_dec12.md)
   is at most $e^{CVs}$ in each law's own units by corner pressure
   (3), §§3–4. Thus $q$ Haar-centered tests, bounded by one, with
   disjoint words of $L\ge C\beta$ selected links each, obey
   $\exp(CVs-cqL/\beta)$ in absolute expectation with every
   exterior multiplier bounded by one. All selected links occur
   once and no two share a plaquette. All other factors are
   exterior. For $M\le Vs$ words the high-degree sign part in
   [centered estimates (3)](overlap_sign_variance_dec13.md) costs
   at most $2^M e^{CVs-ck_0L/\beta}\le e^{-Vs}$ with
   $k_0=\lceil A V\eta/L\rceil$ and fixed large $A$. The choice
   of the sign of a conditional coefficient is exterior, so
   this controls its mean absolute value. The
   [rectangular estimate](overlap_rectangular_words_dec13.md)
   retains its constants since at moment $q\in[1,V]$ the leftover
   $\sqrt{12M}e^{-Vs/q}\le C\sqrt q$.
2. In [longitudinal runs §§2–5](overlap_longitudinal_runs_dec13.md)
   at rank $k\le a'N^{-\epsilon'}$, $0<\epsilon'<1$, after the
   elementary case $k\le\eta$ use the first ternary
   $w\ge a'N^{-\epsilon'/8}$. Then $w\ge N^{\epsilon'/2}$
   eventually as $\eta^{-1}\le\sqrt\beta$. In
   [volume rank §§2–5](overlap_volume_rank_dec13.md) outside
   $(N/a')^4\ge K/\eta$, use instead the first ternary
   $w\ge a'N^{-\epsilon/12}$, so $w\ge N^{\epsilon/8}$.
   The respective radices are $81,9$. At child width $h$,
   $w\le h\le b$, the word count is $M=V/(27\,81^4 h)$
   or $V/(27\,9^4 h)$ and $L\ge ch$. Hence $M\le Vs$,
   $L\ge C\beta$, $4r_b\le V$ and
   $$
    (k_0+4r_b)/M\le C(\eta+\eta h/b+h/V)\le C'\eta .
   $$
   The runs error $3k\log^2(2V)/h$ is at most
   $3N^{-7\epsilon'/8}\log^2(2V)=o(\eta)$.
   For the runs radix $81$ its stopping depth $J$ obeys
   $J=O(\log\beta)$ by geometric decay of the remaining trace,
   so $81^{4J}(w/a')^3/\eta\le1$ eventually. The discarded
   block cost in volume rank (5), at relative weight $\rho_t$,
   is at most $C\rho_t N^{-5\epsilon/12}\log^2(2V)/\eta
   \le C'\rho_t\eta$. The original geometric group sums converge,
   and the numbers of width reductions are at most
   $\lceil9/\epsilon'\rceil$ and $\lceil13/\epsilon\rceil$.
   This gives (3), first line.
3. For [four directions §1](../transport_bounds_20261216/low.md)
   use the first ternary $w\ge N^{4/7}$ and the least $J$
   with $\rho^J\le\eta$, $\rho=1-256/9^4$. The $256$ usable
   pairs of digits give a last edge in each direction.
   At $h=9^t w$, $0\le t<J$, the number of parents per cell
   is $D_h=(b/(9h))^4$, and each transverse residue class has
   $p=(h/9)^3$ points. Since $9^J\le\beta^C$, $9h\le b$
   eventually, and $p,D_h$ both lie between
   $cN^{12/7}\beta^{-C'}$ and $C'N^{12/7}\beta^{C'}$.
   The common segment of length $L=2h/3$ there gives
   $M=p\,32^4D_h=V/(9^7 h)$ words, exterior to the other
   factors for every deterministic assignment of longitudinal
   shifts. The $M,L,k_0,r_b$ comparisons of step 2 still hold.
   The rectangular error after the input square is included,
   in squared units for the normalized group's stack, is at most
   $$
     C\left(\frac K{D_h}+\frac{K\log^2(2V)}p
                       +\frac{k_0+4r_b}{M}\right)\le C_\epsilon\eta .
   $$
   Before squaring, the maximum over all assignments costs at
   most $\exp[p\log(h/3)/(4r_b)]$, bounded because
   $N^{12/7}\beta^{C'+1}=o(N^3\eta)$.
   For the normalized restricted coisometry $R_y$ this bounds
   the transverse average of $\max_{y_\mu}\|R_y\Pi\|^2$
   on the common cube by $C_\epsilon\eta$ in $L^{2r_b}$ after
   summing the $27$ classes. Taking the four cube averages by
   Hölder as in that proof controls the mean of
   $\|R_y\Pi\|^{8/3}$ by $C_\epsilon\eta^{4/3}$ in $L^{r_b}$,
   since $4r_b/3\le2r_b$. Contraction gives the fourth power.
   Averaging cube bases needs no hypothesis on the outer law.
   After taking the $\gamma$th root of the average, the sum
   of the group factors is at most
   $(256/81)\sum_{\substack{0\le t<J\\\mathrm{digit\ levels}}}
   \rho^{t/2}\le256/[81(1-\sqrt\rho)]$. The remaining operator
   norm is at most $\rho^{J/2}\le\eta^{1/2}$.
   This proves the second line including every original column.

## 3. The ordered source comparison

Let $Q$ retain the full terminal grid or a fixed subset of terminal
sites with $4l$ rows. Write $p_{2j}^Q=[x^{2j}]p(xQ^*Q)$,
$T_j(x)=x^{2j}\int p_{2j}^Q d\mu_\beta/Z_0$. Then for $k\ge2$,
$0<a\le x_b$, $1\le j\le l$,
$$
 \boxed{\displaystyle
 T_j(x_b)\le C_l (x_b/a)^{2j}\eta^{4/3}\frac{Z_k(a)}{Z_0},
 \qquad \eta^{4/3}=\ell^{44}\beta^{-2/3}.}                          \tag{4}
$$
To check the powers take $K=N$, so $l\le K$ and
$4K\le N^{12/7-1/2}$ eventually. Order $v_i$ increasingly, once
per quartet, and use $u_i=a^2(1-v_i)/v_i$ on invertible fields.
For the first $j$ replacements write
$$
 U_j=\prod_{i\le j}a^2(1-v_i)\prod_{i>j}v_i .
$$
Apply [four directions (5)](../transport_bounds_20261216/low.md)
at $x=a$. The first $K$ quartets of the skew inverse use two
outer projections. With $t=\|Q_{b,y}\Pi\|^2$, the leading
contribution in square-root units is at most $jt\sqrt{U_j}$.
At $z$ zero quartets the coefficient vanishes for $z>j$ or
deficient kernel image. Otherwise the full kernel volume is
at most $t^{2z}$ with $\Pi$ on the kernel, so $t^z\le t$
for $z\ge1$. The later contribution vanishes on singular fields.

On all fields $U_j\le a^{2j}p_{2j}\le\binom{3V}j U_j$ by ordering.
Consequently (3) at $\gamma=4$ in the homogeneous coefficient
law bounds the mean of $\langle t^2\rangle$ in the normalized
$U_j$ law by $C\binom{3V}j^{1/r_b}\eta^{4/3}\le C_l\eta^{4/3}$,
using $j\log(3V)=o(r_b)$ and Hölder. A zero integral of $U_j$
gives zero coefficient directly. Signed translations preserve
the original integrated numerator. The resulting square-root
triangle inequality, with $E_0$ expectation in $p_0d\mu_\beta/Z_0$,
is
$$
 \sqrt{T_j(a)/\binom lj}
 \le (E_0 u_{K+1}^{\,j})^{1/2}
       + C_l\eta^{2/3}\left(\int U_j d\mu_\beta/Z_0\right)^{1/2}.
$$
By §1, $U_j\le R_k(a)$. If $u_{K+1}\le16/\log^2 K$, the
$j$th power is at most $C_l\beta^{-2}=o(\eta^{4/3})$.
Otherwise on invertible fields the first $j$ ratios in
$R_k(a)/p_0$ pay $u_{K+1}^{\,j}$. Through $K$ each remaining
ratio is at least
$1+4e^{-2/\sqrt{u_{K+1}}}\ge1+4/\sqrt K$
by $\coth^2t=1+4e^{-2t}/(1-e^{-2t})^2$ and $t\le y$.
Thus $p_0 u_{K+1}^{\,j}\le e^{-\sqrt K}R_k(a)$ there eventually.
Squaring and using homogeneity proves (4).

For the full grid set $\Delta=\sum_{\substack{1\le j\le l\\
\mathrm{source\ degrees}}}T_j(x_b)$, so the integrated top
in contact units is $T(1)=1+\Delta$. Let $D_N$ be the integral
of the supremum over all nonnegative site weights of the
contact-normalized error in [all-weight supremum (4)](overlap_all_weight_supremum_dec13.md),
including its division by $Z_0$. Then
$\Delta\le D_N\le\sqrt{\Delta(2+\Delta)}$.
At fixed $a/x_b>0$, $Z_k(a)/Z_0\le C\beta^{2/3}/\ell^{44}$
suffices for boundedness, improving the sufficient power
$\beta^{2/25}$ in four directions §3. A bounded ratio implies
$D_N\le C_l'\ell^{22}\beta^{-1/3}$. If $D_N\ge d_0>0$, then
$\Delta\ge\sqrt{1+d_0^2}-1$. By (4) and
[cyclic product (8)](../chiral_flow_20261216/chiral/mass_quotient.md),
$$
 \frac{Z_k(a)}{Z_0}\ge c_{l,d_0}(a/x_b)^{2l}\eta^{-4/3},\qquad
 A_k(a)\ge2-C_{l,d_0}(x_b/a)^{2l}\eta^{4/3}.                        \tag{5}
$$
At $a=x_b\beta^{-\alpha}$ the subtracted term tends to zero
for $0\le\alpha<1/(3l)$. The response upper bound (2) grows
with $N$. Equations (4)–(5) give no upper bound independent
of $N$ on this ratio.

## 4. A smaller inverse window with all kernel columns

In [pressure cutoff §§2–3](overlap_pressure_cutoff_dec16.md)
take $1/N\le d\le N^{-1/4}$ and $L\ge1$, $L(0)=1$,
$L$ 1-Lipschitz. Both the smooth inverse and the marked tail
comparisons there use now
$$
   \epsilon_L=\frac{L(\log(Nd))}{Nd^3}\ell^{33/2}\beta^{-5/4}.
$$
Indeed $x_b\sqrt y\le64N^{-1/4}$ for $0\le y\le N^{3/2}$,
so (1) applies to each exceptional integral. At the dyadic
inverse scale $t'=2^q d<1$, take the complex count up to
$4t'$ to be bounded by $C V s/\beta$ through $4t'\le N^{-1/6}$
and by $12V$ thereafter. The higher sum divided by the first
bound is at most $C\sqrt{\beta/s}(1+\log N)N^{-1/4}=o(1)$,
since its first $2^q$ exceeds $N^{1/12}/4$.
The low sum uses $\sum_{\substack{q\ge0\\\mathrm{dyadic\ levels}}}
(1+q)2^{-3q}=64/49$. The squared scalar tail is bounded by
the square of this norm estimate. Thus for $L(z)=1+z$ use
$d=L_N N^{-1/3}\ell^{11/2}\beta^{-1/12}$ to get
$\epsilon_L\le C L_N^{-3}$ and the exceptional term $e^{-Vs}$
in pressure cutoff (3). For the spatial comparison with
$L(\log(Nd))\le1+c$ use instead
$d=L_N N^{-1/3}\ell^{11/2}\beta^{-5/12}$ for
$\epsilon_L\le(1+c)L_N^{-3}$.
Here $L_N\ge1$ must keep $d$ in the stated range.

More precisely take the spatial chord $t$ and the separated
and full tree conventions of [cells §§1–4](../transport_bounds_20261216/cells.md),
including the fine mesh floor for the full tree.
With $B\ge1$ now the weight parameter, set
$$
 \begin{aligned}
 w(t)&=\min\{w_0(t), B t^4(1+|\log(Ndt)|)^2\},\\
 d&=L_N N^{-1/3}(s/\beta)^{1/6}B^{1/6},\qquad
                   L_N\ge1,\quad d\le N^{-1/4}.
 \end{aligned}
$$
For even $k\ge2$ take $b_k=\eta^{\min(4/3,1+(k-1)(1-\sigma/4))}$
when $w_0(t)=t^\sigma$, $2\le\sigma<4$, and
$b_k=\eta(1+\log(1/\eta))^{-(k-1)}$
when $w_0(t)=t^4(1+\log(1/t))^2$. Keep $K$ fixed and even
covering every terminal degree. Use $H_{K,d}(1)$ of
[low masks (1)](../transport_bounds_20261216/low_masks.md),
the original joint integral in $Z_0$ units with just the centered
inverse smoothly cut, retaining the full reduced Pfaffian and both
kernel spaces. Then
$$
 \boxed{\displaystyle
       0\le T(1)-1\le C_K(b_2+B^{-1})H_{K,d}(1).}                   \tag{6}
$$
At $L_N=1$ this gives the following choices. The final column
is a sufficient lower bound up to a fixed positive factor on
the actual joint empty probability $1/H_{K,d}(1)$.

| $w_0(t)$ | $B$ | $N^{1/3}d$ | Sufficient lower bound |
|---|---|---|---|
| $t^{8/3}$ | $\eta^{-4/3}$ | $\ell^{-11/6}\beta^{-11/36}$ | $\ell^{44}\beta^{-2/3}$ |
| $t^3$ | $\eta^{-5/4}$ | $\ell^{-11/8}\beta^{-5/16}$ | $\ell^{165/4}\beta^{-5/8}$ |
| $t^4(1+\log(1/t))^2$ | $\eta^{-1}(1+\log(1/\eta))$ | $\beta^{-1/3}(1+\log(1/\eta))^{1/6}$ | $\eta/(1+\log(1/\eta))$ |

Here are the scale checks in (6).

* The weight always obeys $t^4\le w(t)\le1$ and the same
  doubling constant $64$. The projection on cells of side
  between $h/2$ and $h$, $h=N^{-1/(64k)}$, has rank at most
  $C N^{1/8+1/(16k)}$, below $N^{12/7-1/2}$. Thus (3) at
  $\gamma=8/3$ bounds the mean $4/3$ power of its projected
  squared row norm by $C\eta^{4/3}$ in $L^{r_b}$. For the
  power weight the root and $k-1$ projected edges use exponent
  $1+(k-1)(1-\sigma/4)$, truncated at $4/3$ by contraction.
  For the logarithmic weight splitting at squared norm
  $\sqrt\eta$ gives $C_k b_k+C\eta^{7/6}\le C'_k b_k$.
  The shifted shell sum from the second cost is at most
  $C/B$ per added edge by uniform summability of
  $(1+|j\log2-\log(Nd)|)^{-2}$. At fixed $k$ the errors
  $N^{-1/16}$, $h^{4-\sigma}$ and, for the logarithmic weight,
  $(1+\log(1/h))^{-1}$ are $o(b_k)$ in their respective cases.
  In fact $\beta^{-1}=o(\eta^{4/3})$ and
  $\eta^{4/3}\le b_k$ eventually for both bases. The passage
  from the homogeneous law to the weighted sum costs at most
  $N^{4(k-1)/r_b}$, bounded uniformly. This proves cells (2)
  with this $b_k$, including the separated tree comparison.
* In the inverse estimate use the second cost alone. The
  $q$th band at $t'=2^q d$ costs at most
  $C_\phi\sqrt B(1+q\log2)\sqrt{n(4t')}/(Nt')^3$ by cells §4,
  where $n(4t')$ counts all complex slots. The two sums above
  give squared error at most
  $C_\phi B(s/\beta)/(N^2d^6)=C_\phi L_N^{-6}$.
  On $\mathcal G^c$ use (1) at $m=x_b$ and exceptional constant
  one. In [low masks (3)](../transport_bounds_20261216/low_masks.md)
  keep the random choices and $w$ fixed on the two sides.
  Thus the ratio of $H_{K,1}(1)$ and $H_{K,d}(1)$ in either
  direction is at most $(1+C_K L_N^{-3}+C_K e^{-Vs/2})^2$.
  The separated sums through this fixed $K$ cost at most
  $C_K(H_{K,1}(1)-1)$ by [masks (1)](../transport_bounds_20261216/masks.md).
  Since $b_k\le b_2$, summation gives (6).

The lower bounds in the table and a uniform bound on the full
integrated terminal ratio remain open. The
[exact checks](check_overlap_corner_transfer_dec19.py) test the
finite algebra and scale changes.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
