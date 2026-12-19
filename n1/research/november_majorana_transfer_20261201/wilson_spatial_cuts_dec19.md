# Wilson source products with local projection rows on every integer period

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**8ee87dd7b868d244ba638e31a1dd2d58d59bf86b**.

Use [spatial phase (1)–(10)](wilson_spatial_phase_dec19.md)
at **4604f09f87101eb9ba51a2c1cac796c3f091d6fb**.
Keep its mass window, negative exponent, charge divisor, original
Wilson gauge law and sixteen real seams, with $\epsilon>0$ fixed.
Here the original side $N$ is **any** sufficiently large integer.
Fix a partition in each coordinate by intervals of $L_a$ bonds,
with the possible remainder added to the last. Denote their
closed product cells by $B$. The rank and gap estimates used
pointwise are [upper kinetic (1)](wilson_spatial_symbol_dec19.md)
and spatial phase (2), valid without divisibility. Use
$D$ of spatial phase §2 to set
$$
 R=\lceil\beta^2\rceil,\qquad
 L=D\lceil\beta^{20}/D\rceil,\qquad L_0=\lceil\beta^{40}\rceil .
$$
The larger grid below has no alignment requirement with the
original $B$.

## 1. A common label on every link

For each positive oriented bond with true link $U_e$ use one
auxiliary random label $\theta_e$ taking values in a finite
net of $SU(2)$ of radius $\beta^{-100}/4$. Choose a maximal
separated set at that distance, so its size is at most
$C\beta^{300}$ by disjoint Haar balls. Use the nearest-point
cells with a fixed ordering on ties. Draw independently per
bond, given the links, by first multiplying $U_e$ by the
central smooth probability density supported in the chord
ball of radius $\beta^{-100}/4$ as in
[disjoint marks §4](wilson_disjoint_marks_dec12.md), then
taking the cell label of that product. Write $p_\theta(U)$
for this conditional probability. In particular a label of
positive probability has
$$
                  |\theta-U|\le \beta^{-100}/2 .
$$
Reverse oriented bonds by inversion of the same matrices.
For reflected copies use the transported conditional law,
including inversion on a reversed bond. One need not assume
that the initial net or its tie rule is invariant under
inversion. Each product below uses **one common draw** on
every shared bond, including different occurrences of an
inverse. Write $\mathbb E_\theta$ for this conditional law.
It has total mass one for every field. The unshifted action
uses only the true links.

On the labels compute the $Q$ of upper kinetic. Include the
fixed-threshold projections required in spatial phase §1.
It is a sum over $B$ of boundedly many projections each,
real on site and color with spin identity in a local
trivialization. For each projection choose a real orthonormal
range basis by projecting coordinate vectors and performing
Gram–Schmidt, skipping zero remainders in fixed order.
Restore the flat spin signs on the column entries by paths
from a common site of $B$ in its enlargement. The flat
trivialization is unique up to a simultaneous sign.
Every row and projection uses only labels in $B$, even
for a coordinate outside $B$. Their integer counts on
any compatible assignment are dominated by $h_B^+$ on
the true links. The same holds after a coordinate reflection,
by the reflected tests there.

In a fixed unitary spin congruence $J=C\,\mathrm{chir}$ has
two skew pairs with upper-right entry one. For each real
range vector take these two ordered pairs of linear rows.
Pad the deterministic label list through the full site-color
dimension in the enlargement with zero rows. Write $a_j$
for the indicator that pair label $j$ is active, using the
same indicator for both of its rows. Each row has support
in the enlargement and coefficients of modulus at most one.
In particular the number of active pair labels in a cell
is at most $h_B^+$. There are at most $C L_a^4$ available
labels per cell, active or not.

## 2. Inverse entries and the product bound

Use $B^\eta(t)=J[H_m^\eta+\mathrm i(Q^\eta+t1)]$ for $t\ge0$,
in the common congruence on the skew form and rows.
The letter $B^\eta$ is a matrix, $B$ without spin superscript
a cell. For $0\le t\le\beta^{20}$ approximate its inverse
by $Q_*(t)$, the inverse block of the Hermitian dilation
polynomial $R_n$ of plane phase §5 on the dilation of
$B^\eta(t)/(1+t)$, divided by $1+t$. Use a fixed uniform
norm bound $\Lambda$ and lower endpoint $c/\beta$ from
spatial phase (2) after this scaling. Take
$n=\lceil C_\epsilon\beta\log\beta\rceil$ large enough that
the Chebyshev residual is at most $\beta^{-101}$ there.
Put $D_*(t)=1-Q_*(t)B^\eta(t)$. For $t>\beta^{20}$ use
$Q_*=(\mathrm i t)^{-1}J^{-1}$ and the same residual.
For the congruence here the scalar derivative is
$\mathrm i J$. The corresponding entry prices are
$$
\begin{array}{c|cc}
 &0\le t\le\beta^{20}&t>\beta^{20}\\ \hline
 Q_* & C_\epsilon\beta/(1+t)&1/t\\
 D_* & \beta^{-100}&C/t
\end{array}                                                         \tag{1}
$$
On compatible labels these are ordinary entry bounds by
spatial phase (2) and the Chebyshev formula. In the large
$t$ case use
$D_*=-(H_m^\eta+\mathrm i Q^\eta)/(\mathrm i t)$ in the
corresponding similarity basis. The entries have range and
support radius at most $R$, since each stencil step uses a
cell of diameter at most $C L_a$ and
$C(2n+2)L_a\le R$ eventually. This radius covers the full support,
including all labels of every cell in the polynomial.
For $t>\beta^{20}$ the residual has range $C L_a$.

Allow any product of the following scalar factors, counting
$k$ occurrences and writing $b_i$ for their prices.

* An entry in (1), at any $t,\eta$, at its displayed price.
* A unit-bounded function of labels in a cell, vanishing when
  a specified pair there is inactive, at price $\beta^{-100}$.
  Each pair label may be specified at most twice. This includes
  the product of the two row coefficients at fixed slots,
  with the indicator. One such product counts once.
* Any fixed-radius polynomial on true links, with supremum
  and price one and degree bounded by a fixed power of $\beta$.

The second condition concerns only the explicit pair factors.
Inside inverse entries the projection occurrences are unrestricted.
For $h$ ordered deterministic unit or smaller site rows at
arbitrary sites, every fixed $\delta>0$ and all sufficiently
large $N$ uniformly in word lengths,
$$
 \boxed{\displaystyle
 \frac1{Z_4}
 \left|I^\eta\left[
       \mathbb E_\theta\!\left(\prod_{i=1}^k F_i\right)
                  \prod_{j=1}^h\lambda(v_j)\right]\right|
 \le (C_\epsilon\sqrt\beta)^h e^{\delta k}
                             \prod_{i=1}^k b_i .}                   \tag{2}
$$
The conditional label expectation is inside the link integral.
An odd row count gives zero. An activation assigned to an
inactive pair has zero coefficient. There is no estimate of
a signed expectation by a larger pointwise signed integrand.

### Two distinct estimates on divided scalars

First divide every factor by its price. On compatible labels
the absolute value of a product wholly contained in one
large cell is bounded by
$$
          \exp\left(200\ell\sum_{\substack{B\\
                              \mathrm{represented\ cells}}}h_B^+\right).
                                                                    \tag{3}
$$
Indeed each represented small cell contributes at most two
factors per active pair, and all other factors have modulus
at most one. The represented cells count whole copies of
the original cell, including reflected ones, not a separate
box per marked row. Their site multiplicity stays bounded
under the cuts below. This bound is used **after** the
conditional label integration as well, by positivity of
that integration.

For an expansion on a cut we need a different bound. At
**any fixed labels**, compatible or not, a divided factor
is polynomial in true link variables, with degree and
supremum bounded by fixed powers of $\beta$. Indeed $Q$
is then a fixed bounded matrix, and all dependence of the
Wilson stencil is polynomial. On the whole dilation interval
the polynomial $R_n$ is bounded by $C(1+n)^2$ by the
derivative argument of spatial phase §4. Both $Q_*$ and
$D_*$ have polynomial bounds after division in (1), including
the $1+t$ scaling and the explicit large-$t$ rule. The other
factors obey this trivially. This second estimate needs no
inverse gap on incompatible labels.

## 3. Expanding a hit and gluing the common labels

Record a cube of radius $R$ for an inverse factor, the entire
closed small cell and enlargement for a pair factor, and its
fixed support cube for a polynomial. At a plane touching such
a cube expand that factor on **all** its links, including all
its label dependencies. There are at most $C R^4$ links.
Sum over the label values on those bonds with a product
of single-link indicators. For each fixed choice, expand
the true-link polynomial by product Haar orthogonality as
in [plane cuts §3](wilson_plane_cuts_dec19.md). A degree-$d$
restriction per link uses irreducible matrix entries of
dimensions through $d+1$, with summed squared dimensions
at most $(d+1)^3$. Cauchy–Schwarz on coefficients and
the uniform supremum bound give, including the net choices,
log absolute coefficient sum at most $C R^4\ell$. A term
has at most $C R^4$ single-link entries and indicators.
All entries are unit-bounded. Remove that factor's slot
in (3) at this expansion.

Away from the plane keep each single-link indicator as
a function of the original label. If several indicators
on a link occur they enforce the **same** value, or the
term is zero. On a link in or bisected by a plane, no
intact factor still depends on its label. Integrate the
indicators on that link jointly before gluing, obtaining
one $p_\theta(U)$ or zero, with one if there was no test.
On a shared tangential link assign this bounded scalar
to one side. On a bisected link we need an expansion into
the two halves. We give a common rule for both cases.

In the bump construction of §1 the normalized smooth
central kernel $\varphi$ has derivatives through order
eight bounded by $C\beta^{1100}$. Its character coefficients
$\alpha_l$ for the dimension $l+1$ representation obey
$$
          |\alpha_l|\le C\beta^{1100}(l+1)^{-7}
$$
by integration with $(1-\Delta)^4$ on the round three-sphere,
using $\Delta\chi_l=-l(l+2)\chi_l$. In the integral of
$\varphi(U^{-1}V)$ over the label cell for $V$ expand
each character into at most $(l+1)^2$ products of matrix
elements. Thus the sum of absolute coefficients of the
one-link expansion, **times the square of the dimension**
on every term, is at most
$C\beta^{1100}\sum_{l\ge0\ \mathrm{representations}}(l+1)^{-3}$.
The same bound holds for an inverted link. The series
converges uniformly and absolutely. We can therefore spend
$C\ell$ in log per such link, including a dimension for
an immediate bisection and a further dimension reserved
for subsequent cuts. If several old ordinary entries
also occur on the link they are kept as separate entries.

Use [coherent gluing §§3–4](wilson_random_reflections_dec12.md)
and [nested cuts §2](wilson_nested_cuts_dec13.md) on the
true links. In particular insert a basis between the two
unitary factors on a bisected link, with cost its dimension.
Rejoin with the same auxiliary Haar variable for **all**
entries on that bond, paying no new dimension in taking
its supremum. In each outcome one unit-bounded entry per
old crossing entry remains, with possibly changed endpoint
vectors. An entry assigned to one half duplicates or disappears.
To check this step with unintegrated labels, integrate the
labels of each open half conditionally before forming the
two kernels. These integrals are independent given the true
links, since all boundary labels were treated above. The
adjoint kernel has the reflected conditional law on its
own interior bonds. Restore the separate conditional draws
on the two interiors after gluing, one per new bond, and
draw unused labels freely. This gives exactly the same
class of decorated products. It never samples a second
label for another occurrence on the same bond.

## 4. The terminal grid

First consider the product after any sequence of the
preceding reflections, with $k'$ intact divided factors,
$e_0$ elementary one-link entries or indicators, and $h'$
rows. We keep all dimension payments separate. Consider
a uniformly translated partition into $L$-bond intervals
with at most one longer interval of fewer than $2L$ bonds
in each direction. These planes all go through sites.
Use §3 on every hit intact factor. The expected log price
is at most $C k' R^5\ell/L$, because the hit probability
is at most $C R/L$ per factor. There is no bisection on
this final grid. All additional indicators on its boundary
links can be integrated together into a unit-bounded
function assigned to one containing cell without expanding
the probabilities. The remaining labels used by intact
factors lie strictly inside their chosen cells. Integrate
all labels including the interior elementary indicators
conditionally there. The resulting scalar per cell obeys
(3) and is a function of its true closed links. The
expected number of active cells is at most
$$
                   C(k'+e_0+k'R^5/L).
$$
The estimate counts every expansion slot even if a term
vanishes, so it is uniform over selected terms. The
unbounded-dimension entries already present need no
expansion at this grid. Their moduli are at most one.

Precisely, intact pair factors of one original $B$
always use the **same recorded enlargement**. At a hit
all those still present expand. At a miss the whole
enlargement is strictly on one side. Under a preliminary
reflection it is duplicated on disjoint interiors or
discarded. Thus the site multiplicity of the represented
small cells never increases. Each copy still carries
at most two factors per pair. At the terminal grid
all surviving represented cells are interior and meet
the hypotheses of spatial phase (10), including their
reflected orientations. Inverse factors do not contribute
additional cells to (3).

Apply [full cells §2](wilson_full_cells_dec15.md) with
the new large-cell bound spatial phase (10). Namely,
in each axis take trace Hölder at $N/b$ for a slab of
length $b$ and bound its Schatten norm by the norm at
$n_b=2\lfloor N/(2b)\rfloor$. The terminal power in that
axis is $1/n_b$ and its period $b n_b$. For cells with
ordinary lengths in every direction the new side is
$N'=L n_L$, hence $2L\mid N'$ and $2D\mid N'$.
All the pure-law restrictions are used **only** on
such regular tori at the original $\beta,u$, with
$\beta/\log N'$ in a slightly enlarged compact interval.
The cost per active cell in the log is at most
$\beta^{-100}$ besides rows and partition by spatial
phase (10). Its products of arbitrary active scalars
include the fully repeated factor of one initial cell.

For cells with any longer length use the unnormalized
bound $\exp(C N^4\ell)$ on the repeated array. Indeed
the actual number of surviving explicit slots is at
most $C N^4$ by the $C L_a^4$ possible labels per
small cell and bounded multiplicity. Each divided
slot costs at most $\beta^{100}$ there. Other factors
have modulus at most one on compatible labels. The
gauge weight is at most one and every ordered unit
row coefficient is bounded by $9^{6 N^4}$ by exterior
compression. The total terminal power for these cells
is at most $C L/N$ as in full cells §2. The partition
price on the ordinary arrays after division by $Z_4(N)$
is at most $C N^3 L\ell$ by the
[signed surface estimate](../joint65_20261211/signed_surface_dec12.md)
at the same $\beta,m$. Every row in a retained slab
occurs $n_b$ times at power $1/n_b$, so the sum of
weighted counts is exactly $h'$. Spin basis changes
cost at most $12^{2h'}$. The resulting log bound in
$Z_4$ units, averaged over grid translations, is
$$
 h'\log(C_\epsilon\sqrt\beta)+
 C(k'+e_0)\beta^{-100}+C k' R^5\ell/L+C N^3 L\ell.                  \tag{4}
$$
Each choice gives an upper bound on the same input
integral. Empty products with no rows use zero log cost
by [the empty signed inequality](wilson_cell_seminorm_dec15.md).

## 5. Preliminary folds

Before applying (4) perform $\lceil N/L_0\rceil$ independent
steps per axis as in [plane cuts §4](wilson_plane_cuts_dec19.md).
Use uniformly translated opposite cuts, the first at a
link midpoint and the other at a site on an odd period.
After paying the coefficient sums at a given cut take
the supremum of the product of the two coherent norms,
then average the log over the fair retained side. Interior
rows duplicate or disappear, shared rows are allocated as
the ordered annihilation and creation lists of
[signed cells §2](wilson_cell_seminorm_dec15.md), and
the row count has unchanged mean. Change spin basis only
once per axis. A zero modulus needs no estimate.

The hit probability per intact factor per step is at most
$C R/N$. A miss has mean copy count one. At a hit there
are at most $C R^4$ elementary occurrences per resulting
word in place of that factor. Any old elementary occurrence
has conditional mean copy count at most one, including
grouping label indicators on a boundary. Its probability
of meeting the planes is at most $C/N$. The total number
of steps is at most $C N/L_0$. Hence the final mean
intact count is at most $k$, the elementary count at most
$C k R^5/L_0$ in mean, and the total mean log cost of
expanding the intact factors and cutting the polynomial
entries and label indicators is bounded by
$$
                   C k R^5\ell/L_0 .                               \tag{5}
$$
For the old indicators use the $O(\ell)$ cost in §3
when they first meet a plane. All these bounds are
conditional counts uniform in the maximizing choices.

For the unbounded representation dimensions in §3,
at a node with $s$ remaining steps allow an additional
log cost
$$
              \frac{C s}{N}
                  \sum_{\substack{\mathrm{existing}\\
                              \mathrm{such\ entries}}}
                               \log(\mathrm{dimension}).
$$
This is zero at the terminal grid. In one step each
existing entry costs its log dimension with probability
at most $2/N$ and has mean copy count at most one.
This proves the allowance by backward induction with
$C\ge2$. At creation, after paying the immediate
bisection, the reserved dimension of §3 pays the new
allowance since $C s/N\le C'/L_0<1$. Equivalently
in the absolute expansion divide each resulting
uncut term by the reserved dimension and carry this
scalar through both norms. The induction is uniform
over the term after this division. Thus the absolute
character expansion introduces no supremum of an
uncontrolled dimension. One can first truncate the
series at a given node and use uniform absolute
convergence there.

Use the last term of (4) only on nonempty words.
The [image-arc estimate (6)–(7)](wilson_random_reflections_dec12.md)
bounds that probability by
$$
                    C(k+h)L_0^4/N^4 .
$$
Indeed all descendants project under the composed
folds into their original cubes or row sites, including
midpoints of rejoined bonds. Each coordinate image has
mean length at most $8+32L_0$, with uniform translation.
The four fold choices are independent and $R<L_0$.
The maximizing choices can discard but cannot enlarge
the original footprints. Thus this surface term costs
at most $C(k+h)L L_0^4\ell/N$ in mean. Combining with
(4)–(5) gives (2) since
$$
 \frac{R^5\ell}L+\frac{R^5\ell}{L_0}
        +(1+R^5/L_0)\beta^{-100}+\frac{L L_0^4\ell}N
                                          \longrightarrow0 .
$$
All projections and choices of range bases occur inside
bounded scalar factors before conditional label integration.
No regularity of a spectral frame as a function of the
original links is assumed.

The [finite tests](check_wilson_spatial_cuts_dec19.py) distinguish
the common draw from independent redraws and check odd
and even cut counts, terminal powers and dimension budgets.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
