# A polynomial upper bound on the full overlap derivative integral

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at B08.5.
Li Botao, operator. OpenAI Codex GPT-6 /root, 19 December 2026 UTC.
Use [the complete Haar density and unit generators](overlap_link_fisher_dec19.md)
and [the conditional count and terminal quadratic](overlap_count_energy_dec19.md)
at **9d10b138ef011c3c5099a7212fe54f7c14a37df1**. Keep their entire
thermal family, the gap $H^2\ge1/2$ on the support and the fixed
terminal rank $4l=12\cdot32^4$.

## 1. All links together

For $b>1$ and $0<a\le1$ use polynomial strength $a$, $x=2\sqrt a/(b+1)$.
For a unit left derivative $X$ write $F_X(a)$ for the conditional
Fisher quantity in count energy (1). Put $s=\beta^{-53/50}$ as in
[reflected pressure (1)](overlap_reflected_pressure_dec16.md).
At fixed source origin or in the joint translated law,
$$
 \boxed{\displaystyle
 \sum_{\substack{X=X_e^i\\\mathrm{positive\ links,\ three\ colors}}}
   \left(I_X+E_a F_X(a)+E_a\|XA_a\|_{\rm HS}^2\right)
          \le C_l (V s)^4 .}                                        \tag{1}
$$
This replaces the exponential price of the supremum-derivative
estimate divided by the vacuum. The bound holds uniformly in
strength, including strengths depending arbitrarily on the cutoff.
It implies the same bound for the summed $A_X(a)=E_a[(Xm_a)^2]$
by count energy (1). It also bounds
$\sum_X Z_a^{-1}\int_0^a Z_u A_X(u)\,du/u$ by count energy (2).
The price still grows with the volume.

We work at one origin. Split off the collar product
$w_*=\prod_f w(U_f)$, keeping the Wilson exponential in the analytic
factor. Below $p$ denotes in turn any of the nonnegative densities
$$
              p_a,\qquad a^j b_j\ (0\le j\le l),\qquad
              p_a(1+h)
$$
from the count calculation, where $h$ is a real or imaginary part of
an entry of $A_a$. They have total integrals at most $2Z_a$. The last
list uses the smooth undivided extensions. No lower bound on any
individual integral is needed. The proof estimates
$\int (Xp)^2/p$ with null sets assigned zero.

## 2. Derivatives of the nonanalytic collar

For a choice of signs on **all** positive links, move each $U_e$ by
left multiplication by $\exp(t B_e)$, with $B_e$ either sign of one
of the generators $\mathrm i\sigma_i$. Use inverses on reversed
links. The joint orbit has period $2\pi$. Write $X$ temporarily for
its derivative, and $\mathbb E_{\rm g}$ for expectation under the
normalized pure gauge product including the collar.

First for any set $S$ of faces,
$$
 \mathbb E_{\rm g}\prod_{f\in S} w(U_f)^{-1/3}\le C^{|S|}.            \tag{2}
$$
Assign each face to its smaller axis in an ordering of the four
axes. Within each of the three possible groups use the assigned
axis as transfer time. Removing $w$ on one crossing face replaces
the convolution $W_\beta$ by $e^{(\beta/2)\operatorname{Tr}}$.
The latter is dominated in positive-operator order by the former
times $(\int w)^{-1}$, because $w-\int w$ is of positive type by
[the character expansion, §§2–3](gauge_weight.md).
Each crossing uses its own edge convolution. For $q$ replacements on
one step, tensoring, restricting and sandwiching give
$0\le T'\le(\int w)^{-q}T$ for the pure transfers there. Thus
$\|T'\|_N\le(\int w)^{-q}\|T\|_N$ by eigenvalue monotonicity.
Apply Schatten Hölder to the $N$ steps, allowing a different
subset on each, and divide by $\operatorname{Tr}T^N$. This bounds
the inverse first-power product for that axis group, since integrating
the modified nonnegative weight also outside the old support only
increases its integral. Ordinary Hölder across the three groups gives
(2). The argument uses positivity only for the pure gauge transfer.

For a single face and $k\ge1$ one has
$$
             |X^k w(U_f)|\le C^{k+1}(k!)^2 w(U_f)^{5/6}.             \tag{3}
$$
Indeed the moving bump in the convolution defining $w$ has the form
$\exp(-1/d(t))$ on $d(t)>0$ with
$d(t)=1-240^2(2-\operatorname{Tr}(U_f(t)^{-1}V'))$ for the
integration variable $V'$. Its inner argument $d$ is analytic with
bounded derivative in a fixed strip by the four unit-speed factors.
For $d(0)>0$ use the disk of radius $c d(0)$ with a sufficiently
small absolute $c$. There $\operatorname{Re}(1/d(t))\ge 11/(12d(0))$.
Cauchy's formula gives $k!(c d(0))^{-k}\exp(-11/(12d(0)))$.
Use $d^{-k} e^{-1/(12d)}\le12^k k!$ and retain the other $5/6$
in the exponential. At $d(0)\le0$ the derivative is zero. Integrate
against the fixed bump and use Hölder to get (3).

For $k\ge1$, expand $X^k w_*$ by the product rule and use (2)–(3)
on the $q$ hit faces. If their positive derivative orders are
$k_1,\ldots,k_q$ with sum $k$, then $\prod_i k_i!\le(k-q+1)!$,
by combining two positive parts at a time. Consequently
$$
 \begin{aligned}
 \left\|\frac{X^k w_*}{w_*}\right\|_{L^2(\mathbb P_{\rm g})}
 &\le C^{k+1} k!
 \sum_{\substack{1\le q\le\min(k,6V)\\\mathrm{hit\ counts}}}
  \binom{6V}q\binom{k-1}{q-1}(k-q+1)!\\
 &\le C^{k+1}(k!)^2 e^{C\sqrt V}.                                  \tag{4}
 \end{aligned}
$$
For the second step the last two factors in the summand have
product at most $k!/(q-1)!$. Bound the remaining series using
$q\le 2^q$ and $\sum_{\substack{q\ge0\\\mathrm{series}}}z^{2q}/(q!)^2
\le e^{2z}$ for $z\ge0$. Equation (4) also holds at $k=0$.

## 3. Vertical shifts of the analytic part

Write $p=w_* J$, with $J$ the Wilson exponential times its fermionic
coefficient. Let $Z_{\rm g}$ be the pure partition. Uniformly in
$0\le r\le\beta^{-2}$ and either sign of the imaginary shift,
$$
 \mathbb E_{\rm g}\left[
 \left(\frac{Z_{\rm g}}{Z_a}
  e^{-(\beta/2)\sum_{f\ \mathrm{faces}}\operatorname{Tr}U_f}
  |J(U(\mathrm i r))|\right)^2\right]\le e^{C_l V s}.                \tag{5}
$$
To see this, the real part of the trace changes by at most $C r^2$
on each face. Its linear derivative on the real orbit is real.
The Wilson exponential therefore costs $e^{C\beta V r^2}$.
For the fermionic part use the simultaneous minor estimate of
[imaginary shifts (1), §3](imaginary_link_shifts_dec12.md)
with floor $\beta^{-1}$, and the second moment in
[the thermal chart §1](overlap_thermal_chart_dec19.md).
There are at most $2l$ distinct terminal charge pairs in the
Pfaffian expansion with $L=D+\alpha Q_b^*Q_b$,
$\alpha=x/(1-x)\le1$. Each pair uses transported rows of
norm at most $e^{8b/\beta}$ on the contour and costs at most
$\beta e^{16b/\beta}$ against the common clipped product.
The finite scalar $(1-x)^{2l}$ is at most one.
For $a^j b_j$, expand $(1-x)^{2l-k} x^k$ at each pair count $k$
and retain the required power $x^{2j}$, with a cost bounded by
a constant depending on $l$. For $p_a A_a$, use
$(1+\alpha)(1-\alpha Q_b L^{-1} Q_b^*)$ and the undivided
cofactor identity of count energy §2. The second term adds at most
one row pair to the expansion and has bounded scalar prefactor.
One can take real or imaginary parts on the real orbit by continuing
the entry and the conjugate entry at the conjugate argument.
All costs beyond the common product contribute at most
$C_l(1+b/\beta+\log\beta)$ to the logarithm, which is $o(Vs)$.
This proves (5) using $Z_a\ge Z_0$. All contour statements are
local to the real closed support. They do not require a holomorphic
continuation of $w_*$.

For $n>0$ integer, along the joint orbit starting at any $U$ put
$$
 F_k(r)=\int_0^{2\pi}e^{-\mathrm i nt}
       (X^k w_*)(U(t))\,J(U(t-\mathrm i r))\,\frac{dt}{2\pi}.
$$
On real angles off the support the integrand is extended by zero.
The fixed gap neighborhood and the flat vanishing at its outer
boundary justify differentiation and integration by parts. By
the chain rule
$$
                  F_k'(r)= n F_k(r)+\mathrm i F_{k+1}(r).
$$
Haar invariance, Cauchy–Schwarz and (4)–(5) give
$\|F_k(r)\|_{L^1(dU)}\le Z_a e^{C_l Vs} C^{k+1}(k!)^2$,
absorbing $\sqrt V$ into $Vs$. Integrating the differential identity
backwards $K$ times gives for $0<R\le\beta^{-2}$
$$
 \frac{\|F_0(0)\|_1}{Z_a e^{C_l V s}}
 \le C e^{-nR}\sum_{\substack{0\le k<K\\\mathrm{orders}}}
                         (C R)^k k!
       +C^{K+1}\frac{(K!)^2}{n^K}.                                  \tag{6}
$$
Indeed the last integral uses
$\int_0^\infty e^{-nr}r^{K-1}dr/(K-1)!=n^{-K}$.
For $n\ge\beta^4$ take $K=\lfloor c\sqrt n\rfloor$ and
$R=c/\sqrt n$ with $c>0$ sufficiently small. The sum is then
bounded by a geometric series and the last term by $C 2^{-K}$.
For negative frequencies use reality. Thus the $n$th orbit
Fourier coefficient $p_n$ satisfies
$$
       \|p_n\|_1/Z_a\le C\exp(C_l V s-c'\sqrt{|n|})
                         \quad (|n|\ge\beta^4).                       \tag{7}
$$

## 4. Recovering a logarithmic derivative

Choose $D_0=\lceil C'_l(Vs)^2\rceil$ for sufficiently large fixed $C'_l$.
For large $N$ it exceeds $\beta^4$. Equation (7) gives
$$
      \sum_{\substack{|n|>D_0\\\mathrm{frequencies}}}
                  |n|^j\|p_n\|_1\le Z_a,\qquad 0\le j\le3 .
$$
For the low frequencies use a smooth real cutoff $\phi$ equal to
one on $[-1,1]$, zero outside $[-2,2]$ and between zero and one.
The convolution kernel for the multiplier
$(\mathrm i n)^j\phi(n/D_0)$ has circle $L^1$ norm at most $C_j D_0^j$.
Indeed the sum of absolute coefficients is bounded by $C_j D_0^{j+1}$
and their second differences have absolute sum at most
$C_j D_0^{j-1}$ by two integrations of a bounded second derivative
after rescaling. Multiply the kernel by $(1-e^{\mathrm i t})^2$
for the latter bound and integrate on either side of $|t|=D_0^{-1}$
in $[-\pi,\pi]$. Haar invariance now gives
$$
             \|X^j p\|_1\le C_j Z_a D_0^j,\qquad 0\le j\le3.         \tag{8}
$$

On each orbit at a positive value of $p$, let $H$ be the supremum
of $|X^2 p|$ within distance $D_0^{-1}$ of the point.
If $|Xp|\le H/D_0$ then $(Xp)^2/p\le2H$ by Taylor's inequality
at the minimizing time of the quadratic bound (with the zero case
immediate). Otherwise use $- \operatorname{sgn}(Xp)/D_0$ as time
to obtain $|Xp|\le 2D_0 p$. Since
$\int H\,dU\le\|X^2p\|_1+2D_0^{-1}\|X^3p\|_1$, (8) proves
$$
               \int_{p>0}\frac{(Xp)^2}{p}\,dU
                         \le C Z_a D_0^2 .                           \tag{9}
$$
This estimate costs the square of the bandwidth **once** for the
entire lattice. Take the signs independently fair and keep the same
color at every link. Averaging (9) kills every cross term. Repeat
for three colors. The resulting sum proves (1) for $I_X$.
Apply the same argument to $a^j b_j$, sum over the $l+1$ counts
and use the subtraction in count energy (1) for $E_a F_X(a)$.
Finally
$$
 p_a (Xh)^2 \le 4\frac{(X[p_a(1+h)])^2}{p_a(1+h)}
                  +8\frac{(Xp_a)^2}{p_a}
$$
on the positive chart, interpreting the first ratio as zero at $1+h=0$,
where $Xh=0$ by minimality.
Use (9) again and sum all entries for the matrix term. All estimates
hold at any one origin. Averaging preserves (1).

In the translated law a fixed link and color in any one direction
therefore costs at most $C_l V^3\beta^{-106/25}$ for each scalar
term of (1), since translations give $V$ identical readings.
The lower bound for $I_X$ in the link calculation is compatible
with this. No cutoff-independent bound on the unsmoothed conditional
count derivatives or on the terminal normalization has been proved.
