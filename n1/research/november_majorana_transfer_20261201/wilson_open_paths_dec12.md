# Open paths and all signed Wilson source coefficients at fixed nonzero bare mass

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **8861e770d53d9e487c427b0f4b0f36a67a853e77**.
[Reflections and cut sources](wilson_random_reflections_dec12.md)
**ce08a3bb55da57838fadb77aa0df11cd6af9d122**.
[Polynomial inverse](wilson_polynomial_inverse_dec12.md)
**ac0672d2f5356ee35085e386657633d7a243f080**.
[Shift removal and spin theorem](wilson_spin_winding_dec12.md)
**e706a1753f008ee693f661a6f9d6c4b2b38fd6b4**.

## 1. Original normalization

Keep the Wilson integral $I^\eta$, spin partition $Z_\eta$
and coupling range in the spin theorem, every sufficiently
large integer $N$, $V=N^4$, and $0<b_0\le |m|\le1/2592$.
Write $\langle O\rangle_\eta=I^\eta[O]/Z_\eta$.
No restriction of gauge links is made. For the time axis
and the weight of the polynomial inverse put

$$
 d(x,y)=a\,\operatorname{dist}_N(x_0,y_0)+
      \zeta\sum_{j\ \mathrm{spatial\ axes}}\operatorname{dist}_N(x_j,y_j),
 \qquad a=|\log(1+m)|-\delta ,
$$

where $\operatorname{dist}_N$ is shortest cyclic distance
in lattice steps, $0<\delta<\min_m|\log(1+m)|$ on this
set, and $\zeta>0$ is the corresponding transverse rate.
Take $P=\prod_{i=1}^k P_i$ as in (1)–(2) of the reflection
estimate, with $l$ distinguished factors. For $2h$ unit
Majorana rows at individual sites $x_j$ in their original
order let $D$ be the minimum, over all perfect matchings
of the row labels, of the sum of the distances of the
matched pairs. Use zero for an empty list.

For any $\epsilon>0$ there is $C_0<\infty$ such that

$$
 \boxed{\displaystyle
 \left|\left\langle P\prod_{j=1}^{2h}\lambda(r_j)
                                      \right\rangle_\eta\right|
          \le 2 e^{\epsilon k}\beta^{-l/4} C_0^{\,2h}e^{-D}.}          \tag{1}
$$

The constants are independent of $k,h$ and the positions.
In particular for two odd lists whose sites are separated
by at least $s$ in time the right side contains $e^{-as}$.
Odd total degree gives zero. The estimates control the
integrated signed coefficients even at the fixed negative
endpoint of the Ward interval. There is no need to bound
a fieldwise inverse there.

There is also a separate bound for general rows
$r_j$ supported on the entire lattice, using their
ordinary Euclidean norms. At each fixed $h$,

$$
 \boxed{\displaystyle
  \left|\left\langle P\prod_{j=1}^{2h}\lambda(r_j)
                                          \right\rangle_\eta\right|
        \le 2 e^{\epsilon k}\beta^{-l/4} C_h
                               \prod_{j=1}^{2h}\|r_j\|_2 .}          \tag{2}
$$

The rows in (1)–(2) are independent of the links.
Polynomial gauge coefficients can be included by
the external word and linearity.

## 2. Separating the paths without dividing by the vacuum

Use the same charge-pair coordinates as in
[the spin proof §2](wilson_spin_winding_dec12.md).
First take coordinate rows. If a coordinate is
repeated, the original integrand vanishes. Otherwise
at most twelve endpoints occur at any site. For
general unit rows at single sites expand each in
coordinates at a cost at most $\sqrt{12}$ and
discard only identically zero terms.

At fixed links start from the auxiliary nonzero
$F_\eta(0)$ of that proof. Restore all the shifts as
in (6) there and put the external rows first in the
Wick list. Each restored pair contains the ordered
two additional rows with coefficient $i q_{x(p)}$.
Every matching together with the internal pair edges
consists of closed cycles and open paths between
external rows, allowing direct contractions between
external rows. All restored pair labels are distinct.
A pair including an external coordinate is allowed
in this expansion: the vanishing of the **full**
corresponding Wick coefficient is retained by summing
all its terms. No nonzero individual matching is
deleted on the basis of this cancellation.

Specify just the open paths, including all pair labels
and slot choices on them. Denote this system by
$\mathcal L$ and its internal pairs by $S(\mathcal L)$.
Move the complete pairs not on paths to the end.
This is an even permutation. There are no matching
edges between their slots and the path slots.
Thus the sign of the open matching is independent
of the remaining matching, with the original external
row order retained. Let $w_\eta(\mathcal L)$ denote
the open Wick contribution including that sign, all
internal coefficients $i q_{x(p)}$ and all its
covariances $G_\eta=(B^\eta(0))^{-1}$. The remaining
sum over all subsets and matchings on the other pairs,
multiplied by $F_\eta(0)$, is exactly
$P^\eta_{S(\mathcal L)}$ by (6) of the spin proof.
Hence the original fixed-link coefficient equals

$$
       \sum_{\mathcal L\ \mathrm{open\ systems}}
              w_\eta(\mathcal L)\,P^\eta_{S(\mathcal L)} .            \tag{3}
$$

For example with two rows the term with no internal
pair is $G_{\eta,ij}P^\eta_\varnothing$ for external
labels $i,j$. Equation (3) includes also the terms
saturating a zero original Pfaffian. In every term
use [the exact insertion (8)](wilson_spin_winding_dec12.md)
for the remaining Pfaffian. Thus all subsequent
gauge integrations use only the original exponent.
Signs are fixed before taking any moduli.

## 3. Summing all lengths

Orient a path from a specified endpoint. Reverse a
covariance entry by skewness with its sign when
needed before expanding its row. Expand every
edge using (2) of the polynomial inverse proof.
Charge each local polynomial twice its supremum
and include the step weight $e^{w(z)}$ there.
The weighted sum over every successive slot and
all terms of its expansion is at most a constant
$C_1$. After an internal pair is entered the other
slot is forced. All paths together have a product
of step weights at least $e^D$, by lifting each
path and using the triangle inequality. The pair
steps do not move in space or time.

The reflection estimate and [the accounting (8)–(9)](wilson_spin_winding_dec12.md)
bound the combined cost of each internal pair
by $C_2\beta^{-1/4}$. In particular the six-pair
bound applies across all paths at once. Additional
external polynomials cost $e^{\epsilon k}\beta^{-l/4}$
in $Z_4$ units. The argument treats the terms in
the full signed integral, including the original
Berezin rows from (8). Taking $N$ sufficiently
large, the price for a path from a prescribed
coordinate to a **choice** of one of the unused
external coordinates is bounded by

$$
              C_1\sum_{\substack{j\ge0\\\mathrm{internal\ pairs}}}
                         (C_1 C_2\beta^{-1/4})^j\le 2 C_1 .          \tag{4}
$$

Indeed the last step is a sum over a subset of
distinct coordinates, already included in the row
bound. When a reached slot could instead start an
internal pair, the two choices are counted at
different lengths in (4). Take the first unused
external row at each start. This enumerates the
open systems without an additional matching
factorial. Dropping disjointness only after assigning
the numerical cost, there are $h$ successive
bounds (4). Divide by $Z_\eta\ge Z_4/2$ using
(1) of the spin theorem and remove the step
weights. Absorbing the coordinate expansions
proves (1). The empty word and all kernel strata
are included.

For (2) decompose each row into site rows with
lengths $u_j(x)$, so $\sum_{x\ \mathrm{sites}}u_j(x)^2
=\|r_j\|_2^2$. Bound $e^{-D}$ by the sum over
all matchings of their products of $e^{-d(x,y)}$.
For each edge the double sum satisfies

$$
 \sum_{x,y\ \mathrm{sites}}u_i(x)e^{-d(x,y)}u_j(y)
 \le\left(\sum_{z\in\mathbb Z^4\ \mathrm{displacements}}
                                       e^{-w(z)}\right)
                                       \|r_i\|_2\|r_j\|_2
$$

by cyclic translation, Cauchy–Schwarz and the
shortest lifts. The sum is uniformly finite for
the given rates. The finite matching number can
be absorbed at fixed $h$. This proves (2).

## 4. Spin comparison for local rows

Keep fixed coordinate representatives of the external
sites in the covering lattice, with the spin seams at
the boundaries of their fundamental cube. Suppose
all these representatives have coordinate diameters
at most $s<N/2$. Let $O$ be the row product in (1).
For every pair of signs,

$$
 \boxed{\displaystyle
 |\langle P O\rangle_\eta-\langle P O\rangle_{\eta'}|
     \le C(2h+V)e^{\epsilon k}\beta^{-l/4}
                                    C_3^{2h} e^{-a(N-s)} .}         \tag{5}
$$

For a proof compare (3) term by term. The difference
of the path factors comes only from spin signs.
A changed sign on an open system requires one path
to end on a different translate from the chosen
endpoint in a changed direction. Its displacement
in that direction has modulus at least $N-s$.
Use the corresponding inverse weights, summing over
the four directions and possible marked paths,
and repeat (4). The other part of the difference
changes $P^\eta_{S(\mathcal L)}$ to
$P^{\eta'}_{S(\mathcal L)}$. In (7) of the spin proof
exclude the pairs in $S(\mathcal L)$ from the outset
by (6) there. The remaining Pfaffian has shifts
on the union of the open and the marked cycle pairs.
They are disjoint, so (9) there still charges each
pair once, and at most six per site. Estimate (10)
there and (4) here give the extra factor $C V e^{-aN}$
for this difference, including the auxiliary vacuum.
The normalization change costs the same factor
by (1) of that proof and (1) here. This proves (5).
When a seam is moved, the original row signs must
be moved with it.

## 5. A quantitative finite expansion

In (3) one may use the last paragraph of §4 of
the polynomial inverse proof with **any fixed**
integer $p\ge1$. Each internal pair then supplies
$p$ distinguished factors, with multiplicity bound
$6p$ per site before adding the external list.
The same proof replaces $C_2\beta^{-1/4}$ in
(4) by $C_{2,p}\beta^{-p/4}$. In particular for
fixed $h\ge1$ the contribution from systems with
at least one internal pair is bounded in the
original normalized integral by

$$
            C_{h,p}e^{\epsilon k}\beta^{-l/4-p/4} e^{-D}.            \tag{6}
$$

To verify the sum use the product of $h$ geometric
series in (4) minus its constant term. The direct
term in (3) uses the full auxiliary covariance at
that same $p$ times the **original** oriented
vacuum. Formula (6) bounds the difference after
integration, with no replacement of that vacuum.
The auxiliary polynomial changes with $p$.

No mass-uniform estimate as $b_0$ decreases to zero
follows. The retained massless source norm along
an actual tuned trajectory thus remains open.

[Finite checks](check_wilson_open_paths_dec12.py)
test the open matchings, complementary signs,
coincident rows, kernel saturation and weighted
sums.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
