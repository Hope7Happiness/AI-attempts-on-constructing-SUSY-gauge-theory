# The finite part of the second repeated inverse

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

We compute the remainder in [the scalar logarithm §2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7678545137)
and [the bounded subtraction §1](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7679534479)
of Li Botao and ChatGPT GPT-6.2. The finite lattice
term is retained even at probe $q=(\log\beta)/\sqrt\beta$.

## 1. A scalar correction independent of the cutoff

Use [the repeated grid (1)–(3)](overlap_repeated_grid_dec13.md)
**72420379ee90bc858577f7dc324f4e67d392bc9e**. Thus the full thermal adjoint half
overlap $D$ uses the smooth gauge collar, positive
Majorana exponent, periodic links and space spin,
antiperiodic time. Keep $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval,
$u_0=\sqrt{\log\beta/\beta}$. Work under the original
sea at any mass in $[0,1]$, an original coefficient law
through $j_{\rm f}(1/2)$ or the massless terminal top
with its own normalization. The independent probe in
$\mathcal R_2(m)$ has $0<m\le1$. No mode is excluded.

On the centered cube $Q=[-\pi,\pi)^4$ use
$v(p)=|D_{\rm f}(p)|^2$ from
[the exact free symbol §1](free_anchor.md)
**a6630ce6ec7a0ac0f3a639699374b2165152c787**. For the
squared mass $t=m^2$, define

$$
 \begin{aligned}
 F_t(p)&=\frac{(1-v(p))^2}{[v(p)+t(1-v(p))]^2},\\
 M_t(p)&=\int_1^\infty s e^{-s(t+|p|^2/4)}\,ds
   =\frac{(1+t+|p|^2/4)e^{-t-|p|^2/4}}{(t+|p|^2/4)^2},\\
 B(z)&=\int_Q e^{\mathrm i p\cdot z}
     \left[F_0(p)-\sum_{k\in\mathbb Z^4\ {\rm reciprocal\ lattice}}
                                  M_0(p+2\pi k)\right]\frac{d^4p}{(2\pi)^4}.
 \end{aligned}                                                       \tag{1}
$$

Here $M_t$ uses all of $\mathbb R^4$ and $B$ uses the
combined integrand at zero mass. We prove
$|B(z)|\le C/(1+|z|)$ for integer displacements $z$.
For the block trace norm, use the seam sign $\eta$
and ordered adjoint transport $P$ acting trivially on
spin. For $Nm\ge 1$, on the common event and in
expectation,

$$
 \boxed{\begin{aligned}
 &\sup_z\frac1V\sum_{x\ {\rm sites}}
 \left\|\mathcal R_2(m)(x+z,x)-\eta(x,z)P(x+z,x)
 \left[B(z)+\frac1{\pi^2}\int_1^\infty
               e^{-m^2s-|z|^2/s}\frac{ds}{s}\right]\right\|_1\\
 &\qquad\le C\left[(u_0/m)^{1/3}+(u_0/m)^4+
                       m^2\log(2/m)+(Nm)^{-1}\right].
 \end{aligned}}                                                      \tag{2}
$$

Take all centered torus displacements. The uniform
bound concerns site averages and also controls their
pairing with unit operator-norm matrix spectators.

## 2. Local subtraction at every lattice distance

Near zero put $a=v/(1-v)$ and $u=|p|^2/4$. We have
$a\ge c u$, $|a-u|\le C u^2$ and
$|\nabla(a-u)|\le C|p|^3$ by the analytic free symbol.
In that ball $F_t=(a+t)^{-2}$. Subtract $(u+t)^{-2}$
and use the mean value theorem. For $p\ne0$,

$$
 \begin{aligned}
 |F_t-(u+t)^{-2}| &\le C u^2/(u+t)^3,\\
 \left|\partial_t(F_t-(u+t)^{-2})\right|&\le C u^2/(u+t)^4,\\
 |\nabla(F_t-(u+t)^{-2})|
       &\le C[|p|^3/(u+t)^3+|p| u^2/(u+t)^4].
 \end{aligned}
$$

The other difference $(u+t)^{-2}-M_t$ integrates the
heat expression from zero to one, with bounded value
and derivatives there. The shifted terms for $k\ne0$
and their derivatives are bounded by summable Gaussians.
Off the small ball use $v\ge c>0$ in the original
formula, including points with $v=1$.

At $t=0$ the combined periodic residual is therefore
bounded in modulus by $C(1+|p|^{-2})$ and its gradient
by $C(1+|p|^{-3})$. Integration by parts in a largest
displacement component gives the claim on $B$. Indeed
opposite faces cancel and the boundary of an excised
ball of radius $\delta$ costs $C\delta$.
Replacing zero by $t$ in the residual costs at most
$C t\log(2/t)$ in $L^1(Q)$. On $u<t$ use the
$C/u$ bound with radial measure a constant times $u\,du$,
and on $u\ge t$ integrate $C t/u^2$, adding $C t$
for the smooth remainder.

Consequently the Fourier coefficient of $F_t$ differs
by at most $C t\log(2/t)$ from

$$
 B(z)+\int_1^\infty s e^{-st}\,ds\int_{\mathbb R^4}
              e^{\mathrm i p\cdot z-s|p|^2/4}\frac{d^4p}{(2\pi)^4}
      = B(z)+\frac1{\pi^2}\int_1^\infty e^{-st-|z|^2/s}\frac{ds}s.
$$

We used integer $z$ to unfold the periodic sum and
absolute integrability at $t>0$ for interchanging.

## 3. Returning to the thermal grid and the gauge law

Globally $|\nabla F_t(p)|\le C(m+|p|)^{-5}$ on $Q$
by the same symbol bounds. On any grid cube of side
$2\pi/N$ the bound by this expression at any point
holds throughout the cube up to a fixed factor when
$Nm\ge1$, using periodic distance. Thus replacing $F_t$
by the step function of its thermal center values costs
at most $C/(Nm)$ in $L^1$ since the majorant integrates
to at most $C/m$. The Fourier coefficient of this step
function is $G_{2,m}(z)$ from repeated grid times

$$
                    \prod_{i=1}^4\frac{\sin(\pi z_i/N)}{\pi z_i/N},
$$

with value one at a zero argument. The product is at
least $(2/\pi)^4$ and differs from one by at most
$C|z|/N$. At $z\ne0$ the coefficient of $F_t$ is
bounded by $C/(m|z|)$ by integration by parts.
Thus the free grid error is at most $C/(Nm)$ even
after removing the product, also at $z=0$ where the
product already equals one. Multiply the scalar error
by twelve and add repeated grid (1) at $r=2$ to
obtain (2).

## 4. Fixed and divergent displacements

Use Euler's constant in its integral form

$$
 -\gamma=\int_0^1(e^{-s}-1)\frac{ds}s+
                    \int_1^\infty e^{-s}\frac{ds}s.
$$

For $|z|\le D_*$ with fixed $D_*$, the scalar comparator
in (2) equals

$$
 \boxed{\displaystyle
 \frac{2}{\pi^2}\log(1/m)+B(z)+\frac1{\pi^2}
 \left[-\gamma+\int_0^1\frac{e^{-|z|^2 v}-1}{v}\,dv\right]
       +O_{D_*}(m^2\log(2/m)).}                                     \tag{3}
$$

Indeed at zero displacement change variables to $m^2 s$.
The omitted integral of $(e^{-s}-1)/s$ up to $m^2$
costs at most $m^2$. In the difference from zero
displacement, replacing $e^{-m^2s}$ by one costs at most

$$
 |z|^2\int_1^\infty \min(1,m^2 s)\frac{ds}{s^2}
             = |z|^2 m^2[1+\log(1/m^2)] .
$$

Set $v=1/s$ in the remaining integral. This proves (3).
The error in using the displayed finite part goes to
zero for $m\to0$, $m/u_0\to\infty$, including $m=q$.
For $u_0\le m\le1$ the logarithmic subtraction is
uniformly bounded with the supremum in (2) restricted
to $|z|\le D_*$.

For $z\ne0$, write $K_0(x)$ for the modified Bessel
function represented at $x>0$ by
$\tfrac12\int_0^\infty e^{-s-x^2/(4s)}\,ds/s$.
Extending the heat integral in (2) down to zero
gives $2K_0(2m|z|)/\pi^2$ by rescaling. The added
integral before its prefactor is at most
$\int_{|z|^2}^\infty e^{-s}\,ds/s\le e^{-|z|^2}/|z|^2$.
Together with the estimate on $B(z)$ this gives the
same bound as (2) with comparator
$2K_0(2m|z|)/\pi^2$ and extra error $C/|z|$ at each
nonzero displacement.

Taking the trace at zero and dividing by four gives
for $R_2$ of repeated grid §4 the scalar comparator

$$
 \frac3{\pi^2}\log(1/m^2)+3B(0)-\frac{3\gamma}{\pi^2}
$$

with the error of (2). In particular
$R_2(m^2)/\log(1/m^2)\to3/\pi^2$ in mean absolute
error whenever $m\to0$ and
$(u_0/m)^4=o(\log(1/m))$. This last condition implies
$Nm\to\infty$: eventually
$4\log(1/m)\le4\log(1/u_0)+\log\log(1/m)$, so
$\log(1/m)=O(\log\beta)$.
The two proposed scalar regimes follow. These are
positive probes. No control of a zero-mass integral
weighted by a singular source or of the terminal
top divided by the vacuum is asserted.

[Exact checks](check_overlap_logarithmic_finite_part_dec13.py)
test the residual bounds, heat primitives,
logarithmic extraction and thermal phases.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
