# Two-sided localization at the Wilson one-loop mass

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**8ee87dd7b868d244ba638e31a1dd2d58d59bf86b**.

Use [spatial cuts §§1–5](wilson_spatial_cuts_dec19.md)
and [spatial decay (1)–(11)](wilson_spatial_decay_dec19.md)
with their hypotheses at **4ea1851e3565d2a240b1064555fc28402e30753d**.
The physical Wilson–Majorana integral $I^\eta$ uses all periodic
$SU(2)$ gauge links on side $N$, volume $V=N^4$, the original
negative exponent and divisor $\operatorname{Pf}(C)$. Write
$Z_\eta=I^\eta[1]$, $Z_4$ for all-antiperiodic spin and $Z_1$
for time-antiperiodic, space-periodic spin. Keep every large
integer period, $\beta=4/g^2$ with $\beta/\log N$ in a compact
positive interval. Write $\alpha_*=2G_0+4I_W$ as in
[upper kinetic §1](wilson_spatial_symbol_dec19.md).

## 1. Signed decay

Fix $\epsilon>0$, $0<\xi<1/2$ and use
$$
            m=-u,\qquad (\alpha_*+\epsilon)g^2\le u\le\beta^{-9/10},
            \qquad s=u-\alpha_*g^2 .
$$
For sufficiently large periods,
$$
 \boxed{\begin{aligned}
  0&\le1-Z_\eta/Z_4\le e^{-(1-\xi)Ns},\\
 \frac1{Z_\eta}\left|I^\eta\left[P
              \prod_{i=1}^{2h}\lambda(v_i)\right]\right|
  &\le C_{h,\epsilon,\xi}\beta^{2h}
       e^{\delta k-(1-\xi)s D}
                           \prod_{i=1}^{2h}\|v_i\|_1 .
 \end{aligned}}                                                     \tag{1}
$$
Here $P$ is a product of $k$ fixed-radius unit-bounded
polynomials of the true links of degrees at most a fixed
power of $\beta$, and $\delta>0$ is arbitrary and fixed.
The deterministic rows are general linear combinations of
site coordinates with absolute coefficient sum $\|v_i\|_1$.
For $D$ take the minimum over pairings of the sum of distances
between paired supports, using maximum shortest cyclic
coordinate distance on sites and minimum on sets, zero for
no rows. For the second line $h$ is fixed. There is also an
estimate at every degree for ordered unit site rows, with
threshold independent of $h$, replacing its right side by
$$
                2(C_\epsilon\beta^{11})^h
                         e^{\delta k-D/\lceil\beta^{8/5}\rceil}.      \tag{2}
$$
Odd degree vanishes. In particular a fixed pair of odd
groups separated by a positive fraction of $N$ has an
exponential bound even with polynomial losses in $N$ from
finite sums. These estimates use $Z_\eta$ at the original
mass, including all near-kernel contributions.

## 2. Restoration with possibly dependent linear rows

Use the common labels, spin basis and charge pairs of spatial
cuts §1. All operations first take place at fixed links and
one compatible label assignment. Write
$$
 B^\eta(t)=J[H_m^\eta+\mathrm i(Q^\eta+t1)],\qquad
 G_\eta(t)=(B^\eta(t))^{-1},\qquad
 F_\eta(t)=\operatorname{Pf}(-B^\eta(t))/\operatorname{Pf}(C)
$$
with simultaneous congruence on numerator, divisor and rows.
The gap of spatial phase (2) makes these expressions regular
for all $t\ge0$. In the pair basis each active projection
pair $j$ adds
$-\mathrm i \lambda(v_{j1}^\eta)\lambda(v_{j2}^\eta)$
to the exponent. In fact in a real orthonormal basis of
one projection, its matrix is the sum of the outer products
of these site-color vectors. Contracting the two spin slots
of $J$ gives precisely the two ordered pairs per range
vector with this sign. There is no orthogonality requirement
between different projections.

Label the two slots of every pair separately. The restoring
factor for an active pair is
$1+\mathrm i\lambda(v_{j1}^\eta)\lambda(v_{j2}^\eta)$.
Its inverse has the opposite sign because the even product
squares to zero. These even products commute even for dependent
rows. Equivalently pull back $G_\eta(0)$ to the ordered row
labels before taking each Pfaffian. The coefficient of an
ordered list in the shifted integral is $F_\eta(0)$ times the
Pfaffian of its pairings with $G_\eta(0)$, by multilinearity
of the negative-exponent Gaussian formula. This proves the
restoration identity [onsite propagation (3)](wilson_onsite_propagation_dec13.md)
for the present rows, replacing each occupied scalar shift
there by the indicator $a_j$ of an active pair. In particular
write $P_S^\eta$ for the oriented Pfaffian with just the pairs
in $S$ left shifted. All other pairs can be restored, even
when they have components in the same coordinates.

### Relative seam sign

For two seams $\eta,\eta'$,
$$
 \frac{F_\eta(0)}{F_{\eta'}(0)}=e^{\mathcal L},\qquad
 \mathcal L=-\frac12\int_0^\infty
       \operatorname{Tr}[(G_\eta(t)-G_{\eta'}(t))\mathrm iJ]\,dt .     \tag{3}
$$
The derivative follows by squaring the nonzero Pfaffian
and the ratio tends to one at infinity. The $Q^\eta$ need
not agree across seams, but they are fixed in $t$, so no
extra derivative occurs.

In (10) of spatial decay take the ordered steps of each
inverse in the contraction direction. Use skewness before
this expansion, never on separate factors of a term.
Each step has the relative sign of its unique short lift.
For the global polynomial this follows by lifting the
stencil paths of total range at most $R_1=\lceil\beta^{8/5}\rceil$.
For a compressed row use its common lifted cube. Every
constituent path stays in this cube and the two-step
enlargement, even if it has many repeated vertices.
Flat seam conjugation holds for that entire computation,
including the residual. Goodness decisions depend only on
the range counts. In a join, the two row coefficients carry
the signs of paths from the same trivializing site. Their
product is the sign between the two selected sites along
a lift of range at most $C L_a$. This also applies to a
projection slot outside its defining cell. The entire list
of entries and joins is therefore common to the two seams
up to the product of their lift signs. For a closed path
$\gamma$ write $s_\gamma$ for that relative product. It
equals the product of relative seam signs to the integer
winding powers.

### The two cancellations

For a partition, the Wick edges and the restored pairs form
alternating cycles. At matching level the permutation sign
factors by cycles since whole two-slot pairs move past each
other evenly. Orient each cycle by a fixed rule on its labels
and expand its scalar contractions into sites. In the
$\eta'$ term of a cycle write $w_{\eta'}(\gamma)$ for its
weight, including the Wick sign, indicators, row coefficients
and the factors $\mathrm i$. Use
$s_\gamma=1+(s_\gamma-1)$ and sum the unmarked cycles by
restoration on the complementary pairs. For pair-disjoint
collections $\Gamma$ of marked cycles and their union of
pair labels $S(\Gamma)$ this gives, exactly as in onsite
propagation (4),
$$
 P_\varnothing^\eta=e^{\mathcal L}
 \sum_{\substack{\Gamma\\\mathrm{marked\ collections}}}
         P_{S(\Gamma)}^{\eta'}
              \prod_{\gamma\in\Gamma}(s_\gamma-1)w_{\eta'}(\gamma).
                                                                    \tag{4}
$$
A one-pair cycle is allowed. After subtracting
$P_\varnothing^{\eta'}$ and expanding the exponential,
every term has a trace or a marked cycle with nonzero
relative winding. The unchanged trace terms in (3)
cancel before taking any numerical bound.

For external rows at a single seam first use **all** pair
labels in the restoration formula, even when dependent on
the external rows. Keep the external labels first. The
components meeting them are open paths joining paired
external labels. Once these paths are fixed, all remaining
pairs move to the end in whole blocks of two. Summing
their closed cycles gives $P_S^\eta$ with just the internal
pairs $S$ of the fixed open paths left shifted, as in
onsite propagation (6). In both arguments the Pfaffian
$P_S$ is returned to the true integral by inserting, per
label in $S$,
$$
              1-\mathrm i a_j\lambda(v_{j1})\lambda(v_{j2}).
$$
The rows here have the seam of that Pfaffian. Expand into
site entries. Each used pair has one explicit indicator
times the product of its two path coefficients and at
most one further such factor from the negative insertion.
Thus spatial cuts (2), with the weights of spatial decay
§4, applies once to each **complete** term, before relaxing
any disjointness. Conditional averaging over the one
label field now leaves the original integral on the left
because $P^\eta_\varnothing$ and the external observables
are independent of the labels. No inversion of a Pfaffian
at the original links and mass has been used.

## 3. Summation

Set $\sigma=\xi/8$, $\theta=(1-3\sigma)s$. For
the prices in spatial cuts (2) use its tolerance
$\min(\delta,1)$, absorbing $e$ per inverse step or
explicit factor as in spatial decay (11). Select one
winding in a partition difference or all $h$ open
paths at fixed degree, with distances (7) there.
The remaining cycles and traces in the partition
difference use the ordinary rate $1/R_1$ on actual
step lengths. The combined product estimate still
applies, since the additional weights on unselected
paths cost at most $e$ per step. Charge each joining
pair its short distance as prescribed there.

At the end of an inverse step, the coordinate fixes a
site in the support of the next pair. There are at most
a fixed number of such enlarged cells, at most $C L_a^4$
pair choices per cell and at most $C L_a^4$ choices for
the next coordinate, including spin and both orientations.
For the optional negative insertion allow
$C L_a^8$ coordinate pairs and two further rows.
Thus one join after price summation costs at most
$$
             C L_a^8\beta^{-100}
                (1+C_\epsilon L_a^8\beta^{1-100})
                         \le\beta^{-94}                             \tag{5}
$$
eventually. This includes the bounded charge weights on
the pair and the fixed price factors. The summation uses
(5) only after the full word bound, so dropping pair
exclusions here only adds nonnegative numerical costs.
No diagonalization with respect to all pairs at once
is needed.

By spatial decay (11) an open path with $j\ge1$ inverse
pieces costs at most
$$
           C_{\epsilon,\xi}\beta^2
                          (\beta^{11}\beta^{-94})^{j-1}
$$
for fixed site-coordinate ends after extraction of the
chosen exponential. In the first $j-1$ pieces sum the
end column, and keep the last one fixed. This uses
the geometric sum of the Neumann residuals in each
orientation without reversing their order. Sum in
$j$, then over the finitely many matchings and the
site coefficients of the external rows. This gives
the second bound of (1) first in $Z_4$ units, with
$\theta>(1-\xi)s$. For arbitrary degree use actual
step weights at rate $1/R_1$ only. Expand each unit
site row in the fixed coordinate basis. Repeated
external coordinates give zero by alternation.
Begin at the first unused coordinate and sum the last
endpoint of each path over all coordinates using the
summed bound $\beta^{11}$. That endpoint determines
its partner among the unused external coordinates
uniquely. Iterating and paying the fixed basis costs
gives (2) in $Z_4$ units, with no matching factorial.

For a trace in (3) use at most $12V$ starts, bounded
fiber cost and (11). The first height range has
integrated cost at most $C V\beta^{11}\log(1+\beta^{20})$.
The rest requires at least one residual because the
direct $Q_*$ is seam independent there, so it costs
at most $C V\int_{\beta^{20}}^\infty\beta^8/t^2\,dt$.
Each marked cycle also has at most $12V$ starts
when started at a coordinate before an inverse.
Each of $j\ge1$ inverse pieces then has one join,
including the last with closure. Dropping closure
in the numerical sum, the bound is at most
$C V(\beta^{11}\beta^{-94})^j$ with $|s_\gamma-1|\le2$.
An oriented traversal lists the pairs and their two
slots in order, so it specifies the matching. An
ordering of distinct marked cycles overcounts by
the factorial of their number before disjointness
is relaxed. The trace exponential already includes
its factorial. Distinguishing one of all nonconstant
components gives
$$
 |Z_\eta/Z_4-1|\le C V\beta^{13}e^{-\theta N}
                \exp(C V\beta^{13}e^{-N/R_1}).                      \tag{6}
$$
For these estimates one can first use finite truncations.
At fixed cutoff the uniform residual sums and the
integrable large-$t$ difference justify absolute expansion,
also before using cancellation of cycles. The finite
conditional label space introduces no new limit.

Since $Ns/\log N$ and $N/(R_1\log N)$ both diverge,
(6) is bounded by $e^{-(1-\xi)Ns}$ eventually.
The orientation and parity trace calculation of
[plane endpoint §2](wilson_plane_endpoint_dec19.md)
uses the same $m>-1$, adjoint transport, negative exponent
and charge divisor on every integer period. It gives
reality, $Z_4>0$ and $|Z_\eta|\le Z_4$ by changing each
periodic spin sign separately. Therefore (6) proves the
first line of (1), and $Z_4/Z_\eta\le2$ changes the row
bounds to the claimed units. All shifts have been removed.

## 4. A necessary physical mass

Use time-antiperiodic spin with space periodic, $Z_N=Z_1$,
$p_-$ the thermal odd probability and $M(t)$ the physical
eight-output clover–gluino matrix of
[one-loop exclusion §1](wilson_one_loop_exclusion_dec13.md).
For $x=e^{-(1-\xi)Ns}$, (1) and the two time signs give
$$
             0\le 2p_-=1-Z_{\rm periodic}/Z_1\le x/(1-x).
$$
For any sequence in $|m|\le1/2592$ with
$m/g^2\to-\alpha$ finite, and $4\le t\le N/2$ with
$t g^2/\log N\to\infty$,
$$
 \boxed{\begin{aligned}
 \liminf\frac{-\log p_-}{N g^2}&\ge |\alpha-\alpha_*|,\\
 \liminf\frac{-\log\|M(t)\|}{t g^2}&\ge|\alpha-\alpha_*| .
 \end{aligned}}                                                     \tag{7}
$$
Use the positive-side bound (3) of one-loop exclusion
when $\alpha\le\alpha_*$. Otherwise fix
$0<\epsilon<\alpha-\alpha_*$. Eventually the mass
lies in (1). The probability estimate gives the first
line on letting $\xi$ decrease to zero after the limit.
For the second line use [balanced derivatives (6)](wilson_balanced_derivatives_dec14.md)
at order zero. Both parity probabilities are positive
there, $p_+=1-p_-$, and
$\log(p_+/p_-)\ge (1-\xi)Ns$ eventually because
$p_-/p_+\le x/(2-3x)\le x$. The prefactor is bounded.
Alternatively each original clover entry with both
placements has only polynomial losses from the spatial
sums in (1). Neither argument selects a single clover leaf.

On the [original physical family](../cliff40_20261126/15/b08_bv_current_defect_20261201/construction_manifest.json)
take $3\mid N$, $N\ge36$, $g^2=1/\log N$, $t=N/3$.
Use the full readouts $c_i$, electric readouts $e_i$
and centered unit difference $\partial_0^c$ of
[plane endpoint §3](wilson_plane_endpoint_dec19.md).
Here $P_t$ is the physical numerator, distinct from
the spectator polynomial of (1), and $\widehat\delta_t$
is the original determinant. Keep **two independent**
integrations in the products
$$
 \begin{aligned}
 \widehat\delta_t/Z_N^2&=c_1\partial_0^c e_1-c_2\partial_0^c e_2,\\
 P_t/Z_N^2&=(\partial_0^c c_1)(\partial_0^c e_2)
                -(\partial_0^c c_2)(\partial_0^c e_1),\\
 W&=c_1\partial_0^c c_1-c_2\partial_0^c c_2>0 .
 \end{aligned}
$$
The positivity of this Wronskian is from
[Ward secants §1](wilson_ward_secants_dec13.md).
Each reading divided by $g^2$ is bounded by a fixed
multiple of the largest norm of $M(t),M(t-1),M(t+1)$
by the exact source relation of one-loop exclusion §3.
The translation average of the point probe cancels the
two $N^{-3/2}$ spatial factors. Thus
$$
 \boxed{\displaystyle
 \limsup\frac1{2t g^2}\log\left(
    \frac{|P_t|+|\widehat\delta_t|}{Z_N^2g^4}+\frac W{g^4}\right)
                         \le-|\alpha-\alpha_*| .}                   \tag{8}
$$

More generally without assuming any limit for $m/g^2$,
let $F_N$ be the maximum of
$N^9|\widehat\delta_t|/(Z_N^2g^4)$ and
$N^{10}|P_t|/(Z_N^2g^4)$. For each fixed $\kappa,\epsilon>0$,
uniformly in the full cap for sufficiently large $N$,
$$
 \boxed{\displaystyle
     F_N\ge\kappa\quad\Longrightarrow\quad
      -(\alpha_*+\epsilon)g^2<m
                      \le-\alpha_*g^2+C_\kappa g^{2+2/17}.}         \tag{9}
$$
Indeed on the new excluded interval (1) the three norms
are at most $C e^{-(1-\xi)s(t-1)}$ by balanced derivatives
as above, uniformly in $u$. Therefore
$F_N\le C N^{10} e^{-2(1-\xi)s(t-1)}\to0$.
For $u>\beta^{-9/10}$ use the old
[plane endpoint (3)](wilson_plane_endpoint_dec19.md)
since $\beta^{1/10}/\ell^6\to\infty$.
The upper side is the [dual estimate](../chiral_flow_20261216/wilson/dual.md)
on exactly the same thermal spin, coupling and two floors.
Hence any such persistent signal forces
$$
                         \frac m{g^2}\longrightarrow-\alpha_* .
$$
The same limit follows if $-\log p_-=o(Ng^2)$, or if
the positive expression inside (8) is at least
$\exp(-o(tg^2))$, by the same exclusion argument and
one-loop exclusion (1),(4), including its no-prior-limit
implication. In the old interval the first line of plane
endpoint (2) supplies the required exponential in $u$
for the probabilities and all three clocks.

For the separate clock $t_N$ of plane endpoint §3, if
$t_N^4|m|\to21/2$ **and** $F_N\ge\kappa$ eventually, then
$$
             \lim_{N\to\infty}\frac{t_N}{\beta^{1/4}}
                         =\left(\frac{21}{8\alpha_*}\right)^{1/4}.
$$
This uses $\beta|m|\to4\alpha_*$. Neither hypothesis
is asserted for a tuned family. A regular determinant
can be exponentially small. These conclusions do not
give a sign of $P_t$ or a single admissible witness with
$\widehat\delta_t\ne0$ and $N|P_t/\widehat\delta_t|\to0$.

The [finite checks](check_wilson_spatial_endpoint_dec19.py) test the
negative-exponent signs, arbitrary retained subsets,
dependent and coincident rows, an originally singular
matrix, cycle recombination and odd and even seam lifts.
The limits and signed estimates use the proofs above.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
