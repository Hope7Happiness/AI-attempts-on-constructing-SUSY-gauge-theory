# Four directions of translation improve the physical low spectrum bound

16 December 2026. Li Botao (李博滔), human operator.
OpenAI Codex GPT-6 /root/overlap. Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap, C14 and C18 at B08.5.
Input main 26b129885a391399e506eb9781f6badb5f4d6e26 and
[PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac. Pressure update
[PR #598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598)
on main cb7d6c68d83ecc5e92b9ce64de56eda02922084f.

Keep the complete thermal adjoint half overlap $D$, smooth collar
$d\mu_\beta$, positive Majorana exponent, periodic links and space,
antiperiodic time spin, $N=32b$, $b=3^i$, $V=N^4$ and
$\beta/\log N$ in a fixed compact positive interval. Write
$\eta=\beta^{-3/50}$, $r_b=\lceil V\eta/b\rceil$.
Use the original [concatenated paths](../overlap_adjoint_20261205/uv20_exact_blocking.md),
with $Q_{b,y}$ the complete transported coisometry at fine origin $y$,
$4l=12\cdot32^4$, $Q=Q_{b,0}$ and $x_b=2/(b+1)$.
Angle brackets average over all fine origins on the same gauge field.

## 1. A fourth moment over origins

For any fixed $0<\epsilon<12/7$ and rank at most $N^{12/7-\epsilon}$,
$$
 \boxed{\displaystyle
 \left\|\sup_{\Pi}\left\langle\|Q_{b,y}\Pi\|^4\right\rangle
              \right\|_{L^{r_b}}
       \le C_\epsilon\eta^{4/3}=C_\epsilon\beta^{-2/25}.}          \tag{1}
$$
Here the inner norm is the operator norm and $\Pi$ is any orthogonal
projection in the rank range, allowed to depend arbitrarily on the
links but common to all origins. The outer norm uses any of the laws in
[rectangular words §1](../overlap_adjoint_20261205/overlap_rectangular_words_dec13.md),
namely the physical gauge marginal at mass in $[0,1]$, homogeneous
coefficient laws through $j_{\rm f}(1/2)$ or the fixed-origin terminal
top in its own units. The outer law need not be translation invariant.
The previous [leading trace bound (1)](../overlap_adjoint_20261205/overlap_volume_rank_dec13.md)
covers much larger ranks but using contraction to control the fourth
moment gives only $C\eta$.

### Applying the reflected pressure on all three laws

Use [reflected transfer §§2–3](../overlap_adjoint_20261205/overlap_reflected_transfer_dec16.md)
with pressure allowance $\beta^{-53/50}=\eta/\beta$.
It gives the rectangular word estimate for the coefficient laws.
For completeness it extends to the other two laws as follows.

* At $u=\beta^{-1}$ use
  [imaginary link shifts (1)](../overlap_adjoint_20261205/imaginary_link_shifts_dec12.md).
  The shifted clipped product is bounded by
  $(1+A u^2)^{3V}p_{m'}$, where
  $m'^2=(m^2+A u^2)/(1+A u^2)$. For $m\le1/2$, $m'\le9/10$
  eventually and $|m'-m|\le\sqrt A u$. The free pressure
  increment is at most $CVu^2$ by the free inverse square sum
  in that note. Thus [reflected pressure (2)](../overlap_adjoint_20261205/overlap_reflected_pressure_dec16.md)
  gives $\log(Z_{m'}/Z_m)\le CV\eta/\beta$. For $m>1/2$
  each of the $3V$ real quartet ratios is bounded by
  $1+4A u^2$ since its denominator is at least $1/4$.
  Now reflected pressure (1) at $m'$ with exponent two
  gives the second moment bound $e^{CV\eta/\beta}$ for the
  shifted clipped product in $Z_m$ units, uniformly on $[0,1]$.
* At $m=0$ use imaginary link shifts (4)–(5). For the full
  terminal top the additional logarithmic cost is at most
  $C_l(1+N/\beta)=o(V\eta/\beta)$. Its own integral is at least
  $2^{-2l} Z_0$ by [the terminal polynomial (1)–(2)](../overlap_adjoint_20261205/terminal_quadratic_response.md)
  since the scalar contact is $(1+b^{-1})/2$. This gives
  the same moment estimate in the required normalization.

These are exactly the holomorphic insertion bounds for
[many-line cancellation (2)](../overlap_adjoint_20261205/many_line_cancellation_dec12.md).
Consequently the centered sign and rectangular estimates apply
as in reflected transfer §3 steps 1–2 on every stated law.
Specifically $M\le V\eta/\beta$ and
$k_0=\lceil A V\eta/L\rceil$ make the discarded sign density
cost at most $2^M e^{CV\eta/\beta-ck_0L/\beta}\le e^{-V\eta/\beta}$
for large fixed $A$. Its rectangular error
$\sqrt{12M}\exp[-V\eta/(\beta q)]$ is bounded by $C\sqrt q$.
All later estimates need only that $\eta^{-1}$ grows as a fixed
power of $\beta$. Thus using the earlier $\beta^{-1/220}$ instead
would give the weaker exponent $1/165$ in (1).

### Keeping a last edge available in every direction

Take the least ternary width $w\ge N^{4/7}$ and group successive
pairs of ternary digits upwards from width $w$ as in
[polynomial rank §§2–4](../overlap_adjoint_20261205/overlap_polynomial_rank_dec13.md).
Of the $9^4$ offsets $Y$ call one usable if both ternary digits in
each of its four coordinates are nonzero. There are $2^8=256$.
Let $\rho=1-256/9^4$ and let $J$ be least with
$\rho^J\le\eta$. Since $J=O(\log\beta)$, $9^Jw\le b$
eventually. Group the columns by the first usable offset, with
$t<J$ preceding unusable ones and the particular usable $Y$.
Put
$$
 \ell=9^tw,\qquad D_\ell=(b/(9\ell))^4,\qquad s=\ell/3.
$$
In one terminal cell there are $D_\ell$ parents of side $9\ell$.
Each contributes one side-$\ell$ child, at offset $Y\ell$,
restricted to fraction $\rho^t$ of its sites. The whole group
has fraction $\rho^t/9^4$ in the terminal cell. Divide its
restricted rows by the square root of this fraction and denote
the resulting coisometry by $R_y$ for the duration of the group
estimate. The normalization follows by summing identical block
squares at each site. Each child now enters with $D_\ell^{-1/2}$
times its own normalized restricted rows and the exterior
orthogonal transport.

Fix one of the four axes $\mu$ and a cube of shifts
$\{0,\ldots,s-1\}^4$ about an arbitrary base origin.
Split the three transverse coordinates into 27 classes by their
residues modulo three. In one class there are $p=(\ell/9)^3$
transverse points. For **each** such point prescribe its own
longitudinal shift $z$ in $\{0,\ldots,s-1\}$. Stack the $p$
resulting full grids. For each parent select the last side-$\ell$
edge in direction $\mu$ in the finer of the two steps to $Y$.
It exists by the digit restriction. Inside it use the links with
longitudinal starts, relative to the unshifted parent,
$$
 [(Y_\mu-1)\ell+s,\ Y_\mu\ell).
$$
Their length is $L=2\ell/3$ and the interval is contained in
the chosen edge for every $z$. Transverse coordinates of the
edge can precede other moves. In each transverse direction the
coarser digit has already been traversed, so the offset transverse
to $\mu$ is a multiple of $\ell$ between $3\ell$ and $8\ell$
in every such coordinate, before the transverse shift.

These are $M=p\,32^4D_\ell$ distinct words with the following
properties.

* Different transverse shifts are separated by at least three
  modulo $\ell$ on some transverse coordinate. At the same shift
  different parents use disjoint intervals or lines separated by
  $9\ell$. The selected links are distinct, all in direction
  $\mu$, and no two share a plaquette.
* Higher paths to the parents use $\mu$-links on transverse
  $9\ell$ grids. Even across different shifts they avoid the
  selected lines. The two steps down to $Y$ use $\mu$-links on
  transverse $\ell$ grids. These avoid all other shifts' words.
  At one shift the path within one parent uses its selected segment
  once by monotonicity and there is only one chosen child per parent.
* All lower $\mu$-links of a restricted child start in
  $[Y_\mu\ell,(Y_\mu+1)\ell+s)$ modulo $9\ell$ relative to the
  unshifted parent, disjoint from the selected interval even when
  this range wraps. This holds across all shifts. Thermal signs
  are fixed orthogonal factors.

### Controlling a maximal shift before averaging

For this deterministic prescription of the $z$'s, expand the adjoint
action of every word in its nine Haar-centered real entries.
For one entry $G_j$ the stacked map, apart from $D_\ell^{-1/2}$,
is $B(G)=\sum_j G_j T_j$ over the $M$ words. The matrices $T_j$
are exterior by the checks above. Each maps to a single twelve-row
block indexed by shift and terminal cell, with operator norm at
most one and squared Hilbert–Schmidt norm at most twelve. All
children of the same shift have disjoint supports. Hence
$$
 \sum_j T_j T_j^*\le D_\ell 1,\qquad
 H=\sum_j T_j^*T_j\le p1.
$$
The first inequality uses the $D_\ell$ children per output block.
The second sums orthogonal input supports separately for each
shift. Within any one block $T_iT_j^*=0$ for distinct words.

Apply [rectangular words (1)](../overlap_adjoint_20261205/overlap_rectangular_words_dec13.md)
with rank bound $k\le N^{12/7-\epsilon}$, $h=D_\ell$,
$q=4r_b$, $k_0=\lceil A V\eta/L\rceil$ as there.
Indeed $M=V/(9^7\ell)$, $M\le V\eta/\beta$, $L\ge C\beta$,
$q\le V$ eventually and the output size is $12p\,32^4\le12V$.
The input term $\operatorname{Tr}(\Pi H)$ costs at most $kp$.
Adding the nine entries by the triangle inequality gives
$$
 \left\|\sup_\Pi
  \left(\frac1{12\cdot32^4 p}\!
        \sum_{\rm transverse}\|R_y\Pi\|_{\rm HS}^2\right)^{1/2}
         \right\|_{L^q}
 \le C\left(\frac{k}{D_\ell}
        +\frac{k\log^2(2V)}p+\frac{k_0+q}{M}\right)^{1/2}
 \le C_\epsilon\sqrt\eta .                                        \tag{2}
$$
Here $y$ includes the prescribed $z$. Both $p$ and $D_\ell$
are between $N^{12/7}$ times fixed inverse and positive powers
of $\beta$ up to constants. Also $q/M\le C\eta\ell/b$ and
$k_0/M\le C\eta$. All these bounds are uniform in the group.

Taking the maximum over all $s^p$ prescriptions increases (2)
by at most $\exp(p\log(s)/q)$, bounded since
$p\log(s)=o(r_b)$. Thus the longitudinal choice can now depend
on the whole gauge field, separately at every transverse point.
The rectangular word estimate itself was used only at deterministic
choices. Set $a(y)=\|R_y\Pi\|^2\le1$. With averages inside the
cube, sum the 27 classes and square (2) to obtain
$$
 \left\|\sup_\Pi
 \mathbb E_{y_{\ne\mu}}\max_{y_\mu} a(y)\right\|_{L^{2r_b}}
       \le C_\epsilon\eta .                                         \tag{3}
$$
The dimension factor in passing from the normalized
Hilbert–Schmidt square to operator norm squared is fixed.

### Combining four independent coordinate averages

On this cube write $a_\mu(y_{\ne\mu})=\max_{y_\mu} a(y)$.
Pointwise $a^2\le a^{4/3}\le\prod_{\mu=1}^4 a_\mu^{1/3}$.
Averaging gives
$$
 \mathbb E_y a(y)^2\le\prod_{\mu=1}^4
              (\mathbb E_{y_{\ne\mu}}a_\mu)^{1/3}.
$$
Indeed in each of the four coordinates one factor is independent
of it. Apply Hölder with exponents $3,3,3$ to the other three,
leaving their separate coordinate averages under their cube roots.
Repeat for the next coordinate. No independence of link variables
is asserted. Take the supremum over the common projection and
Hölder over gauge fields using (3), since $4r_b/3\le2r_b$.
The result is at most $C_\epsilon\eta^{4/3}$ in $L^{r_b}$.
Averaging cube bases gives the same bound for all origins.

Finally take the fourth root in the origin average, then the
supremum over projections and the $L^{4r_b}$ gauge norm. Triangle
inequalities bound the full result by
$$
 \rho^{J/2}+C_\epsilon\eta^{1/3}
              \sum_{t=0}^{J-1}256\,\rho^{t/2}/81
       \le C'_\epsilon\eta^{1/3}.
$$
The first term uses the exact norm of the remaining restricted rows.
This proves (1), including every column of the original paths.

The same right side in (1) holds with exponent $8/3$ in place
of four. Indeed keep $a^{4/3}$ on the left of the coordinate
inequality. Take the $3/8$ power in the origin average,
the supremum and then $L^{8r_b/3}$ in the last triangle
inequality. Each normalized group now costs $C_\epsilon\eta^{1/2}$
and the remainder costs $\rho^{J/2}\le\eta^{1/2}$.
Raising to $8/3$ proves the assertion.

## 2. Two projections of the low modes and every saturated kernel

Use [ordered pressure §§1–3](../overlap_adjoint_20261205/overlap_ordered_pressure_dec13.md)
with the original untwisted quartet, sign and pole inputs. Order the
squared singular values $v_i$ of $D$ increasingly, once per quartet.
Write $p_0=\prod_i v_i$, $Z_0=\int p_0\,d\mu_\beta$ and $E_0$ for
the original massless expectation. For $x>0$ set
$$
 \begin{aligned}
 u_i&=x^2(1-v_i)/v_i\quad(v_i>0),\\
 U_j&=\prod_{i\le j} x^2(1-v_i)\prod_{i>j}v_i,\\
 T_j(x)&=\frac{x^{2j}}{Z_0}\int p_{2j}^Q\,d\mu_\beta,
 \qquad p_{2j}^Q=[x^{2j}]\,p(xQ^*Q).
 \end{aligned}
$$
For $l\le K$ with $4K\le N^{12/7-\epsilon}$ and $1\le j\le l$,
$$
 \boxed{\displaystyle
 \sqrt{\frac{T_j(x)}{\binom lj}}
 \le (E_0 u_{K+1}^{\,j})^{1/2}
       + C_\epsilon j\,\eta^{2/3}
                 \left(\frac{\int U_j\,d\mu_\beta}{Z_0}\right)^{1/2}.}  \tag{4}
$$
In particular one may take $K=N$ eventually at $\epsilon=1/2$. The power in the
leading product after squaring is $\beta^{-2/25}$, with the later
product paid separately. The same conclusion holds for a fixed
subset of terminal sites using its own $l$ since deleting rows
does not increase their norms.

First take $D$ invertible. In
[consecutive marks §2](../overlap_adjoint_20261205/overlap_consecutive_marks_dec13.md)
use the fine skew matrix $x(D^{-1}-1)$ on the two chiralities
together. Its singular values are $\sqrt{u_i}$, four times each.
Let $\Pi$ project onto its first $K$ quartets of singular vectors,
splitting ties in reducing subspaces and keeping the same splitting
over origins. Such a choice follows by using the paired negative
chiral vectors and their corresponding positive chiral vectors
in that proof, completing on the zero frequency space. At origin
$y$ put $t=\|Q_{b,y}\Pi\|^2$. Write $s_i$ for the singular values
of the compressed skew matrix in decreasing order once per quartet.
The low compression has $i$th such singular value at most
$t\sqrt{u_i}$ by the two outer factors $Q_{b,y}\Pi$ and
$\Pi Q_{b,y}^*$. More explicitly one may use singular value
number $4i-3$ throughout. The omitted part has norm at most
$h=\sqrt{u_{K+1}}$. The variational characterization by best
rank-$(4i-4)$ approximation therefore gives
$$
 s_i\le\sqrt{u_i},\qquad s_i-h\le t\sqrt{u_i}.
$$
For $j\le l$,
$$
 \prod_{i=1}^j s_i-h^j
   =\sum_{a=1}^j h^{j-a}(s_a-h)\prod_{i<a}s_i
   \le jt\prod_{i=1}^j\sqrt{u_i},
$$
since $h\le\sqrt{u_i}$ for $i\le l$. The terminal polynomial
divided by $p_0$ is $\prod_{i\le l}(1+s_i^2)$ at this probe.
Its degree-$2j$ term is bounded by the product of the first $j$
squares times $\binom lj$. Thus at each origin,
$$
 \left(\frac{x^{2j}p_{2j}^{Q_{b,y}}}{\binom lj}\right)^{1/2}
       \le \sqrt{p_0 u_{K+1}^{\,j}}+jt\sqrt{U_j}.                    \tag{5}
$$

On a singular field set the first term on the right to zero.
For $z$ exact zero quartets the coefficient vanishes if $z>j$
or the image of the kernel is deficient. Otherwise use $\Pi$ on
the kernel alone. Its rank is $4z\le4K$. For an isometry $U$
onto this kernel the volume in
[consecutive marks §3](../overlap_adjoint_20261205/overlap_consecutive_marks_dec13.md)
obeys
$$
 \det(U^*Q_{b,y}^*Q_{b,y}U)^{1/2}\le t^{2z}.
$$
The remaining $j-z$ squared frequencies after compression are
bounded in product by $\prod_{i=z+1}^j u_i$. Restoring the
unmarked product and the $x^{2z}$ term leaves at most
$\binom{l-z}{j-z}t^{2z}U_j$ for the numerator on the left
of (5). Since $t^z\le t$, (5) holds in either kernel chirality.

Finally the homogeneous coefficient
$p_{2j}=[m^{2j}]\prod_i(v_i+m^2(1-v_i))$ obeys
$U_j\le x^{2j}p_{2j}\le\binom{3V}j U_j$ by ordering, including
zero factors. Under the probability proportional to $U_j$, the
density relative to the coefficient law is at most $\binom{3V}j$.
Consequently (1) and Hölder bound the mean of
$\langle t^2\rangle$ in this probability by
$C_\epsilon\binom{3V}j^{1/r_b}\eta^{4/3}\le C'_\epsilon\eta^{4/3}$.
Here $l$ is fixed and the coefficient law range includes $j\le l$
eventually by ordered pressure §3. An identically zero integral of
$U_j$ would give zero coefficient directly.
Signed translations leave the integrated numerator unchanged.
Take the $L^2$ triangle inequality in (5) over the origins and
$d\mu_\beta/Z_0$. This proves (4) without any division on a
singular field. The [larger-rank extension (1)](trace_review.md)
at $\gamma=4$ also permits $4K\le N^{3-\epsilon}$ for
$0<\epsilon<3$ in (4).

## 3. A physical window and one product of clipped factors

Use $K=N$, $x=x_b$ and $\delta>0$ fixed. With $B_q(x,\delta)$
exactly the undivided window integrals of
[physical window §1](../overlap_adjoint_20261205/overlap_physical_window_dec16.md),
$B_0=1$, (4) gives
$$
 \sqrt{\frac{T_j(x)}{\binom lj}}
 \le\left(\delta^j+
        \frac{B_j(x,\delta)}{\binom{K+1}j}\right)^{1/2}
    +Cj\,\eta^{2/3}
      \left(\sum_{q=0}^j\delta^{j-q}B_q(x,\delta)\right)^{1/2}.        \tag{6}
$$
Indeed on $u_{K+1}>\delta$ the first $K+1$ labels give at least
$\binom{K+1}j$ contributions of size $p_0 u_{K+1}^j$ on invertible
fields. In $U_j$ keep just those marks with
$x^2(1-v_i)>\delta v_i$ and replace all others by $\delta v_i$.
Every forced zero among the first $j$ stays marked. Thus
$B_q(x_b,\delta)\le C\beta^{2/25}$ through $q=l$ suffices
for bounded terminal normalization, improving the former sufficient
power $3/50$ from using the reflected leading trace alone. If the left sides of these hypotheses are
$o(\beta^{2/25})$ for every fixed $\delta>0$, let $\delta$
decrease to zero after the limit to get convergence to contact.

There is also a test without subset sums. For $l\le r\le K$ put
$$
 C_r(\delta)=\frac1{Z_0}\int
    \prod_{i\le r}\max\{v_i, x_b^2(1-v_i)/\delta\}
    \prod_{i>r}v_i\,d\mu_\beta .
$$
Then
$$
 \boxed{\displaystyle
 \sqrt{\frac{T_j(x_b)}{\binom lj\delta^j}}
 \le C_r(\delta)^{j/(2r)}+
            Cj\,\beta^{-1/25}\sqrt{C_r(\delta)}.}                  \tag{7}
$$
The integrand before normalization dominates $U_j/\delta^j$.
On invertible fields it dominates $p_0 (u_{K+1}/\delta)^r$,
so Jensen in $E_0$ bounds the later term in (4). This proves (7).
In particular take $r=l+\lceil\log\beta\rceil$ eventually.
The single bound $C_r(\delta)\le C\beta^{2/25}$ suffices
for bounded $T(1)=1+\sum_{j=1}^l T_j(x_b)$ of
[the terminal normalization](terminal.md). Indeed
$\limsup C_r(\delta)^{j/r}\le e^{2j/25}$ under that hypothesis.
Only the first $r$ factors can change, and only at singular values
strictly below $x_b/\sqrt{\delta+x_b^2}$. Any fixed multiple of
$1/N$ however small can be used as an upper limit by taking
$\delta$ large. If $C_r(\delta)=o(\beta^{2/25})$ for every
fixed $\delta>0$, the same limit argument gives $T(1)\to1$.
This test uses more ordered slots than (6) and does not require
control of all positions in the window.

### Consequence for the cyclic response

For clarity, at $k\ge2$, $0<a\le x_b$ and with precisely
$R_k(a), Z_k(a), A_k(a)$ of
[reflected transfer §§1 and 4](../overlap_adjoint_20261205/overlap_reflected_transfer_dec16.md),
(4) gives
$$
 T_j(x_b)\le C_l (x_b/a)^{2j}\beta^{-2/25} Z_k(a)/Z_0 .
$$
Use (4) at $x=a$. The single factors of $R_k(a)$ dominate
$\max(v_i,a^2(1-v_i))$ including at zero, hence $U_j\le R_k(a)$.
When $u_{K+1}\le16/\log^2 K$ its $j$th power is bounded by
$C_l\beta^{-2/25}$ at $K=N$. Otherwise on an invertible field
the first $j$ factors cover $u_{K+1}^{\,j}$ relative to $p_0$.
Each remaining factor through $K$ contributes a ratio at least
$1+4e^{-2/\sqrt{u_{K+1}}}\ge1+4/\sqrt K$ by the same
hyperbolic inequality as in reflected transfer §4. Thus
$p_0 u_{K+1}^{\,j}\le e^{-\sqrt K}R_k(a)$ eventually on this set.
Since $Z_k(a)\ge Z_0$ the claim follows by homogeneity.
For the all-weight contact error $D_N$ of that comparison,
$D_N\le\sqrt{\Delta(2+\Delta)}$ with
$\Delta=\sum_{j=1}^l T_j(x_b)$. A bounded cyclic ratio at
$a=x_b$ therefore gives $D_N\le C_l\beta^{-1/25}$.
If instead $D_N$ is bounded below by a fixed positive number,
then $\Delta\ge\sqrt{1+D_N^2}-1$ and
[cyclic masses (8)](../chiral_flow_20261216/chiral/mass_quotient.md)
gives
$$
 Z_k(a)/Z_0\ge c_l(a/x_b)^{2l}\beta^{2/25},
 \qquad A_k(a)\ge 2-C_l(x_b/a)^{2l}\beta^{-2/25}
$$
with constants also depending on the lower bound. At
$a=x_b\beta^{-\alpha}$ this excludes a uniform response
strictly below two whenever $0\le\alpha<1/(25l)$.

## 4. One bounded test under the original terminal top

One can use the transported rows directly and dispense with all
ordered products in a necessary and sufficient test. Keep
$n=4l$ fixed and write $p_b=p(x_b Q^*Q)$, $E_1$ for probability
with density $p_b/(Z_0 T(1))$. Let $\xi$ be an independent
complex Gaussian in $n$ dimensions of density
$\pi^{-n}\exp(-\|\xi\|^2)$. For any fixed $\tau>0$ project by
$\Pi_\tau$ onto the singular space of $D$ with singular values
at most $\tau x_b$, including all of the kernel. For $\tau=\infty$
take the identity. Use a single right hand side
$$
  u\in\operatorname{Ran}\Pi_\tau,\qquad
  Du=\Pi_\tau(1-D)Q^*\xi,\qquad H_\tau=x_b^2\|Q u\|^2 .
$$
Set $H_\tau=+\infty$ if the equation fails to have a unique solution
or if $p_b=0$. Put $q_\tau=E_1\mathbb E_\xi e^{-H_\tau}$,
$\kappa=(\sqrt{4+\tau^{-2}}+\tau^{-1})/2$. Then
$$
 \boxed{\displaystyle
   \kappa^{-n/2}q_\tau^{-1/4}\le T(1)
                         \le\kappa^{n/2}q_\tau^{-1}.}                \tag{8}
$$
In particular for **any** fixed $\tau>0$, boundedness is equivalent
to a positive lower bound on the probability that this one
random solve has $H_\tau\le M$ for some fixed finite $M$. Indeed
$e^{-M}\Pr(H_\tau\le M)\le q_\tau\le\Pr(H_\tau\le M)+e^{-M}$.
Neither eigenvalue counting nor any change of the physical top
weight enters this test. At $\tau=\infty$ it is dimension free.
At very small $\tau$ its constants can be large.

On $p_b>0$ a singular $D$ has its full kernel seen by $Q$ by
[terminal §1](terminal.md). The equation is then inconsistent for
almost every $\xi$, since projection on the kernel requires
$(Q U)^*\xi=0$ with $U$ an isometry onto that nonzero kernel.
These fields remain in the sampling probability. At zero top,
$p_0=0$ too. On invertible fields $D$ is normal, the spectral
projection commutes with $D$, and
$$
 B_\tau=x_b Q(D^{-1}-1)\Pi_\tau Q^*,\qquad
 \mathbb E_\xi e^{-H_\tau}=\det(1+B_\tau^*B_\tau)^{-1}.
$$
Indeed each squared singular value $\lambda$ gives the integral
$\int_0^\infty e^{-(1+\lambda)t}\,dt=(1+\lambda)^{-1}$.
For $\tau=\infty$ this conditional average is $(p_0/p_b)^4$
by the skew determinant and quartet identity in §2.
For finite $\tau$ the omitted skew block has norm at most
$\tau^{-1}$ since $x_b\sqrt{1-v}/\sqrt v\le\tau^{-1}$ there.
For any terminal vector the pair of lengths
$(\|v\|,\|B_\tau v\|)$ bounds the corresponding pair for
$B_\infty$ componentwise after multiplication by the matrix
$$
 \begin{pmatrix}1&0\\ \tau^{-1}&1\end{pmatrix}
$$
of norm $\kappa$. The reverse comparison holds as well.
Thus the two positive determinant matrices bound one another
in quadratic form up to $\kappa^2$.
Writing $g=\mathbb E_\xi e^{-H_\tau}$, it follows that
$$
 \kappa^{-n/2}g\le \kappa^{-n/2}g^{1/4}
      \le p_0/p_b\le\kappa^{n/2}g^{1/4}
 \qquad(p_b>0).
$$
Integrate in $E_1$, using $E_1(p_0/p_b)=1/T(1)$ and Jensen
on the right. This gives (8).

The projection estimate (1) and upper bounds (4), (6)–(8)
hold on the actual laws. A uniform bound on the necessary
physical low response remains open. In particular (1) averages
origins and cannot directly replace the constraint at the
fixed origin in the test (8).

[Exact checks](check_low.py) exercise the digit partition,
maximal shift geometry, coordinate inequality, ordered products,
kernel factors and the determinant comparison.

Signed by OpenAI Codex GPT-6 /root/overlap under Li Botao.
