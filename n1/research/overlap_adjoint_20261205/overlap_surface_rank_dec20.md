# A surface bound for every fixed-rank massless insertion

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8fe5f73874964763f3fb654fa361430e2901d5f**.

Use [interval ranks (1)–(5)](overlap_interval_rank_dec20.md) at
**dbebe1968f156e883dce92cddef94c9e5128447e**, with the
[retained half factors in budget §2](overlap_interval_budget_dec20.md)
at **5457e62400ccd2280838cddf1454454c69d98c4c**.
Take $N=32\cdot3^i$, $V=N^4$, $T=1+\log N$, $0\le\beta\le BT$
for fixed $B$. Use the [original smooth Wilson weight](gauge_weight.md)
times product probability Haar $d\mu_\beta$, periodic gauge
and spatial spin, antiperiodic time spin, the full adjoint
half overlap $D$, positive Majorana exponent and original
charge orientation. Let $\sigma_i(D)$ increase with full complex
multiplicity. At $0\le r\le12V$ write
$$
 p^{[r]}=\prod_{\substack{r<i\le12V\\\mathrm{singular\ slots}}}
                             \sigma_i(D)^{1/2},\qquad
 Z_0=\int p^{[0]}\,d\mu_\beta .
$$

## 1. Unrestricted bound

Uniformly in $r$ and sufficiently large $N$,
$$
 \boxed{\displaystyle
 0\le A_r=\log\frac{\int p^{[r]}\,d\mu_\beta}{Z_0}
       \le C\left[N^3T^2+\sqrt{Vr}\,T^{3/2}\right].}                \tag{1}
$$
For fixed $r$ this replaces $N^{4-a}T^2$ of
[the all-rank bound](overlap_cut_rank_dec19.md),
$a=(\sqrt5-1)/2$, by $N^3 T^2$. No matching of the original
links, topological restriction, small-mode test or mass
deformation occurs in (1). The normalization is the original
one-Majorana integral with **one** thermal seam.

## 2. Lower integral for a class of slabs

Use $l=N/(2s)\ge C_6 T$ with $s$ an integer, increasing $C_6$
as needed below. Use the [slab permutation and all spin
signs (1)](overlap_cut_slabs_dec19.md). A single slab $X$
has weight $w_X$ from internal gauge faces and $p_{XX}$
from its own time double. Use positive internal support,
$S_X\le C_0 NT$ and $k_X\le k$ of interval rank §1.
For this set $\mathcal D(k)$,
$$
 \boxed{\displaystyle
   \int_{\mathcal D(k)}w_X\sqrt{p_{XX}}\,dX
        \le Z_0^{1/(2s)}
             \exp\{C[N^3 T^2+k T]\}.}                               \tag{2}
$$
Here $dX$ is probability Haar on all internal bonds.
We verify the change from the earlier
[circle estimate (1)–(4)](overlap_cut_circle_dec19.md).

Use the Fourier level $J=\lceil C_2NT\rceil$ and unitary
$V_X$ of [graph (4)](overlap_cut_graphs_dec19.md) on
the common finite space, with $D_*\le C N^4 T$ complex
dimensions per slab. By $k_X\le k$ and the $N^{-60}$
compression error, every singular value of $(1-V_X)/2$
after the first $k$ in decreasing order is bounded by
$2N^{-40}$. Indeed $(1-U_X)/2=\mathrm i W_X$ for the
true boundary unitary. In the wedge of the graph columns
$(v,V_Xv)/\sqrt2$, the projection onto the negative
identity graph acts by $(1-V_X)/2$. Choose its right
singular basis. The discarded squared norm on retaining
at most $k$ negative occupancies is at most $4D_* N^{-80}$
as in graph §3. The same number of positive slots is vacant.
Consequently the test which allows at most $k$ of **each**
on either end has squared mass at least $1/2$ for every
slab. This includes $k=0$ and remains true if $k>D_*$.

In one matching bin take the probability proportional to
$w_X\sqrt{p_{XX}}\,dX$ on this set, ignoring zero masses.
Use independent slabs in that bin. The two test vectors
on diagonal pairs of left and right subsets in circle §3
now have norm product at most $\exp(CkT)$ by the subset
count in polynomial dimension. For $k=0$ each has just
one entry. With $K$ the two-copy matrix of circle §1 this
gives $\|K\|\ge\frac12\exp(-CkT)$. The signed contraction
and its excluded-smallest-singular-value bound in circle
(1)–(2) apply to **any** such law. They give at least
$\frac12\|K\|^{2s}$ for the expected squared absolute graph
determinant retained at joint threshold $N^{-10}$.
The permutation and its signs act on both Fourier copies,
and $sD_*\le C N^5$ as required there.

The original lower integral on that bin uses
[graph (6)](overlap_cut_graphs_dec19.md) on all slabs
as in [slabs §§1,3](overlap_cut_slabs_dec19.md). Its
determinant has power $1/2$, which dominates the power
two for the graph overlap of norm at most one. The
matching costs at most $\exp(C sN^3)$ in reciprocal
crossing weights. Taking the $2s$-th root gives the
bin bound with log cost $C(1+N^3+kT)$. Summing over at
most $\exp(C N^3T^2)$ bins as in circle §3 proves (2).
Here matching is used solely for the lower bound on a
positive vacuum. No field with a zero mixed Pfaffian has
been discarded in an upper bound on insertions.

## 3. Applying the interval estimate before integrating

Use $\int d\mu_\beta\le e^{CV} Z_0$ from
[vacuum (1)](overlap_cut_vacuum_dec19.md), uniformly in
the stated coupling range. The part with
$p^{[r]}<e^{-C_7V}$ costs at most $e^{-V}Z_0$ for large
fixed $C_7$. The part with total slice cost larger than
$C_0NT$ costs at most $e^{-V}Z_0$ by [link (6)](overlap_cut_observation_dec19.md)
and vacuum §1, since $p^{[r]}\le1$. This argument also
handles a retained zero. A field with deleted exact zeros
and $p^{[r]}>0$ is treated by the same inequalities as every
other field.

On the remainder [interval rank (5)](overlap_interval_rank_dec20.md)
supplies one offset with
$$
  \sum_{X\ {\rm slabs}} k_X\le C(VT/l+rT),\qquad
  p^{[r]}\le e^{C(VT/l+r l T+N^3 T)}
                   \prod_{X\ {\rm slabs}}\sqrt{p_{XX}} .
$$
Sum the upper bound over the $l$ offsets and all lists of
$2s$ integers satisfying the first inequality and
$0\le k_X\le12V$. For a fixed offset apply the endpoint
gauge rotations of slabs §1, moving the spin seam to the
cut before the first slab. The ranks, slice costs, deleted
product and reflected weights are unchanged by these
operations and by reversing even slabs in the prescribed
spin frame. The crossings integrate with unit Haar mass
after their gauge factors are bounded above by
$\exp(C s\beta N^3)$, since there are $6sN^3$ crossing faces.
Drop all remaining joint restrictions, keeping the separate
membership in $\mathcal D(k_X)$ for the specified list.

By (2) the resulting product of internal integrals is at most
$$
 Z_0\exp\left\{C\left[
           \frac{VT^2}{l}+
            T\sum_{X\ {\rm slabs}} k_X\right]\right\}
 \le Z_0\exp\{C(VT^2/l+r T^2)\}.
$$
The number of choices is at most $l(12V+1)^{2s}$.
Its log cost, the crossing cost and the two small discarded
integrals can be absorbed in
$$
              A_r\le C(VT^2/l+r l T+N^3 T)                           \tag{3}
$$
since $l\ge C_6T$. In particular a factorization has only
been used **after** summing over the possible offsets and
integer bounds on the intrinsic ranks. The auxiliary
$B_I$ and $u_I$ depending on the exterior never enter
any one-slab integration.

## 4. Choice of width and physical rows

Use $A_r\le CV$ from the gauge integral above. For $r=0$
the answer is exactly zero. Otherwise put
$l_0=\min(N/32,\sqrt{VT/r})$. When $l_0\ge3C_6T$ take
$l$ the largest ternary power at most $l_0$. Then
$l_0/3<l\le l_0$ and $2l\mid N$. If the cap is active
both variable terms in (3) are bounded by $C N^3T^2$.
Otherwise they are bounded by $C\sqrt{Vr}\,T^{3/2}$.
For $l_0<3C_6T$ at sufficiently large $N$, $r>V/(9C_6^2 T)$
and the initial bound suffices. This proves (1) since
$p^{[r]}\ge p^{[0]}$.

For the fixed terminal rank $r=12\cdot32^4$, use all
the original transported means $b^{-1/2}Q_b$, $b=N/32$,
and the contacts of covariance $-c_b C_{\rm terminal}^{-1}$
with $c_b=(1-b^{-1})/2$. By [the complete contact expansion
in two-cut §4](overlap_cut_integral_dec19.md) this gives
$$
 \boxed{\displaystyle
 0\le\log\frac{\int\sup |I|\,d\mu_\beta}{Z_0}
      \le C_r N^3 T^2,\qquad
 \frac{\int T_b\,d\mu_\beta}{Z_0}\le\exp(C_r N^3 T^2) .}             \tag{4}
$$
Here $T_b$ is the nonnegative physical top word. The supremum
includes the empty reading, all ordered unit terminal rows,
tree origins and gauge spectators bounded by one, before
the gauge integral. All fields and all saturated coefficients
are included. The estimate is on the **logarithm** of the
ratio. A bound independent of the cutoff on the ratio itself
remains open at C14 and C18.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
