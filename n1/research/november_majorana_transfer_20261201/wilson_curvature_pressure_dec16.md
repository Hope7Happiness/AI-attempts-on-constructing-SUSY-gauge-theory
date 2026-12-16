# The signed Wilson pressure from repeated local tests

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**663477021a165941173251130af3282fbbb93757**.

## 1. Result

Use [centered pressure §§1–3](wilson_centered_pressure_dec15.md)
**88cd917fe9151d13faf73451932b27a0f8c062fe**.
Thus $N$ is any large integer, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a compact
positive interval. Keep periodic gauge links, product
probability Haar $dU$, gauge energy $E=S_W/4$,
pure probability $\mathbb P_{\rm g}=e^{-\beta E}dU/Z_{\rm g}$
and the original oriented Majorana multiplier
$P_m^\eta=\operatorname{Pf}(-C D_W^\eta(m))/\operatorname{Pf}(C)$
for all sixteen real spin seams $\eta$ and charge
$C$. Write $Z_i(m)$ for the integral with this
multiplier and antiperiodicity in time only ($i=1$)
or in all directions ($i=4$). They are positive by
[canonical transfer §§2–4](wilson_signed_pressure_dec12.md)
**893f67f7d8ca929e450324d9ac63a467876355fd**.
The law $\mathbb P_{+u}^{(4)}$ uses the pointwise
positive multiplier $P_{+u}^{(4)}$ at $+u>0$ since
$\operatorname{Re} D_W^\eta(+u)\ge u$ and the
orientation there continues from large positive mass.

Take $\ell=1+\log\beta$, $H$ the largest power
of two at most $\beta^{1/9}$ and $u>0$ with

$$
       \beta u^2\le C_*,\qquad \beta u^2 H/\ell\to\infty .
$$

Put $m=\pm u$, $s=u\beta^{-1-1/2000}$ and
$q=\beta^{-2/5}$. In particular
$\beta^{-5/9}\le u\le 1/2592$ eventually.
Let $f(m)=\log P_m^{(1)}(1)$ at identity links.
Use the bounded real $a=a(\beta,u)$ of
[lower height (1), (5)](wilson_lower_height_dec16.md)
**54b218aff244349d132f813600bd207c6e2c00be**
at **990fae6c609b0439a9e66ec1758216051ed80b04**.
Let $C_m^\eta(\beta^{-1})$ be the product of singular
values floored at $\beta^{-1}$ once per skew pair.
Then for $i=1,4$, every real seam and every fixed
$p\ge1$,

$$
 \boxed{\begin{aligned}
 \left|\log\frac{Z_i(m)}{Z_4(+u)}-f(m)+f(+u)
                         -\frac{V(u-m)a}{\beta}\right|&\le C Vs,\\
 \log\mathbb E_{+u}^{(4)}
 \left[\left(\frac{Z_4(+u) C_m^\eta(\beta^{-1})}
                      {Z_i(m)P_{+u}^{(4)}}\right)^p\right]&\le C_p Vs .
 \end{aligned}}                                                      \tag{1}
$$

For the additional assertion use the cells of
[the larger open chart §1](wilson_tree_roots_dec16.md)
**9e89e8725704d20df0374de2f17a311ef8a93257**
at **440eb32ca922a95ef21a5dc071ba38b8eb56fafd**.
Take $L_a=2^{\lceil(\log_2\beta)/3\rceil}$ bonds
per axis and $N=n L_a$ with $n$ even. For any
$j$ distinct specified cells on that grid,

$$
 \boxed{\displaystyle \mathbb P_{+u}^{(4)}
       (\text{all }j\text{ cells fail})\le e^{-c\beta j}.}           \tag{2}
$$

The pressure proof uses the signed integral at
negative mass. The regular grid is needed only for
(2) and an intermediate lower bound.

## 2. Repetition with no constraint on the total number of failures

On the regular grid use $M=n^4$ and the cell
seminorm of [signed cells §2](wilson_cell_seminorm_dec15.md)
**88274f3741579bf313441e193abba53de222231a**.
For a scalar of one closed cell write $\mathcal R F$
for its product over the grid by alternating
reflection and conjugation. At mass $m$ use

$$
    \|F\|_{\square,m}^M=
   \left|\frac{Z_{\rm g}}{Z_4(m)}
        \mathbb E_{\rm g}(P_m^{(4)}\mathcal R F)\right| .
$$

The scalar inequality (2) and triangle inequality
there use the positive transfer density at $m>-1$
and even slab count, with no polynomial bounds or
scale condition on $m,L_a$. The vacuum has
$\|1\|_{\square,m}=1$.

Use the cell passage indicator $G$ of the larger
open chart. Its test is invariant under all cell
reflections. Here $H\mid L_a$ and
$8\lceil u^{-1/2}\rceil\le L_a\le\beta$ eventually,
since $5/18<1/3$. Thus
$\mathbb E_{\rm g}\mathcal R(1-G)\le e^{-c\beta M}$.
Use [clipped moment (2)](wilson_signed_marks_dec12.md)
**18f53ebb511168a3489498d9f172d093ce5d0adc**,
with [its uniform comparison §§2–3](wilson_many_line_dec12.md)
**0b9c9b70c2525f261b7132c1d999b318567fa96a**.
By Cauchy–Schwarz for either mass,

$$
  \|1-G\|_{\square,m}^M
      \le \exp(C V\beta^{-221/220}-c\beta M/2)
      \le e^{-c'\beta M},
$$

because $L_a^4\le16\beta^{4/3}$ and
$4/3-221/220<1$. Applying signed cells (2)
with the other factors equal to one gives (2)
here by positivity at $+u$. The triangle inequality
in both directions yields, with $d=e^{-c'\beta}$,

$$
      (1-d)^M\le\|G\|_{\square,m}^M\le(1+d)^M .
$$

On $\{\mathcal R G=1\}$ both multipliers are
positive and the least singular values are at
least $u/2$, by the larger open chart and the real
part at $+u$. In particular

$$
 \begin{aligned}
   \mathbb P_{+u}^{(4)}(\mathcal R G=1)&\ge(1-d)^M,\\
   \mathbb E_{+u}^{(4)}
           [(\mathcal R G)P_{-u}^{(4)}/P_{+u}^{(4)}]
                        &\le (1+d)^M Z_4(-u)/Z_4(+u).              \tag{3}
 \end{aligned}
$$

The second line is an upper bound on the restricted
integral by the actual vacuum times an explicit
factor. Simple deletion of failing configurations
in a signed lower bound would be unjustified.

## 3. Comparison to positive mass

For arbitrary $N$ take the event $\mathcal A$ of
centered pressure §2 with lower height (1) replacing
the old mass trace. Namely intersect that event of
lower height with [smoothed count (1)](wilson_smoothed_transport_dec13.md)
**56b8bcd110ac5a454d97577885003321cd1de5c7**
at allowance $2$ each, giving
$\mathbb P_{\rm g}(\mathcal A^c)\le e^{-Vq^2}$.
At height $\beta^{-1}$ the regularized log

$$
 \tfrac14\operatorname{Tr}\log
       (D_W^\eta(m)^* D_W^\eta(m)+\beta^{-2}1)
$$

dominates the log floor product and changes by
at most $C N^3\ell$ under any spin change by the
rank bound in that §2. If all singular values
$\sigma_j$ are at least $u/2$, by interlacing
and that count on $\mathcal A$,

$$
 \begin{aligned}
 \sum_{j\ {\rm complex\ slots}}\sigma_j^{-2}
 &\le C\sum_{\substack{v=2^k u/2\le9,\ k\ge0\\{\rm dyadic\ edges}}}
                \frac{V(v^4+q^4)+N^3}{v^2}\\
 &\le C' V(1+q^4/u^2+1/(N u^2))\le C''V,
 \end{aligned}
$$

since $8/5-10/9>0$. In this case the floor
product equals the absolute Pfaffian and the
regularized log exceeds its log by at most
$C V\beta^{-2}$. Use this at least in the denominator.
For the centered ratio write

$$
 X=e^{f(+u)-f(m)-V(u-m)a/\beta}
                C_m^\eta(\beta^{-1})/P_{+u}^{(4)} .
$$

On $\mathcal A$, lower height (1) gives
$\log X\le C Vs$, since $\beta^{-2}+\ell/N=o(s)$.
We also have $\log X\ge-C Vs$ there if the numerator
has the stated gap.

For any fixed $p\ge0$, centered pressure §3 gives

$$
       \mathbb E_{+u}^{(4)}[\mathbf1_{\mathcal A^c} X^p]
                          \le e^{-Vq^2/3}.                          \tag{4}
$$

Indeed the all-field log bound there for either
floor product after free subtraction is
$C[(1+E)\ell^2+V\beta^{-4}+N^3\ell]$.
The log moment of the exponential of any fixed
multiple is at most $C_p V\ell^2/\beta$
by $\log\mathbb E_{\rm g}e^{\beta E/2}\le9V\log2$
and concavity. The positive floor is inactive
since $u>\beta^{-1}$. Use the same estimates at
powers $1,-1$ to bound the free-subtracted log of
$Z_4(+u)/Z_{\rm g}$ on both sides. The pure integral
now uses the two powers $p,1-p$ and the center
costs $O_p(Vu/\beta)$. Cauchy–Schwarz on the
indicator proves (4), as $\ell^2/\beta=o(q^2)$.
It follows that $\log\mathbb E_{+u}^{(4)}X^p\le C_p Vs$.
With $p=1$ and $P_m^{(i)}\le C_m^{(i)}(\beta^{-1})$
this gives the upper pressure bound.

## 4. Lower bound and restoration of the period

For a regular period, by (3) and (4) at $p=0$,

$$
 \mathbb P_{+u}^{(4)}(\mathcal R G=1,\mathcal A)
           \ge (1-d)^M-e^{-Vq^2/3}\ge\tfrac12 (1-d)^M .
$$

Indeed $-\log(1-d)\le2d$, $d/L_a^4=o(s)$,
$s=o(q^2)$ and $Vs\to\infty$. This needs no
smallness of $Md$. By positivity inside the second
line of (3) we may keep this intersection there
for a lower bound. With $m=-u$ and $\eta=(4)$ use
the lower estimate on $\log X$ to obtain

$$
 \frac{Z_4(-u)}{Z_4(+u)}
   \ge \tfrac12\left(\frac{1-d}{1+d}\right)^M
       \exp\!\left(f(-u)-f(+u)+\frac{2Vu a}{\beta}-C Vs\right).
$$

The log cost outside the exponential is at most
$\log 2+3Md=o(Vs)$ in modulus.

For any other period take $2 L_a\lceil N/(2L_a)\rceil$
at the **same** $\beta,u$, allowing a slightly larger
compact coupling range. Use [signed surface (1)](../joint65_20261211/signed_surface_dec12.md)
**57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f**
and canonical transfer (1). For either mass, both
spin log densities differ from their common
infinite-volume density by at most $C/N$ on each
side. The free thermal densities satisfy the same
comparison to their momentum integral by
[opposite masses §4](wilson_opposite_masses_dec13.md)
**9d4d97b85562a49846040a8cabb13fce82035a99**,
using the integrable inverse-distance gradient
and temporal antiperiodicity on the cells at zero.
The correction in density units is unchanged by
the common rule in lower height §3. This transfers
the pressure bound since $1/N=o(s)$ and includes
the positive-mass spin change. Dividing the bound
on $\mathbb E_{+u}^{(4)} X^p$ by the corresponding
centered ratio to power $p$ proves (1).

[Exact checks](check_wilson_curvature_pressure_dec16.py)
test the two-sided cell comparison, a signed example
where deletion fails, the power change, floor costs
and the regular and arbitrary period estimates.
The normalized log bound in (1) remains extensive.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
