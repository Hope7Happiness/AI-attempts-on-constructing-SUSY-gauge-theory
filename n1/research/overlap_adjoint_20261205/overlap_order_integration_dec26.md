# Higher derivatives of the complete integrated step

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **fd3abe3c1c05acbd9baa419137589cbabfffe675**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use §7.4 on regular and forced coefficients, §§10–12,
(13.1)–(13.13), §§14–15, Lemma 16.1, (119.4)–(119.5)
and the two-leg operation in (120.5).
The matter term, actual hard predicates and inverse
coupling band are specified below.

* [Kernels §§1–5](overlap_order_kernels_dec26.md)
  **2defd13a61842e148cf526e84dd05a93ce149c19**.
* [Fields §§2, 7](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Components §§1–5](overlap_occupied_components_dec24.md)
  **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**.
* [Integrand §§1–3](overlap_occupied_integrand_dec24.md)
  **2d7533f6e81eb64d8a9b608248764072445d4367**.
* [Mixed §§1–3](overlap_occupied_mixed_dec24.md)
  **0acf56e684731b3bb5b6cabfb00e02c4c1bd8326**.
* [Startup §§1–4](overlap_occupied_startup_dec24.md)
  **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**.
* [Rotation §§2–4](overlap_occupied_rotation_dec24.md)
  **9b74dea22bc3b6cf0aa8807c834afbf127780494**.
* [Regions §§1–4](overlap_occupied_regions_dec24.md)
  **12b8fbc35cb90ba60fa0fa61975948fdc33c61af**.
* [Repair §§1–3](overlap_occupied_repair_dec24.md)
  **675aca93ccc4f06c717cfcd21657901feff34368**.
* [Inherited §§1–4](overlap_occupied_inherited_dec24.md)
  **69098102f891afa35f8f070a4ebdbe44ab4218f6**.
* [Cancellation (1)–(4)](overlap_occupied_cancellation_dec24.md)
  **cd213eb2739fe44ee330d8cffb65d7b236714e6c**.
* [Lifts §§1–3](overlap_occupied_lifts_dec24.md)
  **fe1f110e8e3131c4253062172201c54d73afc2d4**.
* [Generated §§1–3](overlap_occupied_generated_dec24.md)
  **a13af93f6505d5b66921d18e16d2f1fcfe3a5bcb**.
* [Spin Gaussian §§1–7](overlap_spin_gaussian_dec25.md)
  **212e71e34a99046ca939b7b14b8947b2d1f4d4d5**.
* [Spin Repair §§1–3](overlap_spin_repair_dec25.md)
  **6bf8084a4db06129c35acf754e2be2dc60282466**.
* [Smooth price §1](gauge_weight.md)
  **b48862a87ad76d1e70707bb647f582671a73238f**.
* [Collar (16)](three_loop_step_and_collar_remainder.md)
  **784f8b8f8ad713c7af7167c6fda6379427db106f**.

## 1. Statement

Fix $D\ge5$, $P=D-2$, $R\ge D+1$ and the choices
of kernels §1. All quantifiers are per fixed choice
of these integers. Use the Wilson gauge rows of that
note, $SU(2)$, one adjoint Majorana on the equal mesh
with all four antiperiodic signs, and no center flux.
The starting vector has the physical collar and all
its words on the left. Work at a step with
$$
 y=x+\frac{11}{3\pi^2}\log L,\quad g=y^{-1/2},\quad
 S_y=\exp((\log\log y)^2),\quad b=b(x)=\lceil(\log x)^2\rceil,
 \quad t=g S_y,\quad t'=x^{-1/2} S_x,\quad w(x)=g t' .
$$
Take the input hypotheses of Spin Gaussian §1, replacing
the two powers of distance in the directions and in the
slot norm by $P$, and six derivatives by $R$. More
explicitly, use link directions bounded at $e$ by
$t(1+d(o,e))^P$ at the original anchor $o$ in the
periodic maximum distance. An input with $d$ slots
in list $I$ costs
$$
         h^d(1+d_o(I))^P e^{n_{b(y)}(X)}
$$
times the maximum of the value and the ordered
direction derivatives through $R$ on the good domain.
Here $d_o(I)$ is the farthest slot distance, zero for
the empty list, $n_{b(y)}(X)$ is the connected ball
cover number of the full read set $X$. Use the
coefficient sums at a prescribed anchor for regular
$E$, sums over terms meeting any prescribed site in
**value** for exceptional $K$ with all assignments
and predicates. Use the same slot weight on each
forced coefficient at a designated anchor of
its support even if the hit is away from it.
This implies the estimate omitting the position
factor there. Indeed the proof of the forced bound
uses only the weaker input value norm, paying the
output position factor by the diameter in §3. On output use $b,t'$ and any of
the finitely many requested fixed cover exponents
$A$ including all reserves. The site norm using
intersections is called the hit bound below. Let
$$
 \|E\|\le\eta\le16w(x),\quad \|K\|\le16w(x),
 \quad y/2\le\operatorname{Re}\beta\le2y,\qquad
 |\operatorname{Im}\beta|\le3y/(1+\log y)^{30},\qquad |z|\le g,
$$
where $\beta$ is the trial inverse coupling and $z$
the trial wave in the comparison column. The first
step at the bare links has its separate domain in §2.
Choose the reserve exponents, then $L$, $h$, then $x$
large, then the side threshold of components §1.
The notation $p$ in a bound means a positive quantity
at most $C_{L,h}(1+b+S_y)^C$, as there. A constant
$C_A$ in a leading term is fixed before $L,h$.
We allow the symmetry averages of the fixed read
sets and tests with the actual probabilities.

**Theorem.** Startup (1)–(2) with only the value
assertion on forced entries, components §1 with
its two local cumulants, and the inherited estimate
(1) hold in these norms. In the inherited estimate
use the short scalar zeros and summed projected
two-leg zeros of Spin Gaussian §5. In particular the
bounds at the requested exponents are as follows.

| Part | Bound |
|---|---|
| Regular logarithm above comparison before the jet adjustments | $p g$ in hit |
| Exceptional activities | $C_{L,h} e^{-c_L S_y^2}$ in hit |
| Nonprincipal contributions containing $E$ at $z=0$ | $p g\eta$ in hit |
| Remainder after the first two local cumulants at $E=z=0$ | $p g^3$ in hit |
| Difference on turning on $E$ at $z=0$, before any conversion of anchors to hits | $(C_A/L+\varepsilon_{L,h}(x))\eta$ in anchored norm |

Here $\varepsilon_{L,h}(x)\to0$ as $x\to\infty$ at
the fixed choices. The identities are for the full
exterior vector with all the induced coefficients
and the scalar retained, and hold on admissible
holomorphic lines at fixed real tests. The constants
are independent of the initial level, step, period
and total number of steps. Identification of the
local cumulants with the prescribed rows, wave and
gauge reset are additional operations.

## 2. Inputs, flags and joined changes of occupied states

For startup take the top coefficient of the Wilson
price to have real part in $[y/2,2y]$ and modulus at
most $3y$, with the bare collar shift as in startup (1).
The Wilson part of Lemma 16.1 uses the §7.4 norm for
$k=R$, direction power $P$ and the fixed relaxation
rate of (16.3). In particular the cube commutations
in (16.2) have a second chord, also on a lifted
selector path. Keep all the charges of startup §2.
For a path of length $l$ starting within distance
$l$ of its anchor a positive order $j\le R$ costs
at most $C_j t^j(1+l)^{(P+1)j}$ by differentiating
the ordered factors. The same bound with $1+l$
replaced by $1+l+$ the initial distance holds
from another anchor. On a relaxed chord use the
bound $t e^{l/r_{\rm sel}}$ of (16.3) or the
corresponding derivative bound. The latter
requires only polynomial length in addition.
The preassigned strict rate reserve pays every
such polynomial. Off the long rows use (15.2)
on short lifted paths with the summed cubic
and quartic subtractions, precisely the Wilson
matching in (16.4)–(16.5). For an expression
vanishing through degree $j-1$ on that chart, a
term using $i<j$ argument derivatives keeps
$j-i$ powers of its radius and at least $i$
weak factors. A term using $i\ge j$ already
has $j$ weak factors. This gives the same
fifth-order gain and the third-order gain
on long rows and changes of the indicator,
with factors polynomial in $1+b(y)$. Hard tests
keep their original predicates. Any nonautomatic
relaxed test extending outside the good region
is in the prescribed flag neighborhood since
$\log(2/t)/b(y)\to0$.

For the gauge weight $w(U_p)$ of smooth price
§1 use the logarithm only on the good chart.
Near the identity it is smooth and positive
before taking the logarithm. Restrict to a
one-parameter subgroup. The central function
is smooth and even in its angle and therefore
has a smooth germ on the nonnegative variable
$r_p^2=2-\operatorname{Tr}U_p$. Indeed Taylor
to order $2j+2$ of the even function bounds
the first $j$ derivatives in the squared angle,
and the squared angle is a smooth function
of $r_p^2$ there. Thus the remainder $r$ of
collar (16) is smooth to every prescribed order,
with $r(0)=r'(0)=0$. At $r_p\le t$ each first
variation of $r_p^2$ is bounded by $C r_p t$,
each positive order $j\ge2$ by $C_j t^j$.
In each derivative of $r(r_p^2)$ either one
factor comes with $r'=O(t^2)$ or at least two
factors are present. This gives $C_R t^4$ including
the value and preserves the zero Hessian at identity.
Consequently the regular bound is
$$
 C(1+b(y))^C\{yt^5+yt^3 e^{-c b(y)}+t^4\}.                          \tag{1}
$$
The term with $m'$ flagged sites has price at most
$\exp(-3S_y^2 m'/64+96\kappa m')$ including the
whole collar at incident plaquettes, by the two
chord cases of Spin Gaussian §6. Here $\kappa$
is the collar slope. All zero factors remain zero.

For the hybrid changes in startup §3 and integrand
§2 use the rotations of the full occupied bands.
Each undressed generator is a sum of diagonal or
two-ended terms obtained from projection differences
and bounded matrix exponentials, with a read at a
changed link or site. In the bare extension on a
failed support retain the bounded extension of
rotation §2 in value. On a smooth chart the
projection proof of kernels §3 gives every fixed
length moment with derivatives through $R+2$.
In a product of $j$ generators an ordered derivative
of order $i$ distributes onto at most $i$ positions
with at most $(1+j)^i$ choices, up to a constant
for the finite number of factors per generator.
Any marked transport contributes only the length
powers just estimated. The same calculation holds
in the dressing and the conjugation of letters,
since each commutator with a quadratic generator
maps one letter to a sum of individual letters.
For $v\ge0$ one has
$$
 \sum_{\substack{j\ge0\\\mathrm{generators}}}
          (1+j)^{R+2}\frac{v^j}{j!}
        \le C_R(1+v)^{R+2} e^v ,
$$
by expanding in falling factorials. Use the
actual simplex order of all changes, also for
successive occurrences at a single coordinate.
For the sum of sizes of changed supports this
gives the exponential of regions (3), with the
polynomial absorbed in its constant in the
exponent for nonempty changes. The reduction
at equal coordinates in rotation §4 and the
two-list encoding of regions §2 are algebraic
identities without a derivative cost. Use
the same boundary signs before cancellation.
No bound on an inverse physical overlap is
needed at a change of rank.

The repair buffers at fixed $L,m$ fit in the
enlargements of the application after delay.
The number of changed sites, short failed roots
and their inspection hulls, counted with the
multiplicities of regions §4, is bounded by
$C_L(1+b(y))^C m'$. Thus even with the additional
derivative and moment charges the exponential
price remains at most $C_{L,h}e^{-c_L S_y^2m'}$.
Indeed for every fixed $j$,
$$
 \frac{(1+b)^j}{S_y}\longrightarrow0,\quad
 g^\alpha(1+b+S_y)^j\longrightarrow0\quad(\alpha>0),
 \qquad g^{-j}(e^{-c_L b}+e^{-c_L S_y^2})\longrightarrow0.          \tag{2}
$$
The additional positive costs from placements and
support sizes in this exponent use only powers of $1+b(y)$.
For startup sum the indicator attachments with
their old good domains and the retained shared
priorities of Spin repair §§1–3. Their hit
before joining is at most
$C_h(1+b(y))^C(yt^3+t^4)$, tending to zero even
after multiplication by a fixed power of $b(y)$.
The tree sum of §4 below with $b(y)$ now proves
the forced bound of startup. This gives the
starting vector on every branch of the original
integral.

## 3. Differentiating integrated components

Take one exact selection as in integrand §3 and
Spin Gaussian §§2–3. Here are the points in
November §§10–12 needed for the increased orders.

1. In Lemmas 10.3, 10.5, 10.6, Proposition 10.7
   and Lemma 10.8 use the single actual pair of
   fields, the selected Gram rows including those
   crossing a window face and the identical tree
   and noise choices in their marginal. The
   covariance in (10.20) is $C$, with the real
   comparison at $a_0=\operatorname{Re}\beta$
   using $yC/a_0$. The relevant scale requirements
   are $b\le b(y)\le 2b$, $t'/t\le2$,
   $b/\log(2/t)\to\infty$, $a_0t^2\ge S_y^2/2$
   and (2). In the centered real coordinates
   $\bar a+gZ$ the remote guards and energy prices
   are precisely those in Spin Gaussian §2.
   The tests do not use $k$ or $P$ to move the
   branch. In (10.17)–(10.23), (10.29)–(10.30)
   take $k=R$. For example, in a product of
   differentiated rows at links along a chain,
   transfer each of its at most $R$ direction
   weights to the anchor by
   $1+d(o,j)\le(1+d(o,i))(1+d(i,j))$.
   The extra powers of the intervening lengths
   are bounded by $(1+l)^{PR}$ with $l$ the total
   path length, hence paid by a single rate
   decrease. In the resolvent expansion (10.24)
   differentiated positions contribute at most
   $(1+j)^R$ at series order $j$. Taking a
   strictly smaller rate leaves the summable
   series of kernels (6) for the ratio errors
   of (10.25). Inverse derivatives themselves
   are finite products with at most $R+1$
   inverse factors. These are the estimates
   with parameters $R,P$ of §7.4.
2. In Lemma 11.1 and (12.6) keep every hard fine
   argument in the set $J_\Gamma$ of Spin Gaussian
   §3 for a component $\Gamma$. This includes
   the repair instructions, the entire lists
   on which a selector is decided, and the
   definition and nonintersection tests. The
   fine links in this set are integrated in
   Haar variables. The copied coarse fields
   vary, the held links do not. All remaining
   explicit dependence of a regular coefficient
   is on the interior charts of the prescribed
   profiles. Use kernels §4 for smooth clipping
   on the inspected lists. In particular $K$ is
   used only in value. Exceptional output needs
   no differentiation. Disjoint components use
   compatible restrictions of the joint instruction
   law. No additional independence assumption is
   made for its intersecting lists.
3. First integrate all unused Gaussian coordinates.
   With $I$ the retained list, set
   $d_I=\dim Z_I$ and use the marginal covariance
   $y C[I,I]/\beta$. The normalizer in Spin
   Gaussian (1) is completely extracted. Relative
   to the real comparison the modulus factor on
   this list is at most
   $$
       \exp\!\left(\frac{9 d_I}{(1+\log y)^{60}}\right),\qquad
        d_I\le C_L(1+b)^4\operatorname{size}(\Gamma).                \tag{3}
   $$
   The size counts covers and seeds as on p. 154.
   Thus (3) spends a vanishing amount per unit
   of size. Neither $R$ nor $P$ appears in its
   exponent.

For the derivative bound treat a held velocity
by differentiating
$(\log(U_e\bar V_e^{-1})-\bar a_e)/g$ at fixed $U_e$.
At order $1$ through $R$ it costs at most
$C_L S_y(1+b+\operatorname{size}(\Gamma))^C$
by the same logarithm chart and (10.20). In
(4) of Spin Gaussian an ordered positive derivative
of the logarithm of the marginal gives at most
one trace or a quadratic polynomial in $Z$.
The factors $C[I,I]^{-1}$ are bounded independently
of $d_I$ by compression of the covariance, and
the Haar log derivatives on the protected lists
are bounded at fixed $R$. The trace costs at most
$d_I$ times the operator bound. By the product rule
the quotient of an ordered derivative of the entire
density by that density, including the Haar factors,
has absolute value at most
$$
 C_L(1+b+S_y+\operatorname{size}(\Gamma))^C
                                    (1+|Z|)^{2R}.                   \tag{4}
$$
This is (12.7) with the new order. Returning to
$Z$ cancels all the hold Jacobians. In the real
comparison the $L^2$ norm of the last factor is
at most $C_{L,R}(1+d_I)^R$, by expanding the
$2R$th moment of the sum of squares and using
the scalar Gaussian moments and Hölder's
inequality. There is one such polynomial for
the component.

The joint fourth moment of the selected Gaussian
ratio factors is estimated by the diagonal tilt
of Spin Gaussian §3. In detail each unmarked
factor costs $\sqrt{b_\gamma}$ times its exponential
there, and each marked factor keeps that gain
after moving a fixed number of powers of
$\sqrt{b_\gamma}P_\gamma$ into a larger exponential.
Here $b_\gamma$ is the ordered bound of (10.25)
and $P_\gamma$ is one plus the squares of the
endpoint variables. Indeed every positive
derivative has the bound for the exponent,
including the factor $b_\gamma$, after retaining
the polynomial of the differentiated directions.
Each ratio is selected at most once. By choosing
the threshold in (10.25) after $R,P$, the larger
tilt still has covariance-conjugated quadratic
part of norm less than $1/2$ in the Gaussian
determinant. Its logarithm costs at most
$C_L\sum_{\gamma\ \mathrm{selected}}\sqrt{b_\gamma}$.
The other fourth norm, of the tail tests, uses
the distinct physical representatives of Spin
Gaussian §3 with the original multiplicities
in their factors. A threshold $c_L S_y$ on
$q$ distinct coordinates gives a fourth norm
at most $C_L^q e^{-c'_L q S_y^2}$ by the same
determinant estimate with a small diagonal
tilt on their sum of squares. Repetitions
alone provide no extra gain.

On a product with $m'$ seeds the cost of
the likelihoods and diagonal terms in that
section is at most
$$
 \exp\!\left\{
 -c_L a_0 t^2 m'
 + C_{L,h}\big[
 b^6(|\beta|t^3+t e^{-c_L b})+
 (1+b)^C(1+\log y)\big]m'\right\}.
$$
The comparison changes of §2 are included in
the polynomial cost in the exponent here.
Fixed differentiated losses of the seed tests
are bounded by a polynomial of $g^{-1}$, $1+b$
and the size whenever a seed occurs. By (2)
the result still has a strictly positive rate
in $S_y^2m'$. This proves the seed estimate also
for derivatives of the integrated regular terms.

For the regular short occupied terms use the
radius $r_{\rm out}=C_L(1+b)^j t$ in components
§3, with that fixed $j$ chosen for all inspected
charts. The radial paths stay in the kernel cap
after delay. On the identity extension outside
the rectangle the sum of argument derivatives
through $R+2$ costs at most $C_L(1+b)^C$ by
kernels §§3–4. This suffices for the second
Taylor coefficient and its $R$ derivatives.
For the third-order remainder one can use the
undifferentiated bound on argument derivatives
of order at least three and Taylor to order
$3-i$ on the $i$th derivative for $i<3$.
In either case the rule in §2 gives at least
three weak factors. Every inverse profile width
occurs with a derivative of its argument of
size at most $C_L(1+b)^C t$ times a fixed
Gaussian polynomial. The terms of orders one,
two, and at least three therefore cost
$p g,p g^2,p g^3$. The long tails cut at
$c_L b$ retain $p e^{-c'_L b}$. The difference
from zero wave costs $p|z|$ by the common
analytic disk for that parameter before the
integration. At each other regular germ a
direction on the entire incoming list uses
one derivative in the assumed norm. A change
of anchor costs at most
$C_L(1+b+\operatorname{size}(\Gamma))^{C}$
in the product of all the differentiated
directions and the single farthest-slot moment,
since the total order is at most $R$ and a
connected read set has diameter at most
$C_L(1+b)\operatorname{size}(\Gamma)$.
This also pays for any additional slot moment
on forced output.

Use Hölder exponents $4,4,2$ for ratios, tail
events, and all the Gaussian polynomials
including (4). This gives (12.9) with one
scale and size polynomial. For unbounded lists
the absolute selection sums below justify
passing the derivatives to the limit. For a
finite list at fixed period, compact containment
on the protected charts and the spare part of
the Gaussian form bound give an integrable
majorant on a neighborhood of the evaluation
point as on pp. 154–155. This step does not
require a common positive neighborhood for all
supports.

## 4. Sums at the two connected expansions

Use the geometric enlargement (11.7) and regions
(4), giving at most
$$
              C(1+n/L)+C d+C l/b                                  \tag{5}
$$
balls for an incoming term of cover $n$, with
$d$ slots and additional connected kernel length
$l$. This includes the first ball on each send
or open leg, and the full guards of the remote
tests. The fixed-length inspection stencils fit
in their assigned balls by delaying $x$. The
constants in (5) are fixed before $L$, using
the fixed $m$ of kernels §1. For all the cover
charges together, first take $L$ so their cost
on $C n/L$ is at most $n/4$, then take $b$
large enough to pay their cost on $C l/b$
from less than half the remaining length rate.
The resulting fixed constant per slot is
absorbed below.

Use $b_L\ge1$ for an upper bound on both
contraction sums, including the list label
and any required fixed length reserve.
For an open end let $l_i$ be the coarse
distance in that end from the parent of the
fine site. Kernels (3)–(5) bound the forward
sum with weight $(1+l_i)^P$ by $C L^{-3/2}$.
The reverse sum is at most $C L^{5/2}$.
Here and in §5 the open sums can carry a length
rate sufficiently small at fixed $L$. For the
flat lifts, take the exponential rate at most
$c/L$ in the fine length, including the paths
within one cell, and use the coarse exponential
decay from the strip. For the difference use
the smaller rate allowed in kernels §3. For
the parent anchor $o'$ and output slots $I'$
one has
$$
 (1+d_{o'}(I'))^P\le
       2^P(1+d_o(I))^P
             \prod_{\substack{i\\\mathrm{open\ ends}}}(1+l_i)^P.    \tag{6}
$$
In particular the input moment is used only once.

For a contracted pair encode the lesser complete
signed coordinate in the two-list order as the
sender and record the whole target label. The
other end accepts exactly once. After coincident
canonical coordinates have been reduced as in
§2, this determines a matching without a choice
of permutation of the partners. With the
temporary weight $u=\sqrt{b_L}/h$ per acceptance
a slot costs at most
$$
          C L^{-3/2}+\frac{b_L}{uh^2}+u .
$$
The factor $u$ cancels on each matched pair.
Enlarge $h$ after fixing $L$ to have
$b_L/h^2\le L^{-D-3}$ with a fixed margin for
the constants on a pair. The result including
(5) is at most $C_A L^{-3/2}<1/2$ per slot.
At most $R$ kernel factors in the product
can lose their leading small bound when
differentiated. Count their choices by
$C_R(1+d)^R$ with the corresponding marked
generator count of §2 for comparison letters.
Use their bounded sums at fixed $L,h$.
Even with (4) and all changes of anchor we
thus have only fixed powers of $1+n+d+l$
times one $p$ in the rough bound. Pay these
from the spare exponential in $n$, the slot
gains and the remaining length rate. For a
hit on a new path sum the old endpoints with
a smaller positive length rate, uniformly in
the period. For a hit on an enlarged ball
sum the possible old anchors in its diameter.
The resulting $p$ is allowed in this section.

At either application of the tree inequality
let $B$ be the per-site majorant with one
spare cover unit. A vertex of cover $n$ with
$q$ children has placement cost at most
$(2b+1)^{4q} n^q$. Use $e^{-n}n^q\le q!$
and the exponential divisor of the ordered
list. Rooting at a specified hit pays for
one distinguished occurrence. The product
of child factorials counts the plane orders.
There are at most $4^j$ plane rooted trees
with $j$ edges. Thus the hit is at most
$$
 B\sum_{\substack{j\ge0\\\mathrm{tree\ edges}}}
                 \big(4(2b+1)^4 B\big)^j .                         \tag{7}
$$
For the first sum use the integrated estimates
on the allowed selections of Lemma 11.1.
The size polynomial in §3 uses one previous
reserve on the total size, and (3) another.
The remaining activities have hit at most
$p g$ by the gauge table on pp. 149–151,
§3 and the bounds $p\eta,p\|K\|$ just proved.
In particular $4(2b+1)^4 B<1/2$ after delay.
For the logarithm (12.14) the alternating
connected graph coefficient is bounded by
the sum over spanning trees. Indeed edges
preserving the vertex distances and the first
available parent in each preceding layer are
free choices once the ordered breadth-first
tree is given. Their alternating sum has
modulus at most one. Apply (7) with the
remaining reserves. For signed slot
coefficients the ambient algebra is even
at both operations. For derivatives on products
there are at most $C_R(1+j)^R$ choices of
the differentiated factors. A fixed increase
of the per-vertex constants and one spare
cover unit suffice for these powers and
all distance transfers since there are only
$R$ marks in total.

Keep the exclusions of all selected forced
components. On restoring the unrestricted
regular exponential use the negative exponential
of the missing clusters meeting their union,
counting each cluster only once, as in Spin
Gaussian §4. Every resulting connected forced
component contains a seed. For (7) increase
the seed weights first by $e^{c'_L S_y^2}$
per seed with $c'_L$ below the available
rate and then restore at least one gain.
Indicator changes from a smaller to a larger
region are supported on a flag of the added
region and meet a supplying component. For
nonnested masks pass through the union. Their
preliminary hit must be small for (7). For
the short terms changed in §5 this follows
from $C_{L,h}(1+b)^C\eta\to0$, including
any fixed power of $1+b$. Thus the final
forced hit has the claimed rate.

At $z=0$ distinguish the $E$ occurrences
and majorize them first at size $\epsilon_*$
in place of $\eta$, and other small factors
at $\epsilon_*/g$ times their weight, where
$\epsilon_*=c[C_{L,h}(1+b+S_y)]^{-M}$ as in
Spin Gaussian §4. Choose $M$ for both uses
of (7) and the exclusions. A nonprincipal
occurrence either meets a seed or a tail, or
has another small vertex at one of the two
sums. Restoring the gains gives
$p(\eta^2+g\eta)\le p' g\eta$ for $\eta>0$.
For $\eta=0$ the positive-degree terms in
$E$ vanish. At zero $E,z$ apply this argument
to the Taylor grades of (14.1), now on the
disk of radius $\epsilon_*/g$ in the grade
parameter. The assignments are the gauge
grades there, the three occupied grades in
§3 and grade three per component requiring
a cut, tail or seed. Equation (2) pays that
charge. The first two orders therefore give
exactly Spin Gaussian (7), with the actual
shared choices and ordered pairs including
the diagonal. Cauchy's bound gives $p g^3$
for the rest. These arguments retain both
the series and the original normalizers.
They also work on an enlarged activity disk
of radius two after delay, giving the asserted
identities by continuation and holomorphy on
admissible lines by the local domination of §3.

## 5. The single term at fixed output anchor

It remains to estimate inherited (2) on the guarded
list at $z=0$. All variations here are at fixed
$Z$, without holding hard variables. Use (10.30)
on the full input directions with the calibrated
origin. The linear term is bounded by
$$
 C\,\frac{t'}{t}
       \frac{(1+d(e,o)/L)^P}{(1+d(e,o))^P}\le 2C .
$$
Indeed its representative in the tree slice
is $A_{\rm tr}$. The bound uses the exponential
rows and the triangle inequality of p. 132.
The factor is independent of $b$ even for a
link far from $o$. The error term and all higher
sensitivities through order $R$ have a factor
$C_L t$ times a polynomial in $1+b+n+d+l+|Z|$.
Apply this as a bound on whole directions of
the old differentiated tensor, without summing
one such bound per fine site. The product of
first sensitivities at leading order thus costs
a fixed $C_R$, and every other term retains a
$t$ and the polynomial after Gaussian integration.
A derivative of a kernel uses an unscaled
derivative times an actual weak variation.
A positive derivative of the marginal at fixed
$Z$ has a positive derivative of $C[I,I]$.
It therefore has the same $t$ by (10.20).
The profile depends on $Z$ only on this list.
Using (3), (5) and (6), the resulting cost
per original anchor before its input weight is
$$
 C_A e^{CA n/L}(C_A L^{-3/2})^d                                  \tag{8}
$$
for the leading term relative to the input
tensor with its slot and derivative weight,
and $C_{L,h}(1+b)^C t$ for the errors after
summing against the spare weights. The errors
may include the $L^4$ count of input anchors.
For $n^3\ge L$ the spare $e^{-c n}$ in (8)
absorbs $L^5$, since $L^5\le n^{15}$. For short
$n$ the $L^4$ anchors leave $C_A L^{-2}$ when
$d\ge4$ and $C_A L^{4-D-3}\le C_A/L$ for
$d=2$ contracted, using the actual pair gain.
The two open signs at $d=2$ must be opposite
by the quarter-turn symmetry at zero source.

For a short scalar use (13.6) on its invariant
evaluation. The weak paths of (13.7)–(13.9)
are internal to its chart by Lemma 10.8 and
the curl bound $CL^{-2}t'+C_L(1+b)^C(t^2+
t e^{-c_L b})$. At derivative order $i\le4$
the first noise Taylor term has zero integral
by evenness, also after differentiating the
covariance at fixed $Z$. The remainder costs
$C_L(1+b)^C(g/t)^2$ by (13.7), with at most
$i+2\le6$ derivatives of the input. In the
deterministic calculation the constant, linear
and residual parts of each scaled argument
cost $C/L,C/L^2,C/L^3$ by (13.10)–(13.11),
valid for $P\ge2$. The scalar zeros and
polarizations of (13.12) leave the powers
$2+3$, $1+1+3$ or $1+2+2$, $1+1+1+2$
and five unit powers at orders two through
five. For $5\le i\le R$ use directly the $i$
first sensitivities of the restored row,
each bounded by $C/L$ up to the errors
of (13.7), at the actual argument. All terms
with a higher sensitivity have the $t$ gain.
Thus (13.13) holds with $S_y^{-2}$, with
no derivative of the input of order $R+1$.
After the anchor count the leading scalar
cost is at most $C_A/L$.

For the two open ends first retain total attached
length at most $c_L b$. The tail has the available
exponential rate including every required moment.
Transport the color indices to the old anchor
and put the inverses on the end kernels, keeping
all added guards as in inherited §3. Apply (13.6)
to the transported tensor and keep the root rotation.
In the scaled logarithms its first derivative at
zero on any constant field vanishes by the
site-linear gauge vanishing at the root. Thus
its change from the identity value costs
$$
 C L^{-2}+C_L(1+b)^C(t+S_y^{-1})
$$
relative to its own tensor bound. For the value
and first derivative use the deterministic argument
through first order, its second differential
remainder, and (13.7) along the two paths.
For orders $2$ to $R$ the product of the first
sensitivities at the actual argument already gives
$C_R L^{-2}$ plus the errors. Again the highest
differential is used only at the actual argument.
Restoring (8) for the two ends gives
$C_A L^4 L^{-3}L^{-2}=C_A/L$ at leading order.

In the identity value replace the open kernels by
their flat rows in the common gauge. The error is
$C_{L,h}(1+b)^C t$ by the radial derivative bounds
of kernels §3 on the short charts. The profile
deficit costs $C_{L,h}(1+b)^C e^{-c_L S_y^2}$
by the tail estimate with no seed. Use one
transport per displacement and the common
indicator of inherited §4. All changes of actual
paths cost $C_{L,h}(1+b)^C t'$ on that hull by
plaquette exchange and differentiation of the
paths. The endpoint and path derivatives in
the transported flat sum obey the same bound.
The mask changes see a flag. Counting the
original roots by the diameter costs at most
$C_{L,h}(1+b)^C\eta$ in their preliminary hit.
Complete the flat numerical sums over both ends
first, keeping the negative of the added
tails on this very mask. The sum of absolute
tail costs includes $C_{L,h}(1+b)^C e^{-c'_L b}$
by the remaining connected length. All these
bounds continue to hold with the extra powers
of the diameter for derivatives and position
moments. No such diameter factor is available
in the numerical sum that follows.

## 6. A two-leg estimate using exactly the available moment

Use the lifted translation kernel $k$ of inherited (5).
The sum with its first position fixed is equal in
norm to the average over all first positions by
the assumed signed translation invariance. Each
ordered pair of slots on each original support
occurs once in that average. For a short pair of
displacement $z$, $|z|_1\le8d_o(I)$ on the lift.
The volume divisor cancels the count of anchors.
Thus, with $J(z)$ the coefficients of the projected
symbol $(1-P_M)kP_M$ as in cancellation §1,
$$
 h^2\sum_{\substack{z\in\mathbb Z^4\\\mathrm{displacements}}}
               (1+|z|_1)^P\big(\|k(z)\|+\|J(z)\|\big)\le C_P\eta .  \tag{9}
$$
The band convolutions use their exponential decay
and submultiplicativity. There is no need of an
extra exponential in (9), since the aligned outputs
are subsequently restricted to a common box of
bounded cover. The zero value and first derivatives
of the **projected** input symbol give the two
moment cancellations of cancellation §2.

Consequently in inherited (5) the shift of the
second end can be replaced by
$$
           T_z-1-
              \sum_{\substack{\mu\\\mathrm{lattice\ axes}}}
                               z_\mu(T_{e_\mu}-1).                  \tag{10}
$$
Here $T_z f(x)=f(x+z)$ on fine sites, $e_\mu$ is
the unit step. For any fine shift $u$, take $j$
fine differences on the second end, $0\le j\le2$.
The sum of the two end norms multiplied together,
over first fine site $x$ and output displacement
$Y$, with weight $(1+|Y|_1)^P$, is at most
$$
               C_P L^{1-j}(1+|u|_1/L)^P .                          \tag{11}
$$
Indeed the reverse sum of the first is at most
$C L^{5/2}$ with any fixed coarse distance
moment about zero. The second forward sum from
$x+u$ with a corresponding moment about its
parent costs $C L^{-3/2-j}$ by kernels (3)
and its difference estimate. The two parents
differ by at most $4+|u|_1/L$ in one-norm.
This proves (11) including cell crossings.

If $|z|_1\le L$, telescope twice as in cancellation
(3). Each signed step subtracts its forward
difference at zero, with the backward step
evaluated at its new origin. At most $|z|_1^2$
second differences with shift at most $2L+2$
remain. By (11) they cost at most $C_P |z|_1^2/L$.
For $r=|z|_1>L$ use (10) without telescoping.
Its three contributions are bounded together by
$$
      C_P\{L(1+r/L)^P+L+r\}
            \le C'_P L^{-1}(1+r)^P,                               \tag{12}
$$
since $L^{1-P}\le L^{-1}$ and $r\le r^2/L$.
In particular the large-displacement bound
does not spend $P+2$ powers of the input.
Equations (9)–(12) give $C_P\eta/(h^2L)$
before restoring $h^2$. Periodization with the
product of winding signs is bounded by the
same absolute sum. The common path is used
only for $|Y|_\infty\le b$ after this estimate.
Its region and signed permutations cost $C_A$
as in inherited §4.

The leading contribution is therefore bounded
by $C_A\eta/L$. The errors from §§4–6 together
allow
$$
  \varepsilon_{L,h}(x)=C_{L,h}(1+b)^C
       \{g(1+S_y)^C+S_y^{-1}+e^{-c_L b}+e^{-c_L S_y^2}\}.
$$
Equation (2) makes this smaller than any
prescribed positive power of $L^{-1}$ after
the choices of $L,h$. In particular the
polynomial in $b$ never multiplies $L^{-1}$
in the leading constant. This proves the theorem.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
