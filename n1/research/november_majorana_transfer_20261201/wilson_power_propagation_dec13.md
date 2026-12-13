# Restoring the signed Wilson law at the improved time exponent

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**35acdbb7e3b8adbaa034f16573adc366e185650c**.

## 1. From the auxiliary expansion to the physical current

Use [the local power estimate (1)–(7)](wilson_power_strip_dec13.md)
**31a1533b13d04425c55d7c2e171b6d21721efd7a**
at integer side $N$, $V=N^4$, $\beta=4/g^2=4\log N$,
$X=\beta^{1/64}$, $b=\log X$ and real
$2/X\le |m|\le1/2592$. Thus $E_*=|\log(1+m)|$,
$a=E_*-1/X\ge1/(2X)$ eventually. Let $I^\eta$ be the
original oriented Wilson–Majorana integral with negative
quadratic exponent, division by $\operatorname{Pf}(C)$,
periodic compact links and any spin signs $\eta$.
Write $Z_\eta=I^\eta[1]$ and $Z_4$ for the partition
with four antiperiodic signs. The physical choice has
periodic space and antiperiodic time.

Take an ordered list of $2h$ fixed unit rows at individual
sites and $k$ scalar link polynomials $P_i$ of supremum
norm at most one, bounded fixed degree and bounded fixed
support radius. For two sites let their distance be

$$
      a\,\operatorname{dist}_N(x_0,y_0)
       +\frac{\zeta}{X}\sum_{i\ {\rm spatial\ axes}}
                              \operatorname{dist}_N(x_i,y_i)
$$

with shortest cyclic coordinate distances and the fixed
$\zeta$ of the local estimate. Let $D$ be the least total
distance of a perfect matching of the row labels, zero
for the empty list. Then for every fixed $\delta>0$ at
all sufficiently large $N$,

$$
 \boxed{\begin{aligned}
 0&\le1-Z_\eta/Z_4\le C V\beta^3 e^{-Na},\\
 \frac1{Z_\eta}\left|I^\eta\!\left[
       \prod_{i=1}^k P_i\prod_{j=1}^{2h}\lambda(r_j)\right]\right|
       &\le2e^{\delta k}(C\beta)^h e^{-D}.
 \end{aligned}}                                                       \tag{1}
$$

The constants are uniform in list lengths and positions.
The result is for signed integrals including all singular
histories. No clipping of the final observable occurs.

In particular let $M(t)$ be the positive form of the eight
physical electric and magnetic outputs with spatial profiles
$N^{-3/2}$ and fields divided by $g$ in [the actual threshold
(2)–(4)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
Let $\mu_z$ be the two-weight measure in signed energy
$E=-\log r$ of the adjoint row for a unit list $z$.
For $T=\lfloor N/2\rfloor$ we obtain

$$
 \boxed{\begin{aligned}
 \|M(t)\|&\le C\beta^3 e^{-ta}
                         &&(4\le t\le T,\ t\ {\rm integer}),\\
 \sup_{\|z\|=1}\mu_z\{|E|\le a-u\}
             &\le C\beta^3 e^{-Tu}
                         &&(0\le u\le a).
 \end{aligned}}                                                       \tag{2}
$$

The following extension holds on **all** of the real
mass cap, including zero,

$$
 \boxed{\displaystyle
 \sup_{|m|\le1/2592}\big(E_*+T^{-1}\log\|M(T)\|\big)
                           \le 4\beta^{-1/64}.}                      \tag{3}
$$

This is a bound on the measured spectral weight and
the full matrix. It permits individual transitions below
the indicated edge.

## 2. Different support and degree costs in the reflection bound

Use the [growing filter (6)–(8)](wilson_local_spectral_filter_dec13.md)
**25e55c61e8d90a18dfc293a1231bfcf28c83585e**
and [signed gluing §§3–4](wilson_random_reflections_dec12.md)
**18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8**.
We give the extension needed for the larger degree in the
local power estimate. Put

$$
 R=\lceil X^3 b^9\rceil,\qquad L=\lceil X^{12} b^{25}\rceil,
 \qquad H=\lfloor X^{16}\rfloor .
$$

Use scalar factors supported in radius $R$, bounded by
one, quaternion degree at most $C_0L$ and sum of absolute
monomial coefficients at most $e^{C_0L}$ for fixed $C_0$.
Call $l$ of $k$ factors distinguished if each has modulus
at most $\beta^{-100}$ when all deficits in its cube are
at most $X^{-22}$. Require bounded fixed multiplicity of
their centers. Ordinary factors may overlap arbitrarily.
Then for $j$ fixed-coefficient unit or smaller site rows,

$$
 \frac1{Z_4}\left|I^\eta\!\left[
      \prod_{i=1}^k P_i\prod_{u=1}^{j}\lambda(r_u)\right]\right|
             \le e^{\delta k}(C\sqrt\beta)^j\beta^{-60l}.             \tag{4}
$$

Here is the cost accounting. For any list of $p$ distinguished
cubes, keep at least $c p/R^4$ vertex-disjoint cubes by
greedy deletion. Select one bad face per remaining cube.
The pure Wilson bound (6) of the filter and the at most
$C R^4$ choices per cube bound the probability that every
listed cube is bad by

$$
               \exp[-c p\beta X^{-22}/R^4] .
$$

The exponent per cube dominates $\log\beta$ since
$\beta X^{-22}/R^4\ge c X^{30} b^{-36}$.
Thus expanding the product of
$\beta^{-200}+\mathbf1_{\rm bad}$ over any surviving
distinguished list of length $l'$ gives pure expectation
at most $(2\beta^{-200})^{l'}$. For a nonempty terminal
list with $j'$ rows, Cauchy–Schwarz and the [clipped
moment (2)](wilson_signed_marks_dec12.md)
**18f53ebb511168a3489498d9f172d093ce5d0adc**
at clipping level $1/\beta$ give, in $Z_4$ units,

$$
       e^{C V\beta^{-221/220}}\beta^{j'/2}\beta^{-99l'} .
$$

In fact each skew pair removed by an ordered minor
costs at most $\beta$ in that clipped product, and
orthonormalizing unit rows costs at most one. The mass
cap lies in a fixed compact subset of $(-1,\infty)$ as
required there. The terminal empty list costs one.

For the four directions take $\lceil N/H\rceil$ random
folds per direction, using the unprojected coherent cut
and the slice or half-link rules of the cited gluing.
The gauge and spin factors themselves are unchanged by
our choice of support and degree. The two-half inequality
bounds the log modulus by the mean of the child log
bounds plus the log cost of expansions at the cut.
The seam after each direction is antiperiodic there.
The following are the size-dependent estimates.

* An intact cube is touched with conditional probability
  at most $CR/N$. Otherwise it has zero or two descendants
  with mean one. At a first touch, expanding the polynomial
  and the quaternion half-link products costs at most
  $CL$ in the logarithm, including taking a maximum over
  the selected terms. This uses degree $C_0L$ and the
  coefficient sum bound. It leaves at most $CL$ elementary
  factors per child, losing the distinction on that cube.
  The expected first-touch count is at most $Ck R/H$,
  and at most $Cl R/H$ of these were distinguished.
* Each surviving elementary factor has mean one descendant
  and later log cost at most $C/N$ per step in expectation.
  Their expected number at any step is at most $Ck RL/H$.
  Thus all scalar costs together are at most $Ck RL/H$.
  The four spin frame changes cost $Cj$ in total and
  $\mathbb E j'=j$. Distinguished centers away from the
  cuts keep their multiplicity by the disjoint interiors,
  giving $\mathbb E l'\ge(1-CR/H)l$.
* The probability of nonemptiness at the terminal stage
  is at most $C(k+j)(H+R)^4/V$. Indeed the fold image in
  one coordinate is translation invariant with expected
  length at most $8+32H$ by gluing (5)–(7). A hit of a
  projected footprint costs at most $C(H+R)/N$. Use
  independence across axes and the original cube and
  row footprints, since every produced elementary factor
  still descends from a point in its original cube.

The two losses per factor consequently obey

$$
              RL/H\le C X^{-1}b^{34},\qquad
 \beta^{-221/220}(H+R)^4\le C X^{-64/220}.
$$

Both tend to zero. Taking the mean terminal log bound
as in filter §5 proves (4), including arbitrary lists
of ordinary factors. This is why replacing the support
by the polynomial degree at the first touch would lose
the claimed exponent. The parameter $H$ here is a
reflection length only.

## 3. Removing all shifts

Use the [finite Pfaffian restoration (3)–(8) and open
paths](wilson_shrinking_mass_dec13.md)
**7d138650ae1835598e391ad8628442637ecbe4b9**.
Its algebra allows any skew perturbation, with both
indices available at restoration. Here the perturbation
is the onsite $K=J q$. We detail the changes in its
absolute expansion costs. Use $A_\eta=CD_W^\eta(m)$ and

$$
 F_\eta(t)=\operatorname{Pf}(-A_\eta-\mathrm i K-\mathrm i t J)
                                  /\operatorname{Pf}(C),
 \qquad G_\eta(t)=(A_\eta+\mathrm i K+\mathrm i tJ)^{-1}.
$$

Apply (4) with scalar cost at most two per internal
step and at most $e^\delta$ per external factor. The
same estimate with the smaller of $\delta,\log2$ permits
both choices. Include $e^{w(z)}$ at each step, with
$w$ from the local power estimate. One must sum
**entrywise** costs, not replicate the bound on a row
at every entry. We justify this detail next.

For either step $Q$ or $D=1-QB(t)$ of the local power
estimate let $U$ denote its corresponding row upper
bound in (2) there. To the supremum of each weighted
entry add $U e^{-R}$ for each displacement in its
stencil and each coordinate. Divide that weighted
polynomial by this enlarged individual bound. It now has
modulus at most one and coefficient sum at most
$e^{CL+R}\le e^{C'L}$ by the row-normalized coefficient
estimate. The total addition to a row is at most
$C R^4 e^{-R}U=o(U)$. Thus the sum over all inverse
steps, including the factor two per scalar, is bounded
by the geometric series with residual ratio at most
$2(1+o(1))/8$ for $t\le\beta^2$, and at most
$C X^2 b^2/t$ otherwise. The inverse row cost is at
most $\beta$ for $t\le\beta^2$ and $C/t$ for larger
$t$. In the latter range the inverse with the first
onsite term removed costs at most $C X^2 b^2/t^2$.
Summing a $K$ edge costs at most
$C X^2 b^2\beta^{-60}\le\beta^{-59}$ by (3) of the
local power estimate. There are at most twelve possible
ends since it is onsite.

For signs $\eta,\xi$ differing just in the time direction,
the fully shifted vacuum ratio at zero is $\exp(\mathcal L)$,
where

$$
  \mathcal L=-\tfrac12\int_0^\infty
       \operatorname{Tr}[(G_\eta(t)-G_\xi(t))\mathrm iJ]\,dt .
$$

The two Pfaffians have the same leading term at infinity
and remain nonzero along the ray. A surviving trace step
sequence has nonzero time winding, hence total weight at
least $e^{aN}$. The large-$t$ onsite term cancels. Integrating
the row costs, including $12V$ starting coordinates,
bounds the sum of costs by $C V\beta^3 e^{-aN}$.
All factors so far are ordinary.

For clarity, let $K[S]$ retain every edge with **at least
one** end in a coordinate set $S$. The exact identity for
the complementary slots uses

$$
 \begin{aligned}
 P_\eta(S)&=\operatorname{Pf}(-A_\eta-\mathrm i K[S])/
                                          \operatorname{Pf}(C)\\
 &=F_\eta(0)\!
    \sum_{\substack{M\ {\rm matchings}\\v(M)\cap S=\varnothing}}
    \left(\prod_{(i,j)\in M}\mathrm i K_{ij}\right)
              \operatorname{Pf}(G_\eta(0))_{[M],[M]} .
 \end{aligned}
$$

Here $i<j$ in each edge, $v(M)$ lists its vertices and
$[M]$ concatenates the ordered pairs. This expands the
restoring exponential at all pairs avoiding $S$. For
the remaining $P_\eta(S)$ return to the original action
by inserting the factors
$1-\mathrm i K_{ij}\lambda_i\lambda_j$ for the incident
edges. Each matching in that expansion can be anchored
at distinct vertices in $S$. The two additional row costs
and choices per anchor give total cost at most
$(1+C\beta^{-59}\beta)^{|S|}\le2^{|S|}$.
The first and restoring matchings each use a coordinate
at most once, hence the distinguished multiplicity per
site is at most 24. No multiplicity restriction is put
on the ordinary inverse steps.

In the empty-set identity pair the Wick edges with the
$K$ edges in alternating cycles. A cycle can be traversed
starting at its smallest vertex, Wick edge first.
The seam ratio on the cycle is a sign, so expand it as
one plus its difference from one. On the selected cycles
this costs at most two each, and the time displacement
cost is at least $e^{aN}$ on each nonzero difference.
All other cycles sum back exactly to $P_\xi(S)$ for $S$
the union of selected vertices, after extracting
$\exp(\mathcal L)$. The signs factor because two-slot
blocks move by even permutations. A selected cycle of
$j$ shift edges has $j$ Wick edges and $2j$ vertices.
Its total charge, summed also over $j$, is at most

$$
          24V e^{-aN}
                  \sum_{j\ge1\ {\rm cycle\ lengths}}
                                (4\beta^{-58})^j .
$$

A set of $k$ cycles costs at most the $k$th power
divided by $k!$. With the empty-set difference
$\exp(\mathcal L)-1$ included, the partition difference
in $Z_4$ units is at most $\exp(C V\beta^3 e^{-aN})-1$.
For any other seam change choose that axis as time in
the local estimate. The signed gluing bound uses all
signs already. Telescope at most four changes. The
exponent tends to zero since $a\ge1/(2X)$. The reality
of the original orientation and $|Z_\eta|\le Z_4$ from
empty-word gluing now give the first line of (1).

With external coordinate rows, repeated coordinates
give zero. For the rest, specify only the open paths of
the same restoration. The remaining cycles again give the
incident-edge expression, without changing spin signs.
The argument of restoration §6 includes the external
coordinates as endpoints and leaves every incident
shift in the residual coefficient. A path with $j$
internal $K$ edges has $j+1$ Wick edges. Summing even
its last endpoint by the full row estimate is allowed
since the external coordinates are distinct. Including
the incident-edge bound costs at most
$4\beta\sum_{j\ge0\ {\rm path\ lengths}}(4\beta^{-58})^j$
per path. Remove the weights by the triangle inequality
to gain $e^{-D}$. The $\sqrt{12}$ per general row in a
coordinate expansion is absorbed in $C$, and
$Z_\eta/Z_4\ge1/2$. This proves (1). All series at
fixed cutoff are absolutely summable in step bounds,
with integrable differentiated vacuum tail as above.
The Grassmann sums are finite.

## 4. Physical matrix and both thermal images

Expand the separated sheet product as in actual threshold
§3. The clovers are bounded-degree local polynomials,
the two rows are at the two centers and the time
separation is $t$. The two profile factors give
$N^{-3}$ and the field divisions give $1/g^2=\beta/4$.
By (1), every unit list $z$ satisfies

$$
 \begin{aligned}
 z^\dagger M(t)z
 &\le C\beta^2 e^{-ta} N^{-3}
       \sum_{x,y\ {\rm spatial\ sites}}
       \exp\!\left[-\frac{\zeta}{X}
              \sum_{i\ {\rm spatial\ axes}}
                  \operatorname{dist}_N(x_i,y_i)\right]\\
 &\le C\beta^2 X^3 e^{-ta}\le C\beta^3 e^{-ta}.
 \end{aligned}
$$

Each one-dimensional geometric sum costs $C X$.
Since $M$ is Hermitian positive its operator norm is
the supremum of these forms. At $T$ the exact multiplier
$f_T(E)=e^{-TE}/(1+e^{-NE})$ is at least
$e^{-(T+1)|E|}/2$ on either sheet. Restricting to
$|E|\le a-u$ in the positive form gives the second
line of (2), since $a$ is bounded. For $|m|\ge2/X$
this proves (3) using $\log(C\beta^3)/T\le 1/X$
eventually. For smaller $|m|$ use the bounded total
two-weight mass from the threshold proof §2, so that
$\|M(T)\|\le C$, and $E_*\le3/X$. This proves (3).

[Exact checks](check_wilson_power_propagation_dec13.py)
test the enlarged reflection costs, entry normalization,
incident restoration, winding, distances and both thermal
images. No sign of a physical mixed response is inferred.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
