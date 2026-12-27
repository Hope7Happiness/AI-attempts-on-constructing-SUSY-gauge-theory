# A local functional on the same quotient from a fixed magnetic period

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Li Botao, operator. OpenAI Codex GPT-6.
Input main **6014833c8c867d2ed4291d3f3c4c06a9a8e8d0c1** with
[Pair (4)](gap_twisted_pair_dec27.md) at **7b3e7d3fa4cef2395c0a0561479e1bf61bee5c8f**.
This concerns the additional hypothesis of [Sector (1)](gap_sector_dec27.md)
beyond D08, D09 and F05. All dependencies on the November and construction
estimates remain. The physical integral is that of A, antiperiodic spin
on four axes, periodic links and one massless adjoint Majorana half overlap.
P is used only as a test of local coefficients.

## 1. Common cutoffs

Write $\omega$ for the common selected four-space functional of
[Symmetry §1](../overlap_adjoint_20261205/overlap_schedule_symmetry_dec26.md)
at zero energy density. Take any of the specified selections with
the additional fixed delays below. Put the fixed period $d$ of Pair
on P at every microscopic spacing of the retained A boxes. Take the
cutoff limit first in each A box, then its selected period limit.
A and P have the same numerical bare parameters at each pair of
regulators. In particular this does not take the couplings fitted
for A at period $d$.

Use the common schedule of
[Common (1)–(3)](../overlap_adjoint_20261205/overlap_schedule_common_dec26.md).
The superscripts $1,2$ there denote the original and increasing
integrations. For each of the two integrations use the scalar per
site in A at the corresponding resolution, times the number of P
sites there, denoted $u_s^{P,1}$ or $u_s^{P,2}$. Because both
integrations give exactly the same A partition function and each
compensated integral is between $\exp(-C V)$ and $\exp(C V)$
at its own terminal site count $V$, one has
$$
 |u_0^{P,1}-u_0^{P,2}|
 \le C\big((d/a_0^1)^4+(d/a_0^2)^4\big).
 \tag{1}
$$
Indeed on A subtract the two logarithms and multiply by the ratio
of physical volumes. Use the original lower bound from Common §4
and its fixed finite steps, the second lower bound in Common (3),
and the absolute integral estimates in
[Limits §2](../overlap_adjoint_20261205/overlap_schedule_limits_dec26.md)
and First boxes (1) of Pair. The onsets may depend on the A period.
Thus (1) and Pair (4) bound the compensated P vacuum on both sides
by strictly positive constants at the second terminal level as well.
For any other fixed level use the finitely many scalar increments of
[Integration (5)](../overlap_adjoint_20261205/overlap_schedule_step_dec26.md).
The constants may depend on $d$ and that level.

In the rest of this proof $a_s$ denotes the spacings of the increasing
schedule, $N$ its top, $M_{s,t}=a_s/a_t$, $L_{s+1}=M_{s,s+1}$ and
$n_s=d/a_s$. Use $x_s,b_s,t_s,w_s,J_s,h_s$ of Integration §1.
Use its freedom in (3) for the finite extra cover reserves and
one distinguished occurrence in the estimates below, through each
fixed order as that order enters the schedule. No estimate needs an
order growing with $N$ for a given word.

For a vector $V$ of $\mathcal V_{\bar w}$ in
[Short §1](../overlap_adjoint_20261205/overlap_schedule_short_distance_dec26.md)
use in P the raw insertion of
[Products (3)](../overlap_adjoint_20261205/overlap_schedule_products_dec26.md)
with the **A** columns and inverses. The profile $f$ is smooth in a
small chart and may be differentiated according to the components of
$V$. Use the same lift in A. Subtract the **A expectation of the raw
insertion**, also in P. Denote the result by $\overline O_N(V;f)$.
This description is independent of the one-label scalar prescription.
All products here are at positive distances. By
[Translations §2](../overlap_adjoint_20261205/overlap_schedule_translations_dec26.md)
there is no additional scalar between different labels on these tests.
For odd or nonzero charge there is no one-label scalar of the forbidden
type, by [Charge](../overlap_adjoint_20261205/overlap_schedule_charge_equivariance_dec27.md).
Use the same order of the letters and of the field arguments in A and P.

The assertions to prove are the following.

1. The normalized P expectations of these separated words admit joint
   distributional limits, denoted by $\omega_P$, after further selection.
   They are locally translation invariant, with $\omega_P(1)=1$.
2. In P, beside separated local words including the empty word, each
   such field factors through the **A** quotient
   $\mathcal Q_{\bar w}=\mathcal V_{\bar w}/\mathcal N_{\bar w}$ of Symmetry.
   For $\varphi$ of [Descent §1](gap_separated_descent_dec27.md),
   $\omega_P(\varphi(f(\cdot/d))\varphi(g(\cdot/d)))>0$ for the two
   functions of Pair.
3. At distances $a_q$ on interior levels $q$, the smooth expansion of
   a pair can use the same *number and field* in both functionals,
   with a positive gain at the sum of the two dimensions.

Only local fixed-period bounds enter. No spectral, positivity of
reflection or rotation assertion for $\omega_P$ is needed.

## 2. A comparison with an insertion

Here are the estimates on changing the side and seams. They also
explain how a small remainder is retained under this change.
Use the actual A parameters throughout, including each wave and
each scalar subtraction. Let
$$
              T_s=n_s/b_s,\qquad u_s=T_s^{3/4}
 \tag{2}
$$
in the following estimates only. The $u_s$ without superscripts here
are rates in the lift bounds. The compensated scalars carry superscripts.
The side satisfies $n_s\ge b_s^2$ by the choice of the common spacing,
increasing the original starting level of Common if needed. By Common
(7), $u_{s+1}\ge3u_s$, and $u_s$ grows faster than
every fixed multiple of $\log M_{0,s}$.

**Unmarked input.** Compare entries on common lifts exactly as in Pair §2,
using now Common (6)–(7) at index $j=J_{s+1}$. The cut on the connected
cover and the copies of paths, retained Gaussian windows, tree choices,
incidences and decisions are the ones of Common §2. At the same period
the change of seams acts by a sign and adjoint frame changes on a
nonwinding lift. This is also true for the arguments of a single joint
kernel prior to taking its Gaussian marginal. In a free kernel use
the translates on the cover with their actual matrices. An unmatched
translate has the long-path bound. The equations for the reference
projections use [Bands (6)–(7)](../overlap_adjoint_20261205/overlap_schedule_bands_dec26.md)
also in the presence of the two color holonomies. At the flat
connection these are three shifts of the momentum mesh, and at
small curvature the path-swap estimate uses only plaquettes.
The interpolation of Bands §3 then compares with the Wilson
rank on the same lattice. The congruence follows from the one-plane
flux calculation of [Vacuum energy §1](../overlap_adjoint_20261205/overlap_vacuum_energy_zero_dec26.md).
In particular a free change of rank by two is never used. The actual
stationary rows can be compared before fitting by Common §2 with its
separate tail $\exp(-n_s^{3/4})$. Under a change of seam retain the
same numerical coefficients and carry the holonomies in the paths,
as in [Stationary §5](../overlap_adjoint_20261205/overlap_occupied_stationary_dec24.md).
On every common list the gauge and spin operations are thereby
identical in its frames. All discarded paths of kernels with several
scales are estimated before summing over their fixed number of
changed factors, by the same convergent inverse and logarithm series.

More precisely, let the difference norm include the discarded tails
of the two lists at a smaller cover exponent. Leave a spare unit for
that purpose. It also includes the difference of scalar increments per
root. The difference at the output is bounded by the difference at
the input plus the long-list costs of Common (6), all multiplied by
a factor $B_s=C'_j x_s^{C'_j}$, allowing larger $C'_j$ below.
There is no derivative of a fitted wave or of a selector on P.
To check this estimate for inputs with short differences, write
the short-zero A input on the common lifts first, then expand in
the difference. For a single distinguished occurrence on the
principal term use the absolute row estimate of Integration §2
*before* deleting the zeroth and first moments. Thus one may
lose $L_{s+1}^4$ for child roots, the fixed-ratio end bounds,
and the powers for the derivatives and moments of that step.
For the scalar this means estimating its value and derivatives
directly by composition on the good arguments, reserving its
indicator. For the spin term one uses the full ends of Bands (7).
These bounds cost at most $B_s$ with the stated delays. The terms
with a further occurrence use the hit estimate of Integration §2.
In particular a difference of size $\exp(-c u_{s+1})$ in a regular
row, even one with a constant term, is summable in the hit norm
with any required polynomial loss. One can also sum these differences
as marks by [Fixed marks §§2–4](../overlap_adjoint_20261205/overlap_order_marks_dec26.md),
keeping the zero-degree value in the one-occurrence estimate and
using the geometric majorant on two or more occurrences.
This argument uses the coverage and the value bound on a flagged
branch, with its assigned flags unchanged. All remaining short
readings, including numbers, have the size of these differences.
Subtract the A terms and leave the differences inside the P density.
The use of a common lift does not require that fitting on the smaller
momentum mesh be defined.

Choosing the finite constants as in Common (7), the downward
induction of (6) there thus bounds the unmarked difference by
$C\exp(-c u_s)$, with the output arrays of P of size at most
$Cw_s$. Indeed $\log B_s/u_s\to0$ and the two direct tails have
exponents at least $3u_s$. At the first levels the same inequalities
are imposed by the starting delay. This gives at a fixed level the
absolute density estimate of Limits (1) on P, using (1) above
for its denominator. In that estimate one exponentiates the
absolute regular cost and bounds the packing by the exponential
of the total hit cost as in Pair §3.

**One insertion.** Suppose its A arrays at levels $s$ are bounded
by $K_s$ in the norms of
[Columns §2](../overlap_adjoint_20261205/overlap_schedule_columns_dec26.md),
with the assigned profile and a spare cover unit. Include a bound
for the stencil at its birth level. Allow
$K_{s+1}\le B_s K_s$, enlarging the fixed ratios in $B_s$.
Work first with one localized profile supported away from the
boundary of a common chart, and with roots on the lifts meeting
its support. For roots represented in the other chart the same
comparison uses the associated change of frame. An entry anchored
outside the common patch reading this support has a long cover
if the patch includes a fixed margin. Its bound is then
$\exp(-c u_s)$ after a change of $c$ depending on that margin.
Terms elsewhere on the large box can be summed by distances
from the support. The possible number of anchors at cover $k$
is at most $C(1+M_{0,s}+k b_s)^4$ on either side for a fixed
physical support. The spare exponent pays the polynomial in $k$.
For stencils with exponentially decreasing microscopic paths,
include the traversed links as in Common. The same statements
apply to arrays with one specified anchor and their total norms.

Let $D_s$ be the difference of insertion arrays, including
discarded tails; compare the scalar *emitted at this step* by the
same bound. At a physical birth on the common stencil the input
difference is zero up to the long-path bound.
For the linear recursion the estimates just used give
$$
 D_s\le B_s\big(D_{s+1}+e^{-c u_s}K_{s+1}\big).
 \tag{3}
$$
The first term comes from transporting the input difference.
For the second, telescope a common list in an unmarked occurrence
or retain the spare exponential on a long list. With the insertion
present the bound for one more occurrence is the polarized
two-input bound of Products (7). The same estimate follows by
summing the list lengths against one reserved exponential. This
proves (3) also for linear combinations suffering cancellations
in the A norm. The first term uses the **whole** difference and
the second uses the **whole A input**. A norm on its separate
large summands is not needed. A finite bound in a smaller exponent
can be used instead of the spare exponent at a step by using the
larger output estimate one step higher. On the actual stencils
the common-list test is made before expansion in the letters.

Iterating (3) gives, for some $c'>0$,
$$
  D_s\le C K_s
   \sum_{\substack{t\ge s\\\mathrm{levels}}}
       e^{-c u_t}\prod_{\substack{s\le i\le t\\\mathrm{levels}}}(1+B_i)^2
       \le C' K_s e^{-c'u_s}.
 \tag{4}
$$
At a finite birth with an error at that level add its propagated
bound explicitly. For the second inequality use $u_{i+1}\ge3u_i$
and $\log(1+B_i)/u_i\to0$, absorbing finitely many initial levels
into the constant. In particular for every fixed $p$ the series
$\sum_{s\ge0,\ \mathrm{levels}} M_{0,s}^p e^{-c'u_s}$ converges.
One may enlarge the exponent two of the product by any fixed
amount. Thus fixed powers of $L_{s+1}$ at a step or a fixed
power of $M_{0,t}$ at the source of an error do not change (4)
apart from constants and rates. On summing scalars, use the
anchor count above. In particular a polynomial loss in level
units on a lifted error must be charged at the level where the
error occurs.

## 3. Separated limits, including small errors

For any fixed list of disjoint profiles the following argument
gives a uniform bound on P with a finite number of derivatives
on each profile. A single A array has a bound
$K_s=C M_{0,s}^p$ by Products (6), for a fixed $p$.
The singleton contribution left over after subtracting the
scalars of A is the sum of the emitted differences in (4), plus
the terminal evaluation. This is bounded, including the sums over
roots. To center at the A expectation one further subtracts only
the A mean of the already subtracted field, bounded in the ordered
limits by Limits and Translations §3. These are the same raw
centerings whether or not the final translation correction is used.

For several insertions at a fixed positive separation, there
are no subtractions between them in the exponent. The connected
arrays on P that use two or more labels have, for all sufficiently
large $s$, a cover at least $c M_{0,s}^{19/20}$ by Products §5.
This applies also to their emitted scalars before erasing the
support. To check the bound with the small unmarked differences,
use the first line of (3) for a linear propagation, at cost $B_s$,
and the bound $B_s^{k}$ for a partition into $k$ actual marked
occurrences, as in Products (7). For fixed label number these
bounds hold with the unmarked perturbations by the preceding
hit estimate. Take another unit on the output and return to the
input exponent. For a mixed label set $I$ the resulting inequality
for its cost $A_s(I)$, also allowing its scalar here, is
$$
 |A_s(I)|\le e^{-c M_{0,s}^{19/20}}B_s^{|I|+1}
   \left(|A_{s+1}(I)|+
   \sum_{\substack{\pi\ \mathrm{partition\ of}\ I\\|\pi|\ge2}}
             \prod_{J\in\pi}|A_{s+1}(J)|\right).
 \tag{5}
$$
An emitted scalar of an earlier step is already outside the
recursion. At the bare end only singletons start. By induction on
the subsets and down the levels, the mixed costs for large $s$
are at most $C e^{-c M_{0,s}^{19/20}/2}$, reducing $c$ once if
necessary. Indeed $\log B_s+\log M_{0,s}$ divided by the exponent
tends to zero. Thus their scalar sums are bounded after counting
the $n_s^4$ roots. Below the fixed onset only finitely many steps
remain. At level zero expand on partitions using the absolute
density and vacuum bounds of §2.

We also use a small raw insertion $G$ with A arrays bounded by
$$
             K_s=C M_{0,s}^{p} M_{s,N}^{-\delta},
                       \qquad \delta>0 .
 \tag{6}
$$
It will be centered at its A expectation. For (4) use
$M_{s,N}^{-\delta}=M_{0,N}^{-\delta}M_{0,s}^{\delta}$.
Both the sum of scalar **differences** and the remaining
terminal singleton are $O(M_{0,N}^{-\delta})$. Equation (5)
on every set containing the label gives the same small factor,
since each partition uses it once. The A mean after the
subtractions tends to zero at fixed A period, with a constant
allowed to depend on that period, by the same finite-period argument.
Hence a product with a centered $G$ tends to zero in P in the
ordered limit. This also applies to any smaller positive exponent
in (6). We never need the individual raw scalar to be small.

Take subsequences first at fixed A period, then along the periods,
on a countable dense set in each separated test space and each
finite coordinate space. The bounds above and multilinearity
extend the limits to all smooth tests there. A countable exhaustion
by compact supports with a positive margin in rational boxes
suffices. For a general separated word on the small torus use a
partition of unity per slot in charts, keeping the original
positive separation. Distinct groups in (5) only need separation
in P; the comparison in (4) for an individual field is local to
its own chart. The A centering is independent of the chosen copy
for a fixed small chart by microscopic translation. In particular
the construction applies to words going around the small period.

The centered raw insertion is translation covariant at the microscopic
mesh. In P the change of variables at a seam includes the constant
color rotation with determinant one, and spin is periodic. In A
a local chart and its translate use the same lift of the spin
test. All nonscalar stencils and profile derivatives are translated
microscopically by Translations (3). The subtracted A expectation
translates with them. Thus the common mesh translations give local
translation invariance of both limiting functionals by the finite
derivative bounds. The argument requires no invariance of a coarse
scalar subtraction by a fraction of a coarse cell.

## 4. Passing the null space and the two older fields

Use
[Field equations (12)–(15)](../overlap_adjoint_20261205/overlap_schedule_field_equations_dec26.md)
in the A coordinate space, at any fixed weight needed below.
Along the given ordered limits each $V$ in the A null space is
a limit of bounded $V_N$ in its lattice null spaces. At the bare
end the decomposition (13) there, after centering, reads
$$
   \overline O_N(V_N;f)
         = R^{V_N}(f)-\big(G^{V_N}(f)-\omega_{\rm A}(G^{V_N}(f))\big).
 \tag{7}
$$
Here $\omega_{\rm A}$ denotes the finite A functional. The exact rows
$R^{V_N}$ have zero A mean. Use their identical equation formulas
with P shifts on P, and define the difference $G^{V_N}$ there with
those same rows. Thus (7) is a bare identity also on P.
The coefficients of the combinations and the inverse matrices are
unchanged. All stencils are common on lifts. The large microscopic
kernels in the equations are the actual overlap and its link
derivatives in the respective geometries. Their mismatched paths
have the exponential bound of Field equations §2, with the same
fixed powers allowed for the coefficients. Thus at the top they
obey the birth estimate of (3)–(4). For the gauge force on a
failed plaquette the norm here is the entry with the differentiated
weight at the first integration, exactly as for that equation in
Field equations §2. It is never estimated as a bounded free-standing
logarithmic derivative.

The A arrays of $G^{V_N}$ obey (6) by Field equations (14) with
$\delta=1/20$, using (11) there or a smaller exponent when a
spare output exponent is needed. In taking an extra output reserve
one may use the first line of Columns (2) on the **difference**
at the next level and pay a factor of $B_s$.
The small term therefore disappears by §3.

For the rows $R^{V_N}$ use the exact gluino and gauge integrations
by parts in P. The contractions inside the row agree with its own
subtractions, including the contact at the differentiated links.
Everything left hits a separated factor, so it either vanishes by
disjoint stencils or has a chain of length at least $c/a_N$.
As in Field equations, Lemma 2, the coefficients then cost
$C a_N^{-C}e^{-c'/a_N}$ after any of the finitely many necessary
derivatives. Here is the bound for integrating the remaining
microscopic letters in P. Apply the proof of
[Both deletions (5)](../overlap_adjoint_20261205/overlap_composite_contacts_dec25.md)
at the original fixed ratio. The complete-line square identity is
pointwise with the real color seams. The whole lines summed over
color, at any prescribed finite list of sites, have at most a
polynomial in $a_N^{-1}$ for their normalized integrals. To see
this directly take one nilpotent mark at each such site, allowing
repeated sites. At a step there are fixed-ratio bounds for a
single occurrence and a fixed polynomial in $1+b_s+S_{x_s}$
per extra occurrence by Connected (2)–(3) of Pair. At a given
root this counts the full $L^4$ possible preimages. The linear
cost is bounded by **a constant** depending on $L,h$, before
moment cancellation. Indeed on degrees at least two use the
absolute ends and on a short scalar subtract its identity value
with the flagged restoration of Local §2. On a long scalar the
cover reserve suffices. A remaining unmarked difference costs
a polynomial times $e^{-c n_s/b_s}$ by Pair §2, hence a bounded
addition. There are at most $m-1$ nonlinear vertices in a
history with $m$ specified marks, and at most $m$ linear lines
at any level. The number of choices of their joining levels is
at most $C_m(1+N)^m$ in the original depth. The product of the
constant costs is bounded by $C_m^{N+1}$, a fixed power of the
inverse spacing. The nonlinear factors grow more slowly than any
fixed positive power of the inverse spacing. Counting the sites
even at the finest resolution for each of the finitely many scalar
factors is still polynomial. Terminal evaluation is bounded by
Pair (4) and the fixed terminal absolute bound. This proves the
needed weaker version of Both deletions (5) by Cauchy–Schwarz,
also with bounded gauge spectators. The two depths refer to the
same microscopic spacing. If an equation force is itself present
as a spectator, first remove it by the second integration by parts
of [Older fields, Lemma 4](../overlap_adjoint_20261205/overlap_schedule_older_fields_dec26.md);
the separated force has no common plaquette with the first one.
No pressure ratio on a changed microscopic mass is used.

It follows that (7) has zero P limit beside separated fields.
Continuity of the centered fields for bounded $V_N$ proves the
null-space assertion. This passes **the A scalar**, not only
the connected part of a field.

For the old bilinear use Older fields (9) and Theorem 2.
On a lowest-weight input its new coordinate is bounded and
converges to $rV$, where $r$ denotes the map there. More generally
the possible null term in (9) has polynomial microscopic coefficients,
and the centered error satisfies (6) with $p=1$ and $\delta=1/20$.
With A centering, (9) is again a raw identity on P on replacing
the equations by their P formulas as in (7). Both the equation
and the error vanish by the same proof. For a bounded input
varying with the regulators use the linearity and the bounds
on a fixed basis. Therefore the two reference vectors in Pair
(2) give precisely the two copies of $\varphi$ in the common
quotient in P. Their A means are zero by charge. From Pair (4),
$$
      \omega_P\big(\varphi(f(\cdot/d))\varphi(g(\cdot/d))\big)
                \ge c_{x,f,g}/C_x>0 .
 \tag{8}
$$
This is where the microscopic origin of the chiral field and
the use of one common scalar prescription enter.

## 5. A simultaneous smooth expansion

Take a large interior level $q$ as in
[Expansion §2](../overlap_adjoint_20261205/overlap_schedule_expansion_dec27.md).
In this section $q$ is a level. Write $r=a_q$ and
$\chi^{r,z}(y)=r^{-4}\chi((y-z)/r)$ for the profile at center $z$.
For two fixed fields in $\mathcal V_{\bar w_i}$ and smooth compact
profiles $\chi_i$ with separated supports take
$$
 A_r(z)=\overline O(V_1;\chi_1^{r,z})\,\overline O(V_2;\chi_2^{r,z}),
                    \qquad \bar\sigma=\bar w_1+\bar w_2 .
$$
Fix a smooth radial $\psi$ of integral one in a ball about zero.
Let $\varpi$ be an allowed order for this parity. For the same
$D_r\in\mathcal Q_\varpi$ in both functionals, for
$\nu=\omega$ and $\nu=\omega_P$, we claim
$$
 \begin{aligned}
 &\left|\nu(A_r(z)W)-\omega(A_r(z))\,\nu(W)
      -\nu\big(\overline O(D_r;\psi^{r,z})\,W\big)\right|\\
 &\hspace{35mm}\le C\,r^{\varpi+1-\bar\sigma-1/10}.
 \end{aligned}
 \tag{9}
$$
Here $W$ is any fixed separated word away from the center, including
$1$. The constant may depend on its class as in Expansion §1, the
profiles and the fixed P box. It is uniform on compact families of
such shapes with a fixed positive separation. For $\omega$ one
may take arbitrary separated words in four-space. For P the tested
profiles are local on the torus and the separation is measured there.
The estimate holds also for one field instead of a pair. The
subtraction in both lines of application is the **same A number**.

**Choice of the coefficient.** Work first at $z=0$ on the common
grid. Use Expansion, Lemmas 1–3, with $\sigma=1$ in its small-scale
notation. Put $\epsilon=1/100$ and $\theta=\varpi+1-\epsilon$.
Its $\Xi_q=\exp((1+\log\log x_q)^7)$ satisfies
$\Xi_q^C\le M_{0,q}^{\epsilon'}$ eventually for any fixed
$\epsilon'>0$. Use thin units as in Short (3) with the bounded
coordinates of Expansion, Proposition 2. For each uncentered
product of thin fields with their one-label scalar extractions,
take the very same $d$ of Expansion (14) on A, the same smoothed
local subtraction and the number chosen in Expansion §4. In this
paragraph $d$ in (14) of that source is a vector. The number
cancels the total extracted scalar on the merged variable, including
the part produced below $q$. It can be chosen before inserting $W$.
The A bound is Expansion (16) applied to $W$ and the empty word.
One can also use its proof of (20) for the centered combination.
We check that the **uncentered** remainder with this number is small
in P. That check is needed before replacing the number by an A
expectation.

**Above $q$.** At $s\ge q$ the single thin arrays have bounds
$K_s=\Xi_q^C M_{q,s}^{C}$, including a reserve of cover by
Short, Lemma 1 and Expansion (8), (12). The same is true of the
comparison field with bounded coordinates multiplied by $\Xi_q^C$.
By (4) the P changes in these arrays have an additional
$C e^{-c u_s}$. The inner two-label arrays have the same comparison,
with a possible increase in $C$ in the powers. Indeed the source of
a difference at a step of the pair is a changed unmarked input,
a changed single input, a long list or the linear image of the previous
pair difference. For the first three use Products (7) with the
single-input estimates, the strong output exponent and (4).
The pair on A has the bound of Expansion, Lemma 1. For the last
use (3) and then (4). A scalar accumulated from all levels $s\ge q$
has difference at most $C\Xi_q^C e^{-c'u_q}$, since the anchor counts
cost at most fixed powers of $M_{0,s}$. For a singleton it is the
difference of the emitted scalars that is being bounded. The large
scalar extraction itself cancels with the prescribed A subtraction.
In particular the numbers $n^J$ of Expansion (9) on this level are
the ones of A up to the stated error. A variable with the local
subtraction is treated in the same way.

A term meeting both the cluster and a distant spectator before
merging has the gain $e^{-c M_{0,s}^{19/20}}$ at $s\ge q$, by
(5) with its fixed-separation constant. A fixed power of $M_{0,s}$
absorbs the thin factors. At $q$ use the exact merging of Expansion
(9)–(12). For regular entries take the products on partitions
there. For a collection of exceptional entries use its original
disjoint supports and the entries of the unmarked packing that
meet its core. The core of cover $k$ costs at most
$C(1+b_q)^4k$ sites. Its summed unmarked hits are bounded by a
constant times this count times
$\exp(-c'_j S_q^2)+\exp(-c u_q)$, where $j=J_{q+1}$.
The second term allows the change of geometry. Their exponential
is at most $e^{k/8}$ after the delay. A telescoping difference
in such a collection costs one factor of the corresponding
difference times the same series with one distinguished member;
the additional polynomial in $k,b_q$ is paid by a spare cover
unit and a power of $\Xi_q$. This leaves the merged difference
at most $C\Xi_q^C e^{-c'u_q}$, after reducing $c'$. The same
calculation retains the gain on a term carrying a spectator,
with a reduction in its exponent, as in Expansion (17)–(19).
This uses the exact packing identity before inserting the center
in the cover.

**Below $q$.** In the absence of a spectator the complete merged
variable $\zeta$ flows linearly. On A the tuned remainder in
Expansion (14) has
$$
                 K_s=\Xi_q^C M_{s,q}^{-\theta}\qquad(s\le q).
 \tag{10}
$$
Use (4) with this very $K_s$, since $K_{s+1}/K_s=L_{s+1}^{\theta}$.
The initial mismatch at $q$ has the exponentially small bound
just proved. Thus (10) holds in P up to a constant. Its emitted
scalar differences below $q$ have total bound
$$
   C\Xi_q^C M_{0,q}^{-\theta}
     \sum_{\substack{0\le s<q\\\mathrm{levels}}}
         M_{0,s+1}^{\theta+4} B_s^2 e^{-c'u_s}
             \le C'\Xi_q^C M_{0,q}^{-\theta}.
 \tag{11}
$$
The factor of four allows all roots of P. The higher-level and
merging differences obey the same bound. Hence the A choice of
number cancels the P scalar up to (11). The singleton terminal
array costs (10) at zero.

With $W$ present a term from the complete variable contains it
exactly once. If it first connects with $W$ at a level $s$ below
$q$, keep the factor $M_{s+1,q}^{-\theta}$ from (10). The gain
of its support at large $s$ is $e^{-c M_{0,s}^{19/20}}$.
It suffices to allow a factor $C B_s^C M_{0,s+1}^C$ at that
step for the spectator inputs. Below the connection all joint
entries keep the connecting supports until scalar extraction.
One can even drop further separation gains on the distinguished
line. The product of the subsequent one-step bounds is at most
$$
           \prod_{\substack{0\le i\le s\\\mathrm{levels}}}
                         (1+B_i+M_{0,i+1})^C .
$$
Its logarithm is at most $C'(1+\log M_{0,s+1})^2$ by the
delay in Integration (3), the lower ratio bound and
$x_i=x_0+(11/(3\pi^2))\log M_{0,i}$ in the increasing schedule.
This is absorbed, with $M_{0,s+1}^{\theta}$, by half the connecting
gain, summably in $s$. At the finitely many lower levels where
there is no such gain, (10) already gives the required power.
Products with spectator-only terms use (5), with their one-label
subtractions retained. If a proper subset of the cluster is used
on its own after merging, a term with an original cluster label
and a spectator already occurred at or above $q$: this is the
variable rule of Expansion (18). Its exponential gain at $q$
absorbs the entire displayed product through $q$, the remaining
thin-label bounds of Expansion (13) and every fixed power of
$M_{0,q}$. This accounts also for a joint scalar before merging.
Thus all terms in the tested P remainder have bound
$C\Xi_q^C M_{0,q}^{-\theta}$. The fixed-period terminal absolute
bound of §2 suffices. There is no replication of a P reflection
plane in this argument.

**Centering and limits.** At fixed $q$ let the tuned coefficients
and numbers converge on a further subsequence as in Expansion §3,
without changing either limiting functional. Use the same argument
on all subclusters in expanding the product centered at the A
means. In thin units these means in the limit are at most $\Xi_q^C$
by Short (11) and the centering step of Expansion (20).
The identity term is exact. Passing from the smoothed local
subtraction to the A-centered one changes the number by its
A mean in **both** functionals. By Expansion (16) with the empty
word the error in the A number is bounded in thin units by
$C\Xi_q^C M_{0,q}^{-\theta+\epsilon/2}$. Replacing the resulting
number by $\omega(A_r(0))$ therefore gives this latter bound
in **both** functionals. The extra $\epsilon/2$ also applies to
the A estimate with spectators.
For the two reference fields with normalized profiles the total
conversion costs at most $C\Xi_q^C r^{-\bar\sigma-\epsilon'}$
for each $\epsilon'>0$ by Expansion, Proposition 2. The term
$O(d,\psi)_0$ converts to the reference field with normalized
profile $\psi^{r,0}$ using the matrix $a_q^4 I_q$ there.
For instance take $\epsilon'=1/100$ and absorb the total
$\Xi_q^C$ into $M_{0,q}^{1/100}$. The loss is at most
$3\epsilon/2+1/100+1/100=7/200<1/10$, giving (9) at zero. Translation of the
entire test gives (9) at $z$, with identical coefficients. For
A use translation in four-space as in Expansion (20). In P
use §3. For the estimate in A the scalar-product proof with a
plane at positive distance may be used after a common translation
of all supports into its positive side. Finally (7) allows the
same passage to the quotient in the P estimate. This proves (9).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
