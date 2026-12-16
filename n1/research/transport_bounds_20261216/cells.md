# A position weight adapted to the spectral cutoff

Li Botao (李博滔), operator. OpenAI Codex GPT-6 /root. 16 December 2026.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18 at D02. Input
[PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/8f2aedb329ce6c829ef812f7db3e3de8fb8064ac)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac on main
26b129885a391399e506eb9781f6badb5f4d6e26. The improved counts and translated norms use
[#598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598) at
cb7d6c68d83ecc5e92b9ce64de56eda02922084f. Internal derivation by /root,
with the logarithmic shell split also suggested by /root/response_review.

## 1. Simultaneous changes of position and spectral resolution

Keep [visibility §1](visibility.md) with the thermal adjoint half
overlap, full smooth collar, periodic links and space, antiperiodic
spin time, positive Majorana exponent, $N=32b$, $b=3^i$, $V=N^4$,
$x_b=2/(b+1)$ and $\beta/\log N$ in a compact positive interval.
The ordered tree moment $A_k$ uses the original massless division
$Z_0$, all chiral assignments and all kernel sectors. Keep the same
chord $t$, including the mesh floor in the full sum. Set
$\eta=\beta^{-3/50}$. Fix an even $k\ge2$. Consider either base
edge cost $w_0$ and the indicated bound $b_k$,
$$
 \begin{array}{c|c}
 w_0(t)&b_k\\ \hline
 t^\sigma,\quad 2\le\sigma<4&
 \eta^{\min(4/3,\,1+(k-1)(1-\sigma/4))}\\
 t^4(1+\log(1/t))^2&
 \eta(1+\log(1/\eta))^{-(k-1)} .
 \end{array}
$$
For $1/N\le d\le N^{-1/4}$ and $B\ge1$ use
$$
 w(t)=\min\big\{w_0(t),\
             B\, t^4(1+|\log(Ndt)|)^2\big\}.                        \tag{1}
$$
The second term makes close positions at distance $1/(Nd)$
cheaper. Use the same edge cost throughout a given tree sum.
Then at every fixed terminal resolution and all sufficiently large
$N$,
$$
 \boxed{\displaystyle
 0\le\frac{x_b^k}{Z_0}\int [x^k]p(xQ^*Q)\,d\mu_\beta
       \le C_k\,(b_k+B^{-1})\, A_k^{\rm sep}(w).}                    \tag{2}
$$
The base weight alone admits the bound with $b_k$ only. The
constant can depend on $\sigma$, the coupling interval and
terminal grid. The result also holds for each individual nonnegative
subset and its absolute integral with a bounded unit spectator.

Use [the sparse law](masks.md) with edge cost (1) and
[its low version](low_masks.md), setting the weight at a coincidence
to zero for the separated test. Let $K$ cover the fixed terminal degree.
If
$$
 d=L_N N^{-1/3}\beta^{-103/300} B^{1/6},
 \qquad L_N\ge1,\qquad d\le N^{-1/4},
$$
then the actual integrated ratio of [terminal §1](terminal.md) satisfies
$$
 \boxed{\displaystyle
 0\le T(1)-1\le C_K (b_2+B^{-1}) H_{K,d}(1).}                        \tag{3}
$$
Thus a lower bound of order $b_2+B^{-1}$ on the **low joint empty
probability** suffices. Here are three choices, each using its own
weight (1), with $L_N=1$. All powers are in the given physical units.

| Base | $B$ | $d$ | Sufficient lower bound up to a fixed positive factor |
|---|---|---|---|
| $t^{8/3}$ | $\beta^{2/25}$ | $N^{-1/3}\beta^{-33/100}$ | $\beta^{-2/25}$ |
| $t^3$ | $\beta^{3/40}$ | $N^{-1/3}\beta^{-397/1200}$ | $\beta^{-3/40}$ |
| $t^4(1+\log(1/t))^2$ | $\beta^{3/50}(1+\log\beta)$ | $(N\beta)^{-1/3}(1+\log\beta)^{1/6}$ | $\beta^{-3/50}/(1+\log\beta)$ |

For the last base with no change of weight, (2) improves the
single-line bound by $k-1$ logarithmic factors. With (1), the last
row uses a smaller inverse window than the fixed-weight
$d=N^{-1/3}\beta^{-1/100}$ in [low masks (4)](low_masks.md).
There is no lower bound on the required probability here.

## 2. Separate cells before projecting

Each cost in (1) increases from zero to one or higher, and the minimum
increases to one. Where differentiable its logarithmic derivative in
$\log t$ is in $[2,6]$. The same two-sided comparison between any
two arguments follows by integrating on the smooth pieces, or
taking minima of the two comparisons. In particular
$$
 t^4\le w(t)\le1,\quad w(t/2)\le w(t)/4,\quad
 w(\min(1,ct))\le c^6 w(t)\quad(c\ge1).
$$
The proof of [pairs §3](pairs.md) therefore works with $64$ per
edge replacement in place of $16$, and with
$w(\delta)\ge\delta^4$ at its fixed separation. The support
argument uses the mesh value $w(1/N)$ throughout and has the
same change of doubling constant. Hence $A_k\le C_k A_k^{\rm sep}$.
The two probabilities in [masks §2](masks.md) likewise use
$c^6$ in the upper bound and $2^{-6}$ in the lower comparison
of the selected scale to the merge length. Both constants stay
uniform in $B,d,N$.

Take $h=N^{-1/(64k)}$ and use $\lceil 1/h\rceil$ equal intervals
per spatial and temporal axis. Use half-open cells of side in
$[h/2,h]$. For the average $H=\langle Q_{b,y}^*Q_{b,y}\rangle_y$
over all fine origins at fixed links, form $P$ on each cell by
the spectral projection of its compression above or at
$h^4N^{-1/8}$. By the trace and block argument of
[cubic §1](cubic.md),
$$
 \operatorname{rank}P\le C h^{-4}N^{1/8},\qquad
 \|(1-P)H(1-P)\|\le C N^{-1/8}.
$$
For each terminal column $r_y$ both its restriction to a cell
and its projection in that cell have squared norm at most $C h^4$.
Keep $a_y=\|Q_{b,y}P\|^2\le1$. The total projected mass of each
column is at most $a_y$. This uses no fourth moment of individual
cell masses.

At fixed links put $A=\sum_{\mathbf i}w_N(\mathbf i)B(\mathbf i)$,
where $w_N$ denotes the minimum tree product with cost (1) and
$B(\mathbf i)$ here denotes the undivided reading as in visibility.
The scalar parameter $B$ in (1) only appears without arguments.
Use the subadditive square root in [cubic §3](cubic.md). Expand
each terminal column as a sum of restrictions to cells. First
separate cell tuples having two equal or adjacent cells, with
adjacency including corners and torus wraps. All such fine lists
have a pair at chord at most $C h$. On these tuples expand **the
original columns** entrywise. Cauchy with the tree weight bounds
the squared sum by $A$ times
$$
 \sum_{\mathbf i:\ \min t_{ij}\le C h}
             w_N(\mathbf i)^{-1}\prod_j |(r_{j,y})_{i_j}|^2 .
$$
There is no cell multiplicity because each fine list specifies
all of its cells. A minimizing tree may contain a shortest edge.
Sum over all labeled trees with a designated short edge and
integrate leaves towards any root. The single-column mass is at
most $C/V$ per line. On a dyadic shell of radius $u\ge1/N$
the number of lines is at most $C V u^4$, including the mesh shell.
Since the inverse of a minimum is at most the sum of the inverses,
the single-edge costs are bounded by a constant times
$$
 u^{4-\sigma}\quad\text{or}\quad
 (1+\log(1/u))^{-2},
 \qquad\text{plus}\quad B^{-1}(1+|\log(Ndu)|)^{-2}.
$$
All three sums over shells are bounded, uniformly in the shift of
the last logarithm. Through $C h$ their sums are bounded by
$C(h^{4-\sigma}+B^{-1})$ or
$C((1+\log(1/h))^{-1}+B^{-1})$, respectively. This proves the
near contribution to (2).

On the remaining cell tuples every fine distance is at least
$c h$. Split each column successively into its projected part and
its remainder as in cubic §3. For an error with one moving remainder
write $Y$ for the other fine lines, $C$ for the moving cell and
$f_Y$ for the fixed cofactor vector. The projection commutes with
cell restriction. The error in square-root units is bounded by
$$
 \sum_{Y,C\ \mathrm{allowed}} c_Y(y)
       |r_y^*(1-P)\mathbf1_C f_Y|,
$$
where $c_Y(y)$ is the product of entry moduli of the other projected
or original columns. Their cells are determined by $Y$ and
$\sum_Y c_Y(y)^2\le1$. Cauchy in both indices costs at most
$C' h^{-4}$ from the first square sum. Averaging the second square
sum over $y$ costs at most
$$
 C' N^{-1/8}\sum_{Y,C\ \mathrm{allowed}}\|\mathbf1_C f_Y\|^2
 \le C'' N^{-1/8} h^{-4(k-1)} A .
$$
Here $|(f_Y)_i|^2=B(i,Y)$ and the tree on each allowed list
costs at least $(c h)^{4(k-1)}$. Thus the mean squared error
is bounded by $C_k N^{-1/8}h^{-4k} A=C_k N^{-1/16} A$.

## 3. Cost of a projected edge

For the term with all columns projected, expand in fine lists
on the allowed cell tuples. As before Cauchy costs $A$ times a
sum of products of the projected squared entries divided by the
tree weight, now with all chords at least $ch$. On shells of
radius $u\ge ch$ each projected column has mass at most
$C\min(a_y,u^4)$ by counting cells. Bound the inverse tree weight
by a sum over trees, keep only the restrictions on their edges
and sum leaves successively. For a single edge the added cost
from the second term of (1) is at most $C/B$ by the same shifted
shell sum. For $a=a_y>0$ the base cost is at most
$$
 \begin{aligned}
 C\sum_{u=2^{-j},\,j\ge0}\min(u^{4-\sigma},a u^{-\sigma})
       &\le C_\sigma a^{1-\sigma/4},\\
 C\sum_{j\ge0}\frac{\min(1,a\,2^{4j})}{(1+j)^2}
       &\le \frac{C'}{1+\log(1/a)} .
 \end{aligned}
$$
For the first line split at $u=a^{1/4}$ and sum the geometric
series on each side. For the second split at
$j=\lfloor\log_2(1/a)/8\rfloor$. Up to this index the numerator
is at most $\sqrt a$. The remaining tail is at most $C/(1+\log(1/a))$
by integral comparison. At $a=0$ the sum vanishes.

The root costs $a$. Multiplying $k-1$ edge bounds, every term
with an added cost is at most $C_k/B$ since all other costs are
bounded. The remaining term is at most a constant times
$$
 a^{1+(k-1)(1-\sigma/4)}
 \quad\text{or}\quad a(1+\log(1/a))^{-(k-1)} .
$$
By [four directions §1](low.md) at the endpoint $8/3$,
$\|\langle a_y^{4/3}\rangle_y\|_{L^{r_b}}\le C\eta^{4/3}$
in the homogeneous coefficient law, $r_b=\lceil V\eta/b\rceil$.
The rank here is below $N^{12/7-1/2}$ eventually. For the first
term use monotonicity of powers on $[0,1]$ above $4/3$ and
Jensen below $4/3$. For the logarithmic term split at $a=\sqrt\eta$.
Below it the mean costs at most
$C_k(1+\log(1/\eta))^{-(k-1)}\langle a_y\rangle_y$.
Above it $a\le\eta^{-1/6}a^{4/3}$, so this part costs
$C\eta^{7/6}$ in the indicated norm. Both bounds give $C_k b_k$
since $\eta^{1/6}(1+\log(1/\eta))^{k-1}$ is bounded at fixed $k$.

To integrate the square estimates, sum the finitely many pieces
with the Cauchy factor for their number. The errors
$N^{-1/16}, h^{4-\sigma}, (1+\log(1/h))^{-1}$ when applicable
are bounded by $C_k b_k$. The change from homogeneous coefficient
to $A$ costs at most $N^{4(k-1)/r_b}$ by Hölder as in
[low masks §4](low_masks.md), since $w\ge t^4$ and $w\le1$.
If the coefficient integral is zero the upper bound holds directly.
Use translation invariance for the physical terminal subset,
sum over subsets, restore $x_b^k/Z_0$ and apply the comparison
with the separated sum from §2. This proves (2). Omitting the
second cost at every step proves the base statement.

## 4. Keeping the reduced Pfaffian in the low comparison

On the event in [reflected transfer (2)](../overlap_adjoint_20261205/overlap_reflected_transfer_dec16.md)
take $s=\beta^{-53/50}$ and the exceptional constant equal to one.
For a smooth inverse band of spectral scale $t'=2^q d<1$, write
$n(4t')$ for its complex rank bound. Use only the **second** term
in (1) to majorize the weighted squared norm. In the proof of
[smooth bands (3)–(4)](../overlap_adjoint_20261205/overlap_smooth_bands_dec16.md)
the replacement for the spatial factor $L(z)$ after extracting
$B$ is $1+|z-\log(Nd)|$. Its value at zero can exceed one.
The proof of the single-band upper bound uses only the ratio
$L(z)/L(v)\le1+|z-v|$, valid by the triangle inequality, and
monotonicity of $u^4 L(\log(1/u))^2$ for $u\in(0,1]$.
Indeed on the Fourier level $j$ divide by
$(Nt')^{-4} L(\log(Nt'))^2$. With $v=j\log2-\log(Nt')$
the remaining summand is bounded by
$(1+|v|)^2\min(e^{2v},e^{-4v})$, summable uniformly in the
translation of the grid. The mesh term obeys the same bound
after summation by monotonicity. The band norm, with the factor
$x_b$ included, is thus at most
$$
 C_\phi\sqrt B\,(1+q\log2)\frac{\sqrt{n(4t')}}{(Nt')^3}.
$$
Use $n(4t')\le CVs/\beta$ through $4t'\le N^{-1/6}$ and $12V$
thereafter. The respective sums of norms are at most
$$
 C_\phi\frac{\sqrt B}{N d^3}
       \left[\sqrt{s/\beta}+(1+\log N)(4d N^{1/6})^3\right].
$$
For the second sum use
$\sum_{q\ge q_0}(1+q)2^{-3q}\le C(1+q_0)2^{-3q_0}$ starting
at the first larger band. Since $d\le N^{-1/4}$ the second
bracketed term is at most $C(1+\log N)N^{-1/4}=o(\sqrt{s/\beta})$.
Squaring gives the uniform error bound
$$
 C_\phi\frac{B\,\beta^{-103/50}}{N^2d^6}=C_\phi L_N^{-6}.
$$

Freeze the weight (1) and its random mask law at the chosen $d$
in both comparisons. Only the cutoff in the inverse changes between
the subscripts $1$ and $d$ of the sparse partition.
Apply [low masks (3)](low_masks.md) at $u=1$ with this squared
norm bound. Its matching proof uses only the tuple estimates
from §2, the increasing costs bounded by one, and the retained
kernel columns and full reduced Pfaffian. On the complement
the unweighted sum is still dominated by the full mass polynomial
at $x_b$ and its integral there is at most $e^{-Vs}$ in vacuum
units. Therefore the ratio in either direction of $H_{K,1}(1)$
and $H_{K,d}(1)$ is at most
$(1+C_K L_N^{-3}+C_K e^{-Vs/2})^2$. The same comparison holds
for the two empty probabilities, and the total variation distance
of the joint laws is at most $C'_K(L_N^{-3}+e^{-Vs/2})$.
Finally $b_k\le b_2$ and [masks (1)](masks.md) bounds the sum
of the separated moments by $C_K(H_{K,1}(1)-1)$. This proves (3).

The spectral restriction only changes the inverse in the sparse
test. Its law still depends on the full gauge field. Equations
(2)–(3) are upper bounds, without any converse from a bounded
terminal ratio to a bounded sparse pressure. See
[finite checks](check_cells.py) and [review](cells_review.md).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
