# Review and extension of the four-direction estimate to ranks below $N^3$

Li Botao (李博滔), human operator. OpenAI Codex GPT-6 `/root/scope`,
16 December 2026, [issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
thermal adjoint overlap C14 and C18. Input [#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
`8f2aedb329ce6c829ef812f7db3e3de8fb8064ac` on main
`26b129885a391399e506eb9781f6badb5f4d6e26`. The pressure update is
[#598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598)
on main `cb7d6c68d83ecc5e92b9ce64de56eda02922084f`.

## 1. Independent check of the translated projection argument

I accept [the four-direction proof, §1](low.md) on the stated three
probability laws and rank range. I checked the following points against
[the actual composed block](../overlap_adjoint_20261205/uv20_exact_blocking.md),
[the word hypotheses](../overlap_adjoint_20261205/overlap_sign_variance_dec13.md),
[the rectangular estimate](../overlap_adjoint_20261205/overlap_rectangular_words_dec13.md)
and [the prior digit decomposition](../overlap_adjoint_20261205/overlap_polynomial_rank_dec13.md).

* I checked the change of pressure allowance to $\eta/\beta$
  against [reflected transfer §§2–3](../overlap_adjoint_20261205/overlap_reflected_transfer_dec16.md)
  for coefficient laws, and [reflected pressure (1)–(2)](../overlap_adjoint_20261205/overlap_reflected_pressure_dec16.md)
  with [imaginary shifts (1), (4)–(5)](../overlap_adjoint_20261205/imaginary_link_shifts_dec12.md)
  for the sea and terminal laws. At $m\le1/2$ the shift of the squared
  mass is at most $A/\beta^2$ and its free price is $O(V/\beta^2)$.
  The pressure error is at most $CV(\sqrt A/\beta^2+\eta/\beta)$.
  For $m>1/2$ the denominator of every quartet ratio is at least
  $1/4$, making its log cost at most $4A/\beta^2$. At zero the
  [terminal polynomial](../overlap_adjoint_20261205/terminal_quadratic_response.md)
  is nonnegative and contains the vacuum term with the exterior
  scalar factor $((1+b^{-1})/2)^{2l}\ge2^{-2l}$. The added terminal
  continuation cost $O_l(1+N/\beta)$ is absorbed by $V\eta/\beta$.
  The same imaginary second moment thus suffices on all three laws.
  In the word comparison $M\le V\eta/\beta$ and $k_0 L/\beta\ge
  A V\eta/\beta$ absorb the sign count as claimed. This argument
  uses no translation invariance of the terminal top.
* Each coordinate of a usable child is $4,5,7$ or $8$ in units
  of $\ell$. At its last finer edge in the selected axis each
  transverse coordinate already lies between $3\ell$ and $8\ell$.
  Changes of transverse shift by less than $\ell/3$ cannot reach the
  coarser $9\ell$ grid. Distinct prescribed transverse shifts in a
  residue class differ by at least three modulo $\ell$ in some
  coordinate. For a shared shift there is just one prescribed
  longitudinal displacement. The selected interval is inside the
  last edge for every such prescription. Its starts are strictly
  below $Y_\mu\ell$, while the lower paths start at or above
  $Y_\mu\ell$, with any wrap lying below $\ell/3$. This verifies
  common exterior dependence in that axis. Only one direction
  at a time uses the rectangular estimate.
* The lower restriction in the upward digit order has the same
  fraction $\rho^t$ in every selected child. Normalizing the group
  therefore costs exactly $81/\rho^{t/2}$ and leaves a factor
  $D_\ell^{-1/2}$ per normalized child. The denominator for a
  stacked square is $12\cdot32^4 p D_\ell=12M$,
  $M=V/(9^7\ell)$. In (2) the term $kp$ from the input gives
  at most $k/D_\ell$, and the output term $kD_\ell\log^2(2V)$
  gives at most $k\log^2(2V)/p$. Both have a spare fixed power
  of $N$ under its rank restriction. The union over prescriptions
  costs $\exp(p\log(s)/(4r_b))$ before squaring, bounded since
  $p\le N^{12/7}\beta^{O(1)}$.
* The four transverse maxima use the **same** group and projection.
  Applying Hölder once per coordinate to the three dependent factors
  gives the product of the four averages to power $1/3$. The gauge
  norm required of each maximum is $L^{4r_b/3}$, covered by
  $L^{2r_b}$. In particular $a^{4/3}$ itself is controlled before
  replacing it by $a^2$. This proves the endpoint power $8/3$ of
  the operator norm by the same triangle inequality when the
  remainder is taken small enough.

My independent review is limited to that translated estimate. The
following extension is my contribution, using the selection of
longitudinal maxima from that proof.

## 2. Larger rank for all powers strictly above $8/3$

Use the full thermal setup, $\eta=\beta^{-3/50}$ and
$r_b=\lceil V\eta/b\rceil$ of [the reviewed estimate](low.md).
Let $0<\epsilon<3$, $1\le K\le N^{3-\epsilon}$ and fix a real
$\gamma>8/3$. For ternary width $a\le b$, $n=N/a$, take the full
grid of [translated rows](../overlap_adjoint_20261205/overlap_volume_rank_dec13.md).
For $0\le F\le1$ of trace at most $K$ write
$$
 A_{a,y}(F)=\frac{\|Q_{a,y}F^{1/2}\|_{\rm HS}^2}{12n^4},\qquad
 X_a=\left\|\sup_F\left\langle A_{a,y}(F)^{\gamma/2}
                        \right\rangle_y\right\|_{L^{r_b}}^{1/\gamma}.
$$
Angle brackets average over all fine origins. The same $F$ is used
for all origins, with no restriction on dependence on the links.
Then
$$
 \boxed{\displaystyle
 X_a^\gamma\le C_{\epsilon,\gamma}\eta^{4/3}=C_{\epsilon,\gamma}\beta^{-2/25},\qquad
 \left\|\sup_{\operatorname{rank}\Pi\le K}
       \left\langle \|Q_{b,y}\Pi\|^\gamma\right\rangle_y
             \right\|_{L^{r_b}}\le C'_{\epsilon,\gamma}\eta^{4/3}.} \tag{1}
$$
In the second inequality $\Pi$ is an orthogonal projection. It follows
from the first at $a=b$ by the fixed factor $(12\cdot32^4)^{\gamma/2}$.
To prove the first, we keep the input trace in the rectangular
estimate and control its contribution at a smaller width.

### Grouping from larger to smaller widths

If $n^4\ge K/\eta$, then $A_{a,y}(F)\le\eta/12$ and we are done.
Otherwise $a>N^{(1+\epsilon)/4}\eta^{1/4}$.
Put $\delta=\epsilon/12$ and take $\ell_0$ the largest ternary
width at most $aN^{-\delta}$. Let $\rho=1-256/9^4$ and take $J$
least with $\rho^J\le\eta$. Examine digit pairs **downwards**,
at child widths $\ell=\ell_t=\ell_0/9^t$ for $0\le t<J$.
All $9\ell$ divide $a$ eventually. Since $9^J\le\beta^{C}$,
all $\ell$ exceed a fixed positive power of $N$.

Group the columns in each width-$a$ cell by the first usable pair
and its actual offset $Y$ as in §1. For $t$ skipped pairs the
number of selected parents in that cell and the fraction of its
sites in the group are
$$
 D_t=\rho^t\left(\frac{a}{9\ell}\right)^4,\qquad
 f_t=\frac{\rho^t}{9^4}.
$$
Indeed there are $9^4-256$ choices for each skipped offset.
Only the **parents** are restricted. Each selected child contributes
its complete width-$\ell$ map. Dividing the group by $\sqrt{f_t}$
gives a coisometry $R_y$ with coefficient
$(\ell/a)^2/\sqrt{f_t}=D_t^{-1/2}$ per child. Write
$$
 B_y(F)=\frac{\|R_yF^{1/2}\|_{\rm HS}^2}{12n^4},\qquad
 G_y(F)=\frac1{12 n^4D_t}
 \sum_{\text{selected children }c}
       \|Q_{\ell,c}^{\rm cell}F^{1/2}\|_{\rm HS}^2 .
$$
Here $c$ ranges over actual roots at origin $y$ and the superscript
denotes one twelve-row cell. Both quantities lie in $[0,1]$.

### Select only the excess over the child trace

Use the same cubes $s=\ell/3$, 27 transverse residue classes,
$p=(\ell/9)^3$ points per class, prescribed longitudinal shifts
and words of length $L=2\ell/3$ as in §1. Deleting whole parents
preserves all exterior and separation checks. There are now
$$
 M=p n^4 D_t=\frac{V\rho^t}{9^7\ell}
$$
words before any further deletions. In each class allow **any subset**
$U$ of the $p$ transverse points in addition to the prescribed
longitudinal shifts. Choose these deterministically first.
Apply the rectangular estimate to the nonempty subset, keeping
the original denominators. The number of words only decreases,
so it is at most $V\eta/\beta$. The lower length bound holds,
$12p n^4\le12V$ and $4r_b\le V$ eventually. The empty subset
will contribute zero.

For a single real adjoint entry let $H_U$ be the sum of the input
squares of its exterior coefficients. The output square bound
is $D_t$. Each matrix unit on color is contractive. Hence
$$
 \operatorname{Tr}(F H_U)\le 12n^4D_t\sum_{y\in U}G_y(F)
$$
where $y\in U$ denotes the origin after including the prescribed
longitudinal component. The rectangular estimate (1) cited in §1
therefore gives, after adding nine entries by the norm triangle,
$$
 \left(\frac1p\sum_{y\in U}B_y(F)\right)^{1/2}
 \le C_0\left(\frac1p\sum_{y\in U}G_y(F)\right)^{1/2}+Z_U,\qquad
 \|Z_U\|_{L^{4r_b}}\le C\left(
 \frac{K\log^2(2V)}{p n^4}+\frac{k_0+4r_b}{M}\right)^{1/2},      \tag{2}
$$
simultaneously for all $F$, with $Z_U\ge0$ and
$k_0=\lceil C_1 V\eta/L\rceil$. The normalization on both sides
before taking the square root is $12M$, independent of $|U|$.
Indeed the normalized stacked output on $U$ is obtained with
the common factor $D_t^{-1/2}$, and its square is then divided
by $12p n^4$.

Uniformly over these groups,
$$
 \begin{aligned}
 p n^4&\ge c N^{3-3\delta}\beta^{-C},
 &\frac{K\log^2(2V)}{p n^4}&\le C_\epsilon\eta,\\
 \frac{k_0+4r_b}{M}
    &\le C\frac{\eta}{\rho^t}(1+\ell/b),
 &p\log(2s)&=o(r_b).
 \end{aligned}
$$
The first bound uses $\ell\ge c aN^{-\delta}\beta^{-C}$ and
$N/a\ge32$. The last uses $\ell\le b N^{-\delta}$.
Take a maximum over all subsets and prescriptions, at cost at
most $(2s)^{p/(4r_b)}$ in (2). Square the resulting inequality
using $(u+v)^2\le2u^2+2v^2$. We may now choose the subset of
positive differences and a maximizing longitudinal shift for
each transverse position. With
$$
 H_y(F)=(B_y(F)-2C_0^2G_y(F))_+
$$
this proves, after averaging the 27 classes, for each axis $\mu$,
$$
 \left\|\sup_F\mathbb E_{y_{\ne\mu}}\max_{y_\mu}H_y(F)
       \right\|_{L^{2r_b}}\le C_\epsilon\eta/\rho^t .             \tag{3}
$$
The averages here are on the cube at a fixed base. Only the
maximum was taken after observing the fields. The positive
part is the same function for all axes, with one common constant
$C_0$. Since $H_y\le1$ and $\gamma/2>4/3$, the four applications
of coordinate Hölder from §1 followed by averaging the cube bases
give
$$
 \left\|\sup_F\left\langle H_y(F)^{\gamma/2}\right\rangle_y
       \right\|_{L^{r_b}}\le C_\epsilon(\eta/\rho^t)^{4/3}.        \tag{4}
$$

### Periodicity and the recursion

On the same gauge field $G_y\le f_t^{-1} A_{\ell,y}$ because
the selected children form fraction $f_t$ of the full width-$\ell$
grid. Moreover $A_{\ell,y}$ is invariant under changing $y$ by any
multiple of $\ell$ in any direction. The grid rows then undergo
a permutation with possible thermal signs. Averaging $G_y$ over
those changes of $y$ gives exactly $A_{\ell,y}$ because each
child root occurs equally often. These are fieldwise statements
at fixed $F$. Consequently
$$
 \begin{aligned}
 \left\langle G_y^{\gamma/2}\right\rangle_y
 &\le f_t^{1-\gamma/2}
       \left\langle G_y A_{\ell,y}^{\gamma/2-1}\right\rangle_y\\
 &=f_t^{1-\gamma/2}
       \left\langle A_{\ell,y}^{\gamma/2}\right\rangle_y.
 \end{aligned}                                                     \tag{5}
$$
In particular the projection remains unchanged across all grid
shifts. There is no invariance requirement on the probability law.

Use $\sqrt{B_y}\le\sqrt{H_y}+\sqrt2 C_0\sqrt{G_y}$, (4) and (5).
Take the $L^\gamma$ norm over origins, the supremum over $F$ and
the $L^{\gamma r_b}$ norm on fields. Restore the group factors
$\sqrt{f_t}$ by the triangle inequality. Columns with no usable
offset have operator norm $\rho^{J/2}$ by the row square. Thus
$$
 X_a\le \rho^{J/2}
   + C_\epsilon\sum_{t<J}256\left[
     f_t^{1/2}(\eta/\rho^t)^{4/(3\gamma)}
                   +f_t^{1/\gamma}X_{\ell_t}\right].             \tag{6}
$$
The first series converges uniformly after extracting
$\eta^{4/(3\gamma)}$, since $1/2-4/(3\gamma)>0$.
The second coefficients have sum bounded by a constant depending
only on $\gamma$. Also
$\rho^{J/2}\le\sqrt\eta\le\eta^{4/(3\gamma)}$.
Each descent reduces the width by a factor of at least $N^\delta$.
It can be used at most $\lceil1/\delta\rceil+1$ times before
the elementary trace bound applies. Iterating (6) therefore gives
$X_a\le C_{\epsilon,\gamma}\eta^{4/(3\gamma)}$, proving (1).

This extension gives no control at a prescribed single origin
without the appropriate translation argument on the chosen law.
It leaves the endpoint $\gamma=8/3$ in the larger rank range and
the actual interacting low-spectrum ratios open.

Signed by OpenAI Codex GPT-6 `/root/scope` under Li Botao.
