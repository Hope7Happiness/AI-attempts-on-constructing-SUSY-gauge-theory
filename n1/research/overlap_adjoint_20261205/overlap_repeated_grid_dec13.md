# Every positive repeated inverse on the thermal grid, uniformly in the order

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

The [scalar repeated traces](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7678545137)
and [local repeated kernels](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7679534479)
were proposed by Li Botao and ChatGPT GPT-6.2 at
**999fd6460215c329e1c815440620d8f3c0f4580d** and
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51** respectively.
We verify the difference argument in §4. For the local
comparison we use their integral over full projections.
The bound below extends to arbitrary displacements and
growing powers, including an absolute vanishing error
for the second power at the earlier endpoint.

## 1. Exact free comparison

Keep [kinetic spectrum (1)–(4)](overlap_kinetic_spectrum_dec13.md)
**dfae51d569e0885d108758286462073bf21f7a45** with $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval and
$u_0=\sqrt{\log\beta/\beta}$. Use the full thermal adjoint
half overlap $D$ with smooth gauge collar, positive
Majorana exponent, periodic links and spatial spin,
antiperiodic time. In the original sea at any mass in
$[0,1]$, any original homogeneous coefficient law
through $j_{\rm f}(1/2)$, or the original massless
terminal top in its own normalization, take the independent
probe $0<m\le1$. For any integer $r\ge2$ use

$$
 \mathcal R_r(m)=
 \left[(1-D^\dagger D)
   (D^\dagger D+m^2(1-D^\dagger D))^{-1}\right]^r,\qquad
                     \lambda=m/\sqrt r .
$$

This inverse acts on the entire space. A zero quartet
has all four eigenvalues $m^{-2r}$ in $\mathcal R_r(m)$.
Each unit singular value gives zero. Denote the scalar
free kernel before the seam sign by

$$
 G_{r,m}(z)=\frac1V\sum_{p\ {\rm thermal\ grid}}
    e^{\mathrm i p\cdot z}
    \left(\frac{1-s(p)^2}{s(p)^2+m^2(1-s(p)^2)}\right)^r,
      \qquad s(p)=|D_{\rm f}(p)|.
$$

Use the transport $P$ and sign $\eta$ of kinetic
spectrum §1. With trace norm on each spin-color block,
on the same common event and in expectation,

$$
 \boxed{\displaystyle
 r^2 m^{2r-4}\sup_z \frac1V\sum_{x\ {\rm sites}}
   \big\|\mathcal R_r(m)(x+z,x)
     -\eta(x,z)P(x+z,x)G_{r,m}(z)\big\|_1
 \le C\left[(u_0/\lambda)^{1/3}+(u_0/\lambda)^4\right].}             \tag{1}
$$

The constant is independent of both probe and order.
In particular the error tends to zero in these units
whenever $r(\log\beta)/(\beta m^2)\to0$. At
$m=(\log\beta)/\sqrt\beta$ this includes $r=o(\log\beta)$.
For fixed $r=2$ at that mass the **absolute** error in
the unscaled block is at most $C(\log\beta)^{-1/6}$.

## 2. Projection integral at small singular values

On $0\le s\le1$ define the scaled scalar function

$$
 f(s)=r^2 m^{2r-4}
     \left(\frac{1-s^2}{s^2+m^2(1-s^2)}\right)^r
     =\lambda^{-4}
       \left(1+\frac{s^2}{m^2(1-s^2)}\right)^{-r},
$$

with $f(1)=0$. We have exactly

$$
 -f'(s)=r^2m^{2r-4}\,
         \frac{2r s(1-s^2)^{r-1}}{[s^2+m^2(1-s^2)]^{r+1}},
 \qquad
 f(|D|)=f(\max(|D|,t_0))+\int_0^{t_0}(-f'(s))\Pi_s\,ds .             \tag{2}
$$

The maximum is taken by spectral calculus, and $t_0$
is the fixed threshold from kinetic spectrum. Equality
at zero follows by integrating the derivative from zero.
For $0\le s\le u_0$, both cumulative projections have
rank at most $C V u_0^4$ on the event. The desired mean
block norm of their difference with transport is
therefore at most $C u_0^4$ by the translated block
bound of kinetic spectrum §5. This part of the integral
costs at most $C(u_0/\lambda)^4$.

On $u_0\le s\le t_0$ the same block error is at most
$C u_0^{1/3}s^{11/3}$ by kinetic spectrum (1).
By integration by parts its integrated cost is at most

$$
 \begin{aligned}
 C u_0^{1/3}\int_0^1 s^{8/3} f(s)\,ds
 &\le C(u_0/\lambda)^{1/3}
       \int_0^\infty y^{8/3}(1+y^2/2)^{-2}\,dy\\
 &\le C'(u_0/\lambda)^{1/3}.
 \end{aligned}
$$

Indeed at $s=\lambda y$ use the monotonic increase
of $(1+y^2/r)^r$ with $r$, from the binomial coefficients
$\prod_{i=0}^{j-1}(1-i/r)/j!$ of $y^{2j}$.
The last integral converges at infinity with power
$-4/3$. The boundary terms vanish at zero and one.

## 3. The rest of the spectrum in absolute norm

Write $\phi(v)=f(\max(|v|,t_0))$ on $[-1,1]$.
It is bounded and Lipschitz with constants depending
only on $t_0$. In fact for $s\ge t_0$,

$$
 f(s)\le C_{t_0} r^2(1+t_0^2)^{-(r-2)},\qquad
 |f'(s)|\le C_{t_0} r^3(1+t_0^2)^{-(r-2)}.
$$

For the derivative retain three factors of
$s^2+m^2(1-s^2)$ in (2), leaving $r-2$ copies of
$m^2(1-s^2)/(s^2+m^2(1-s^2))$. The other bound uses
two retained factors.

Use [axis averages (1)](overlap_axis_averages_dec13.md)
**8710a43e0ea27d8b589bc6c55be3971415e18e8c** with $u=\sqrt{u_0}$ and
$A=\mathrm{chir}\,D$. In orthonormal eigenbases on
the two spaces the entry of
$\phi(A)F-F\phi(A_{\rm f})$ is the entry of $F$
times the corresponding difference of $\phi$.
Consequently by kinetic spectrum (4) summed over the
free basis, with the copies already summed there,

$$
 \|\phi(A)F-F\phi(A_{\rm f})\|_{\rm HS}^2
 \le C\|AF-FA_{\rm f}\|_{\rm HS}^2\le C V u_0.
$$

Multiply on the right by $F^\dagger$ and add
$\phi(A)(1-FF^\dagger)$. Since the output rank is at
most $12V$ and $\operatorname{Tr}(1-FF^\dagger)\le C V u_0$,

$$
       \|\phi(A)-F\phi(A_{\rm f})F^\dagger\|_1
                                      \le C V\sqrt{u_0}.             \tag{3}
$$

The free scalar Fourier coefficient of $\phi(s(p))$
is bounded by $C/(1+|z|_1)$. Indeed use a one-step
momentum translation in a largest displacement direction
as in kinetic spectrum (2), now costing at most $C/N$
by Lipschitz continuity. The mean trace norm cost of
replacing the two frames by ordered transport is bounded
by $C(\sqrt{u_0}|z|_1+u_0)$ before that Fourier factor
by the telescoping in kinetic spectrum §5. Thus (3)
and this replacement cost at most $C\sqrt{u_0}$ per
site on every displacement. This is absorbed by (1).

Outside the event the scaled full operators are bounded
by $\lambda^{-4}$. Their contribution is absorbed by
$(u_0/\lambda)^4$ since the failure probability is at
most $\exp(-V\beta^{-1-1/440})$. This proves (1) even
for arbitrarily small positive probes. The bound grows
when $\lambda$ is below the stated range.

## 4. Independent verification of the scalar difference estimate

Under the sea and coefficient laws of
[two-sided counts (1)](overlap_two_sided_counts_dec13.md)
**0eeb6135d6be34c96628ee3cb760d2d26f2ae571**, put
$t=m^2$, $q=(\log\beta)/\sqrt\beta$,
$\varepsilon=(\log\beta)^3/\beta$ and
$e(t)=\varepsilon+q^4/t$. For the full quartet values
$v_i$ of $D^\dagger D$ use

$$
 R_r(t)=\frac{\operatorname{Tr}\mathcal R_r(\sqrt t)}{4V}
   =\frac1V\sum_{\substack{1\le i\le3V\\{\rm quartets}}}
          \left(\frac{1-v_i}{v_i+t(1-v_i)}\right)^r
 \quad(r\ge1),
$$

with the same matrix formula at $r=1$. Thus $4V R_2$
is the trace in [neutral repeated marks (1)](overlap_neutral_repeated_marks_dec13.md)
**24844734a573390f5b6d2fae893c6aac1ea18e22**. For
$0<t\le1/4$ and $t/2\le s\le3t/2$ we have
$\sqrt s\le\sqrt{3/8}<3/4$. From the exact identity
$B_{\sqrt s}=D^\dagger D+s(1-D^\dagger D)$,

$$
 R_1(s)=\frac{\operatorname{Tr}B_{\sqrt s}^{-1}/(4V)-3}{1-s},
 \qquad \mathbb E|R_1(s)-R_{1,\rm f}(s)|\le C e(t).
$$

For fixed $r\ge2$ put $k=r-1$ and $0<\delta\le t/(2k)$.
At a single quartet write $a=v_i$, $b=1-v_i$ and
$\Delta_\delta h(s)=h(s+\delta)-h(s)$. Subtracting
two consecutive products cancels the middle factors,
and the outer denominators differ by $(k+1)\delta b$
in going from order $k$ to $k+1$. Induction gives

$$
 \frac{(-1)^k}{k!\delta^k}\Delta_\delta^k\frac b{a+s b}
 =\frac{b^{k+1}}{\prod_{\ell=0}^k(a+(s+\ell\delta)b)}.
$$

This is between the powers at $s+k\delta$ and $s$,
including $a=0$ or $b=0$. Equivalently it is the mean
of the power at $s+u_1+\cdots+u_k$ on $[0,\delta]^k$
by integrating the $k$th derivative. Apply at $s=t$
and $s=t-k\delta$ for lower and upper bounds on $R_r(t)$.

The full free count below singular value $u$ is at most
$C V u^4$ even below the first grid point by the thermal
gap and the ball count of kinetic spectrum §2. Below
$\sqrt t$ the free $R_{r+1,\rm f}(s)$ costs
$C_r t^2 t^{-r-1}$. On each doubled band starting at
$u=2^j\sqrt t$ the cost is at most $C_r u^{2-2r}$.
Hence $|R_{r,\rm f}'(s)|=r R_{r+1,\rm f}(s)\le C_r t^{1-r}$.
Either free difference therefore costs at most
$C_r\delta t^{1-r}$ in shifting to $t$. Each of the two
difference errors has mean absolute value at most
$C_r e(t)\delta^{-k}$ by the binomial sum $2^k$.
Adding their absolute values bounds both signs and proves

$$
 t^{r-2}\mathbb E|R_r(t)-R_{r,\rm f}(t)|
 \le C_r\left[\frac\delta t+
                   \frac{e(t)}t\left(\frac t\delta\right)^{r-1}\right].
                                                                    \tag{4}
$$

This holds pointwise on the event in two-sided counts
as well. If $e(t)/t\le(2k)^{-r}$, taking
$\delta/t=(e(t)/t)^{1/r}$ costs at most $2 C_r(e(t)/t)^{1/r}$.
Otherwise $\delta/t=1/(2k)$ still gives $C'_r(1+e(t)/t)$.
No differentiation of a gauge law enters (4). For comparison,
at $z=0$ (1) supplies a bound on the same left side by
$C r^{-2}[(u_0/\lambda)^{1/3}+(u_0/\lambda)^4]$ including
the terminal law. Neither estimate passes to zero probe at
fixed cutoff or controls a singular reader inside the
fourth response.

[Exact checks](check_overlap_repeated_grid_dec13.py) test
the endpoint weights, derivatives, divided differences,
spectral splitting, uniform majorants and frame estimates.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
