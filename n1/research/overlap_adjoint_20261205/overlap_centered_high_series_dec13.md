# Restoring the overlap sources from one derivative and a short series

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

## 1. The first derivative at the original low source

Use [relative restoration (1)–(4)](overlap_relative_high_restoration_dec13.md)
**ca7313a6b2160d5936196c3b457aaf3ebc0aa319** with the full adjoint
thermal half overlap $D$, periodic gauge and spatial spin,
antiperiodic time spin, original positive Majorana exponent,
auxiliary division and smooth gauge collar $d\mu_\beta$.
Take $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a compact
positive interval, ternary width $b\le N/32$, $2R=12V/b^4$
rows on the grid, $2R'$ rows $Q$ on a nonempty tested subset,
$s_b=(1+b^{-1})/2$, $x_b=2/(b+1)$ and $0<h\le1$.

Use [saturated rows (1)](overlap_saturated_rows_dec13.md)
**f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1**, with $R'$ tested pairs.
Let $F(z)$ denote the ordinary polynomial with its high
quadratic multiplied by $z$, so $F(0)=F_h$ keeps the high
vacuum product and the full contact, $F(1)=F$ restores
the original source. Take the Hilbert coefficient norm
$N_a$ at degree $2a$ in units $s_b^a\sqrt{\binom{R'}a}$.
For $2r=\dim\ker D$ with full kernel image rank write
$L,E$ for the low and high matrices on $(Q\ker D)^\perp$
including $x_b$. Both are anti-Hermitian for the original
real splitting. This uses the circle identity from the
[November involution and half overlap, lines 14–20 and 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**. On the admitted
kernel the self-adjoint polarity squares to one, hence
$2D-1$ is unitary and $D^{-1}-1$ is anti-Hermitian
on the positive singular space.

At $r<a\le R'$ put $n=R'-r$, $m=a-r$ and use the real
logarithmic derivative at the low endpoint,

$$
 \gamma_a=\left.\frac{d}{dt}\log N_a(F(t))\right|_{t=0},
 \qquad c_a=\frac{m}{4n}\operatorname{Tr}(E^\dagger E).
$$

Take both numbers zero for $a\le r$ or deficient
image rank. In these cases the degree is constant in $z$.
For all other cases and every complex $z$,

$$
 \boxed{\begin{aligned}
 N_a(e^{-\gamma_a z}F(z))&\le e^{c_a|z|^2}N_a(F_h),\\
 \left|\log\frac{N_a(F)}{N_a(F_h)}-\gamma_a\right|&\le c_a .
 \end{aligned}}                                                       \tag{1}
$$

Use the second line only at positive norm. At the top
degree $a=R'$ the two norms are the full and low positive
mass insertions $p(x_b),p_h(x_b)$ on $Q^TQ$ and

$$
 \gamma_{R'}=\tfrac12\operatorname{Tr}
                   [(1+L^\dagger L)^{-1}L^\dagger E] .
$$

This is [scalar difference (3)](overlap_scalar_difference_dec13.md)
**4a2d1efdc6bb0cde5e3aa816ab7e4533325f6a7d** at the low endpoint.
It is a single mixed trace. The exponential in (1) only
rearranges a series for the original observable. All
factors are restored before comparison in the original
massless partition units.

## 2. Concavity and both signs of the second derivative

At any real $t$ take the skew congruence of
[degree phase §§2–3](overlap_degree_phase_dec13.md)
**e3cac9f9a499c07975781883066a28904b7003ec** for
$(1+L+tE)C^{-1}$ on the complement, with charge $C$.
Write $d_i\ge1$ for its positive pair sizes and
$w_i=d_i^2$. In this one fixed basis let $b_i$ be
the upper entry on pair $i$ of the transformed
$E C^{-1}$ and $y_i$ the mean of the two squared
column norms of that derivative on the pair. Write
$e_m$ for the elementary symmetric polynomial of order
$m$. In the size-$m$ subset probability proportional to
the product of the selected $w_i$, let $p_i$ denote
the probability of selecting $i$. For $m=n$ use
$p_i=1$. The diagonal pair averages of the perturbed
Gram matrix at $t+z$ are exactly

$$
        v_i=w_i+2d_i\operatorname{Re}(z b_i)+|z|^2 y_i .
$$

By [complex high modes §2](overlap_complex_high_modes_dec13.md)
**f5c19c9ef952e0bb5233e985da59fb36862a0991** the ratio of squared
degree norms at $t+z,t$ is bounded by $e_m(v)/e_m(w)$.
Indeed the squared singular values occur in pairs.
The matrix of squared basis overlaps averaged over
pairs is doubly stochastic, and averaging increases
$e_m$ on the nonnegative cone.

For $v>0$ entrywise, concavity of $\log e_m$ gives

$$
 \begin{aligned}
 \log \frac{e_m(v)}{e_m(w)}
 &\le\sum_{i\ {\rm pairs}}\frac{p_i}{w_i}(v_i-w_i)\\
 &=2\operatorname{Re}\left(z
             \sum_{i\ {\rm pairs}}p_i b_i/d_i\right)
          +|z|^2\sum_{i\ {\rm pairs}}p_i y_i/w_i .
 \end{aligned}                                                       \tag{2}
$$

For clarity, the real-root calculation in degree phase
§3 applied at each positive point on the segment says
that the restriction of $e_m$ to this real line has
only real zeros, or is constant. Its logarithm has
nonpositive second derivative there by factorization.
Its gradient divided by its value has entries $p_i/w_i$.
Use continuity after exponentiation for zero entries.
The sum multiplying $z$ is real by the physical phase
calculation there and equals $(\log N_a(F(t)))'$ by
differentiation. Also $p_i/w_i\le m/n$ there, including
$m=n$ by $w_i\ge1$, and $2\sum_{i\ {\rm pairs}} y_i
=\operatorname{Tr}(E^\dagger E)$. This proves the first
line of (1) at any real center, with its own derivative.

To obtain the lower bound with the same constant,
write $u(t,y)=\log N_a(F(t+iy))$. It is smooth near
every real point of positive norm. For the corresponding
holomorphic degree vector $f$ with constant divisor,

$$
 u_{tt}+u_{yy}
   = 2\frac{\|f\|^2\|f'\|^2-|\langle f,f'\rangle|^2}{\|f\|^4}
   \ge0 .
$$

The first line at $t$ bounds each of $u_{tt},u_{yy}$
above by $2c_a$ at $(t,0)$ by symmetric differences.
Thus $-2c_a\le u_{tt}(t,0)\le2c_a$. Integrate with
weight $1-t$ from zero to one. No lower bound on a
complex determinant away from the real path is used.

## 3. Number of high insertions

For integer $j\ge1$ use the following vector at degree
$2a$. Coefficient extraction is in the high parameter
alone, at the original low mass.

$$
 e^{\gamma_a}\sum_{\substack{0\le k<j\\{\rm Taylor\ orders}}}
                [z^k]\left(e^{-\gamma_a z}F(z)\right).              \tag{3}
$$

Only terms with at most $j-1$ high pairs are needed
besides the scalar derivative. The expression uses the
finite coefficients of $F$ even if $j$ exceeds the
degree. At $j=1$ it is $e^{\gamma_a}F_h$.

The $N_a$ error from $F$ is at most

$$
 \boxed{\displaystyle
        e^{2c_a}\left(\frac{2e c_a}{j}\right)^{j/2}N_a(F) .}         \tag{4}
$$

Here $e$ is the natural exponential base. For
$c_a>0$ apply Parseval to the first line of (1) on
radius $\rho>1$. Cauchy–Schwarz on the omitted
coefficients costs
$\rho^{1-j}e^{c_a\rho^2}/\sqrt{\rho^2-1}$ times
$e^{\gamma_a}N_a(F_h)$. Choose $\rho^2=1+j/(2c_a)$,
use $1+j/(2c_a)\ge j/(2c_a)$ with exponent $(1-j)/2$,
then (1). At $c_a=0$ let the radius tend to infinity.

For the complete polynomial with arbitrary finite
nonnegative site weights $W$, use (3) with $\gamma_{R'}$
on the entire $F(z,W)$. Divide the Hilbert norm by the
norm of its contact $G(W)$ and take the supremum over $W$
at each field. The very same bound (4) holds with
$a=R'$ and $N_{R'}(F)=p(x_b)$ on its right.
Indeed [all-weight supremum (3)](overlap_all_weight_supremum_dec13.md)
**d602d6f8eb6379a033603e6922dfbb6c0ac78212** and scalar difference (3)
give the first line of (1) in this norm for each
$W$ with right side $e^{c_{R'}|z|^2}p_h(x_b)$.
Apply Parseval before taking the supremum. This
also retains weights that vanish on a kernel image.

## 4. The estimate under the physical gauge integral

Use $\beta^{221/440}\le b\le N/32$, $x_b\le h\le1$,
$s=\beta^{-221/220}$ and sufficiently large $N$.
As in relative restoration set

$$
 \theta=\min\left(1,\frac{R(b^{-1}+\beta^{-441/1100})}{R'h}\right).
$$

Let $\mathcal N_a$ integrate $N_a$ against
$d\mu_\beta/Z_0$ with $Z_0=\int p_0\,d\mu_\beta$.
There is a fixed $C$ such that with
$D_a=C a\theta (x_b/h)^2$ the integrated error
of (3) is at most

$$
         e^{2D_a}(2eD_a/j)^{j/2}\mathcal N_a(F)+e^{-Vs}.            \tag{5}
$$

This includes the supremum version at $a=R'$.
Indeed $c_a\le D_a$ on the common event by relative
restoration (3) and $m/n\le a/R'$. Everywhere
$c_a\le R/2$ since $\|E\|\le x_b/h\le1$.
The multiplier in (4) is at most $e^{3c_a}$
by maximizing its logarithm in $j$. Since
$R\le6Vs^2$, the proof of relative restoration (4)
absorbs this loss by increasing the fixed event constant.
Use $N_a(F)\le p(x_b)$ by
[ordinary degrees (1)](overlap_ordinary_degrees_dec13.md)
**267cf8fcbc8ae51faf3076381eb5244caede2cf7**.
For example $j\ge 32(D_a+u)$ with $u\ge1$ makes
the first multiplier at most $e^{-u}$. If $x_b/h\to0$
and $R'\to\infty$, taking $u\to\infty$ with $u/R'\to0$
requires only $o(R')$ high insertions for vanishing
relative error, since $\mathcal N_a(F)\ge1$.

At $D_a\to0$ even $j=1$ suffices. More precisely
(1) gives

$$
 \left|\frac{\int e^{\gamma_a}N_a(F_h)\,d\mu_\beta}
                  {\int N_a(F)\,d\mu_\beta}-1\right|
          \le e^{D_a}-1+e^{-Vs}.                                    \tag{6}
$$

Use $e^{\gamma_a}N_a(F_h)\le e^{c_a}N_a(F)$
on the exceptional event. Thus boundedness of this
one corrected low integral in $Z_0$ units suffices
for absolute convergence of (3) at $j=1$.
For $R'=R$ and fixed $0<h<1$ this applies at
$b$ between fixed positive multiples of
$N^{2/3}\beta^{-\gamma}$ with $\gamma<441/6600$.
For $b=N/32$ the relative scalar error in (6)
is bounded by $C_h\beta^{-441/1100}/N^2$.

In the same $D_a\to0$ regime the integrated error
of using $F_h$ alone, divided by $\mathcal N_a(F)$,
tends to zero exactly when

$$
  \frac{\int |e^{\gamma_a}-1|N_a(F_h)\,d\mu_\beta}
       {\int N_a(F)\,d\mu_\beta}\longrightarrow0 .
$$

Apply both triangle inequalities with (3) at $j=1$,
using the exact all-weight supremum for $F_h$ in
the complete case. A signed cancellation in (6)
does not verify this last absolute test. The size
of the corrected low integral at the physical mass
remains open.

[Exact checks](check_overlap_centered_high_series_dec13.py)
test the two curvatures, diagonal averaging, mixed
trace, high orders and rate constants.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
