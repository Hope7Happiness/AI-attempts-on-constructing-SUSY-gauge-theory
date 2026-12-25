# Comparison with the complete thermal logarithms

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [loop (1)–(4)](overlap_window_loop_dec25.md)
through **3732b392d28c71ed422bb435b970d18567c9100f**.
Fix the fitted history of [trajectory (1)–(9)](overlap_occupied_trajectory_dec24.md).
Keep $L,h,x,n_0$ in that order with the fixed
reserves below. We shall prove
$$
 \boxed{\displaystyle
 \left|\sum_{\substack{s\le j<t\\\mathrm{levels}}}
                 (\log\lambda_j-\alpha_j)\right|\le C_{L,h}
                                \quad(0\le s\le t\le N).}           \tag{1}
$$
Here $\lambda_j$ uses the actual short placements
of [tree (1)](overlap_window_tree_dec25.md).
A bounded error on **every** interval suffices.
This lets us compare two exact representations
of the same physical tangent even if their short
readings assign different parts of the long tail.

## 1. Comparisons on the regular domains

Use $y=x_{j+1},\,g=y^{-1/2},\,b=b(x_j)$ and
$p\le C_{L,h}(1+b+S_y)^C$ as in
[components §1](overlap_occupied_components_dec24.md),
blob **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**.
The polynomial can change a fixed number of times.
In particular $pg^\theta\to0$ for every $\theta>0$.
Use its regular anchor norm with exponent one on
input and any of the required fixed larger exponents
on output. On a single marked increment use
[local (1)–(3)](overlap_division_local_dec24.md),
blob **4eaabd8fabdb19f3d377fe7701b94e11e091efe7**,
without the radius, and assigned root the mark.
Include the exceptional value norm when estimating
a marked error. Use a common large exponent $A$
on output before the last changes, then give up
fixed reserves for those changes. All leading
constants denoted $C_A$ precede $L,h$. A factor
$p$ is allowed only in a strictly smaller term.

Realize the following three tensors as local
comparisons in the **regular exponent**.

* For the tree mass $F_j^o$ use its three
  projected Taylor tensors as target coefficients
  in the ambient site space. Transport the flat
  coefficient on all slots from the root. Subtract
  the resulting first Taylor term from the target,
  fill the difference with based curvatures, and
  repeat at order two. This time keep the resulting
  representative before any further projection.
  At each order the difference kills a gradient
  because both series transform covariantly and
  the lower terms agree. The axial expansion of
  [stationary §3](overlap_occupied_stationary_dec24.md)
  therefore works in the ambient space. Evaluation
  on the reference ket projects all slots. The
  three jets are unchanged since they were
  already those of the projected family.
* For $W_j,V_j^o$ of loop use just the projected
  flat tensor, with the same endpoint transports
  on the actual links. For $W_j$ anchor at a
  distinguished slot, averaging transformed
  choices as in [lifts §§1–2](overlap_occupied_lifts_dec24.md).
  Include the full signed lifts also for the
  two same-type slots of either mass coefficient.
* In each of these sums use connected lengths
  at most $\delta_L b$ for a sufficiently small
  constant $\delta_L>0$, using one common good
  rectangle per anchor of radius $C b$ and
  all necessary guards. The comparison is a
  chosen finite array. Whenever it is subtracted
  from an exact expression retain the entire
  difference. The omitted **comparison** tails
  in Taylor calculations have norm
  $C_{L,h}e^{-c_L b}$ after a rate decrease by
  tree §§2–4 and loop (4). For paths of length
  $l$ the added cover costs at most $C(1+l/b)$,
  and the six derivatives and endpoint moments
  cost fixed polynomials in $1+l$ on the
  actual coordinate paths.

For $F_j^o$ correct the resulting constant reading
to $h^2 v$ with the matching local stencil.
For $V_j^o$ correct to zero. These changes cost
$C_{L,h}e^{-c_L b}$. For $W_j$ correct the finite
$W_{q_f}$ to zero using the path stencil of
[wave (3)–(4)](overlap_occupied_wave_dec24.md)
cut in the same way. The denominator stays above
$1/2$ in modulus. Indeed the finite signed symbol
of the retained lifts is the sum of their cover
terms at the allowed mode. Its error and the error
in the difference quotient are bounded by the
tail with one moment. Apply the **two** copies
of the short kinetic restoration of wave §3 to
this corrected comparison, with both good masks.
They sum to zero on their common domain. Their
coefficient has absolute value at most
$C_L q_f/x_j$ by the second moment estimate of
wave (2) on the short sum. The longer copy has
cover $m_L=\lceil L^{1/3}\rceil$, and the pair
costs at most $C_{L,h}/x_j$ even at the larger
exponents. Give the negative of any net masked
change its original correction as in wave §3.
Thus the comparison has zero short value and
first derivatives and exact zero finite wave.
It consists only of positive-degree terms.
Denote these realizations by
$\widehat F_j^o,\widehat V_j^o,\widehat W_j$.
For the bare step use the original raw $X$ pair
as in [insertions §2](overlap_division_insertions_dec24.md)
on the full integration. Its open projection
at regular links gives the indicated three
terms on the bare chart.

The three comparisons satisfy
$$
 \|\widehat F_j^o\|_A\le C_A h^2,\qquad
 \|\widehat W_j\|_A+\|\widehat V_j^o\|_A\le C_{L,h}/x_j .           \tag{2}
$$
For the leading bound on $F$ use the order-zero
estimate of tree §2 with its fixed pre-$L$ rate.
The positive orders and positive normalized
derivatives of the transports cost $pt$ with
$t=\tau(y)$ after summing the true lengths, hence
can be made smaller than one before the letter
weights. The common rectangle costs $C_A$.
To specify the geometry, first take the cut
in attached kernel lengths as in components §3
and [inherited §4](overlap_occupied_inherited_dec24.md),
then choose the fixed radius multiple large
enough for the guards and those short lists.
On the next step this previous multiple costs
at most twice itself divided by $L$ in coarse
units. It fits the same rectangle with room
for new guards. Take $L$ so its cover is below
$m_L$. The larger kinetic copy has diameter
at most $(2b(y)+1)m_L$, also fitting after
projection to parent cells. Use the geometric
side margin of [reset §1](overlap_occupied_reset_dec24.md).
## 2. What survives through order two

Here is the step estimate with these comparisons
in place of the positive-degree input. Allow
the incoming scalar regular terms at their full
reset bound with their short zeros, and the full
unmarked exceptional input of reset. On the bare
step allow the scalar and exceptional terms of
[startup (1)–(2)](overlap_occupied_startup_dec24.md).
Use the actual wave $z=z_j$, so $|z|\le pg^2$.
For unmarked input $\widehat W_{j+1}$ and marked
input $L^{-1}\sum_u(\widehat F_{j+1}^u+
\widehat V_{j+1}^u)$ over the children, the
positive-degree outputs before any short
restoration or mass division agree up to $pg^3$
with the following lists on the common rectangles.

1. For the unmarked output take the first right
   side of loop (3), with $z$ for $\zeta_j$.
   Use transported flat entries and omit the
   kinetic restoration in this list.
2. For the mass output take $\widehat F_j^o$
   and the second right side of loop (3), again
   with $z$ for $\zeta_j$ and **omitting**
   $-\alpha_j F_j^o(0)$. For the correction
   terms use transported flat entries.

The comparison is additive at each root, on a
common list of slot, chart and support positions.
The marked error includes the contributions on
assigned flags. We give the estimate in detail
because a bound tending just to zero times the
tree pair is too large for (1).

### Order zero of a marked occurrence

For the tree pair at regular fine links the
principal operation has exactly two open ends,
with no contraction. At fixed gauge arguments
on the smooth domain it multiplies the unmarked
output exponent by this two-slot insertion.
This follows by applying rectangular (7) to the
two projected slots on the displaced input
wedge, allowing the two raw slots at startup.
The complementary projection comes from the
occupied band before displacement. The open
output slots lie in the bands of the outgoing
reference. In particular the statement concerns
the exponent, with the common displacement still
present in the ket.

In the connected expansion for a single such
mark, first split off its flat transferred
pair using the canonical output transports.
For each lifted ordered set of output sites
use a common transport from the assigned parent.
The subtraction is made on every short summand
at its own flat value. The positive copy
independent of the integration variables can
be pulled out in the output exponential.
There are two equivalent ways of performing
this cancellation. On an intact integration
chart one can multiply the output by the
exponential of the negative copy. In the
order-by-order connected calculation an
independent additive insertion cancels from
every cumulant with another entry. For example
its product with the second order of the gauge
density cancels against the same product in
division by the unmarked integral. The marginal
in both terms must be the same on the remaining
coordinates.

To check this rule on the cut lists, keep
the insertion on its original masks until
the common rectangles are formed. In a term
with no attachment, an extra interior profile
on its own Gaussian read list changes the
constant integral by at most
$g^{-C}p\exp(-c_L S_y^2/(1+b)^C)$ by
[generated §2](overlap_occupied_generated_dec24.md),
blob **a13af93f6505d5b66921d18e16d2f1fcfe3a5bcb**.
The same estimate holds in any connected
term through order two after deleting this
profile. Indeed the joint law is a marginal
of the common covariance, and a profile
failure requires a coordinate of size at
least $c_L S_y$. All other factors at these
orders have polynomial bounds in the coordinates
on the common smooth lists. The union of the
read sets per connected term has at most a
fixed power of $1+b$ sites. The estimate
includes derivatives by the differentiated
marginal bound of components §2. Removing
an unused normalized tree law costs nothing.
A constant factor now cancels exactly against
the same factor in the products of lower
means, even for repeated labels. For a
nonzero term with a pairing to the mark the
pair is no longer a constant open product.
Such terms through order two are counted
separately below.

The following bounds justify restriction to these
lists and these orders.

* Keep the full incidence, companion and
  coverage tests of components §§3–5 and
  local §2. A long attached length costs
  $p e^{-c_L b}$, including the cover and
  all moments. Any seed, hard comparison or
  exceptional input to a nontrivial flagged
  term has the reserve of components (3) and
  local §2, including the multiplicity of
  choices incident to a seed. Tail groups
  have the reserve of the same proof. These
  costs are below $pg^3$ after delay. Changing
  indicators to one common good rectangle
  keeps the signed differences on the original
  domains. The enlarged hits before taking the
  differences are at most $p$ for the tree
  pair, $pg^2$ for a correction. Use one
  radius $g^4$ on the single mass label before
  the tree sums and cancel it at the end.
  A nonzero difference sees a failed test,
  hence receives the compulsory flag gain in
  the packing. The unmarked changes have small
  hits as required by components §5. All assigned
  sets and their negative tests are retained.
* On the protected rectangles the mass pair
  has the same Taylor bounds as the occupied
  kernels in components §3. Its two incoming
  slots, projected if required, use the
  expansions of tree and the same bounded
  extensions of [integrand §2](overlap_occupied_integrand_dec24.md).
  With both open ends attached the finite
  derivatives through order eight cost a fixed
  polynomial in $1+b$, using the spare length
  sums and derivative of the augmented inverse.
  The bare raw case uses the same gap there.
  In the local axial frame every logarithm
  and each of its positive normalized derivatives
  costs $pt$. Thus the terms after subtraction
  through field degree two have bound $pg^3$,
  including six output derivatives. This follows
  by Taylor after the argument differentiations
  of order zero, one or two, and directly from
  the three or more differentiated arguments
  otherwise. No Taylor expansion is made of
  an arbitrary incoming scalar correction.
* In the regular connected sums give each
  graded factor of order $k$ the multiplier
  $\zeta^k$ of components §5, now also giving
  order two to $z$, each incoming comparison
  correction and each incoming scalar of
  size at most $pg^2$. The mark may have order
  zero. For its estimate root both trees at
  that occurrence by local §2. Its rescaled
  hit costs at most $p$, since there is just one
  such occurrence with a given label. The other
  hits still fit on
  $|\zeta|\le c g^{-1}[C_{L,h}(1+b+S_y)]^{-M}$
  for fixed sufficiently large $M$. Use the
  absolutely converging wave expansion on the
  fixed disk of [wave §2](overlap_occupied_wave_dec24.md).
  The same rescaling applies to its change of
  the letter maps. Cauchy's estimate on each
  majorized list, or undoing three powers in
  the absolute series, costs $pg^3$ for all
  remaining orders. This includes a mark of
  degree zero with at least three other first
  orders. No regular projection of high fermion
  degree has been discarded.
### The retained terms

After the constant cancellation, the pair on its
own and with the gauge and occupied vertices has
exactly the cumulants of loop §2. To see the
matching of local representatives, in the axial
frame at the mark first remove the outer profiles
of these polynomials as in generated §2.
Restore the ordinary Taylor jets including
the derivatives of the frame paths. The errors
from the length cut and period comparison of
tree §4 have absolute kernel sum
$p(e^{-c_L b}+e^{-c_L n_j(i)})$. For the mean
through degree two, the cubic and the flat
covariance use the three replacements of
generated §3, with the marked root as first
occupied root. In a product at fixed tags
with the conditional means subtracted, a
Gaussian pair joins the two kernels. Sum
from the mark along this pair with the
exponential bounds of loop §2. The comparison
error on the joined product is bounded by
the same exponential errors times $p$.
For the covariance over tags, the ideal
linear conditional mean of the marked insertion
is independent of the tree by the root-fixing
argument of tree §4. Subtract this common
mean as in [mixed §3](overlap_occupied_mixed_dec24.md),
summing the polynomial number of overlapping
second roots. The tree argument works also
for the unmarked correction of (2) in loop.
Consequently the field-dependent terms through
order two are the stationary jets at output
and the flat fluctuation terms are exactly
$\beta_{j+1}^{-1}(Q_j+\mu Q_j^o)$. In this
calculation the zero-order transport just
subtracted from the mass can depend on the
coarse field. Its two coarse jets must be
added back. It has no fine derivative.
Return to the original coordinates with
the actual transports. Equality of the three
mass jets leaves error $pg^3$ on subtraction
of $\widehat F_j^o$ by the same Taylor bound.
For the fluctuation terms even the first
transport change costs $pg^3$ including
the coefficient. This argument uses the
flat part of the $r=-1$ terms of generated §2
as well as the comparison at $r=0,1$.

An incoming regular scalar on its own has
no output slots. In the marked term its only
possible contribution through order two is
multiplication of the constant pair. On the
common domain this cancels with the product
of means for **every** such scalar. For a
scalar on a large support one need not extend
the chart of the mark across that support.
Indeed inside the joint integral the constant
pair uses no integration coordinate once its
own profile is removed. The remaining marginal
with the scalar's profiles is its original one.
To bound the profile error use the bounded
scalar norm on those profiles, the union
marginal and the tail on the short marked
list. The differentiated bound follows also
by the following split. With scalar cover $n$
larger than $(1+b)^2$ first use the spare
input exponential of local (3). This costs
$p e^{-c(1+b)^2}$ after the output cover and
anchor changes. Otherwise the union has size
polynomial in $1+b$ and the differentiated
marginal and tail estimates above apply
directly. In the product of means keep the
union of the two output masks. This proves
the cancellation without supposing the
scalar to be flat on the fine chart.

For $\widehat W_{j+1}$ alone, and its connected
terms with the mark, there is already a factor
$C_{L,h}/y$. The same is true of
$\widehat V_{j+1}^u$. Replace all regular
arguments of these products by their values
at zero in the common frame, including those
of open **and** contracted kernels. The cost
of the change is $pg^3$ by the degree-one
estimate. The incoming restoration copies
of wave §3 cancel on the common domain at
this order, since their stencils and slot
positions are identical. Their different
interior profiles and indicator reads are
handled by the same two bounds, retaining
all attachments. The unpaired product with
the constant mark cancels as before. The
other products are the connected Wick
operations (1) of loop, with a contraction
to the mark. For pairings whose input sites
are far apart use this crossing kernel in
the connected length cut. Thus no unconnected
sum over the first site in $\widehat W_{j+1}$
is made. Finite-jet and truncation errors
in these terms are below $pg^3$. Reanchor
the unmarked short sums at a distinguished
output slot before taking the absolute value
of the combined flat coefficient as in
inherited §4. This costs at most a polynomial
in $1+b$ on errors and failed tests. On the
leading numerical sum the operation simply
sums the translations giving loop (1)–(3).
Finally the linear wave on the empty input
and on the pair gives the two derivatives
of loop §3 by the identical flat calculation.
This proves both comparisons.
## 3. Exact reentry with the physical fits

We now use §2 as an additive estimate inside
the existing integration. At level $j$ write
the unmarked positive-degree regular part
as $\widehat W_j+R_j$. Write a normalized
marked column as
$$
       \widetilde H_j^o=\widehat F_j^o+
                              \widehat V_j^o+G_j^o.                 \tag{3}
$$
Here $G_j^o$ includes the full marked exceptional
part. The norm of $G_j$ below is a supremum over
assigned roots. No unmarked scalar or exceptional
term is included in $R_j$. We construct the
representations with
$$
 \begin{gathered}
        \|R_j\|\le x_j^{-11/8},\qquad
        \|G_j\|\le x_j^{-5/4},\\
        P_3G_j^o=0,\quad W_{q_f}(R_j)=0,\quad
         J_{<}(R_j)=0.                                             \tag{4}
 \end{gathered}
$$
At the bare end the errors vanish with the raw
interpretation in §1. At each step keep the
actual unmarked scalar, all the occupied and
gauge rows, all supports of the prescriptions
and the same fitted couplings. We explain why
their use is consistent under the permitted
additive redistributions.

For the unmarked terms use all inherited
estimates before the new fits on the scalar
and the remainder. Each meets the short
hypotheses separately, by (4) and reset (1).
For the positive-degree output error, the
principal singleton of $R_{j+1}$ costs
$(C_A/L+o(1))\|R_{j+1}\|$ by
[inherited (1)](overlap_occupied_inherited_dec24.md),
blob **69098102f891afa35f8f070a4ebdbe44ab4218f6**.
Here $o(1)$ is bounded by the last display
of inherited plus $pg$, and is taken below
$1/L$ by delay. This estimate uses the
actual norm, also for a large number of legs.
There is no principal positive-degree output
from the scalar. Apply components §5 to
terms with the remainder and another small
occurrence, paying $pg\|R_{j+1}\|$, including
the wave difference. The splitting can be
made before taking the principal expectation,
since it is linear. For the singletons keep
the placement of inherited §4 for the remainder.
The canonical short rectangle used in §2 need
only contain the comparison lists. There is
no multiplier polynomial in $b$ on the leading
remainder estimate.

Thus at the actual wave $z_j$ the regular
positive-degree error against the first list
of §2 has norm bounded by
$$
               C_A L^{-1}\|R_{j+1}\|+pg^3 .
$$
Taking the actual finite wave test and using
the denominator in loop §3 gives
$$
  h^2|z_j-\zeta_j|\le C_A L^{-1}\|R_{j+1}\|+pg^3 .                  \tag{5}
$$
The cut error is already included, and the
transported wave stencil has norm $C_A h^2$.
We can therefore restore the short zeros in
the difference and the comparison separately.
For the difference, (2) of wave bounds its
short coefficient by
$C(q_f+e^{-A m_L})/h^2$ times its pre-restoration
norm at exponent $A$. Thus the regular cost
including the longer copy is bounded by
$C_A$ times the same norm using $A m_L\le L$.
Use linearity of the short prescription on
these two lists with the same stencil and
larger support. This gives
$$
        \|R_j\|\le C_A' L^{-1}\|R_{j+1}\|+pg^3.                     \tag{6}
$$
The constants permit choosing $L$ before $h$.
With the leading factor below $1/2$ the bound
in (4) follows since $pg^3/g^{11/4}\to0$.

For completeness, the scalar and the unmarked
flags can be propagated together with this
choice. Before scalar reset the scalar estimate
is the one of inherited and generated, with
the same principal estimate on the scalar
input. All terms from a principal comparison
correction cost at most $C_{L,h}/y$ times a
polynomial in $1+b$ or a further small factor.
One can also use inherited (1) directly for
their scalar terms. This is below $w(x_j)/L$
after delay, since every fixed power of $1+b$
divided by $S_y$ tends to zero. Terms from a
principal remainder satisfy the same assertion
by (4). The terms with a second small vertex
and the differences with a wave obey components
§5 and wave (5). The ordinary scalar changes
of reset §§2–3 act only on those scalar terms.
This gives the input inequalities of reset (1)
at the next step. The same cover reserves allow
all the described mask changes at the indicated
hits, by components §5. In particular no estimate
of an incoming exceptional derivative has been
used.

At fixed unmarked input the pre-wave and
post-wave kets are exact. A change of placement,
with all the compensations above, leaves the
line and the positive-degree logarithm at every
link argument of the common weak neighborhood
unchanged. By [action (4)](overlap_charged_action_dec25.md)
the wave test is intrinsic there. The actual
wave therefore obeys the zero used in (5).
By reset (4) and trajectory (2) the gauge
reading of the same line uniquely determines
the next $\beta_j$ since the unit response is
strictly positive. Moving a field-independent
constant does not affect it. This proves by
induction that the reexpression can use the
original parameters. Outside this neighborhood
every additive identity still has its signed
indicator terms and the full prescribed
packing. In particular we have made no
approximation of a density on the cutoff
support by a density defined only near identity.
## 4. The normalized marked column

With (4) at input use
[linear (1)](overlap_division_linear_dec24.md),
blob **46cb5a1bb46922831f48fca12c52cc5c390f9c41**,
on $G_{j+1}$, including the exceptional
coefficient as part of its norm. Its unmarked
data just verified are eligible. The zero
reading gives $C_A L^{-4}$ on each child.
Thus the sum with the factor $L^{-1}$ costs
$C_A L^{-1}\|G_{j+1}\|$. For the other part
of (3) a connected contribution involving
$R_{j+1}$ has bound $p\|R_{j+1}\|$ by the
distinguished hit proof in local §2, increasing
its majorant to the convergence threshold
and undoing one factor. The change of the
mass wave term in §2 costs $p|z_j-\zeta_j|$.
Collect the results using (2), (5) and loop (4).
Before division the exact marked sum is
$$
 \begin{aligned}
 &(1+\alpha_j)(\widehat F_j^o+\widehat V_j^o)+D_j^{\,o,\mathrm{err}},
 \\
 &\|D_j^{\,o,\mathrm{err}}\|\le C_A L^{-1}\|G_{j+1}\|
                   +p\|R_{j+1}\|+pg^3 .                            \tag{7}
 \end{aligned}
$$
Here the extra $\alpha_j\widehat V_j^o$ costs
$C_{L,h}g^4$, and $\alpha_j$ on the nonconstant
terms of the tree costs $pg^3$ in the axial
frame. After undoing the frame the common
endpoint transports remain. Thus the comparison
is with a covariant pair also in (7).

Let $\widetilde\lambda_j$ be the common signed
reading divided by $h^2$ in (7). Use translated,
real and reflected placements as in
[scalar §1](overlap_charged_scalar_dec25.md),
so the two signed readings are equal.
All terms on the right of (7) are full marked
increments and have no scalar by charge. Hence
$$
 |\widetilde\lambda_j-1-\alpha_j|
       \le C h^{-2}\|D_j^{\,o,\mathrm{err}}\|,\qquad
                             \widetilde\lambda_j\ge1/2 .
$$
For the second inequality use loop (4), the
input bounds in (4) and delay. Divide (7) by
$\widetilde\lambda_j$ to define (3) at the next
level. Subtracting its prescribed comparison
after division costs at most $C_A$ times
the norm of $D_j^{\,o,\mathrm{err}}$, by (2).
The resulting error has exactly zero $P_3$.
Take $L$ large so the leading multiplier on
$\|G_{j+1}\|$ is below $1/2$. The remaining
terms divided by $g^{5/2}$ tend to zero by
(4) since $pg^{1/4}\to0$. This proves (4)
for the marked coefficients and gives
$$
      |\log\widetilde\lambda_j-\alpha_j|
                             \le C_{L,h}x_{j+1}^{-5/4}.             \tag{8}
$$
The quadratic Taylor cost of the logarithm
is bounded by $C_{L,h}x_{j+1}^{-2}$.

## 5. Comparison of the two exact readings

Undo the step divisions on the uniform
perturbation. At any level $s$ the two marked
representations, each summed over its translates,
give the same tangent to the integrated ket
after multiplication respectively by
$$
       \prod_{j=s}^{N-1}\lambda_j,\qquad
       \prod_{j=s}^{N-1}\widetilde\lambda_j .
$$
Both have used the same $L^{-1}$ per child
from the same bare pair. At flat links take
the logarithm divided by the line and use
the two allowed frequencies $\pm\pi/n_0$
of [scalar (4)](overlap_charged_scalar_dec25.md)
at this level. For the first normalized
representation the common reading lies in
$[3/4,5/4]$ by that formula. For the second
the same proof applies. In detail the short
constant reading is one by construction.
The norm of its two-slot part divided by
$h^2$ is bounded before $L,h$ at exponent
one by (2),(4). A phase difference and change
of band projection therefore cost $C\pi/n_0$
by its first position moment. Its long
regular terms cost $C e^{-m_L}$ on the
actual mesh. There are no flagged terms at
these links. The translates cancel the
two normalized plane-wave volume factors.
The bare case uses the raw slots as before.
Thus both readings lie in $[3/4,5/4]$,
increasing $L$ and then the minimum side if
needed. The ratios of the two products lie
between $3/5$ and $5/3$. Divide the products
at $s$ by those at $t$. It follows that
$$
 \left|\sum_{\substack{s\le j<t\\\mathrm{levels}}}
       (\log\lambda_j-\alpha_j)\right|
 \le 2\log(5/3)+ C_{L,h}\sum_{\substack{j\ge s\\\mathrm{levels}}}
                                            x_{j+1}^{-5/4}
 \le 2\log(5/3)+4C_{L,h}x_s^{-1/4}/\ell .
$$
This proves (1) without matching any individual
long-support placement to a thermal zero mode.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
