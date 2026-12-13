# Full complex Wilson disks, local derivatives and the one-loop exclusion interval

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**e5ee1838c405d909faaca2b7bbe1d19eccd61a8a**.

## 1. All centers and a common exceptional set

Use [the local row estimate (1)](wilson_residual_local_rows_dec13.md)
**ed33a822c6568f28a0dab68df37631abf69d9868**.
Take fixed $0<c<c'<\alpha_*=2G_0+4I_W$,
$b=m+cg^2>0$, $m\le m_1$, $d=(c'-c)g^2$,
$a=\log(1+b)$, $V=N^4$, $\beta=4/g^2$ comparable
to $\log N$. Keep all sixteen spin signs $\eta$,
every ordered source of degree $2h\le12V$ and
$L(r_i)=\min(\|r_i\|_{4/3},g^{-1}\|r_i\|_2)\le1$
on each row in the site norms of that proof. Take
$H=1$, or $H=l(2h-l)e^{-as}$ for odd groups of lengths
$l,2h-l$ at cyclic separation at least $s$ along one axis.

For a fixed $\kappa>0$ sufficiently small, every
original partition $Z_\eta(z)$ is zero-free on the
closed additive mass disk about $m$ of radius

$$
                           d_0=\kappa\beta^{2/3}/V .                 \tag{1}
$$

For any interval $I$ of length $w>0$ in $\tau=\log(1+m)$
inside the stated band and any $0<\alpha<1$, outside a
measurable subset of $I$ of length at most $\alpha w$,
one can also use radius

$$
        d_I=\frac{\kappa}{\sqrt V}
           \min\left\{(1+\log(1/g^2))^{-1/2},
                   \sqrt{\frac{\alpha w}{w+\beta^{-2/3}}}\right\}.   \tag{2}
$$

For either available radius $d_*$, all sufficiently
large $N$ and every integer $j\ge0$,

$$
 \boxed{\begin{aligned}
  \int \sup_{\rm lists}\left|
      \frac{J^\eta_{2h}(z)}{Z_\eta(z)}\right| d\mu_{\rm g}
           &\le 4 H C^h \qquad (|z-m|\le d_*),\\
  \int \sup_{\rm lists}\left|\partial_m^j
     \frac{J^\eta_{2h}(m)}{Z_\eta(m)}\right| d\mu_{\rm g}
           &\le 4 j! d_*^{-j} H C^h .
 \end{aligned}}                                                      \tag{3}
$$

All derivatives use fixed rows, which may depend
measurably on the links, and include the original
denominator derivatives. The same exceptional set
works for every indicated norm and all seam choices.
For unrestricted Euclidean unit rows multiply by
$g^{-2h}$. No such factor is needed on single sites.

## 2. Centering without polynomial absorption

Use the [residual inverse (1)–(2)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
on the common no-bad-box event $G$. Its real Pfaffians
$p_\eta(m)$ are positive by [the sector comparison (2)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**.
Let $Z_1$ denote the physical thermal partition,
antiperiodic in time only. For real $\gamma$ and
$r>0$ we require

$$
 \begin{aligned}
  r&\le d/8,\qquad C_0 V(1+\log(1/g^2))r^2\le1,\\
 \log Z_1(m\pm r)-\log Z_1(m)\mp\gamma r&\le1 .
 \end{aligned}                                                       \tag{4}
$$

Here $C_0$ is a sufficiently large fixed constant. We
prove (3) with $d_*=r/2048$. The real points $x=m,m\pm r$
all have positive Pfaffians on $G$, by continuity and
invertibility along the interval. Sector (2) with
complex center displacement $x-m$ bounds the integral
on $G^c$ of each modulus by $\varepsilon$ times that
on $G$, $\varepsilon=N^4e^{-\kappa_1/g^4}$.
For [residual winding (1)](wilson_residual_winding_dec13.md)
**fce50a0781c00b6744b5cc14fec820e9b6c51dbe**
use the thresholds $(c+c')/2,c'$ and the **same**
center $m$. The first threshold does not enter the
box definition, and $|x-m|\le d/8$ fits its disk.
The exponent is then at least $\log(1+d/2)$ even
when $b$ is arbitrarily small. Consequently

$$
          \int_G p_\eta(x)d\mu_{\rm g}=(1+o(1))Z_1(x),
                    \qquad Z_\eta(x)=(1+o(1))Z_1(x) .               \tag{5}
$$

This avoids any need for $x$ to satisfy the original
strict inequality on the center or the upper bound
$m_1$.

On $G$, Taylor expansion with analytic log chosen
at zero gives, for $|u|\le r$,

$$
   \log\left(e^{-\gamma u}\frac{p_\eta(m+u)}{p_\eta(m)}\right)
           =uY+E(u),\qquad Y=\partial_m\log p_\eta(m)-\gamma,
     \qquad |E(u)|\le |u/r|^2.
$$

Indeed the second derivative is minus half the trace
of the squared inverse, bounded by half its squared
Hilbert–Schmidt norm from residual inverse (2).
The real $Y$ satisfies

$$
 \frac1{Z_\eta(m)}\int_G p_\eta(m)e^{r|Y|}d\mu_{\rm g}
  \le\frac{e}{Z_\eta(m)}
    \sum_{\sigma=\pm1\ {\rm sides}}e^{-\sigma\gamma r}
                       \int_G p_\eta(m+\sigma r)d\mu_{\rm g}
  \le 2e^2(1+o(1))\le20
$$

by (4)–(5). On $|u|\le r/2048$ the log has modulus
at most $(1+r|Y|)/2048$. Use convexity of the
exponential on the positive half-line. The integral
on $G$ of $|e^{-\gamma u}p_\eta(m+u)-p_\eta(m)|$ is
at most $20e Z_\eta(m)/2048$. In particular
$\int_G |e^{-\gamma u}p_\eta(m+u)| d\mu_{\rm g}
\le (1+o(1)+20e/2048) Z_\eta(m)$.
For the complementary contribution use the first line
of sector (2) **separately** at $m+u$ and $m$,
multiplying the former bound by $|e^{-\gamma u}|$.
The additional cost is at most $3\varepsilon Z_\eta(m)$.
Thus

$$
     |e^{-\gamma u}Z_\eta(m+u)|\ge(7/8) Z_\eta(m).
$$

Apply the local row estimate at $m+u$, multiplying
both sides by $|e^{-\gamma u}|$. Division by the last
lower bound proves the first of (3) after the exponential
cancels. The scalar Cauchy formula, then the list
supremum and integration in the links, give the
second. The finite-dimensional row sets are compact,
including the finite unions over supports.

## 3. The pressure inputs

We use [the centered disk §4](wilson_centered_disk_dec13.md)
**8e130a0c9e65474c33d31d15c5fa66745ce104d8**
and [interval averaging §3](wilson_typical_disks_dec13.md)
**a12a594219b1012da0853143f69559edc1854712**
only for the physical real tests. Their earlier
kinetic lower bound need not hold at this larger
displacement. The [thermal slopes (1)–(2)](wilson_cap_slopes_dec13.md)
**9f092de01a8e055852fca9d999021e825214418d**
apply on the whole mass cap, with the stated fixed
enlargement for the first derivative.

For (1) take $r=2048d_0$ and $\gamma$ the free thermal
log derivative at $m$ in additive mass. As in centered
§4 the errors in the two real tests are bounded above by
$C_2 V(\beta^{-2/3}r+r^2)$ by the uniform first-slope
error and free second-derivative bound. Thus (4) holds
for small enough $\kappa$ and large $N$.

For (2) set $r=2048d_I$, $p(\tau)=\log Z_1(e^\tau-1)$
and $\gamma=p'(\tau)/(1+m)$. The log coordinate
displacements for $m\pm r$ differ from $\pm r/(1+m)$
by at most $C_3 r^2$ and have modulus at most $2r$.
As in interval averaging §3, both real differences
are bounded above by

$$
      C_4 V r^2+2r\int_{\tau-2r}^{\tau+2r}p''(y)\,dy .
$$

Here $p''\ge0$, $|p'|\le C_5 V$ and the integral
of $p''$ over $I$ enlarged by $2r$ at either end
is at most $C_5 V(w+\beta^{-2/3})$ by the two
endpoint slope bounds, since $r\le\beta^{-2/3}$
eventually. Thus the integral of this common upper
bound on $I$ is at most
$C_6 V r^2(w+\beta^{-2/3})\le\alpha w$ by (2)
for small $\kappa$. Omit the set where the upper
bound exceeds one. The first line of (4) follows
directly from the first term in (2) and $r\le
2048\kappa/\sqrt V$. This proves (1)–(3).

## 4. Differentiated winding and growing lists

For the normalized vacuum difference of two spins
$\eta,\xi$, the same radii give

$$
  \int\left|\partial_m^j\left(
       \frac{p_\eta(m)}{Z_\eta(m)}-\frac{p_\xi(m)}{Z_\xi(m)}
                  \right)\right|d\mu_{\rm g}
     \le C_7 j! d_*^{-j} N^3 (1+b+d/2)^{-N}.                        \tag{6}
$$

Apply winding (1) at $z=m+u$ with thresholds as in
(5). Multiply by $|e^{-\gamma u}|$ and use the
centered bounds of §2. The difference of the two
centered partitions is bounded by the integral of
the centered absolute difference. Divide first by
the centered partition for $\xi$, using the normalized
vacuum case of (3) on the correction. Cauchy's
formula proves (6).

At $g^2=1/\log N$, let $m/g^2\to\mu>-\alpha_*$
finite, $s/N\to\xi_0>0$, and use unit site rows in
the two separated odd groups. Take $h=o(N/\log N)$
and $U=\limsup j(\log N)^2/N<\infty$. With $p_0=4$
on every center and $p_0=2$ on included centers
of (2) for $w\ge c_2 g^2$ and $\alpha\ge\beta^{-C_8}$
with fixed $c_2,C_8>0$, if

$$
                         (p_0+1)U<\xi_0(\mu+\alpha_*),
$$

the second integral in (3) is at most
$e^{-c_3N/\log N}$ for some $c_3>0$.
Indeed choose $c$ sufficiently close to $\alpha_*$,
$c<c'<\alpha_*$, before choosing exceptional sets.
Then $a\log N\to\mu+c$, $\log d_*^{-1}\le
p_0\log N+O(\log\log N)$, $\log(j!)\le j\log N$
eventually, and $h\log C=o(N/\log N)$.
The polynomial factor $l(2h-l)\le(12V)^2$ is harmless,
as is any fixed polynomial rescaling. This removes
the $\log\log N$ per-pair loss for local lists.
The same reasoning applies to uniformly bounded
support sizes by the support estimate of the local
row proof.

[Exact checks](check_wilson_residual_disks_dec13.py)
test the common shift buffer, centering constants,
integrated curvature and derivative costs. The disks
shrink with the cutoff. The excluded centers in (2)
may contain a prescribed mass.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
