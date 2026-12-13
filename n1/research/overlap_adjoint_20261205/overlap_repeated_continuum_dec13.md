# Fourier limit of the higher repeated inverse at every separation

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

We evaluate the higher powers proposed by Li Botao and
ChatGPT GPT-6.2 in [the trace calculation §2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7678545137)
and [the kernel calculation §2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7679534479).
The following bound also applies at increasing order and
beyond bounded rescaled displacements.

## 1. Uniform estimate

Use [the repeated grid (1)](overlap_repeated_grid_dec13.md)
**72420379ee90bc858577f7dc324f4e67d392bc9e**. Keep the full adjoint half overlap $D$,
original smooth gauge collar and positive Majorana
exponent, periodic links and space spin, antiperiodic
time. Take $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval and
$u_0=\sqrt{\log\beta/\beta}$. Use any original sea mass
in $[0,1]$, any homogeneous coefficient law through
$j_{\rm f}(1/2)$ or the original massless terminal top
in its own normalization. The positive probe $0<m\le1$
in the full repeated inverse $\mathcal R_r(m)$ is
independent of the law.

For integer $r\ge3$ take $\lambda=m/\sqrt r$, and use
the following rescaling of the proposed Fourier integral:

$$
 \begin{aligned}
 {\cal K}_r(y)&=\int_{\mathbb R^4}
       \frac{e^{\mathrm i p\cdot y}}{(1+|p|^2/4)^r}\frac{d^4p}{(2\pi)^4},\\
 r^2{\cal K}_r(\sqrt r\,y)&=\int_{\mathbb R^4}
       e^{\mathrm i p\cdot y}(1+|p|^2/(4r))^{-r}\frac{d^4p}{(2\pi)^4}.
 \end{aligned}
$$

For $u_0\le\lambda$ and all sufficiently large $N$,
on the common event and in expectation,

$$
 \boxed{\begin{aligned}
 &\sup_z\frac1V\sum_{x\ {\rm sites}}
 \left\|r^2m^{2r-4}\mathcal R_r(m)(x+z,x)
  -\eta(x,z)P(x+z,x)\, r^2{\cal K}_r(mz)\right\|_1\\
 &\hspace{12mm}\le C\left[(u_0/\lambda)^{1/3}
            +\lambda^2\log(2/\lambda)+\frac1{N\lambda}\right].
 \end{aligned}}                                                       \tag{1}
$$

Use the ordered transport $P$ times spin identity, the
seam sign $\eta$ and all centered displacements $z$ as
in repeated grid. Norms are trace norms on spin-color
blocks. At $r\ge4$ the logarithm can be omitted. Replacing
$r^2{\cal K}_r(mz)$ by $\pi^{-2}e^{-|\lambda z|^2}$
costs at most an additional

$$
           \frac{12}{\pi^2}\frac{3r-2}{(r-1)(r-2)}.                 \tag{2}
$$

In particular the Gaussian limit holds whenever
$r\to\infty$ and $r u_0^2/m^2\to0$, even if the probe
mass stays fixed.

## 2. Comparing the two scalar symbols at the grid points

Let $v(p)=|D_{\rm f}(p)|^2$ on the centered momentum
cube, and put $a(p)=v(p)/(1-v(p))$, using infinity
at $v=1$. By [the free symbol §1](free_anchor.md)
**a6630ce6ec7a0ac0f3a639699374b2165152c787**,
$v(p)=|p|^2/4+O(|p|^4)$ at zero by expansion of
the cosines and the square root, whose square differs
from one only at fourth order. The only zero is there,
since vanishing requires all sines zero and the Wilson
scalar negative. Thus $a(p)\ge c|p|^2$ everywhere and
$|a(p)-|p|^2/4|\le C|p|^4$ on a fixed small ball.

For $x\ge0$ write $L_r(x)=(1+x/r)^{-r}$. Then

$$
          0<L_r(x)\le C(1+x)^{-3},\qquad
          |L'_r(x)|=(1+x/r)^{-r-1}\le C(1+x)^{-4}.
$$

The inverse powers follow by retaining the constant
and highest needed term of degrees three and four in
the two binomial denominators. The coefficients of
these degrees are bounded below at $r\ge3$ by
$\binom r3/r^3\ge1/27$ and
$\binom{r+1}4/r^4\ge1/108$. At $r\ge4$ each decay
power may be increased by one by the same argument.
With $\xi=p/\lambda$ this gives inside the ball

$$
 \left| L_r(a(p)/\lambda^2)-L_r(|\xi|^2/4)\right|
                \le C\lambda^2|\xi|^4(1+|\xi|^2)^{-4}.             \tag{3}
$$

The first term times $\lambda^{-4}$ is exactly the
scaled free multiplier of repeated grid (2).

Use the entire shifted grid in $\xi$ of side
$h=2\pi/(N\lambda)$, including the temporal half step.
For $h\le1$, any ball of radius $M\ge1$ contains
at most $C(M/h)^4$ grid points by disjoint cells.
Each point has weight $h^4/(2\pi)^4=1/(V\lambda^4)$.
Thus the sum in (3) costs $C\lambda^2$ up to radius
one and $C\lambda^2$ on every doubled shell through
$C/\lambda$. On the complementary part of the cube
and for the added model grid points outside the cube,
the bound $C(1+|\xi|^2)^{-3}$ costs $C\lambda^2$ in
total by the geometric sum starting at $c/\lambda$.
For $r\ge4$ the shell costs in (3) decrease by a
summable additional factor $M^{-2}$. These bounds
are unchanged by phases of modulus one.

## 3. The Fourier comparison for large translations

Let $g(\xi)=L_r(|\xi|^2/4)$ and let $g_h$ take
the value at each shifted grid point on its cube of
side $h$. From the derivative bound above,

$$
 |\nabla g(\xi)|\le C(1+|\xi|)^{-7},\qquad
             \int_{\mathbb R^4}|g_h-g|\le C h.
$$

Indeed the same majorant up to a fixed factor holds on
each segment to a cube center since $h\le1$. For
$y=\lambda z$, integration on the cells gives exactly

$$
 \int e^{\mathrm i\xi\cdot y}g_h(\xi)\frac{d^4\xi}{(2\pi)^4}
 =\prod_{i=1}^4\frac{\sin(h y_i/2)}{h y_i/2}
    \left(\frac h{2\pi}\right)^4
       \sum_{\xi\ {\rm shifted\ grid}} e^{\mathrm i\xi\cdot y} g(\xi).
$$

Use one at zero in each factor. The product lies between
$(2/\pi)^4$ and one since $|h y_i/2|\le\pi/2$.
Its difference from one is at most $C h|y|$.
Integration by parts in a largest component of $y$
bounds the Fourier integral of $g$ by $C/(1+|y|)$
by the two integrable majorants. Thus removing this
product costs at most $C h$ uniformly in $z$, using
also the $L^1$ error for the integral of $g_h$.
Combining with (3) compares $r^2m^{2r-4}G_{r,m}(z)$
to $r^2{\cal K}_r(mz)$ at cost
$C[\lambda^2\log(2/\lambda)+(N\lambda)^{-1}]$.
Multiplying by twelve for the block and adding
repeated grid (1) proves (1).

## 4. The constants

Using sphere area $2\pi^2$ and $u=|p|^2/4$,

$$
 {\cal K}_r(0)=\frac1{\pi^2}\int_0^\infty\frac{u\,du}{(1+u)^r}
   =\frac1{\pi^2}\left(\frac1{r-2}-\frac1{r-1}\right)
   =\frac1{\pi^2(r-1)(r-2)}.
$$

The rescaled integrand $L_r(|p|^2/4)$ dominates
$e^{-|p|^2/4}$ since $\log(1+x/r)\le x/r$.
The latter transform is $\pi^{-2}e^{-|y|^2}$ by
four one-dimensional Gaussian integrations. The
absolute Fourier error is therefore bounded by the
difference at zero. Multiplying by twelve gives (2).

Taking the trace at $z=0$ and dividing by four
gives, with $R_r$ of repeated grid §4,

$$
 \left|m^{2r-4}R_r(m^2)-\frac{3}{\pi^2(r-1)(r-2)}\right|
 \le \frac{C}{r^2}
      \left[(u_0/\lambda)^{1/3}+\lambda^2\log(2/\lambda)
                                  +(N\lambda)^{-1}\right].          \tag{4}
$$

This also holds in mean absolute error. At any fixed
$r\ge3$ this proves both proposed limits as $m\to0$
with $m/u_0\to\infty$. Arbitrary field-dependent
block spectators of operator norm at most one are
permitted by trace duality. At bounded $Nm$ condition
$u_0\le\lambda$ fails. No inverse at zero or uniform
bound for a product of singular sources follows.

[Exact checks](check_overlap_repeated_continuum_dec13.py)
test the symbol comparison, dyadic costs, grid
normalization and both multiplicity factors.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
