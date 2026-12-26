# Auxiliary kernels for fields of arbitrary fixed dimension

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **fd3abe3c1c05acbd9baa419137589cbabfffe675**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
The specific inputs are Definition 3.1, §7.1, Theorems 8.1 and
9.1, (8.15)–(8.19), §8.7, (13.6)–(13.7) and (122.6)–(122.7).
The comparisons with (118.5), (118.12), Lemma 119.2 and (126.6)
below replace the fixed fourth power in the matter calculation.

* [Fields §§1–3, 7](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Chain (2), (4), (7)](overlap_occupied_chain_dec24.md)
  **c9c0d637e7553f0a75746d932f12cff6a0d4211e**.
* [Rectangular substitution (1)–(8)](overlap_occupied_determinant_dec24.md)
  **99ccc444c8cc938df7160bc6f07061d8c77ef898**.
* [Bands (1)–(6)](overlap_occupied_bands_dec24.md)
  **f7332454fb005e30cec2a97a8cb97eaced2631b5**.
* [Ends (1)–(8)](overlap_occupied_ends_dec24.md)
  **3c27ff60b3809220492baf75556549295d15ff1b**.
* [Curved transfer §§1–4](overlap_occupied_curvature_dec24.md)
  **c538a7143c6f641ae5ad171ee5424b01d4a746b8**.
* [Stationary §§1–5](overlap_occupied_stationary_dec24.md)
  **be6db9289afcec35ad04616a858153b785a437dd**.
* [Repair §§1–2](overlap_occupied_repair_dec24.md)
  **675aca93ccc4f06c717cfcd21657901feff34368**.
* [Screening (1)–(8)](overlap_occupied_screening_dec24.md)
  **31a8c82d9ff8e6e20d903d7e37b856edc8a633ee**.
* [Trajectory (3)–(4)](overlap_occupied_trajectory_dec24.md)
  **861e6c03a5bd8857304e336f339076d1115f7b58**.
* [Running (2)–(3)](overlap_occupied_running_dec24.md)
  **52565373e8e22a80c3396679b6485691534042a8**.
* [Tree §4](overlap_window_tree_dec25.md)
  **002b3d6d8e26d18537b122bae1a9df1d572a4d68**.
* [Common trajectory §1](overlap_antiperiodic_common_dec25.md)
  **7b906167516995dad0b39bbe0d74309ae5ea4eb4**.
* [Gauge rows §§5–6](overlap_gauge_rows_dec25.md)
  **dfb7646472768599e21d88fb0d9a6865e7f97a21**.
* [Instruction covariance §§1–3](overlap_spin_repair_dec25.md)
  **6bf8084a4db06129c35acf754e2be2dc60282466**.
* [Spin change §4](overlap_spin_blocking_dec25.md)
  **6fed84d8d5d02c84bd0cedd9387feaf24a0713ba**.
* [Integrand §1](overlap_occupied_integrand_dec24.md)
  **2d7533f6e81eb64d8a9b608248764072445d4367**.
* [Step Lemma 2](overlap_composite_step_dec25.md)
  **00e1f47fca40616f1b903db9a731aa1e24dd7e00**.
* [Rotation §1](overlap_occupied_rotation_dec24.md)
  **9b74dea22bc3b6cf0aa8807c834afbf127780494**.
* [Inherited §§2–3](overlap_occupied_inherited_dec24.md)
  **69098102f891afa35f8f070a4ebdbe44ab4218f6**.

## 1. The choice of the column

Fix an integer $D\ge5$ in fields §2. Use the direction
power $P=D-2$, the derivative order $R\ge D+1$ and a
fixed finite list of desired cover exponents. Here $P$
with no subscript in an exponent denotes a number.
For the gauge predictor take a constant smoothing index
$J\ge\max(6,D)$, the normalized noise of stationary §1 and
the same positive stiffness at every level. Take a fixed
integer $m\ge D-1$ for the number of centered averages
in the comparison fermion column. These choices precede
the sufficiently large power $L$ of three. At the
step $s+1\to s$ write $M=L^{N-s-1}$ for the incoming
width from the finest level $N$. Bounds below apply to
every such width, including $M=1$. Constants $C$ may
depend on the fixed choices before $L$. Constants $C_L$
may also depend on $L$.

Use the massless adjoint Majorana measure with periodic
gauge links, spin antiperiodic on all four axes and trivial
center background. Use all its signed source coefficients.
For distances and differences use the lifts, signs and
matrix norms in the cited notes. The auxiliary change can
be made **after** a measured word. To see this let $S^\dagger$
have the probability weights of the $m$-fold convolution
multiplied by $L^{3/2}$ and the adjoint transports averaged
over coordinate orders along the total displacement.
The transport includes its spin sign. Its path length is
at most $2m(L-1)$ and the support radius in each direction
is at most $m(L-1)/2$. For fixed links this is a real
spin-independent column. The rectangular substitution
(2) fixes the filled-plus bra on every vector. Thus the
auxiliary ket can be used inside the original expectation,
irrespective of its occupied number, prior multiplications
or the vanishing of the vacuum coefficient at these links.
The observed ternary column of chain (2)–(4) and its noise
term are unchanged. No observed slot is pushed through a
different column by this argument.

**Proposition 1.** For these choices the gauge and fermion
extensions satisfy fields (6)–(7), including the polynomial
test assertions there. The estimates of curved transfer (1)
hold on a cap that gives an additional gain $L^{-D-2}$
for the difference of each of its open kernels from its
transported flat value, in row and column sums with $P$
endpoint moments. The difference assertion concerns the
values. The differentiated kernels of orders through $R+2$
have summable expansions at fixed $L$ with any prescribed
fixed number of length moments, on their indicated smooth
branches. On a branch with an input displacement these
derivative bounds assume the corresponding bounds on the
displacement.

**Proposition 2.** The stationary rows (1) and the two
interval estimates screening (8) and running (2)
can be used with the new column. Running (3) then holds
whenever the integrated corrections satisfy trajectory (4). In particular their
bounds do not acquire a factor increasing with the
number of integrations. The comparison cap can be met by
the repaired fields on the whole original domain. A bound
on derivatives of a discrete repair decision is never used.

These results settle (S1), (S3) and the column, stationary
and cap requirements of (S2). The estimates on integrated
interactions and the comparisons of normalized composite
fields at different orders are separate questions.

## 2. The two flat extensions

For the gauge field use the specific analytic extension
$A_0$ of November (8.15), including its longitudinal term.
This choice is forced in the present estimate by undoing
the tree gauge *inside* the gauge-invariant coefficient.
In (13.6) write $b$ for the extended logarithms of the
coarse links in their fixed axial gauge, $\varphi(b)$
for the site transformation of §8.7 and $u(V,0)$ for the
fine logarithm with zero noise after that transformation.
At first order the copied row and the tree mean add to
$A_{\rm tr} b$. The two endpoints add
$\varphi_{e^-}(b)-\varphi_{e^+}(b)$, the difference
$(A_0-A_{\rm tr})b$ on edge $e$ by §8.7. The difference
between the actual window mean and its linear row here
is bounded in (13.7), including the cutoff of the
extended field. For an open color tensor also transform
each endpoint in its own representation and retain the
inverse on the adjacent contraction. These endpoint
rotations equal the identity at zero. Their deviations
and positive derivatives in the normalized directions
on a short chart are bounded by $C_L(1+b(x))^C t$
by the paths in §8.7, where $b(x)$ is the scale radius
and $t$ the fine link unit of the incoming step.
This is the restoration in the proof of (126.13).
In particular one does not apply the difference estimate
to the uncorrected tree solution. Such a change of
representative can destroy the estimate by gauge rows §5.

For $j\le P\le J-2$, November Theorem 8.1 gives the
exponential row sum of the $j$ fine differences of $A_0$
at most $C_J L^{-1-j}$ with distances in coarse units.
Its nonprincipal aliases vanish to order $J$ and the
principal row at zero is $L^{-1}1$. This proves fields
(6) directly, without an identification of noise
coefficients in two parametrizations. It also allows
every fixed coarse moment by taking a smaller rate.
The hypothesis on histories holds for constant $J$ and
constant sufficiently large $L$ in Definition 3.1.
These statements use the Wilson stationary kernel in
the normalized fundamental metric of stationary §1.

For the matter column use bands (2)–(5) with $j=m$ and
$\theta_M=1/M$ at all widths. In particular $M\theta_M=1$.
The free band is the same bare Wilson band at $M=1$.
For the centered momentum cube and a sufficiently small
complex strip, the nonprincipal sum in bands (2) and
all its fixed derivatives on a smaller strip are bounded
by a constant times
$$
 \sum_{\substack{r\in\mathbb Z^4\\\mathrm{aliases}}}
     \prod_{\substack{1\le i\le4\\\mathrm{axes}}}(1+|r_i|)^{-2m}
       <\infty .
$$
Indeed on a nonzero component use the denominator sine
bound and on a zero component the normalized geometric
sum. The pole factor divided by $M$ is bounded there
because the centered alias is at least $\pi/M$ from
zero in one component. The principal normalization in
the denominator $H$ of bands (5) is $H(0)=2$. The
real lower bound off a fixed ball and the uniform
strip derivative bound in that proof apply without
change. This proves a common analytic strip for the
projections $P_M$ and gives
$$
 P_M(0)=P_-,\qquad
 \partial_\mu P_M(0)=\mathrm i\Gamma\gamma_\mu/2.                   \tag{1}
$$
All closed smaller strips and bounds here may depend on
$m$. There is no comparison taking $m$ to infinity at
a fixed threshold. The real leading pole is
$2p/|p|^2$ up to a bounded term, uniformly in $M$.
Consequently the interpolation in bands §3 works with
a common small ball, a smooth cutoff on its annulus and
a uniform second absolute Fourier moment. In particular
the positive rank in the admissible collar agrees with
the Wilson rank on the same lattice and obeys bands (6).
The original Wilson gap on the physical collar at bare
width is retained. The quaternionic and reflection laws
use only the real centered weights, coordinate-order
average and spin signs. Quarter turns are applied
exactly as in rotation §1.

In the orthonormal alias basis of ends §1, coarse
momentum $p$ gives $q_l=(p+2\pi l)/L$ on a fine alias.
With $h_L$ the normalized centered box of bands (2),
$$
 t_l=L^{-1/2} h_L(q_l)^m,\qquad
 X_{LM}(p)=
  \sum_{\substack{l\in(\mathbb Z/L)^4\\\mathrm{aliases}}}
             |t_l|^2 X_M(q_l).                                    \tag{2}
$$
This is the tile identity for $h_{LM}$ raised to
power $2m$. On real momenta it is a graph identity
away from zero. For $l\ne0$ the norm of $X_M(q_l)$
is at most $CL/(1+|l|)$, and $|t_0|\ge cL^{-1/2}$
on a common smaller strip. The real-column norm is
at most $CL^{-1/2}$ by square summation. In ends (3)
the factor multiplying $g-SX f$ is bounded by $C|p|$
in the real cube. Hence the bound on $w$ there is
$C(|g|+\sqrt L |f|)$. Determine the remaining
principal minus entry by its retained minus equation,
using $|t_0|^{-1}\le C\sqrt L$ and the nonprincipal
bound on $X_M$. This gives ends (4), including zero
by continuity of the two Gram matrices at fixed ranks.
The proof uses the rectangular map. In particular it
requires no invertible completion of the centered scalar
average on a chosen set of discarded coordinates.

For the two open ends continue (2) as in ends (6) by
multiplying the graph identity on the right by the
coarse projection in the appropriate band. The sum
over $l\ne0$ is bounded by $C$, so division by the
continued $|t_0|^2$ costs at most $CL$. The reflected
continuation gives the same bound in the complementary
band. For either column $E$ this proves on the strip
$$
 \|E_l(p)\|\le
    \frac{C\sqrt L}{1+|l|}
       \prod_{\substack{1\le i\le4\\\mathrm{axes}}}
                            (1+|l_i|)^{-m}.                         \tag{3}
$$
The inverse alias transform costs $L^{-2}$. A fine
difference multiplies by a factor of modulus at most
$C(1+|l|)/L$. For $1\le j\le P$ distribute
$(1+|l|)^{j-1}$ onto one of the four factors by the
maximum bound. That factor has summable power
$m-j+1\ge2$. For $j=0$ drop the denominator in (3).
Contour displacement as in ends §3 gives the stated
exponential sum with bound $C L^{-3/2-j}$. Reindex
the aliases at crossing a cube boundary and include
the actual coarse displacement when a fine difference
crosses a cell face.

For polynomial tests use the free band frame of
fields (3). Each nonprincipal column vanishes at
zero to order at least $m$. In the hole column
the principal minus component before the inverse
alias transform is $\sqrt L$ times the identity
on the minus datum at zero, by ends (6).
The particle case uses the plus datum. In these
frames the principal coefficient divided by
$\sqrt L$ has uniformly bounded derivatives
through any fixed order by (3) and the local
bounded inverse of the band frame near zero,
which follows from (1). A wave differentiated
$l'$ times on its phase gives degree $l'$ on
the fine sites with factor $L^{-l'}$. Moving
the fine origin inside its cell contributes only
bounded powers of its displacement divided by
$L$. Therefore a test of degree $l\le D-3$
has top factor $L^{-3/2-l}$, and each lower
degree $l'<l$ has a coefficient bounded by
$C L^{-3/2-l'}$. This includes the lower
parts coming from derivatives of the band frame.
The gauge polynomial statement follows in the
same way from $A_0$ and the unit-edge integrals
of fields §3. In both assertions the polynomial
tests are on the cover. Periodize the kernels
with signs, without periodizing an unbounded
polynomial as a physical source.

## 3. The curved kernels and their derivatives

Use the two-length convention and connected read sets of
curved transfer §1. For a graph with the rate in that note
take, for a sufficiently small fixed $c_1>0$,
$$
     a=c_0L^{-3},\qquad
     \delta\le c_1 L^{-(200+3P+D)} .                                \tag{4}
$$
Here $\delta$ bounds the plaquette and pair errors,
the displacement norm of that note and the change of
the wave multiplier from one. The polynomial change
of the cap is made before choosing the delay in the
coupling. A stationary displacement with a slower
length rate is treated below.

The new path radius only changes constants of curved
transfer (2)–(3). In detail the absolute position
weights of $S^\dagger$ sum to $L^{3/2}$ at a coarse
root. The sum at a fixed fine point is $L^{-5/2}$
because each box projects to the uniform law modulo
$L$ and convolution preserves that law. This computes
the sums of the path weights before cancellations.
The square sums of the aliases of $S^\dagger$ on a
fixed strip are at most $C/L$. Thus the symbols used
in both fixed-space Gram matrices there have the same
strip and derivative bounds. The new paths and the
sorted paths have length at most $C_m L$ per cell
plus the distance between the cells. Sorting their
concatenations costs at most twice the squared total
length times $\delta$ in adjoint color. Coarse hops
are first replaced by the compared fine paths, with
their winding signs retained. At the single-lattice
rate the projection argument of curved transfer §2
uses the strip just proved and the *original* Wilson
resolvent on the bare lattice.

In particular a contour at distance $cL^{-2}$ from
the free spectrum has free inverse size $CL^2$ in
a strip of width $c'L^{-2}$ by the uniform first
derivative bound and ends (4). For a fixed endpoint,
the sum over cell displacements with $j$ powers of
the path length costs at most $C_j L^{8+3j}$.
There are at most $CL^4$ indices per cell. Before
taking the extra moments, the two-factor product
error thus costs $C\delta L^{30}$ times the two
symbol bounds. Both Gram errors in curved transfer
(5) cost at most $C\delta L^{54}$, each lifted
resolvent at most $CL^{14}$, and the inverse
identity error at most $C\delta L^{68}$. On
increasing the lower bound on $L$ this last cost
is at most $1/2$. The same proof on the gap interval
for each Gram matrix proves the two-sided inverse
bound, with the positive scalar of the rectangular
calculation. The inverse difference costs
$C\delta L^{82}$. In the open ends the three
possible additional exponents in curved transfer §4
are bounded by
$$
   \max(82+6\cdot12,\ 14+18+5\cdot12,\ 2+7\cdot12+6)
      =154<180 .
$$
Use the bound $C\delta L^{180}$ for the graph
and end errors. For connected length $d$ the extra
endpoint weight fits into $(1+d)^P$ up to a fixed
factor. At half the rate in (4) the loss is at
most $C_P L^{3P}$. Hence the error including the
weight is at most
$$
             C_P\delta L^{180+3P}\le C'_P L^{-20-D}.                \tag{5}
$$
The free lifts themselves have $P$ moments in
**coarse** endpoint displacement by (3) and
contour displacement, with their original powers
$L^{-3/2}$ and $L^{5/2}$. For the reverse sum
use the $L^4$ offsets per coarse cell. This proves
the value bounds with room for a fixed enlargement
of the constants and for a graph correction.

Here is the rate convention when the stationary
graph has a smaller rate. Prove (5) at zero graph
first. Keep both endpoint sums in the weight
$(1+\mathrm{dist})^P$ on parent displacement and
at a common positive length rate below the available
rates. The triangle inequality makes this weight
submultiplicative. At this fixed $L$ the zero-graph
resolvents on the contours and gap intervals have
finite norms in that weight. For a change
$\Delta Z$ in either Gram matrix, use the series
in $-(Z-z)^{-1}\Delta Z$ times $(Z-z)^{-1}$ on
the right. The degree-one and degree-two terms
of $\Delta Z$ in the graph have norm bounded by
$C_{L,P}$ times the graph norm for norm at most
one. Decrease the graph cap until the series ratio
is at most $1/2$ and the entire change in the
ends is at most $L^{-20-D}$. All constants in
this choice are zero-graph bounds or stationary
row bounds, independent of the depth. The same
argument bounds the graph output and internal
contractions, and permits the arbitrarily small
graph output required on decreasing the caps
at fixed $L$. No power estimate with a freely
varying rate has been used.

For derivatives through order $R+2$, hold every
discrete choice fixed. Differentiating a transport
of length $d$ in $j$ directions of growth power
$P$ from an endpoint costs at most
$C_j(1+d)^{(P+1)j}$ at unit size. Each derivative
has at most $d$ positions and all undifferentiated
transports are unitary. For a different anchor
at distance $l$ include $(1+l)^{Pj}$. The same
bound applies to repeated positions and reversed
links by differentiation of the inverse group
element. Polynomial factors in $d$ and prescribed
extra moments are absorbed in strict decreases of
the rate. For a series of powers of an error of
norm at most $1/2$, at most $j$ of its $n$ copies
are differentiated. At order $j$ the series
for $n\ge j$ is majorized by a constant times
$$
        \sum_{\substack{n\ge j\\\mathrm{series\ orders}}}
                    (1+n)^j 2^{-(n-j)} <\infty .                    \tag{6}
$$
This applies first to marked positions with unit
directions and then to the total connected length
with the polynomial weight. For a differentiated
product whose anchor is outside one of its factors,
the distance to that factor is bounded by this
same total length. One strict decrease suffices
for the whole product. The logarithm is handled
on the fixed contour as in curved transfer (6).
A complex wave near one uses the two analytic
column factors of integrand §1 and continuation
from the real formula. It uses no positivity
of a complex matrix. This proves Proposition 1.

## 4. Uniform stationary rows and realization of the cap

There is no feedback from a new nonlinear comparison
cap to the flat stationary recursion. At every finite
period the latter uses a germ at the identity. Its
undisplaced graph is zero there by (2), and the
two stationary Taylor orders use the derivatives at
zero given by §3. The stationary gauge branch and
its two derivatives are those of November Theorems
8.1 and 9.1. Changing a tree is the root-fixing
transformation of stationary §2. The new column
transforms at its endpoints, so both branches
give the same rooted scalar and graph, including
the ordered occurrences of the old graph. The
reversal intertwiner of stationary §2 still applies
because the centered convolution is real, even
and signed-permutation invariant and transport
is averaged over the coordinate orders.

For clarity the bounds that must be **small**
before iteration are as follows. Work with the
exponential coefficient norm with one extra
length moment in stationary §3. In curvature order
$k=1,2$ the inherited graph row has the factor
$$
 C L^{5/2}L^{-3/2}L^{-2k}=C L^{1-2k}.                               \tag{7}
$$
The differentiated input of this order meets
the two flat ends and $k$ curl rows, by
rectangular (8). No derivative of those factors
can multiply a new order-$k$ input in the same
order. The new length from the old labels is
at most $(k+1)/L$ times the old length after
a possible change of anchor, plus the displacements
of the ends and curl rows with multiplicities at
most $k+1$ and a constant. Their uniformly
stronger exponential rates absorb the new
displacements. In the inherited scalar use the
zero ordinary plaquette-pair moment separately
for each orientation pair. Subtract the product
of the two curl rows at the anchor. Up to input
radius $\sqrt L$ the two-row difference has
bound $C\,\mathrm{radius}/L^5$ by Theorem 8.1.
Above it the extra input moment gains $L^{-1/2}$
over the direct $CL^{-4}$ estimate with compressed
exponent and moment. The $L^4$ preimages and the
bounded ordinary-moment subtraction therefore
cost at most $C L^{-1/2}$ together. The number
of matter anchors per gauge site is one. Winding
inputs have length at least $Ln_s$ and output
length at most $3n_s$ in these orders. Increase
the minimum side after fixing the rates as in
stationary (3).

Choose $L$ so both (7) and the scalar factor
are below $1/2$. In the **generated** parts the
two fixed derivatives, tree gauges and replacement
of axial loops by plaquette and period circulations
cost fixed powers of length. They are paid at
successively smaller positive rates, first in
order one, then two, then the scalar. At a given
order the generated part depends only on the
previously bounded lower graph orders, or both
graph orders for the scalar. A generated bound
$B$ thus gives radius $2B$ by the preceding
contractions, with no decrease of rate for the
inherited term of that order. The rows themselves
are now fixed sums with exponentially weighted
paths. Derivatives through $R+2$ of their
evaluation use the path rule of §3. This does
not iterate differentiated norms of the germs.
The period comparison of tree §4 also holds.
For paths too long for a common lift, the cost
is $C_L e^{-c_L n_s}$ at a smaller positive rate.
At repeated steps the majorant is
$$
 \sum_{\substack{r\ge0\\\mathrm{finer\ levels}}}
                  C_L^{r+1} e^{-c_L L^r n_s}
                   \le C'_L e^{-c'_L n_s}
$$
after increasing the minimum side. Use the
periodic stationary rows on the physical mesh
with the spin character on every lifted path.
A change of sign on a closed path requires at
least one winding. On an open path remove the
sign on a shortest path first. Any disagreement
then requires length at least half a period.
This proves the stationary errors on all four
antiperiodic axes.

For the uniform displacement cap of §3, cut
the bounded stationary rows at a fixed length
so that the tail in the weaker weighted norm
is below half the required cap, including
the two band factors. Choose the minimum
period so the retained terms have no winding
label. Each contains at least one curvature,
bounded on this finite list of shapes by a
fixed constant times the plaquette cap. Decrease
the latter to pay for the other half. Use
repair §1 with this choice, below the index
cap and the support of the original collar.
Use its joint covariant instruction law. With
$\eta$ the cap on the independently repaired
field, choose the clipping radius $d_0$ so
$\eta+8d_0$ and $2Ld_0$ in repair (2)
also meet the required bounds. In the
integrand version one clips the raw fine links
on their tree relative to the replicas. The
same two inequalities hold on every branch.
The new matter path needs a larger but still
fixed inspection hull at this $L,m$. All
instructions cover this hull before tests of
disjointness. On the good interior, repair (3)
and the noise guard put every inspected link
inside the identity branch of the clipping
after delay. Derivative estimates here refer to
smooth kernels at supplied arguments or to this
smooth clipping at fixed choices. On failed
branches keep the actual predicates and read
sets. This proves the cap assertion without
discarding any configuration.

## 5. The interval constants

The calculation can use the four physical signs throughout
the matter trace. This avoids a comparison of two infrared
determinants. Let $n=n_s$, $q=2\pi/n$, $V=n^4$ as in
screening §1. Use $p_*=(q/2,q/2,q/2,q/2)$ in the gauge
identity of §2 there. Every spin wave on this mesh and
every translate by a gauge momentum has norm at least $q$
in the centered cube. The unperturbed overlap compression
$A_0(p)$ of that note on this mesh has
$$
 A_0(p)=\tfrac12\mathrm i P_+\slashed p\otimes 1+O(|p|^2),
 \qquad \|H_0(p)^{-1}\|\le C|p|^{-2} .
$$
Here $A_0(p)$ refers only to the compression in this
paragraph. Equation (1), the strip and the lower bound
of bands (5) give these bounds and the remainders
differentiated through order three as in screening (2).
For $T=-\mathrm i\operatorname{ad}(\mathrm i\sigma_3)$
the first variation in a link of direction $1$ at
$(qe_1,p_*)$ has numerator
$-\mathrm i q D_1\otimes T/2+O(q^2)$ and denominator
$1-e^{\mathrm i q}$ in the gauge identity there.
Here $D_1=\mathrm i P_+\gamma_1$. Moving to $(k,p)$
with $|k|\le q$ changes that variation by at most
$C_L(|p|+q)$ by the differentiated summable kernels of
§4. This argument uses the gauge identity only at mesh
momenta. It gives the same first vertex (3) of screening,
with the graph contribution included.

In the annulus $r=|p|\ge3q$ use the even transverse
difference in screening (5). In a dyadic shell of
radius $r$ the normalized mass is at most $Cr^4$.
The two-inverse error after the even subtraction is
bounded there by $C_L(r^{-3}+qr^{-5})$, the one-inverse
error by $C_L r^{-2}$. The replacement of the leading
integrand by its cell average costs at most $Cqr^{-5}$
outside a fixed enlargement of the omitted ball.
Thus the sum of errors is bounded by
$C_L\sum_{\substack{r\ge 3q\\\mathrm{dyadic\ shells}}}
 (r+r^2+q/r)$ up to the cube diameter, uniformly in
$n$. The finitely many cells at $r<3q$ and in its fixed
enlargement cost at most $C_L/(Vq^4)$ each. The sphere
moments and adjoint trace give the logarithmic coefficient
$$
  \frac{2\pi^2}{(2\pi)^4}\,8
       \left(\frac{16}{24}-\frac{16}{8}+\frac84\right)
        =\frac2{3\pi^2}.
$$
The compression has the one Gram logarithm with factor
$1/2$. The physical bra has not been doubled.

Use now the linear gauge column of §2 in screening (7).
At transverse input $q e_0$ polarized along direction $1$,
the longitudinal term of (8.15) vanishes by its external
difference in direction $1$. The principal coefficient
equals $L^{-1}+O_L(q)$, while every nonprincipal
coefficient is bounded by $C_L q^J$. The response per
fine site in a unit wave is bounded by $C_L(1+\log(Ln))$
by the two-inverse bound there applied to this mesh.
The contribution of all nonprincipal aliases after
division by $Vq^2$ is at most $C_L q^{2J-2}(1+\log(Ln))$.
Changing the signs in the stationary identities costs at
most $C_L n^8e^{-c_Ln}$ after the same division. Write
$J_s$ for the transverse Hessian divided by $Vq^2$ as
in screening, unrelated to the smoothing index $J$.
Consequently
$$
 \left|J_s-\frac{2\log n_s}{3\pi^2}\right|\le C_L,\qquad
 |J_s+u_{f,s}-J_{s+1}|
             \le C_L\frac{1+\log n_s}{n_s}.                         \tag{8}
$$
For $i\le s<i+j\le N$ the second bound sums to at most
$$
 \frac{C_L}{n_i}
 \left(\frac{1+\log n_i}{1-L^{-1}}+
                   \frac{L^{-1}\log L}{(1-L^{-1})^2}\right).
$$
After telescoping use the first bound at the two ends.
This gives screening (8) with an interval-independent
$Z_L$. In the gauge determinant calculation of running §1
the hypotheses on the history are exactly fixed $J\ge6$,
large $L$, and the Wilson germ with the fixed metric.
The cut in the third momentum, the two ghost ratios and
the zero quadratic readings are unchanged. The uniform
bound on the two remainders of (122.6)–(122.7) therefore
gives running (2) with $2C_g$. On the same interval
$$
 \left|
   \sum_{\substack{i\le s<i+j\\\mathrm{levels}}}
             (u_{g,s}+u_{f,s})+\frac{3j}{\pi^2}\log L
 \right|\le 2C_g+Z_L .                                             \tag{9}
$$
Subtracting the equations in trajectory (4) gives
running (3) with the additional sum of $|\Delta_s|$.
This last use is conditional on the integrated bound
for $\Delta_s$. None of (1)–(9) requires bounded total
variation of that sum as $N$ increases. This proves
Proposition 2.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
