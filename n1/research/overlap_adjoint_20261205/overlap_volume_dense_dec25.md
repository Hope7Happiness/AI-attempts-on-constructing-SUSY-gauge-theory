# The scalar sum and the cost of a fully occupied array of current insertions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [budgets (1)–(5)](overlap_volume_budgets_dec25.md)
at **e095546eb3a3ca0f12f1f44d2ce6ccd554515c4e**,
[scalar (1)–(6)](overlap_division_scalar_dec24.md)
and [Haar (1)–(5)](overlap_volume_haar_dec25.md),
blob **40bda352906db2b68f861c5ee9d0e87bcd335e3c**.
With the lists there, allow the transformations
of [marks §2](overlap_volume_marks_dec25.md) on
individual tiles, including their pending numbers.
Call the product of the resulting insertions $F$.
Write $\|\cdot\|$ for the sum of absolute ordered
coefficients with radii $r q_i/8$ and use $\|\cdot\|_\infty$
for the analogous sum of the suprema of the birth
operator norms. Here $r$ denotes the small radius.
Write $\ell'$ for a character index $0,1,2,3$
in the notation of [return (5)](overlap_volume_return_dec25.md).

We prove
$$
 \boxed{\displaystyle
    \|F\|_\infty\le e^{C V_t},\qquad
          \frac{\|N_{\ell'}(F)\|}{\mathcal Z}
                      \le e^{C V_j+w_0 V_0}.}                      \tag{1}
$$
One can also retain a bounded linear reading on the
remaining ket at $j$ in the second estimate, with
its norm multiplier. Constants can depend on the
fixed starting data but are independent of the
tiling, degree, volume, $j,t,N$. Use the physical
onsets of the vacuum estimate. Only the thermal
denominator is used.

## 1. Scalar contributions from the different tiles

At a level $s$ let $n=n_{b_s}(X)$ denote the cover
of one recorded scalar support as in budgets §2.
Write $M=(n_j/b)^4$ for the total number of tiles
and $V_s=n_s^4$ throughout. At a specified output
root the number of tiles within distance
$C(1+n)b_s a_s$ is at most
$$
                  C(1+n)^4(1+s)^8                                 \tag{2}
$$
when $s\ge j$, by budgets (1). On the other hand,
for one tile the number of possible output roots
within this distance is bounded at **any** level by
$$
             C\left(1+b a_j/a_s+(1+n)b_s\right)^4.                 \tag{3}
$$
Count mesh points in the enlarged tile before
projecting. This bound applies also to a tile at
its placement before any reflections. The bounds
count the central points and the whole descendant
set required by scalar §2.

First take $j\le s<t$ and all entries whose
labels come from just one tile. On that tile
use the unrestricted scalar remainder estimate
(4) there on the **original** multilinear
functions. The assigned profiles have the same
derivative bounds and the weights in that tile
sum to at most one. Such a remainder can contribute
only if the tile is counted by (2), for its
profile arguments or for the central point.
At a given root the degree $k\ge2$ and cover $n$
cost, including the radius reduction, is bounded
for this tile by
$$
  C(1+k)^4 2^{-k}(1+n)^4 e^{-2n}
              L^{-2s k/5}\rho_s^4 K_W r^2 L^{-\gamma s},
  \qquad \rho_s=L^{-9s/10},\quad\gamma=1/25 .
$$
The degree-one subtraction is exact. The estimates
also cover a missing common lift by scalar (4).
Apply (2) and sum using $V_s=V_0 L^{4s}$. The full
one-tile remainders from all the tiles together
are bounded in the scalar exponent by
$$
           C V_0 r^2
             \sum_{\substack{s\ge j\\\mathrm{levels}}}
                      (1+s)^8 L^{-11s/25}\le C' V_0 r^2 .           \tag{4}
$$
The exponent is $4-36/10-4/5-1/25=-11/25$.

Next consider entries with labels from at least
two tiles. Every local scalar counterterm on
such a set is zero, even for a pair of coincident
orientation labels, by disjointness of the
profile supports. Use the evaluated **unsubtracted**
representatives of budgets (5). A nonzero entry
has original arguments in two different tile
interiors. They have separation at least $2a_j$
on the torus. Thus $C(1+n)b_s a_s\ge a_j$.
For each such entry use
$$
                   1\le C(1+n)^5 b_s^5 L^{-5(s-j)} .
$$
The polynomial in the cover is paid by the support
weight. Passing from the moving to the physical
radii pays at least $L^{-4s/5}$. The sum of all
these entries is bounded by
$$
 \begin{aligned}
 C r^2 \sum_{\substack{j\le s<t\\\mathrm{levels}}}
       V_s b_s^5 L^{-5(s-j)} L^{-(4/5+\gamma)s}
 &\le C' r^2 V_j
       \sum_{\substack{s\ge j\\\mathrm{levels}}}
             L^{-(s-j)}(1+s)^{10} L^{-21s/25}\\
 &\le C'' r^2 V_j .                                                \tag{5}
 \end{aligned}
$$
This estimate includes multiple copies interacting
in a connected scalar. It never separates their
gauge averages.

## 2. Pending numbers and the reading at birth

At each $0\le s<j$ the product retains a scalar
subtraction for each individual tile in its
original placement, transported on its coefficients
as in marks §2. Here no integrated remainders
are available. Sum the absolute **subtractions**.
At one root for one tile the degree-one cost is
at most $C r L^{-2s/5}$, using connected (2)
on collision (3) and reducing the radius. At
cover $n$ keep the factor $e^{-2n}$. For higher
degrees use scalar (2) and the bound in
[birth §3](overlap_division_birth_dec25.md)
for Taylor polynomials of total order at most
three. The cost at cover $n$, after summing
degrees, is at most
$$
             C(1+n)^3 e^{-2n} r^2 L^{-(4/5+\gamma)s}.
$$
The factors $(1+k)^3$ from the orders are absorbed
in the radius reduction. Count roots by (3) with
$a_j/a_s\le1$ and sum separately over at most
$M$ tiles. In total this gives
$$
 C M(1+b)^4 r
       \sum_{\substack{0\le s<j\\\mathrm{levels}}}
            (1+s)^8 L^{-2s/5}\le C' V_j r .                         \tag{6}
$$
Here $M b^4=V_j$. The estimate remains valid if
every tile comes from a **single** original tile.
No distribution of the original pending numbers
over distinct lower cells is assumed.

For the birth operator, also charge the unapplied
subtractions for $j\le s<t$. Use (2) instead of
(3) and count all $V_s$ roots at that level.
The same per-root bounds give a total at most
$C r\sum_{j\le s<t\ {\rm levels}} V_s\le C' r V_t$
since $(1+s)^8 L^{-2s/5}$ is bounded. These are
the transported upper subtractions by marks §2.
At each birth site at most one tile has a nonzero
profile there. The small per-site costs of
collision (3),(8) and the bounded masked stencils
therefore give at most $C r V_t$ for the other
terms of the birth exponent. Taking suprema of
operator norms before summation is allowed in
this last argument. Exponentiate these bounds
with (6), using the product rule for the
ordered coefficient norms. This proves the first
bound of (1) without using the integrated gain
in (4).

## 3. Physical evaluation to $j$

Use the same marked array through level $j$
with (4)–(6) in its scalar exponent. By budgets
(4) the additional rooted cost in the regular
logarithm and the packing is bounded by
$C r V_j$ in sum. Apply the argument of
Haar §1 at this level. The unmarked direct
prices in its (2) have not changed. On the
other factors, including the graph and the
ordered ket evaluations, the operator norms
are majorized by the absolute letter bounds.
The marked terms increase that exponential
estimate by at most $C' r V_j$ in the exponent.
The disjoint-family bound applies to all
increments of a packing entry on the same
flag conditions. This is the estimate of
scalar §4 before the last bra, with the actual
upper integration and the pending term (6).
In particular the plaquette integrations give
$-\tfrac92(V_j-n_j^3)\log x_j$ as in Haar (3).
For $u_{\ell',j}-u_{0,j}$ use the winding
bound in return §2. Now apply Haar (5) with
$u_{0,j}$ and the original vacuum. This proves
the second bound of (1). No absolute value of
an individual microscopic ket was substituted
before the marked integration.

By return (5), for the common observation on the
comparison ket this implies at the onset
$2^{-(N-t)}e^{C' A_t}\le1$, with a sufficiently
large fixed $C'$,
$$
       \frac{\|\widetilde N_{\ell'}(F)\|}
            {\widetilde Z_{\ell'}}
        \le \frac{\widetilde Z_0}{\widetilde Z_{\ell'}}
                       \exp\{C'' V_j+w_0V_0\}.                     \tag{7}
$$
Here $A_t=(1+x_t+w_0)V_t$. In particular the effect
of the heat comparison on the full copied product
is paid **before** the root of its bound is taken.
For the prescribed $t=\lfloor(\log_L\log x_N)/8\rfloor$
this onset is available by delaying $N$ at each
selected period. No spatial spin ratio has been
assumed bounded in this argument.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
