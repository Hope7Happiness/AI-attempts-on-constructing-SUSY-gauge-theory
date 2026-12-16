# Ordinary separated bounds fail through order k at k insertions

Li Botao (李博滔), operator. OpenAI Codex GPT-6 /root, proof.
16 December 2026. [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 at D02. Input main
26b129885a391399e506eb9781f6badb5f4d6e26.

## 1. The shortest distance and a tree of distances give different tests

Use the **unweighted** positive ordered measure $\mu_N$ of
[tree moments (1)](../overlap_adjoint_20261205/overlap_tree_moments_dec15.md)
summed over all assignments at $k=2j\ge2$ fixed. Keep the full thermal
half overlap with the original gauge collar, periodic gauge and spatial
spin, antiperiodic time, positive Majorana exponent, strength
$x_b=2/(b+1)$ per line, $N=32b$, $b=3^i\ge3$, $V=N^4$ and
$\beta/\log N$ in a fixed compact positive interval.
Use the minimum **unclipped** chord
$d(X)=\min_{i<i'}\sqrt{q_{ii'}}$ and the union $\Delta$ of pair
diagonals in the [contact criterion](../overlap_adjoint_20261205/overlap_contact_order_dec15.md).
For constants $c_k>0$ and $R_0$ independent of the cutoff, at all
large $N$ and every integer $R_0\le R\le\sqrt\beta/(\log\beta)^2$,

$$
 \boxed{\displaystyle \mu_N\{d(X)\ge R/N\}\ge c_k(N/R)^k .}          \tag{1}
$$

Consequently for each fixed real $0\le a<k$ and at the endpoint,
$$
 \int_{\Delta^c}d(X)^a\,d\mu_N\ge c_{k,a}N^{k-a},
 \qquad
 \int_{\Delta^c}d(X)^k\,d\mu_N\ge c'_k\log\beta .                   \tag{2}
$$
The first follows at $R_0$. For the second use
$d^k=\int_0^d k t^{k-1}\,dt$. For
$R_0/N\le t\le\sqrt\beta/[2N(\log\beta)^2]$ use $R=\lceil Nt\rceil\le2Nt$
in (1). This gives a lower bound
$k c_k 2^{-k}\log(\sqrt\beta/[2R_0(\log\beta)^2])$.

By the cited criterion **no** cutoff-independent bound in ordinary
$C^k$ holds on all smooth tests supported off the diagonals with
arbitrarily small support gaps. This remains true after any
distributional subtraction supported on $\Delta$. In particular
the sufficient ordinary $C^3$ hypothesis in [visibility §6](visibility.md)
fails from four insertions onwards. The **product** of cubic edge
weights on a minimizing tree can be much smaller than the cube
of the shortest distance. This argument leaves the cubic tree test
open. No conclusion about convergence on each fixed separated test
or about the renormalized terminal sources follows.

## 2. An inverse estimate on separated rectangular blocks

Work first on the invertible part of the common event in
[spectral windows §§1–2](../overlap_adjoint_20261205/overlap_spectral_windows_dec13.md).
It has probability tending to one in the original $p_0/Z_0$ law.
Use $K=D^{-1}-1$, $u_0=\sqrt{\log\beta/\beta}$ and here choose
$m=u_0$. Write $K_m=K(1+mK)^{-1}$ and let $K_>$ be $K$ restricted
to $|D|>u_0$ and extended by zero. Use the sitewise coisometry $F$
of [color resolution (1)](../overlap_adjoint_20261205/overlap_color_resolution_dec13.md).
The [single-inverse comparison](critical_power_review.md) gives
$$
 \|K_mF-FK_{m,\mathrm f}\|_{\rm HS}^2
       \le C V u_0^2\log(2/u_0).
$$
Indeed the proof there uses only $m\ge u_0$ up to this step.
For clarity, on $|D|\le m$ and on each dyadic band $t<|D|\le2t$
starting at $m$, the [rank estimate (1)](../overlap_adjoint_20261205/overlap_all_rank_inverse_dec13.md)
costs $C u_0^2\sqrt{V\cdot Vt^4}$ before the squared inverse, taking
$t=m$ on the first set. The inverse costs $C/t^2$. There are at
most $C\log(2/u_0)$ bands, including the last partial band.

The circle identity gives $\|K_m\|\le1/m$. Below and including
$u_0$ the squared cost of $K_>-K_m$ is at most $CVu_0^4/m^2$.
On a higher band its operator norm is at most $m/t^2$, since
$K-K_m=mK^2(1+mK)^{-1}$. Each such squared cost is at most
$CVt^4m^2/t^4$. We have proved
$$
 \|K_> F-FK_{m,\mathrm f}\|_{\rm HS}\le
 C\sqrt V u_0\sqrt{\log(2/u_0)},\quad
 \|K_>\|\le1/u_0,\quad
 \operatorname{rank}(K-K_>)\le CVu_0^4 .                            \tag{3}
$$

Use two site projections $P,Q$ containing whole spin and color fibers
with **every** cross distance at least $R/2$ in Euclidean lattice units.
Suppose their cross pairs at distances in $[R,4R]$ number at least
$c V R^4$. In the free kernel use the
[annular lower bound](free_annulus.md). For $P F K_{m,\mathrm f}Q$
each such pair adds at least $c'R^{-6}$ to the squared norm,
because the multiplier is identical on every color copy and
$F(x)F(x)^*=1_3$. Here $Q$ on the copies acts by the same sites.
The thermal wrap changes only a sign. Thus by (3) and $FF^*=1$,
$$
 \|P K_> Q\|_{\rm HS}=\|P K_> QF\|_{\rm HS}
 \ge c''\sqrt V/R-C\sqrt V u_0\sqrt{\log(2/u_0)}
 \ge c''\sqrt V/(2R).
$$
The last inequality is uniform since
$(\sqrt\beta/(\log\beta)^2)u_0\sqrt{\log(2/u_0)}$ tends to zero.

For any skew completion $J$ of the old-list Schur correction in
[pairs §2](pairs.md) with rank at most $4k$, restrict the inputs
to the kernel of $P(K-K_>-J)Q$. The complementary rank is at most
$CVu_0^4+4k$. On the kernel the compressed full correction and high
part agree. Thus
$$
 \begin{aligned}
 \|P(K-J)Q\|_{\rm HS}^2
 &\ge \|P K_> Q\|_{\rm HS}^2-(CVu_0^4+4k)/u_0^2\\
 &\ge c''' V/R^2 .
 \end{aligned}                                                       \tag{4}
$$
Here $R^2u_0^2$ and $kR^2/(V u_0^2)$ tend to zero uniformly.
The rectangular geometry is important. Cutting entries independently
according to their separation could destroy the rank bound on the
uncertain low part.

## 3. Building the pair lists

Fix a prefix $Y$ of at most $k-2$ lines with positive reading.
Place cubes of side $\lfloor R/16\rfloor$ on the torus at origins
$16R(a_1,\ldots,a_4)$ with $0\le a_i<\lfloor N/(16R)\rfloor$.
Take $P$ initially on their union. Take $Q$ initially at all sites
at distance at least $R/2$ from this union. Discard from both masks
the sites within distance $R$ of any old site. At large $R_0$ and
$N$ the initial union has at least $cV$ sites, and the exclusion
removes at most $C_k R^4$. For each remaining site of $P$, every
displacement of length in $[R,4R]$ reaches the initial $Q$.
Indeed the cube diameter is at most $R/8$, and the distance to
any other cube is at least $16R-R/8$ before displacement.
There are at least $cR^4$ displacements, for instance all integer
vectors in $[R,3R/2]^4$. At most $C_k R^8$ ordered pairs are lost
from deleting sites of $Q$, since each such site has at most
$C R^4$ possible partners. This proves the pair count required
in §2. Every new endpoint is far from **all** old points.

Given a positive prefix, the [Schur identity (3)](pairs.md)
expresses the reading with a new plus and minus as $B(Y)$ times
the squared quaternionic norm of the corrected block. Reverse
orientation uses its adjoint up to sign. Sum over both assignments
with first site in $P$ and second in $Q$. The result is
$B(Y)\|P(K-J)Q\|_{\rm HS}^2/2$ since each complex representation
counts twice. For an empty prefix take $J=0$, $B(Y)=p_0$.
A zero prefix requires only nonnegativity. In physical units (4)
thus supplies at least $c_k x_b^2 V/R^2\ge c'_k(N/R)^2$ per pair.
Every Euclidean periodic lattice separation at least $R/2$ gives
a chord at least $2R/N$ by the coordinate inequality
$2\sin(\pi t)\ge4t$ for $0\le t\le1/2$.

Iterate at this same $R$ for the $j$ consecutive pairs. Each
completed ordered list has unique prefixes. The sum over all
lists meeting the minimum separation includes this restricted
sum. Integrate on the common event with the original gauge weight,
divide by $Z_0$ and use that its vacuum probability exceeds $1/2$
eventually. All saturated fields outside this calculation contribute
nonnegatively. This proves (1).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
