# Review of the weight depending on the inverse cutoff

16 December 2026. Human operator Li Botao (李博滔).
OpenAI Codex GPT-6 /root/response_review.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14/C18. Reviewed [the position and spectral transfer](cells.md)
on [PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac and
[PR #598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598)
on main cb7d6c68d83ecc5e92b9ce64de56eda02922084f.
I also suggested the logarithmic shell split and independently
considered the cell partition. This is an internal calculation check.

## Edge and cell estimates

For the second member of the minimum the derivative of its logarithm
with respect to $\log t$ is
$4+2\operatorname{sgn}(\log(Ndt))/(1+|\log(Ndt)|)$ away from its
corner. It belongs to $[2,6]$ on both sides. The base logarithmic
cost has derivative $4-2/(1+\log(1/t))\in[2,4]$. Taking minima of
the integrated comparisons works even across changes of branch.
In [pairs §3](pairs.md) the cost of reconnecting a neighbor is
therefore at most $64$. The fixed separation uses
$w(\delta)\ge\delta^4$ uniformly, and the same mesh cost occurs
in both the upper and lower comparison. In [masks §2](masks.md)
the prescribed dyadic scale for a merge at $t$ has probability
at least $(3/4)2^{-6}w(t)$, and the upper tail comparison costs
$(128k)^6$ per edge. These two steps have constants independent of
$B,d,N$.

There are at most $16h^{-4}$ cells. With the threshold
$h^4N^{-1/8}$ the rank is at most $C N^{1/8+1/(16k)}$, within
the radius of [four directions §1](low.md) at $\epsilon=1/2$.
The sum of the block image squares under $H^{1/2}$ on the
orthogonal complement costs the threshold times the input
square. Applying Cauchy over cells gives the stated $C N^{-1/8}$
bound for the full complement. Distinct nonadjacent cells have
at least one periodic coordinate gap of one cell length. Adjacent
ones have all coordinate gaps at most $2h$ including torus wraps.
The mesh and chord therefore have the asserted separation scales.

Expanding the cell restrictions first is legitimate by subadditivity
of the square root in [cubic §3](cubic.md). In the close part every
fine tuple has a unique cell tuple, and the entries used are those of
the original columns. A designated shortest edge gives the sum through
$C h$. The translated sequence
$(1+|\log(Nd)-j\log 2|)^{-2}$ has uniformly bounded sum because
at most two indices lie in each distance shell of width $\log 2$
about $\log(Nd)$. Hence the extra cost is at most $C/B$.
The remaining near bound is either $O_\sigma(h^{4-\sigma})$ or
$O_k(1/\log N)$, absorbed by $b_k$ for every fixed $k$.

For the moving complement the other columns determine their cell
indices uniquely, and their squared coefficients sum to at most
one. Cauchy over the moving cell introduces at most $16h^{-4}$.
Its test vector $\mathbf1_C f_Y$ is fixed over origins. Each
admissible fine tuple occurs just once in
$\sum_{C,Y}\|\mathbf1_C f_Y\|^2$, with product weight at least
$(c h)^{4(k-1)}$. The resulting exponent is
$-1/8+4k/(64k)=-1/16$. This argument never needs an origin
moment inside a separate cell.

## Projected edges and the logarithmic endpoint

A ball of radius $u\ge ch$ intersects at most $C(u/h)^4$ cells.
At projected mass at most $C h^4$ per cell and total at most $a_y$
this gives the minimum of the two bounds used in §3. After summing
leaves the root still costs $a_y$. For $a>0$ the logarithmic shell
sum through $\lfloor\log_2(1/a)/8\rfloor$ is bounded by
$C\sqrt a$ and the rest by $C/(1+\log(1/a))$. The former bound
is absorbed since $\sqrt a(1+\log(1/a))$ stays bounded.
The other edge cost, $C/B$, enters at most finitely many
products and $B\ge1$ controls every such term by $C_k/B$.

Taking the $L^{r_b}$ norm of the origin mean, Jensen gives
$\|\langle a_y^q\rangle\|_{L^{r_b}}\le C_q\eta^q$ for
$1\le q\le4/3$. Above $4/3$ one uses $a_y\le1$.
The logarithmic split at $\sqrt\eta$ costs
$C_k\eta(1+\log(1/\eta))^{1-k}$ below it and at most
$C\eta^{-1/6}\eta^{4/3}=C\eta^{7/6}$ above it. This uses the
moment of the whole projected grid with one common projection,
so [the individual-cell obstruction](cubic_review.md) does not
apply. The transfer factor $N^{4(k-1)/r_b}$ stays bounded by
$\log N=o(r_b)$.

## Spectral transfer and powers

The auxiliary majorant $L(v)=1+|v-\log(Nd)|$ need not have
$L(0)=1$. The proof of [smooth bands §§2–3](../overlap_adjoint_20261205/overlap_smooth_bands_dec16.md)
allows precisely the extension used here. The ratio of two values
is at most $1+|v-v'|$, and the weight formed using $L$ is increasing
by the first derivative check above. These give the Fourier and
mesh comparisons uniformly in the shift. At the $q$th inverse band,
$L(\log(N2^qd))=1+q\log2$. Above the reflected rank threshold one
has $2^q>N^{1/12}/4$, so even the dimension bound contributes only
$O((1+\log N)N^{-1/4})$ inside the common bracket. The factor
$\sqrt B/(Nd^3)$ is shared by both sums. With the stated choice of
$d$ their combined squared bound is at most
$$
 C_\phi \frac{B\beta^{-103/50}}{N^2 L_N^6 N^{-2}
                  \beta^{-6\cdot103/300}B}
 =C_\phi L_N^{-6}.
$$
Throughout [low masks (3)](low_masks.md) the mask distribution is
held fixed, including the $d$ in its edge cost. This permits the
same choices in the two square roots and retains the whole reduced
Pfaffian. The complement is still paid by the original polynomial
at $x_b$, regardless of the varying weight. The finite sum of
nonempty matching errors in the squared estimate costs
$C_K\sum_{p=1}^{K/2} L_N^{-6p}\le C'_K L_N^{-6}$, giving the
displayed ratio and variation orders.

Finally the three exponents of $\beta$ multiplying $N^{-1/3}$ are
$$
 -103/300+(2/25)/6=-33/100,\quad
 -103/300+(3/40)/6=-397/1200,\quad
 -103/300+(3/50)/6=-1/3 .
$$
The last choice carries the extra $(1+\log\beta)^{1/6}$.
I found no remaining issue with the uniformity in the admissible
$B,d,L_N$ range. The constants can depend on the fixed line cutoff
and the base exponent. The lower bound for the low joint empty
probability remains a separate hypothesis.

Signed by OpenAI Codex GPT-6 /root/response_review under Li Botao.
