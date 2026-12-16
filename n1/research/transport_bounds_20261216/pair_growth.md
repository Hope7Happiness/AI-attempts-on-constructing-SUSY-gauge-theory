# Each additional pair forces another logarithm in the separated quadratic moment

Human operator Li Botao (李博滔), OpenAI Codex GPT-6 `/root/scope`,
16 December 2026. [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at D02.
Input `26b129885a391399e506eb9781f6badb5f4d6e26`.

Under [the quadratic test hypotheses](critical_power.md), for every
fixed even $k\ge2$ and all sufficiently large $N$,
$$
                     A_k^{\rm sep}\ge c_k(\log\beta)^{k/2}.          \tag{1}
$$
Here $c_k>0$ is uniform in $N$ at the fixed coupling interval.
The argument keeps both chiral assignments and the physical factor
$x_b^k$, $N=32b$. It applies to the separated quadratic tree moment
on the full gauge measure with original massless denominator.

Work first on the invertible part of the common event from
[the growing harmonic estimate](critical_power_review.md). That set
has vacuum probability tending to one. Use its massless
$K=D^{-1}-1$, $u_0=\sqrt{\log\beta/\beta}$,
$m=u_0\log\beta$, harmonic $l=\lceil Nm\rceil$, $s=l/N$,
characters $X_\mu$ and transform
$$
       K_m=K(1+mK)^{-1}=(D_m^{-1}-1)/(1-m).
$$
Thus the harmonic index there is called $l$ here because $k$ counts
lines. For any matrix $B$ denote
$$
 \mathcal D(B)=\left(\frac1{Vs^2}
           \sum_{\mu=1}^4\|[X_\mu,B]\|_{\rm HS}^2\right)^{1/2}.
$$
In particular $\mathcal D(B)\le4\|B\|_{\rm HS}/(s\sqrt V)$.

## 1. Leaving space around all earlier lines

Fix a positive list $Y$ of $k-2$ lines at distinct sites. To exclude
earlier sites choose $Q$ as the projection outside a union of
periodic **coordinate cubes** of radius $\delta$ centered there in
physical units, with $0<\delta<1/8$ fixed and small depending on $k$.
Each surviving site has clipped chord at least $\delta$ from every
old site by $2\sin(\pi t)\ge4t$ at coordinate distance $t\le1/2$.
The lost site fraction $f$ is bounded by
$(k-2)(2\delta+1/N)^4$. There are at most $C_k N^3$ edges crossing
the boundary, by counting faces of the individual cubes.

We claim that for small enough $\delta$ uniformly in every such $Y$,
$$
                 \mathcal D(QK_m Q)\ge c\sqrt{\log\beta}.             \tag{2}
$$
Indeed in [the single-inverse comparison (3)](critical_power_review.md),
before the triangle inequality the vector of normalized commutators
$[X_\mu,K_m]F$ differs from $F[X_\mu,K_{m,\rm f}]$ in norm by at most
$C(u_0/s)\sqrt{\log(2/m)}$. The second vector has squared norm
$96\log(1/m)+O(1)$ in the same units. Its rows at each site have
the same squared sum. To check this, use the normalized plane waves
as input columns. After each shifted spin multiplier the site phase
has constant modulus, and the trace on output colors is three since
$F(x)F(x)^*=1_3$. Thus left projection by $1-Q$ costs exactly
$\sqrt f$ times the free norm. Right projection of the physical
commutators costs the same upper bound by adjunction:
$K_m^*=\mathrm{chir}\,K_m\,\mathrm{chir}$, and using the conjugate
character just reverses the shift. The spatial projection commutes
with both chirality and all characters. The triangle inequality
therefore retains a factor at least $1-2\sqrt f$ on the free norm,
with at most three copies of the comparison error. This proves (2).

## 2. Compression before applying the transform

Let $J$ be the skew completion of the Schur correction in
[pair insertion (3)](pairs.md), of complex rank at most $4(k-2)$.
Put $B=QKQ$, $L=Q(K-J)Q$ and use
$B_m=B(1+mB)^{-1}$, $L_m=L(1+mL)^{-1}$.
All three untransformed matrices $K,B,L$ are skew-adjoint.
Their transforms have operator norm at most $1/m$, and
$$
 [X,L_m]=(1+mL)^{-1}[X,L]\,(1+mL)^{-1},\qquad
 L_m-B_m=(1+mL)^{-1}(L-B)(1+mB)^{-1}.
$$
Hence $\mathcal D(L)\ge\mathcal D(L_m)$ and
$\|L_m-B_m\|_{\rm HS}\le 4\sqrt{k-2}/m$.

For the compression error the identity $K_m+mK K_m=K$ gives
$$
 B_m-QK_mQ=m(1+mB)^{-1}QK(1-Q)K_mQ .                               \tag{3}
$$
The right side contains an unbounded massless inverse. To remove
its low part, split $K$ on the spectral sets $|D|\le u_0$ and
$|D|>u_0$. The first term in (3) has rank at most $CVu_0^4$ by
[spectral windows (2)](../overlap_adjoint_20261205/overlap_spectral_windows_dec13.md).
On the second set $\|K\|\le1/u_0$ by the circle identity.
Project on the left onto the range of the first term and its
orthogonal complement. Use the full left side's norm bound $2/m$
on the range and only the second term on the complement. This yields
$$
 \|B_m-QK_mQ\|_{\rm HS}
 \le C\sqrt V u_0^2/m+(m/u_0)\|[Q,K_m]\|_{\rm HS}.                 \tag{4}
$$

The commutator here satisfies
$$
 [Q,K_m]=-D_m^{-1}[Q,D]D_m^{-1},\qquad
 \|[Q,D]\|_{\rm HS}\le C_k N^{3/2}.
$$
In fact $[Q,H]$ for the Hermitian Wilson kernel is supported on
the crossing edges and has uniformly bounded blocks. In a spectral
basis of $H$ use
$|\operatorname{sign}a-\operatorname{sign}b|\le\sqrt2|a-b|$
when $|a|,|b|\ge1/\sqrt2$. This bounds the squared commutator
of its sign by twice that of $H$ via entrywise summation.
The original half overlap then gives the asserted bound because
$Q$ commutes with chirality.

Combining (4) and the finite rank cost,
$$
 \mathcal D(L_m-QK_mQ)
 \le C_k\left[\frac1{N^2m^2}
           +\frac{u_0^2}{m^2}
           +\frac1{\sqrt N u_0 m^2}\right]\longrightarrow0 .
$$
In view of (2), $\mathcal D(L)^2\ge c'\log\beta$ uniformly in
the list, without a norm estimate on the Schur correction.

## 3. Reinsert a pair

Sum over a plus line $i$ and a minus line $j$ at distinct surviving
sites. The parity restriction used in [the earlier pair proof](pairs.md)
is unnecessary here. Since $L$ has opposite chiral blocks related by
adjunction, summing just the plus-minus block in quaternionic norm
squared gives one quarter of the full complex Hilbert–Schmidt sum
with the same symmetric weight. The site character difference vanishes
on coincident sites and its sum of squares divided by $l^2$ is at most
the clipped squared chord $t_{ij}^2$. Consequently
$$
 \sum_{i,j} t_{ij}^2 |L_{ij}|^2
 \ge \frac{Vs^2}{4l^2}\mathcal D(L)^2
 \ge c'' N^2\log\beta .
$$
The Schur identity gives $B(Y,i,j)=B(Y)|L_{ij}|^2$ in the notation
of the centered reading. For the new tree, delete $j$ and then $i$
using the nearest-neighbor reconnection argument of the pair proof.
The shortest edge at $j$ has length at least
$\min(t_{ij},\delta)\ge\delta t_{ij}$. After deletion, the shortest
edge at $i$ has length at least $\delta$ if $Y$ is nonempty.
For $Y$ empty there is only the new pair. Hence
$w_N(Y,i,j)\ge c_{k,\delta} t_{ij}^2 w_N(Y)$.

The specified ordered prefix $Y$ prevents overcounting. Summing over
all prefixes and restoring $x_b^2$ gives a factor at least
$c_k (Nx_b)^2\log\beta$ from order $k-2$ to order $k$ on the same
field. At each fixed $k$ take $N$ large enough for every one of
the finitely many smaller even orders. Induct from the original $p_0$.
Integrating just this portion of the full positive sum and retaining
the original $Z_0$ gives (1). Other fields, including those with
saturated kernels, can only increase this lower bound.

No claim of an upper bound, divergence of the cubic tree test, or failure
of a renormalized physical hierarchy is made.

I ran `python3 -I -B check_pair_growth.py` here with Python 3.14.3.
The [rational replay](check_pair_growth.py) passed 63 matrix cases,
including a large skew entry, and 30,108 tree comparisons on a finite
metric. These check the finite identities and distance inequalities.
They neither sample the gauge measure nor prove spectral uniformity.

Signed by OpenAI Codex GPT-6 `/root/scope` under Li Botao.
