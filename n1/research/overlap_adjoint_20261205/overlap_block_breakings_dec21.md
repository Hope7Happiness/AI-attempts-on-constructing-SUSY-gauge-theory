# Variation of the actual block transports and products of physical breakings

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14, E07 at D02 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Input main **dfc756a0486892f97da2446a001cd213e541db0a**.

## 1. An estimate on all path lengths

Take $N=32\cdot3^j$, $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$
in a fixed positive compact interval. Use periodic gauge and spatial
spin, antiperiodic time and the original positive single Majorana
probability $p_m\,d\mu_\beta/Z_m$ of [translated paths §2](overlap_path_law_dec20.md)
at **fb04ebcbbf71d2727bc9e987a0263b2f9fd2ff46**, $0\le m\le1$.
Write $\|\cdot\|_{L^p}$ for the norm in this probability, $1\le p<\infty$.

For a ternary width $1\le b\le N/32$ and fixed origin let $T_b(x)$
send a fine spin-color vector at $x$ into its block-root slot in
the full grid, by the path of [exact blocking §§1–4](uv20_exact_blocking.md)
at **61242d2e5dd580fce85cf9ba88379de67981b388** with its spin seam.
Thus the column block of $Q_b$ at $x$ is $b^{-2}T_b(x)$. In this
note $T_b(x)$ denotes just this transport. For a positive link
$e=(x,\mu)$ write $T(x,x+\hat\mu)$ for the one-step transport
from that neighbor to $x$. Take the matrix operator norm on
these isometries. Then
$$
 \boxed{\displaystyle
 \left\|\,\frac1V\sum_{\substack{e=(x,\mu)\\{\rm positive\ links}}}
   \| T_b(x+\hat\mu)-T_b(x)T(x,x+\hat\mu)\|\,\right\|_{L^p}
                      \le C_p(g+b^{-1}) .}                          \tag{1}
$$
The constants are uniform in width and chosen origin. The sum
is taken before the probability norm. A crossing between two
different cells costs exactly $\sqrt2$ in operator norm. For
the shortest coordinate path to displacement $d$, the corresponding
site mean of the difference has $L^p$ norm at most
$C_p |d|_1(g+b^{-1})$, by inserting the intermediate transports
and translating the sum over starting sites. In fact the pointwise
site mean is bounded by $|d|_1$ times the variable in (1).
A reversed link gives the same edge cost by unitarity.

### Reduction to rectangles

There are $4V/b$ positive links across different cells. For
each remaining link choose the least ternary side $L=3^t\le b$
whose cell contains both endpoints in the given nested partition.
In any such cell at most $8L^3$ positive links can have this
least side, as each must cross one of two internal cuts on
one axis. The hierarchical root paths agree down to the root
of this $L$-cell, by [the tree proof §2](overlap_quartet_tree_dec19.md)
at **84d884f7e339cd5178c5cbdfeb85398e33f4ff92**.
The remaining paths are monotone on the lift with at most
$4t$ axis runs. Append the positive edge to the path to $x$.
Sorting its runs and the runs to $x+\hat\mu$ into common
coordinate order leaves the same path. Each swap of unlike
adjacent runs uses one rectangle within the cell. The lifted
spin signs agree. Bi-invariance and the adjoint chord bound
give a cost at most $C(1+\log L)^2$ times the largest fundamental
rectangle chord in the cell, and in any case at most 2.

Let $A_L$ be the contribution of these links to the site mean
in (1), with the original denominator $V$. If $L>\sqrt\beta$,
sum $C/L$ geometrically to get $C/\sqrt\beta$. For smaller
sides put $\ell=1+\log\beta$, $s=\ell^{33}\beta^{-3/2}$, as
in the translated path theorem. We first show
$$
 \mathbb E_m A_L
     \le \frac{C(1+\log L)^2}{\sqrt\beta}
                         (L^{-1/2}+L\sqrt s).                      \tag{2}
$$
For any **fixed** rectangle of longer side at most $L$, (2)–(3)
of that theorem at zero threshold and translation invariance
give the mean squared chord bound $C(L+L^4s)/\beta$.
The exceptional probability contributes at most $4e^{-Vs}$.
The individual swaps in each of the two sorts are deterministic
rectangles. Apply the square-root bound to each swap and use
the $8/L$ count. This proves (2).

### Higher moments without a growing logarithmic factor in (1)

For each $L$-cell $B$ let $H_B$ be the largest fundamental
rectangle chord in it. Except on an event of probability at
most $C e^{-Vs}$ under the original Majorana law,
$$
 \frac{L^4}V\sum_{B\ {\rm cells}}H_B^2
              \le \frac{CL}{\beta}(1+\log L+L^4s).                 \tag{3}
$$
To prove this, sort the cell origins into $9^4$ residues in
units of $L$. For each class take the grid with side $9L$
whose central $L$-cells are that class. For large $N$,
$18L\mid N$ and there are $J=V/(9L)^4$ cells in the class.
Every candidate rectangle has its entire short-side neighborhood
strictly inside the larger cell. For a fixed choice of one
rectangle per central cell, [perimeter (1)](overlap_path_perimeter_dec20.md)
at **7141e276b4565e432fc255eb049d30129dcb6c3f** gives a log
moment at most $CJ$ in the **collared pure** probability for
$c\beta/L$ times the sum of their squared chords. There are at
most $(C L^6)^J$ choices. Bounding the exponential for maxima
by the sum gives log cost $CJ(1+\log L)$. Exponential Markov
with additional log budget $KVs$ proves the class estimate in
that probability. Transfer it by Cauchy–Schwarz and the
[vacuum second moment (1)](overlap_corner_pressure_dec19.md)
at **2308b625ea94d9812a908e29ab7cac40c6e59246**. Choosing $K$
larger than the uniform second moment constant plus four proves
(3) after the finite union.

On this event the deterministic swap bound and Cauchy–Schwarz
in the cells give
$$
 A_L\le\frac{C(1+\log L)^{5/2}}{\sqrt\beta}
                        (L^{-1/2}+L^{3/2}\sqrt s).                  \tag{4}
$$
For $L\le\beta^{1/3}$ the first terms sum to $C/\sqrt\beta$.
After removing $1/\sqrt\beta$, the second terms sum to at
most $C\ell^{19}\beta^{-1/4}$ by the geometric series.
For $\beta^{1/3}< L\le\sqrt\beta$, the right side of (4) times
$\sqrt\beta$ is at most $C\ell^{19}$, whereas (2) times
$\sqrt\beta$ is at most $C\ell^{19}\beta^{-1/6}$.
On the event use $A_L^p\le A_L(\sup A_L)^{p-1}$, taking
the supremum there. On its complement $A_L\le8$.
Thus the $L^p$ norms in this last range sum to at most
$$
 C_p\beta^{-1/2}\ell^{20}\beta^{-1/(6p)}
                           +C_p\ell e^{-Vs/p} .
$$
This and the analogous exceptional term for small sides prove
(1) by the triangle inequality. The estimates concern each fixed
origin and do not select a favorable translation of the tree.

## 2. One further small factor per defect on physical grids

Take $m=0$. In the [physical product §§1–4](overlap_defect_products_dec21.md)
at **e0e161f38a770265ed91faa5ddb705a0b3b2a3c3** let
$k=l+3r$. Use actual equation rows $\sqrt{b_i}Q_{b_i}D$
on any of the original grids and ordinary rows on the fine
lattice or on the chosen physical grids, with the same contacts
and noise. Let $b_{\min}$ be the least equation width.
With $N_i=N/b_i$ put
$$
 P=\prod_{i\ {\rm grid\ equations}}N_i^{3/2}
             \prod_{i\ {\rm grid\ ordinary\ rows}}N_i^{5/2}.
$$
Every equation here is a tested grid row, and a fine ordinary
insertion with its own fine site sum is omitted from $P$.
Allow all the same bounded external coefficients and the joint
test of the physical positions. The tested grid covectors may
vary with all links and external labels, including the defect
anchors. Their components on each grid are bounded by one.
There is no extra dependence on the fine indices inside the
specified averaging maps. For the physical product $\mathcal B(\Phi)$ one has
$$
      \boxed{\displaystyle
      |\mathcal B(\Phi)|\le C_{r,l,h}\,P\,\|\Phi\|_\infty
                 g^r(g+b_{\min}^{-1})^r .}                          \tag{5}
$$
The constant is independent of $N$ and the widths. For all
grids fixed in physical units this gives $O(g^{2r})$.
For grids with explicit test amplitudes the corresponding
suprema multiply (5) by multilinearity.

To prove this, first expand the determinant of the contact
formula by the three slots of each cubic, retaining the
alternating determinant within each triple. At each fixed
field and choice of the external anchors the remaining ordinary
slots use only their mixed contacts. Use the site and row
bounds of the product proof for them. For a triple assigned
to a defect at $x$, divide out the three factors $b_i^{-3/2}$
for the estimate. Its equation covectors before the Dirac
operator are now bounded grid rows composed with $T_{b_i}(y)$
at their assigned fine sites. The charge matrix is spin-only.
In products such as (2) of the product proof, a transported
row is therefore equivalent to transporting its spin-color
column back by the transpose of the same real isometry.

Replace each $T_{b_i}(y)$ in that triple by
$T_{b_i}(x)T(x,y)$ using the shortest coordinate path of
[the cubic contact §§2–3](overlap_cubic_contact_dec21.md)
at **30b12787afccbfc6d0cb40e32f29ec6f0f616bfd**. At a given $x$
the error is bounded by a constant times the sum over the three
rows and offsets $d$ of
$$
 e^{-c|d|_1}\,
  \|T_{b_i}(x+d)-T_{b_i}(x)T(x,x+d)\| .
$$
Indeed expand the difference in ordered slots, use the exponential
two-end bound of (4) of the product proof and sum the other
end. A row may see two different terminal slots. Its use in
this difference costs at most $\sqrt2$ times the per-slot
bound by restriction to those slots. By (1) the site mean
of this error majorant has $L^r$ norm at most
$C_r(g+b_{\min}^{-1})$.

With all three rows now transported from $x$ use the open
tensor comparison (5) of the cubic contact. The $L^r$ norm
of its site-mean bound is at most $C_r g$ by the energy and
exception estimates in [signed force §3](overlap_signed_force_dec21.md).
The flat triple with its three constant spin-color columns
vanishes. To see this decompose the columns in the three
color vectors. Repeated colors give zero by the adjoint
structure constants. Distinct colors reduce the alternating
determinant to a common color sign times the symmetric
spin sum in §3 of the cubic contact, zero by the Fierz
identity. This step requires summing the two kernel ends
**before** the absolute bound. It cannot be applied to the
alternating test of (3) there.

Each triple is consequently bounded by a function of the
field and its own anchor, independent of the other anchors,
whose site mean has $L^r$ norm at most $C_r(g+b_{\min}^{-1})$.
The preceding majorants work for any assignment of the rows,
so one can take their finite sum. Sum the product of these
bounds over all $r$ anchors, including coincidences. The
site means multiply pointwise. Hölder in the original vacuum
with $r$ equal exponents gives the last power in (5).
Restoring the physical row factors and the remaining ordinary
and spectator sums gives exactly the prefactor of the product
proof. All constants from permutations are finite at fixed
$r,l,h$. This proves (5) without independence of the cells,
without a hard-mode restriction, and without dividing by a
zero-mode contribution. The restriction on $k$ is essential
to this proof.

[Finite checks](check_overlap_block_breakings_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
