# Physical test norms on changing Wilson grids and every temporal array

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14, C18 at
B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **3f27618e2d8f1de1a9e457dcd4ff264ff351fea7**.

Use [terminal forest (1)–(5)](wilson_holonomy_forest_dec21.md)
at **c9f43b73b11546e891d957f1c3a731bcd170e004** and
[temporal arrays §§1–5](wilson_holonomy_arrays_dec21.md)
at **e4f840541e8f48d82d9a3b469037c99d9e60c273**.
Keep the original negative Majorana exponent, charge divisor,
periodic gauge and spatial spin, antiperiodic time spin,
$m\in J\Subset(-1,\infty)$ and $\beta=4/g^2$ with $\beta/\log N$
in a compact positive interval. Take $N=nb$, $n\ge2$, $b=3^j$,
$v=n^4$ and the original time-first ternary transports with all
spin signs. Use $Z_1$ for the physical vacuum and $Z_2$ with
one additional antiperiodic spatial axis. In §§1–3 take
$$
 \begin{array}{c|c}
   \text{divisor }Z&\text{condition}\\ \hline
   Z_1&\log(Z_2/Z_1)\le c_1N/(2\beta)\\
   Z_2&\text{none}
 \end{array}                                                        \tag{1}
$$
with $c_1$ of [physical transport (5)](wilson_holonomy_paths_dec21.md).

## 1. Inhomogeneous radii

Take either $P=H$ or $P=U$ of terminal forest (2) after factoring
out its displayed Gaussian. Keep all twelve coordinates in each
cell. Thus $H$ generates the means $M_X=b^{-1/2}Q_b\lambda$ at
the indicated cell, and $U$ includes all mean contractions in
the unintegrated density at field $\chi_b$. Use the sum of
absolute coefficient suprema weighted by the product of a
nonnegative radius $r_X$ for each occurrence at $X$. Denote
this norm by $\|\cdot\|_r$. Its supremum is on all terminal
gauge products, or on **every fine temporal link** and all
terminal spatial products. Use the same notation for both.
Write $\bar P$ for the product probability Haar integral on
these variables. Put
$$
   t_X=\frac{\beta^2}{\sqrt b}
          \begin{cases}r_X&P=H,\\1+r_X&P=U.\end{cases}
$$
For some $A,C,c>0$, if $b\ge A\beta$ and $\max_X t_X\le 1/A$,
then for sufficiently large $N$ in either observation,
$$
 \boxed{\begin{aligned}
 \|\bar P-Z_1/Z\|_r
   &\le \exp\!\left(C\sum_{X\ \mathrm{cells}} t_X^2\right)-1,\\
 \|P-\bar P\|_r
   &\le C\left(v e^{-cb/\beta}+N^3e^{-cN/\beta}
             +(\beta/b)^4\sum_{X\ \mathrm{cells}}t_X^2\right)
      \exp\!\left[C\left(v e^{-cb/\beta}+N^3e^{-cN/\beta}
                       +\sum_{X\ \mathrm{cells}}t_X^2\right)\right].
 \end{aligned}}                                                      \tag{2}
$$
In particular
$$
 \|P-Z_1/Z\|_r\le
 \exp\!\left[C\left(v e^{-cb/\beta}+N^3e^{-cN/\beta}
                       +\sum_{X\ \mathrm{cells}}t_X^2\right)\right]-1 .
                                                                    \tag{3}
$$
The circle term $N^3e^{-cN/\beta}$ can be omitted for the terminal
observation. The first line of (2) holds already for $b\ge\beta$,
with the same smallness of $t_X$. The weight on $U$ charges the
constant term of each nonempty mean subset as well.

## 2. Neighboring cells in the absolute Fourier sum

In each cell the coefficient $L_I$ of terminal forest (2) at
mean count $p$ has $\chi_b$ degree at most $p$, since every
$\chi_b$ costs a mean in that expansion. Thus for $p\ge1$
its norm costs at most $[C(1+r_X)]^p$ by applying the radius-one
estimate of [forest density §3](wilson_forest_density_dec19.md)
first. For $H$ the weight is $r_X^p$. This argument has no
exponential in $r_X$. The sums over coordinate choices are
absorbed in fixed constants since $p\le12$.

Use the absolute Fourier estimates **after** the common signed
integration in terminal forest §§2–3, valid there at $b\ge\beta$.
An empty cell with zero outgoing list costs one. At positive
$p$ and zero outgoing list the unrestricted price is at most
$$
                   C t_X^p(\beta/b)^{2(p\bmod 2)}.
$$
A nonzero outgoing list summed over its labels costs at most
$C e^{-c b/\beta}$ if empty and otherwise at most
$$
                 C t_X^p(\beta/b)^{4-2(p\bmod 2)} .                 \tag{4}
$$
The last price holds also with zero outgoing list when a site
is anchored at the root, possibly by an active arm. Indeed one
anchored site leaves at most $\lfloor(p-1)/2\rfloor$ freely
placed components in that proof. With all terminal labels zero,
a single mean in a cell vanishes by its root triplet. Thus the
remaining choices cost $1+C t_X^2$ per cell. Removing the one
vacuum term proves the first line of (2).

For a nonzero terminal list, mark every cell with a nonzero
outgoing list. Also mark every cell of zero outgoing list
with an incoming nontrivial edge and a site anchored to its root.
Use the selection in terminal forest §4 before summing the
decomposed arms. Every unmarked cell costs at most $1+C t_X^2$.
In fact a lone occurrence without an anchor would be the
only occurrence of its unanchored component, which is forbidden.
With an anchor but no incident labels its full coefficient is
zero by the independent terminal rotation. One can first remove
such full coefficients before splitting into arms. Each marked
cell has summed price at most
$$
                       C\left(e^{-c b/\beta}+(\beta/b)^2 t_X\right)
                                                                    \tag{5}
$$
by (4).

Connect distinct cells at terminal graph distance at most two,
using undirected nearest-neighbor distance on the torus. The
degree is bounded independently of $n$. Every marked vertex has
a marked neighbor. For a nontrivial edge from $X$ to $Y$ this
holds if $Y$ has a nonzero outgoing list or has another nontrivial
incoming edge, whose origin must differ from $X$ since $n\ge2$.
Otherwise the independent rotation at $Y$ requires an anchored
site in $Y$ as in terminal forest §4. Its incoming last bond is
used by no mean and no outgoing last bond is active. The second
kind of mark already has a marked incoming origin.

Here is the summation used below. For nonnegative vertex weights
$w_X$ on a graph of maximum degree $d$, assume
$\max w_X\le1/(4(1+d)^2)$. The sum of the products over connected
sets of size at least two is at most $C_d\sum_{X\ \mathrm{cells}} w_X^2$.
Indeed choose an oriented first edge of a spanning tree and
walk the tree in depth-first order, returning along each edge.
For size $j\ge2$ there are at most $(1+d)^{2j-3}$ continuations.
Retain the first two weights, bound all others by the maximum,
sum over $j$ and use $2w_Xw_Y\le w_X^2+w_Y^2$ on the first edge.
The sum over nonempty sets with no isolated vertices is at most
$\exp(C_d\sum_{X\ \mathrm{cells}} w_X^2)-1$ by allowing all collections of connected
sets and keeping the factorial of the component count.
Use (5) for $w_X$ with sufficiently large $A$. The unmarked
factors contribute at most $\exp(C\sum_{X\ \mathrm{cells}} t_X^2)$. This proves
(2) for the terminal observation, by decreasing $c$ and using
$e^y-1\le y e^y$ for $y\ge0$.

## 3. Every fine temporal link

As in temporal arrays §2 the additional Fourier variables
are the conjugacy classes of nonroot temporal circles. A
positive label $k_x$ there is paid by (3) of that proof if
the common ternary divisor of the spatial coordinates within
the cell is at most $b/27$, or $k_x>48$. In fact
$(1+k_x)^{C n}e^{-cNk_x/\beta}\le e^{-cNk_x/(2\beta)}$
once $b\ge A\beta$ with large $A$. The reserved original
unweighted active length still pays the costs of §2, with
a decreased $c$. Circle bonds off root columns do not meet
terminal temporal edges. The product over these additional
options costs $\exp(C N^3 e^{-cN/\beta})$. To use at least
one of them subtract one from this last bound.

For the remaining selected circles use the marked spatial
blocks of temporal arrays §§4–5. Each such block consists
of all $n$ time cells over one spatial cell. For each of
these spacetime cells, at $T<b/40$ the six forced site
occurrences in distinct components give, by (5) there
before the last inequality, the weighted price
$$
        C t_X^p(\beta/b)^{12},\qquad 6\le p\le12 .
$$
At $T\ge b/40$ count all $b^{4p}$ placements. With the mean
factors and the radii this costs
$C t_X^p(b/\beta)^{2p}e^{-c b/(40\beta)}\le C'e^{-c' b/\beta}$
even when $b<\beta^4$. All choices of the nonempty bounded
circle lists in that block and their splittings cost a fixed
factor per time cell, since there are at most $9^3-1$ possible
columns and each label is at most 48. Thus each spacetime cell
of a selected block costs at most
$$
                    C\big(e^{-c b/\beta}+(\beta/b)^{12}t_X^6\big).
                                                                    \tag{6}
$$

On the complement use §2. A marked vertex there can be isolated
in the induced graph only within distance two of a selected block,
since the root selection rule elsewhere is unchanged. The nonroot
circles introduce no variable at a terminal root. For each selected
cell allow all choices of isolated marks within that distance,
at cost at most a fixed factor per selected cell by bounded degree
and (5). Absorb this factor into (6). For all other components
use the connected-set bound without an exclusion on positions.

Increase $A$ so (6) including this factor is at most one.
The product of its $n\ge2$ prices is at most the product
of the first two, hence at most half the sum of their squares.
Summing these products over spatial blocks therefore costs
at most
$$
 C\left(v e^{-c b/\beta}+(\beta/b)^{24}
                      \sum_{X\ \mathrm{cells}}t_X^{12}\right).
$$
Allow all collections of selected blocks and subtract the empty
one when a selection is required. The last term is bounded by
$C(\beta/b)^4\sum_{X\ \mathrm{cells}} t_X^2$. Combining the three nonconstant
possibilities of terminal labels, paid circles and selected blocks
gives (2) and (3). More precisely each family, including its
empty choice, has a bound exponential in its summed price and
the nonempty part has the same bound minus one. Multiplying
and removing the jointly empty case gives (3). The use of
(6) allows arbitrary internal cancellations between a mean path
and a circle. All products in this proof multiply numerical
majorants, without factoring the original gauge integral.

## 4. Restoring the physical fields and tests

Use $Z=Z_1$. For physical spacing $a$ put $R=ab$.
The full generating density in [forest density (5)](wilson_forest_density_dec19.md)
is $e^{-c_b z^T C^{-1}z/2}H$ with $c_b=(1-b^{-1})/2$.
Test the physical terminal fields $R^{-3/2}\chi_b$ against
rows $f_i(X)$ with the four-dimensional cell volume $R^4$,
inserting independent left odd tags of radii $r_i$. For the
entrywise absolute sum on the twelve components write
$\|f_i(X)\|_1$. Use
$$
 r_X=R^{5/2}\sum_{i\ \mathrm{rows}}r_i\|f_i(X)\|_1,\qquad
 \sum_{X\ \mathrm{cells}} t_X^2
   =a\beta^4\sum_{X\ \mathrm{cells}}R^4
                   \left(\sum_{i\ \mathrm{rows}}r_i\|f_i(X)\|_1\right)^2 .
                                                                    \tag{7}
$$
Indeed each coordinate after substitution costs at most $r_X$.
This holds even for bounded coefficients depending on the observed
gauge array when the displayed entrywise majorants are deterministic.
For the original Gaussian the exponent has norm at most
$C\sum_{X\ \mathrm{cells}} r_X^2$, equal up to that constant to $R$ times the
squared test norm on the right of (7). The same bound applies
to its negative. Thus for bounded squared test norm and bounded
$R$, the **full** generating density differs from its prescribed
Gaussian by the bound in (3) times a bounded factor.
For $R\to0$ the Gaussian itself differs from one by $O(R)$
at bounded squared test norm. With $a=1/N$, for example, (7)
is $O(\beta^4/N)$, uniformly over the number of tags.

Consequently if $a\beta^4\to0$ and $b\ge A'\beta\log N$ for
large fixed $A'$, the observed errors tend to zero uniformly
for bounded squared test norm and bounded $R$, on every grid
obeying (1). This uses $v\le N^4$ and includes the observation
of all temporal links. Integrating the array first needs only
$b\ge\beta$ for deterministic tests by the first bound in (2).
For prescribed arrays the scalar of $H$ is then uniformly positive
by reality and (3). If the latter bound is $\Delta<1$, division by
the scalar gives contact-removed error at most $\Delta/(1-\Delta)$,
and the log norm at most $-\log(1-\Delta)$ by the series at one.
The error bounds before such division also apply after integration
against any Borel gauge spectator on the observed variables of
supremum at most one.

For an independent test of **all coordinates** at physical tag
radius $r_0$ use $r_X=r_0 R^{-3/2}$, without the volume factor.
For $H$ and $U$ together (3) suffices if
$$
           \frac{v\beta^4}{b}(1+r_0 R^{-3/2})^2\to0 .               \tag{8}
$$
Indeed this also implies $b/\beta$ dominates $\log N$ since
$\beta/\log N$ stays in a compact positive interval.
At fixed positive physical period $Na$ it suffices that
$n^8\beta^4/N\to0$. The variable $\chi_b$ in $U$ is still
the original unscaled integration variable. Restore its exact
factor $c_b^{6v}e^{-\chi_b^T C\chi_b/(2c_b)}$ as in terminal
forest (2). The log of the scalar body of that density differs
from $6v\log c_b$ by at most $-\log(1-\Delta)$.
Equation (7) is for integrated fields with tests. It does not
imply (8) on the same finest grids.

[Exact checks](check_wilson_moving_terminal_dec21.py) test the
component count, circle and root choices, and both physical powers.
These statements concern the retained fields. They do not supply
renormalized local composites or the missing spin estimate at a
critical mass.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
