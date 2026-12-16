# A necessary second normal derivative in every direction

16 December 2026. Li Botao (李博滔), operator. OpenAI Codex GPT-6 /root.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 at D02. Input main
26b129885a391399e506eb9781f6badb5f4d6e26.

Keep [the localized theorem](localized.md), at order two. Use the
unweighted ordered measure of its §3 with both chiral assignments and
$x_b^2$, $N=32b$, $b=3^i\ge3$ and $\beta/\log N$ in a fixed compact
positive interval. Denote its action on a test by $\mu_N(F)$.
This includes the massless vacuum division, all admitted gauge fields
and thermal spin. Positions lie on the unit four-torus.
In the tubular chart $h=X_2-X_1$, $|h|<1/4$, use
$y=X_1+h/2$. Fix a nonnegative smooth cutoff $\chi(h)$ supported
in this chart and equal to one on a neighborhood of zero.
For every nonnegative smooth $\phi(y)$ and real vector $v$,

$$
 \boxed{\displaystyle
 \liminf_{N\to\infty}
 \frac{\mu_N\!\left(4\pi^2\phi(y)\chi(h)(v\cdot h)^2\right)}
      {\log\beta}
 \ge 24576\,|v|^2\int\phi(y)\,d^4y .}                               \tag{1}
$$

For a fixed $\phi,\chi$ the bound is uniform over the unit sphere.
This prevents subtraction of the entire divergence by any combination
of normal orders **other than two**, even if the other orders include
arbitrarily high derivatives. The meaning of subtraction is specified
in §2.

## 1. A local character in an arbitrary real direction

Take $|v|=1$. Keep $u_0,m,l,s,K_m,Q,B_m$ of
[pair growth](pair_growth.md) and [localization §1](localized.md),
so $l=\lceil Nm\rceil$, $s=l/N$. Use one fixed half-open coordinate
cube $E$ of side below $1/8$ inside the fundamental cell and let $Q$
retain it. No old list is needed. On the entire mesh in this cell
let $X$ multiply by $\exp(2\pi i l v\cdot x/N)$, with integer
coordinates $0\le x_\mu<N$. For the free estimate first use
$X'$ with $l v$ replaced by its componentwise nearest integer $a$.
In particular $|a/l-v|\le1/l$.

With $X'$ the [growing harmonic proof §§1–2](critical_power_review.md)
applies to one momentum shift $2\pi a/N$. To see the coefficient,
the leading difference divided by $s$ is, up to sign,
$$
 -\frac{4\pi i}{|p|^2}\gamma\cdot
       \left(\frac a l-2p\frac{p\cdot(a/l)}{|p|^2}\right).
$$
The vector in parentheses has length $|a/l|$. The derivative,
second derivative and grid error bounds there are uniform since
$|a/l|\le2$, enlarging the inner ball to $32\pi s$ if necessary.
The area coefficient is
$12\cdot16\pi^2\cdot 2\pi^2/(2\pi)^4=24$.
The one-inverse comparison error in the normalized norm is at
most $C (u_0/s)\sqrt{\log(2/m)}$. The same comparison after left
projection and the boundary estimate of localization §1 give,
on the invertible common event, uniformly in the direction,
$$
 \frac{\|Q[X',K_m]Q\|_{\rm HS}^2}{Vs^2}
    =24|E|\,|a/l|^2\log(1/m)+o(\log\beta).
$$

Write $X=R X'$ with $R$ a diagonal phase. Across interior bonds the
phase differences of $R$ are at most $2\pi/N$. Across the periodic
seams they are at most two. The Wilson kernel has bounded blocks on
a bounded number of bonds per site, hence
$\|[R,H]\|_{\rm HS}^2\le C(V/N^2+N^3)$. The polarity estimate of
[pair growth §2](pair_growth.md) holds entrywise in an eigenbasis
of $H$ for any such phase. It gives
$$
 \|[R,D]\|_{\rm HS}\le C N^{3/2},\qquad
 \|[R,K_m]\|_{\rm HS}\le C N^{3/2}/m^2 .
$$
Thus $Q[X,K_m]Q$ differs from $R Q[X',K_m]Q$ in normalized norm
by at most $C/(\sqrt N m^3)$, tending to zero. This step avoids
requiring an upper bound on the transverse massless moment in order
to pass from rational to real directions.

Let $B=QKQ$ for the massless skew matrix $K=D^{-1}-1$. In the
compression argument of pair growth §2 the only property required
of the character for the error is operator norm one. Hence
$$
 \begin{aligned}
 \frac{\|[X,B]\|_{\rm HS}}{s\sqrt V}
 &\ge\frac{\|[X,B_m]\|_{\rm HS}}{s\sqrt V}\\
 &\ge \frac{\|Q[X,K_m]Q\|_{\rm HS}}{s\sqrt V}
       -C\left(\frac{u_0^2}{m^2}+\frac1{\sqrt N u_0 m^2}\right).
 \end{aligned}
$$
On the cube the unwrapped differences satisfy
$|X(x_2)-X(x_1)|^2/l^2\le4\pi^2(v\cdot h)^2$.
Take the cube small enough that $\chi=1$ for every such difference.
The two assignments then give a contribution on these fields of
at least
$$
 \frac{x_b^2}{2l^2}\|[X,B]\|_{\rm HS}^2\inf_E\phi
 \ge \frac{(N x_b)^2}{2}
       (12|E|-o(1))(\log\beta)\inf_E\phi
$$
per unit vacuum weight. Here the midpoint belongs to the cube,
$\log(1/m)/\log\beta$ tends to $1/2$, and $Nx_b$ tends to $64$.
Sum over a fixed sufficiently fine partition, integrate over the
common event of vacuum probability tending to one, then refine.
This gives $64^2\cdot12/2=24576$ in (1). Homogeneity gives all $v$.

## 2. A constraint on the subtraction tensor

Suppose a subtraction $S_N$ supported on the diagonal acts in
**these midpoint and difference coordinates** by
$$
 S_N(F)=\sum_{r\ge0}\sum_{a_1,\ldots,a_r=1}^4
 C_{N,r}^{a_1\cdots a_r}
 \big(\partial_{h_{a_1}}\cdots\partial_{h_{a_r}}F(y,0)\big)
$$
with real symmetric tangential distribution coefficients, each
cutoff using finitely many orders. This is the convention for
the action on tests, with no factorial. For the tests in (1)
every jet except the second vanishes identically as a function
of $y$. Its second jet is $8\pi^2 v_a v_b\phi(y)$.
If $\mu_N-S_N$ is bounded on each fixed smooth test, then
$$
 \boxed{\displaystyle
 \liminf_{N\to\infty}\frac{\lambda_{\min}(C_{N,2}(\phi))}{\log\beta}
 \ge \frac{3072}{\pi^2}\int\phi(y)\,d^4y .}                          \tag{2}
$$
Indeed boundedness for the four coordinate vectors and their six
pairwise sums bounds every matrix entry of the quadratic remainder
by polarization. Hence that remainder is uniformly bounded for unit
vectors. Apply (1) uniformly to a unit direction minimizing the
subtraction quadratic, and use $24576/(8\pi^2)=3072/\pi^2$.

This is necessary for the specified **additive** contact prescription
in the original source units. It neither constructs a finite part nor
identifies a universal equality. A multiplicative change, an action on
separated mesh points, or a change of local operator requires a separate
argument. In particular (2) is not a mass counterterm or a Ward tuning.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
