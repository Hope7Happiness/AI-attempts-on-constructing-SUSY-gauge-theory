# Thermal pressure with a single logarithm at the massive seam

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8fe5f73874964763f3fb654fa361430e2901d5f**.

Use the [massive trace estimate (1)–(4)](overlap_surface_trace_dec20.md)
at **95a515cf8bdae4aa181c08a51898b21fb5b2d175** and the
[surface estimate (1)](overlap_surface_rank_dec20.md) at
**a76124ea2b44c88a31b06c015247e188444ec49c**.
Use the original [gauge factors](gauge_weight.md), probability
Haar, periodic gauge and space spin, antiperiodic time spin,
$D_m=m+(1-m)D$, $D=(1+\Gamma\,\mathrm{sign}(H))/2$ and
positive Majorana weight $p_m=|\det D_m|^{1/2}$.
Write $P_N(m,\beta)=N^{-4}\log Z_m(N,\beta)$ for the full
thermal pressure and $P(m,\beta)$ for the infinite-volume
pressure of [cut pressure §3](overlap_cut_pressure_dec19.md)
and [cut vacuum §§2–3](overlap_cut_vacuum_dec19.md).

## 1. A common slab integral for two periods

For even $N$ sufficiently large, $0\le\beta\le N$ and
$0<m\le1$, with $t=\log(1/m)$, we prove
$$
 \boxed{\displaystyle
        |P_N(m,\beta)-P(m,\beta)|
                  \le C [\log(2+\beta)+t]/N .}                      \tag{1}
$$
We use $e^{-\beta}W_\beta$ on **every** face, subtracting
$6\beta$ per site. Write $\widehat Z$ for the resulting
partition integral and $\widehat\mu_\beta$ for the shifted
gauge measure on a rectangular torus whose four sides are
$N$ or $2N$. Let $V$ be its volume and $N_0$ its time period.
The [tree-ball proof (1)](massless_vacuum_pressure.md) gives
$$
 \begin{aligned}
 \log\widehat Z
     &\ge -C V-\tfrac32(3V+1)\log(1+\beta),\\
 \log\int d\widehat\mu_\beta
     &\le C V-\tfrac92(V-V/N_0)\log(1+\beta).
 \end{aligned}                                                       \tag{2}
$$
In the lower bound the free anchor
[$2^{-12V(1-1/N_0)}$](free_anchor.md) holds on this rectangle.
There are $3V+1$ non-tree links and $6V$ faces. The radial
interpolation and Haar change of variables use just these
counts, the Wilson norm and gap near the identity and radius
$2^{-22}/\sqrt{1+\beta}$. Use $p_m\ge p_0$ by the circle
identity. The backwards temporal integration in the upper
bound uses $3(N_0-1)V/N_0$ independent new spatial bonds.
This proves (2) with common constants. Thus
$\int d\widehat\mu_\beta\le e^{C V}\widehat Z$. For fixed
sufficiently large $C_0$ the set $p_m\ge e^{-C_0 V}$ carries
at least half the full integral, uniformly also in $m$.

Change one period, keeping all transverse sizes and the
physical spin signs fixed. Take $l=N/2$ and $q=2$ or $4$
intervals of length $l$ in that direction, with transverse
size $A=V/(ql)$. For an open slab $Y$ of this length use the
internal shifted gauge product $\widehat w_Y$, the double
weight $p_{YY,m}$ with antiperiodic spin along the reflected
direction, and its intrinsic matrix $W_Y$ from trace §1.
For a sufficiently large absolute $C_1$ define
$$
 J=\int_{\{\|W_Y\|_1\le C_1 A\}}
         \widehat w_Y\sqrt{p_{YY,m}}\,dY ,
$$
where $dY$ is probability Haar on the internal links and
only positive internal support is used. This is the **same**
integral for both values of $q$. In particular the
antiperiodic double in a spatial cut is auxiliary.

On the set carrying half the full integral, trace (4) gives
one offset with $\sum_{Y\ {\rm slabs}}\|W_Y\|_1
\le C(1+C_0)q A$. Hence each slab qualifies if $C_1$ exceeds
$4 C(1+C_0)$. Use the upper side of trace (2) and sum over
all $l$ offsets. Each time move the original spin sign to a
cut, bound all shifted crossing weights by one and integrate
the crossing bonds with unit Haar mass. The remaining
restrictions are intrinsic ones for each separate slab.
Thus
$$
                  \widehat Z\le 2l\,e^{C q A}J^q.                   \tag{3}
$$
In particular $J>0$. A single fixed offset would require
an estimate stronger than the average in trace (4).

For the lower bound sort the internal tangential links at
the two ends of one slab into joint chord bins of diameter
$\delta=c/\sqrt{1+\beta}$ per link. The $6A$ links need
at most $\exp[C A\log(2+\beta)]$ bins by a volume cover
of the three-sphere. Take a bin with largest contribution
to $J$. Use independent samples restricted to that bin in
the $q$ slabs, reversing even slabs. Reversal preserves
the two factors in the integrand and the trace restriction
by trace §1. As $q$ is even, the two tangential bonds
across every join, including the closing join, correspond
to the same end in the original bin. Restrict the $q A$
crossing bonds to the chord ball about identity of radius
$\delta$. Its Haar probability is at least $c'\delta^3$.
Each of the $3q A$ crossing plaquettes has chord at most
$4\delta$, hence lies in a compact subcollar of positive
convolution for small fixed $c$. Its shifted Wilson factor
is at least $\exp(-8\beta\delta^2)\ge e^{-8c^2}$.
Thus the reconstructed gauge histories are admitted. Trace
(2) in the lower direction applies with the original spin
along the joins, and costs at most $C(1+t)q A$ in the log.
Consequently
$$
      \widehat Z\ge J^q\exp\{-C q A[\log(2+\beta)+t]\}.              \tag{4}
$$
No reflection positivity for a spatial seam was invoked.

Divide (3) and (4) by volume in logarithms. The common term
is $(l A)^{-1}\log J$ since $V=ql A$. Change the four periods
one at a time. As $\log(2l)\le C A$, this gives
$$
       |P_N(m,\beta)-P_{2N}(m,\beta)|
                 \le C[\log(2+\beta)+t]/N .
$$
Repeat for $2^jN$ keeping $m,\beta$ fixed, and sum the
geometric series. The fixed-mass limit in cut pressure
(3) identifies the limit, proving (1).

## 2. The mass comparison including zero

For the physical sides $N=32\cdot3^i$, $V=N^4$, put
$T=1+\log N$. For $0\le\beta\le N$ and $t\ge4\log(12V)$,
$$
 \boxed{\displaystyle
 0\le P_N(e^{-t},\beta)-P_N(0,\beta)
                    \le C[T^2/N+T^3/t].}                           \tag{5}
$$
First extend surface rank (1) from $\beta\le B T$ to
$\beta\le N$. As in [collar moment §2](overlap_collar_moment_dec20.md),
the shifted weights in (2) give the initial log cost $C V$
for replacing $p_0$ by any deleted product. The Haar
exponential bound there with parameter $c'N^3$ on
$\sum_{j\ {\rm time\ slices}}\log^+(1/\lambda_j)$ costs
$e^{C V T}$, where $\lambda_j$ is the least spatial color
Laplacian eigenvalue. The shifted density including any
deleted product is at most one, and (2) bounds the reciprocal
massless integral by $e^{C' V T}$. Increasing the fixed
slice threshold to $C_2 N T$ leaves cost at most $e^{-V T}$
in vacuum units. In the lower bound of surface rank §2,
matched joins have chord at most $N^{-60}$ after endpoint
rotations, hence shifted Wilson factors at least
$\exp(-\beta N^{-120}/2)$ and a fixed positive lower bound
on the convolution. In the upper bound drop shifted
crossings at cost one. The shift on each internal factor
and every crossing is counted once. The intrinsic rank,
circle test and width choice do not involve $\beta$.
Thus for the product $p^{[r]}$ dropping the $r$ smallest
complex singular slots of $D$ with the Majorana power retained,
$$
      A_r=\log\frac{\int p^{[r]}d\widehat\mu_\beta}
                        {\int p_0 d\widehat\mu_\beta}
          \le C[N^3T^2+\sqrt{Vr}\,T^{3/2}]
                        \qquad(0\le r\le12V).
$$
The circle gives $\sigma(D_m)^2=m^2+(1-m^2)\sigma(D)^2$
in each slot. Expand the product of
$\sqrt{\sigma(D)}+\sqrt m$ as in cut vacuum §1, including
all subsets at a massless zero. Then
$$
 \begin{aligned}
 \frac{Z_m}{Z_0}
 &\le\sum_{\substack{0\le r\le12V\\\mathrm{deletion\ ranks}}}
             \binom{12V}{r}\exp(A_r-tr/2),\\
 C T^{3/2}\sqrt{r/V}-\frac{tr}{4V}
 &=\frac{C^2 T^3}{t}
       -\frac t4\left(\sqrt{r/V}-\frac{2C T^{3/2}}t\right)^2 .
 \end{aligned}
$$
Use $\binom{12V}{r}\le(12V)^r\le e^{tr/4}$ and absorb
$V^{-1}\log(12V+1)$ into $C T^2/N$ to obtain (5).

For every $\beta\ge0$ and $t\ge1$ this implies
$$
 \boxed{\displaystyle
   0\le P(e^{-t},\beta)-P(0,\beta)
     \le C[1+\log(2+\beta+t)]^3/t .}                                \tag{6}
$$
Choose the least allowed side $n\ge C_3(2+\beta+t)^2$,
so $n<3C_3(2+\beta+t)^2$ for $C_3$ large.
When $t\ge C_4[1+\log(2+\beta+t)]$ with $C_4$ large,
(5) applies at $n$. Compare masses $e^{-t},e^{-2t}$
there by increasing the difference to the one from zero.
The two pressure replacements by (1) cost at most
$C[\log(2+\beta)+2t]/n\le C'/t$ in total. This proves
the right side of (6) for the single difference.
Repeat at $2^j t$ with a new $n$, the same $\beta$ and
the same threshold test, which persists since the log
grows by at most $\log 2$ per doubling. The sum uses
$\sum_{j\ge0\ {\rm dyadic\ levels}}2^{-j}(1+j)^3<\infty$
and the infimum at mass zero. For the smaller $t$ use
the absolute constant bound from (2) at fixed $\beta$
as $N$ increases, absorbed by the right side of (6).

## 3. The original massless pressure

For $N=32\cdot3^i$ sufficiently large,
$$
 \boxed{\displaystyle
  \sup_{\substack{0\le m\le1\\0\le\beta\le N}}
       |P_N(m,\beta)-P(m,\beta)|
                  \le C N^{-1/2} T^{3/2}.}                         \tag{7}
$$
Take $t=\sqrt N\,T^{3/2}$. Above $e^{-t}$ apply (1).
Below it compare both pressures to their values at
$e^{-t}$ by monotonicity, (5) and (6). Indeed
$1+\log(2+\beta+t)\le C T$ and
$t/N=T^3/t=N^{-1/2}T^{3/2}$. The bound concerns the
original one-seam integral all the way to $m=0$. For
fixed terminal rank, surface rank (4) and the lower
bound $T_b\ge2^{-r/2}p_0$ of [the top word](terminal_spectral_probability.md)
give the same rate for its per-site log integral and
for that of the supremum of terminal readings including
the empty reading. The additional log cost per site
is at most $C_r T^2/N$ in the upper direction.
The errors are summable on the ternary sequence before
multiplication by the volume. A uniform bound on the
unscaled normalized source coefficients is still missing.

[Exact checks](check_overlap_surface_pressure_dec20.py)
cover both periods, all four seam directions, internal and
crossing weights, and the pressure exponents.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
