# The overlap spectral window at the scale of the mean squared hopping error

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **09354408b49420a6b1d13068710a6fbe1dc2d909**.

## 1. Sharp projections

Use the full thermal adjoint half overlap $D$ on
$N=32\cdot3^i$, $V=N^4$, periodic links and spatial
spin, antiperiodic gluino time, smooth gauge collar
and positive Majorana exponent. Let $\beta/\log N$
lie in a fixed compact positive interval, with $N$
sufficiently large. Put

$$
      u_0=\sqrt{\log\beta/\beta},\qquad
      \sigma=1/[\beta(\log\beta)^2] .
$$

Use the common event of [threshold erasure §2](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850**.
Its complement has probability at most $e^{-V\sigma}$
under every physical mass in $[0,1]$, every original
homogeneous coefficient law through the free mean
quartet count at mass $1/2$, and the original
zero-mass top at $b=N/32$ in its own units.

With $A=\mathrm{chir}\,D$ for spin chirality,
let $\Pi_t$ project onto $|A|\le t$, including exact
zeros. Write $A_{\rm f}$ for its identity-link counterpart
on every free copy. Let $F$ be the sitewise color map of
[color resolution (1)–(5)](overlap_color_resolution_dec13.md)
**9e1b00a10c0d3b3d6d1eb0931b0969a01174264d**,
tensored with the spin identity. It satisfies
$FF^\dagger=1$ exactly. Write $P_p$ for all copies
of the thermal momentum $p$ and $s(p)$ for the scalar
singular value there. Put

$$
  \Pi_{t,\rm f}=\sum_{\substack{p\ {\rm thermal\ momenta}\\s(p)\le t}}P_p,
   \qquad B_t=F\Pi_{t,\rm f}F^\dagger .
$$

For trace norm $\|\cdot\|_1$ and all
$u_0\le t\le t_0$ at a sufficiently small fixed $t_0$,
on that event we obtain

$$
 \boxed{\begin{aligned}
 |\operatorname{rank}\Pi_t-\operatorname{Tr}B_t|
                 &\le C V t^3 u_0,\\
 \|\Pi_t-B_t\|_1 &\le C V t^3 u_0[1+\log(t/u_0)] .
 \end{aligned}}                                                      \tag{1}
$$

The trace of $B_t$ is exactly twelve times the free
momentum count, independent of the number of copies.
In particular

$$
 \boxed{\displaystyle
 \left|\frac{\operatorname{rank}\Pi_t}{V t^4}
                   -\frac6{\pi^2}\right|
       \le C\left[\frac{u_0}t+t^2+\frac1{Nt}\right].}                \tag{2}
$$

For comparison, [the previous local law §§1–2](overlap_local_spectral_law_dec13.md)
**e027e94043b32e7aaa3c0246715e8f3a5df6ae71**
uses $t\ge(\log\beta)/\sqrt\beta$ and an additional
localization loss. A shell version of (1) below
also gives relative control in windows of width
small compared with $t$.

## 2. Inputs with their exact multiplicities

Set $R=AF-F A_{\rm f}$.
The [momentum trace (2)](overlap_momentum_trace_dec13.md)
**91f4a6c1681606ccdc75c2fa8e0da525261d2b0c**,
[fourth moment (1)](overlap_resolution_fourth_dec13.md)
**d5a7f2ac563c08e315a742af23c68bcad7e8d632** and
[all ranks (1), §4](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901**
apply with precisely the event above by threshold
erasure §2. In Hilbert–Schmidt norm they give

$$
 \begin{aligned}
 \|F P_p\|_{\rm HS}^2&=12,&
 \|R P_p\|_{\rm HS}^2&\le C u_0^2,\\
 k=\operatorname{rank}\Pi_t&\le CVt^4,&
 \|\Pi_t R A_{\rm f}^{-1}\|_{\rm HS}^2
              &\le C u_0^2\sqrt{k V}\le CVt^2u_0^2 .
 \end{aligned}                                                       \tag{3}
$$

The last estimate acts on the entire stack on the
right. Only the free matrix has been inverted.

By [the free symbol in variational counts §4](overlap_variational_counts_dec13.md)
**1af1e364563d6ac58782112b98aec6d471d609f7**
the square of $s$ is smooth, positive off zero
and even with quadratic part $|p|^2/4$. In polar
coordinates $p=r\omega$, $|\omega|=1$, Taylor's
formula on the fixed ball gives

$$
       |s(r\omega)-r/2|\le C r^3,\qquad
       |\partial_r s(r\omega)-1/2|\le C r^2 .
$$

For the second estimate differentiate the smooth
square before dividing by $2s$. The full gradient
of $s$ is bounded there off zero. Thus $s$ is
Lipschitz across the origin as well.
Taking $t_0$ small fixes all sublevels through
$3t_0$ in this ball, with radial derivative at
least $1/4$. For $u_0\le d\le t$ the band
$|s-t|\le d$ contains at most $C V t^3 d$
thermal momenta. Indeed the disjoint cubes of
side $2\pi/N$ around them are in the enlarged
band of width $d+C/N$ with radii at most $C t$.
Use $N u_0\to\infty$ and integrate along the rays.
The same upper bound holds for $|s-t|\le 2d$
by enlarging the fixed ball and using the full
sublevel count if $2d\ge t$.

## 3. The directed errors

Take the free momentum projections of the following
disjoint sets, respecting the split $s\le t$ and
$s>t$. For each such projection $E$ let $P=1-\Pi_t$
on the lower side and $P=\Pi_t$ on the upper side.
The trace contribution to be bounded is
$\|PFE\|_{\rm HS}^2$ and the operator contribution
is $PFEF^\dagger$.

On either part of $|s-t|<u_0$ both costs, the
second measured in trace norm, are at most $CVt^3u_0$
by (3) and $\|PFEF^\dagger\|_1\le
\|PFE\|_{\rm HS}\|FE\|_{\rm HS}$.
For the remaining momenta through $s=2t$ take bands
$d\le|s-t|<2d$ with $d=2^l u_0$ at nonnegative
integer $l$ and $d\le t$.
Between an interacting eigenvalue $\lambda$ on $P$
and any signed free eigenvalue $\nu$ on the band
one has $|\lambda-\nu|\ge d$.
In those orthonormal bases the corresponding entry
of $R$ is that of $F$ times $\lambda-\nu$. Hence

$$
 \begin{aligned}
 \|P F E\|_{\rm HS}^2
    &\le d^{-2}\|R E\|_{\rm HS}^2
      \le C V t^3 u_0^2/d,\\
 \|P F E F^\dagger\|_1
    &\le\|P F E\|_{\rm HS}\|F E\|_{\rm HS}
      \le C V t^3 u_0 .
 \end{aligned}                                                       \tag{4}
$$

The squared errors sum geometrically. The second
bound is used at most $C[1+\log(t/u_0)]$ times.

Finally take $E$ on $s>2t$, so $P=\Pi_t$.
Now $|1-\lambda/\nu|\ge1/2$. By (3),

$$
 \begin{aligned}
 \|\Pi_t F E\|_{\rm HS}^2
    &\le4\|\Pi_t R A_{\rm f}^{-1}\|_{\rm HS}^2
     \le CVt^2u_0^2,\\
 \|\Pi_t F E F^\dagger\|_1
    &\le\sqrt{k}\|\Pi_t F E\|_{\rm HS}
     \le C V t^3 u_0 .
 \end{aligned}
$$

The second inequality uses the output rank and
$\|F^\dagger\|_{\rm op}=1$. For the rank difference
in (1), subtract the lower-side squared errors
from the upper-side ones using $FF^\dagger=1$.
For the trace norm take the same signed sum of
operator contributions, since

$$
 \Pi_t-B_t=\Pi_t F(1-\Pi_{t,\rm f})F^\dagger
                    -(1-\Pi_t)F\Pi_{t,\rm f}F^\dagger .
$$

This proves (1). The free grid count from the
same cubes or previous local law (2) gives (2)
including the thermal half shift. The four-ball
of radius $2t$ has volume $8\pi^2 t^4$ and there
are twelve physical slots per thermal momentum.

## 4. A narrow window and the two signed spin spaces

For $u_0\le\Delta\le t$ and $2t\le t_0$ take either
$T=A$, $T=-A$ or $T=|A|$. Write $P$ for the spectral
projection of $T$ on $(t,t+\Delta]$ and $E$ for the
corresponding free projection. Let $m_T$ be six
for either signed test and twelve for $|A|$.
Indeed on each momentum the free Hermitian symbol
has square $s(p)^2$ times identity and trace zero.
Its two spin terms are proportional to chirality
and chirality times a linear combination of the
four gamma matrices, each traceless. Each sign
therefore has two spin slots and three colors.
Since $F$ is spin independent and $FF^\dagger=1$,
the compressed trace at each allowed momentum
is exactly $m_T$ by taking the diagonal site block
of its spin projection.

We have the sharper width dependence

$$
 \boxed{\begin{aligned}
 \|P-F E F^\dagger\|_1
   &\le C V t^3 u_0[1+\log(\Delta/u_0)],\\
 \left|\frac{\operatorname{rank}P}{V t^3\Delta}
               -\frac{2m_T}{\pi^2}\right|
   &\le C\left[\frac{u_0}{\Delta}+\frac{\Delta}t
                              +t^2+\frac1{N\Delta}\right].
 \end{aligned}}                                                      \tag{5}
$$

First $\operatorname{rank}P\le C V t^3\Delta$ by
subtracting (1) at the two endpoints for $|A|$,
using the free band count and $\Delta\ge u_0$.
For the incoming and outgoing errors in §3 use
the distance of the free spectral value for the
chosen $T$ to the nearer endpoint. This is a lower
bound for the absolute signed eigenvalue difference
whenever one value is in the window and the other
outside. For $|A|$ this uses the reverse triangle
inequality. The bands with $s(p)\le4t$ at distance
less than $u_0$ or in $[d,2d)$ have at most
$C V t^3 u_0$ or $C Vt^3d$ momenta respectively.
For $d\ge t/2$ use the whole sublevel through $4t$,
decreasing $t_0$ if needed. Use (4) on both sides
at both edges, including a tied free edge in the
innermost band. For $s(p)>4t$ the previous far
estimate still holds since $|\lambda|\le2t$.
This proves

$$
        |\operatorname{rank}P-\operatorname{Tr}(F E F^\dagger)|
                  \le C Vt^3 u_0 .
$$

For the operator error, once $d>\Delta$ all such
free values are outside the window. Use the rank
of $P$ on the left of the corresponding term.
With $E_d$ the free projection on this band
restricted to $s(p)\le4t$, (4) gives

$$
     \|P F E_d F^\dagger\|_1
      \le\sqrt{\operatorname{rank}P}\,\|P F E_d\|_{\rm HS}
      \le C V t^3 u_0\sqrt{\Delta/d}.
$$

These bounds sum geometrically. This gives the
first line of (5). To evaluate the free count,
on each ray use $v=s(r\omega)$ as radial variable.
Then $|r-2v|\le C v^3$ and
$|r^3(dr/dv)-16v^3|\le C v^5$. Integrate on
$t<v\le t+\Delta$ using sphere area $2\pi^2$ and
momentum density $V/(2\pi)^4$. The grid error at
the two boundaries is at most $C Vt^3/N$ by the
cube argument. This proves the second line of (5)
without dividing a ball error of order $Vt^6$
by a much smaller shell volume.

## 5. Kernels at physical spin and color multiplicities

Let $J_{\rm f}(x+z,x)$ be the exact free block on
one copy for the chosen window. It includes the
antiperiodic seam sign. Write $U(x+z,x)$ for the
original adjoint transport along ordered shortest
coordinate runs, acting identically on spin.
For fixed $D_*>0$ and graph length $|z|_1\le D_*/t$,

$$
 \boxed{\displaystyle
 \frac1{Vt^3\Delta}\sum_{x\ {\rm sites}}
  \|P(x+z,x)-U(x+z,x)J_{\rm f}(x+z,x)\|_1
     \le C_{D_*}\frac{u_0}{\Delta}[1+\log(\Delta/u_0)].}             \tag{6}
$$

Indeed the sum of the trace norms along a fixed
displacement is bounded by the total trace norm
by the blockwise dual test of previous local law §4.
Thus (5) pays for replacing $P$ by $F E F^\dagger$.
In the latter kernel the free spin factor has norm
at most $C t^3\Delta$ by the momentum count.
The color factor is $F(x+z)F(x)^\dagger$, writing
just the color rows. Telescoping the hops of color
resolution (1) in the site-mean quadratic norm
costs at most $C |z|_1 u_0$ before multiplication
by $F(x)^\dagger$. Its operator norm is one and
the row square at $x$ is exactly identity.
The averaged trace norm obeys the same bound up
to the fixed slot count by Cauchy–Schwarz. This
proves (6) including seam crossings and arbitrary
bounded matrix tests on the displacement.

For the ball $\Pi_t$ itself the same argument
with (1) and the free grid estimate of previous
local law (2) gives, with $\eta(x,z)$ the sign
on crossing the time seam and
$\Phi(y)=(2\pi)^{-4}\int_{|p|\le2}e^{ip\cdot y}\,d^4p$,

$$
 \frac1{Vt^4}\sum_{x\ {\rm sites}}
 \|\Pi_t(x+z,x)-\eta(x,z) U(x+z,x)t^4\Phi(t z)\|_1
 \le C_{D_*}\left[
     \frac{u_0}t(1+\log(t/u_0))+t^2+\frac1{Nt}\right].              \tag{7}
$$

All these conclusions also hold in expectation
under each of the stated laws. Off the event, the
integrands before the volume and spectral factors
are bounded by $C V$ since the projections and the
compressed free operators are contractions. This
absorbs the exception even after the stated divisions.
These estimates give a two-sided count through
$t=C_0 u_0$ for sufficiently large fixed $C_0$.
They give no exclusion of individual zero modes
or reciprocal estimate below that threshold.

[Exact checks](check_overlap_spectral_windows_dec13.py)
test both directions of spectral leakage including
tied edges and exact zeros, the loss on the far
subspace, the rank improvement for thin bands,
shifted momentum cells and spin multiplicities.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
