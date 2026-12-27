# Calibration by separated probes for every product through dimension four

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **09ad1dfc25af16aac09c7ba55b032a1cfa9213dc**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Stencils §§3–4, (5)](overlap_dimension_four_stencils_dec27.md)
  **8b1d81a1c0ab3a65a4de21e7a34e29d429e23149**.
* [Planes §§1–3, (1)–(4)](overlap_dimension_four_planes_dec27.md)
  **979fba2686e3c288d1874050027cc99cd451dcd0**.
* [Flow §1, (2)](overlap_dimension_four_flow_dec27.md)
  **1aced2b0d770cb076a955e07a2a9d94aa9c2a93e**.
* [Comparison §§1–3, (1)–(5)](overlap_dimension_four_comparison_dec27.md)
  **059e53b25251c0012c822f718b9d97aac76d3d14**.
* [Inverse §§2–3, (3)–(6)](overlap_dimension_four_inverse_dec27.md)
  **61e94acd67b5cf80edba0475679ed38182c2cc8e**.
* [Null operators (1)–(12), Theorem 1 and Proposition 1](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Orders §§1–2, (1)–(4)](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.
* [Contacts §§1–4, (1)–(7)](overlap_full_action_contacts_dec26.md)
  **8bfeb1bac0f827d795692e19a75b7237e6197959**.
* [Reflection §5, (13)–(14)](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Separation §1, (1)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Tuning §§1–5, (1)–(9)](overlap_dimension_four_tuning_dec27.md)
  **1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
* [Numbers (1)–(7)](overlap_dimension_four_numbers_dec27.md)
  **8e8a8195463204d1f36d2e93d6d8deba526de73f**.
* [Volume §§1–6, (1)–(9)](overlap_dimension_four_volume_dec27.md)
  **3c92ee439af322716b14d5bf81bbfe63c4451c87**.
* [Sectors §§1–4, (1)–(7)](overlap_dimension_four_sectors_dec27.md)
  **70ea52c6917bcfa1e91eb9951500127561852a50**.
* [Calibration §§1–5, (1)–(10)](overlap_dimension_four_calibration_dec27.md)
  **005e1429218d42647c56bf88729d238c50d185de**.
* [Slab §§1–3, (1)–(5)](overlap_diagonal_density_slab_dec26.md)
  **3baf44b89977cfbce4ebb808ea7e96fdb85e9341**.
* [Fibers §§1–3, (1)–(6)](overlap_diagonal_density_fibers_dec26.md)
  **8b774d4f37e5013115ad45d2af33023fc6f9d25b**.
* [Evaluation §§1–4, (1)–(4)](overlap_joint_covariance_evaluation_dec27.md)
  **b05723c06ecd352845b0eed53e1d945ec387f16e**.
* [Batches §5](overlap_dimension_four_batches_dec27.md)
  **ba74552ecbb592d43686ca57ebbec53f13af80ee**.

## 1. A finite prescription at each degree

Use all $6+24+85$ independent columns
of Comparison. Write $Z$ for the common
completed product after any fixed admissible
change of Null operators Proposition 1
with unchanged singletons. Take the same
choice of limits as in Volume and Sectors.
Subtraction of fixed singleton means can
always be made on the outside, including
on their sublists. Use the actual means
in this construction.

For $M=M_{0,q}=a_0/a_q$ let $S_q$ be the
separated product of the same single fields
with the one factor per surviving pair of
Separation (1). It has constant term one.
As in Calibration, we seek
$$
             Z_q[\eta]=e^{D_q[\eta]} S_q[\Psi_q(\eta)],
         \qquad (\Psi_q)_1=1,\qquad (D_q)_1=0 .                    \tag{1}
$$
Here the subscript one denotes source
degree one and $1$ in the vector equation
denotes the identity map. Use the ordered
source algebra of Comparison. In applying
(1) take the indicated block derivatives
before the pair factors. The numerical
exponent is outside those factors.
For a multiple block $A$ use its top
$$
           w_A=4+\sum_{\substack{i\in A\\\mathrm{positions}}}
                                      (\Delta_i-4)
$$
with $\Delta_i$ the dimension of its input
column. Write its vector and number in the
normal coordinates of Planes (3).

**Theorem.** For every fixed finite degree
one can choose (1) by a finite set of
readings of $Z$ independent of $q$, and
readings of separated single fields at $q$.
The field coordinates of every multiple
block can be required to lie in the
complements of Planes §1. For a coefficient
of a field of dimension $w$ with $k$ profile
derivatives, counting also its tangential
derivatives, or of a number with $w=0$,
we have
$$
 \begin{aligned}
       w+k&\le w_A,\\
       |\text{coefficient}|&\le C_\epsilon M^{w_A-w-k+\epsilon}.
 \end{aligned}                                                       \tag{2}
$$
For every $0<\epsilon<1/8$ and fixed
compact box the error on a joint test
$\Phi$ satisfies
$$
        \boxed{\displaystyle
        |(Z_q-Z)_A(\Phi)|\le
                  C_{\epsilon,A}M^{-1/8+\epsilon}\|\Phi\|_{C^r}} .   \tag{3}
$$
Here $r$ is finite and may depend on the
list. The same rate applies in Sectors
(1), (4)–(7) with the norms there, with
a factor per difference for separated
groups. In particular one can take any
fixed number of stress tensors of the
same prescription, with all the currents
and bilinears. There is no uniform bound
in source degree. When no top-four input
is needed the sharper rate of Calibration
(10) is available.

The tests can be chosen once and for
all on each finite list of types, with
the same rule on a sublist irrespective
of containing lists. The procedure will
use only the chosen target data and the
fixed off-diagonal hierarchy. It will
not require a choice among possible
limit points of auxiliary coefficients
at fixed $q$.

## 2. Why a projection by itself does not suffice

Begin with any limiting choice of the
coefficients in Volume §6, giving a pair
of maps of the form (1) without the
complement condition. This gives (2)
and (3) without the positive loss in (3)
by Tuning, Numbers, Volume and Sectors.
For a fixed admissible change of the
target precompose that whole expression
with the fixed source map and multiply by
the fixed external exponential. Use the
same change on the exact functional.
Every test so produced is independent of
$q$. These operations give (2) again,
as follows. When the fixed map is applied
on a partition with field outputs of
dimensions $\Delta'_B$ and $k_B$ derivatives,
a further coefficient acting on that list
with dimension $w$ and $k'$ derivatives
has exponent before losses at most
$$
       4+\sum_{\substack{B\\\mathrm{field\ blocks}}}
                (\Delta'_B-4)-w-k'
             \le w_A-w-k'-\sum_{\substack{B\\\mathrm{field\ blocks}}}k_B .
                                                                    \tag{4}
$$
This is for one coefficient, where the
blocks partition $A$. The other numerical
terms are additive in the exponent, or
are disjoint in the full product.
Equation (4) uses Stencils (5), including
all profile derivatives on grouped inputs.
It applies also to a further numerical
term. This proves the assertion for a
fixed admissible change.

Write the current pair of maps as
$\Psi,D$ and the corresponding approximation
as $Y$. On a multiple block the only
direction in Planes (3) which can be null
is the order-zero normal jet of an all
dimension-four list. Let $v_A$ denote its
coefficient in the full even space
$\mathcal V$ of Planes (1). A component
at weight three without a derivative can
have size $C_\epsilon M^{1+\epsilon}$.
However the projection $\pi$ onto
$\mathcal N_2$ along $\mathcal U_4$ in
the limiting space gives
$$
             n_A=\pi v_A=\pi(v_A)_4,\qquad
             |n_A|\le C_\epsilon M^\epsilon .                     \tag{5}
$$
Indeed all the weight-three and first
profile derivative coordinates lie in
the complement by Planes (1), and (2)
holds at $w=4,k=0$. On the other blocks
take $n_A=0$. A null direction can
contain an independent column and a
derivative of a lower field. Its separated
identity on a differentiated test need
not hold when the derivative was taken
**before** multiplication by a cutoff.
One cannot just remove $n_A$ inside $S_q$.

## 3. Precomposing with a symmetry of the exact product

For each such null direction $n$ and
profile $f$ use the identity with the
actual means of Null operators (4), (12)
for the target $Z$:
$$
       (\partial_{\xi_{n,f}}-\partial_{X_{n,f}})Z
                                       = b_{n,f} Z .               \tag{6}
$$
Here $\xi$ is the single source direction,
$X$ its field contacts beginning at degree
one, and $b$ its numerical contacts including
$\nu(n)\int f$ at degree zero. They are
linear in $n,f$, with weight bounds as in
that theorem. Use one fixed linear choice
on a basis. In particular their coefficients
are independent of $q$. All output fields
still have dimension at most four.
The identity holds beside every separated
exterior. A fixed change on the exterior
simply gives a sum of such words.

For clarity, this last identity holds as
an identity of the slab operators on the
active supports, including fixed other
groups a positive distance away. Pair
their difference between separated word
vectors on the two exterior sides of
the slab. The pairing vanishes by (6)
on this exterior, with products also
allowed in the other groups. These vectors
are dense on both sides by Slab §1.
Every term is bounded with the indicated
margins by Slab. Thus the operator is
zero. Fibers (2)–(3) and Sectors §2
transfer this equality to the simultaneous
sectors, also with both heat margins.
Joint evaluation commutes with its finite
local terms by Evaluation (2)–(3).
This uses (6) only for the completed target.

Work in increasing degrees $l\ge2$.
Fix $n_A$ by (5) on all degree-$l$ blocks
at the beginning of this step. Write
$f_A$ for the product of the profiles
of the block at the same point with
their variables in order. As in Flow (2)
the column indices are in $n_A$. Starting
at the identity and zero respectively,
solve for a source map $\Sigma$ and a
number $s$ with parameter $0\le t\le1$:
$$
 \begin{aligned}
     \dot\Sigma(t)&=\sum_{\substack{|A|=l\\\mathrm{source\ blocks}}}
        \left(-\xi_{n_A,f_A}+X_{n_A,f_A}[\Sigma(t)]\right),\\
     \dot s(t)&=\sum_{\substack{|A|=l\\\mathrm{source\ blocks}}}
                                   b_{n_A,f_A}[\Sigma(t)] .
 \end{aligned}                                                       \tag{7}
$$
For a given degree the right sides use
only lower degrees, since $f_A$ consumes
$l$ positions. The solution is polynomial
at every fixed degree, obeys (4) for the
allowed weights, and every coefficient
of these **precomposing** maps costs
$C_\epsilon M^\epsilon$ for every
$\epsilon>0$. This follows inductively
by (5), using smaller losses for finitely
many factors. The degree-$l$ change of
the vector is exactly $-\xi_{n_A,f_A}$.
No arbitrary test values enter (7).

By (6) differentiation gives zero for
$e^{s(t)}Z[\Sigma(t)]$. Replace the
approximation at this step by
$$
 \begin{aligned}
      Y_{\rm new}&=e^{s(1)}Y[\Sigma(1)],\\
      \Psi_{\rm new}&=\Psi\circ\Sigma(1),\qquad
      D_{\rm new}=s(1)+D\circ\Sigma(1),\\
      Y_{\rm new}-Z&=e^{s(1)}(Y-Z)[\Sigma(1)] .
 \end{aligned}                                                       \tag{8}
$$
Thus at degree $l$ the null direction
has been removed from the vector, since
the linear part of $\Psi$ is the identity.
The number changes by the actual mean
at this degree. Lower degrees are
unchanged. All the coefficients of the
new maps satisfy (2) by (4), (5) and (7).
The last line of (8) gives (3) using only
the losses on the precomposing maps and
on the previous **whole difference**.
Take these losses sufficiently small at
each of the finitely many steps for the
desired final $\epsilon$. No power of a
weight-three coefficient of $\Psi$ has
multiplied an approximation error.

On several separated groups (8) factors
over the groups in the ordered source
algebra, since all local changes across
a gap vanish. For a group without a
difference use the target plus its
difference to keep a uniform bound.
For $h$ differences expand (8) on each
of them and use the original $h$-group
estimate before multiplying the indicated
coefficients. This gives one factor
$M^{-1/8+\epsilon}$ per difference.
For later use the same argument can
include fixed separated unchanged
polynomial groups of any dimension.
Substituting all the way to the required
degree gives a reference pair in (1)
obeying (2)–(3) with every multiple
field output in the specified complements.

## 4. Determination from the physical tests

We now give a rule not using (7) or any
unknown maps as data. Start with the
identity singletons in (1) and zero
singleton number. Work upwards in block
size. With all proper terms known, set
the multiple block $A$ itself to zero
in both maps in (1). On this list let
$Y_{<A}$ be the resulting expression,
including products with all its proper
numerical terms. For the probes of
Planes §3 use a fixed list of tests of
the form
$$
        \Phi(x,u)=g(x)\frac{u^\beta}{\beta!}\chi(u),
$$
with $\chi$ equal to one near zero,
$x$ the barycenter and $u$ independent
differences as in that section. Use the
identity and exterior words of mutually
separated low singletons. Take the
testing matrix $P$ of Planes on the
uncentered field and number coordinates,
with the indicated parity and top.
For one ordered choice of input columns
set
$$
        \boxed{\displaystyle
        \text{column on }A=P^{-1}
                       \big((Z-Y_{<A})_A\text{ on the probes}\big).} \tag{9}
$$
An empty space requires no test.
The evaluation with the exterior is the
expectation of the joint insertion, with
the exterior unchanged. All cross
multipliers in the probe calculation
are one for large $q$, and all diagonal
terms across the exterior gap vanish.
In particular the column arising from
a single vector block on $A$ in (1) is
exactly its tested singleton in $P$.
A single numerical block on $A$ gives
the corresponding number times the
exterior reading. Neither can occur
with another nonempty block on $A$.
All other terms are already in $Y_{<A}$.
Use physical word order for (9), converting
the coefficient of the ordered sources
as in Stencils §3. A derivative along
the common point is in the field coordinate
and differentiates the whole diagonal
profile. For an integrated number its
integral is zero. No derivative on a
pair multiplier is part of $P$.

Choose these solutions on ordered bases
and extend multilinearly. Impose graded
permutations by averaging the transported
solutions, including transformation of
the jet coordinates. One can also impose
reflection and signed spin symmetries
when the reference prescription and the
chosen complements respect them and the
cutoff is radial. Use conjugation, order
reversal and the signs of Reflection
(13)–(14) on the adjoint. In all cases
this is a finite real-linear average
of coefficient maps. As in Calibration
§3 the resulting condition is the
average of the transported solutions.
An unaveraged probe equality need not
hold following an average.

We verify (9) by successive adjustments
of the reference pair from §3. Suppose
its blocks through degree $l-1$ already
agree with the prescribed solutions,
including all imposed symmetries. This
holds at $l=2$. On a block $A$ of size
$l$ the difference of the unaveraged
answer (9) and the current reference
column is $P^{-1}$ times the tested
difference of $Z$ and the **whole**
reference approximation. Thus (3) gives
the coordinate bound
$$
       |\text{difference on }A|
                       \le C_{\epsilon,A} M^{-1/8+\epsilon}.         \tag{10}
$$
Each transported reference approximation
has the same error bound against $Z$
and the same proper maps, by the imposed
symmetries. Its multiple coefficients
are in the complements. For permutations
use the barycenter, so differences transform
among themselves. Testing the transported
reference against (9) gives (10) for it
as well. Transporting back, or averaging
these inequalities, proves (10) for the
averaged solution relative to the original
reference.

Let $V_l,d_l$ consist of these small
differences, new minus reference, in
vector and number coordinates at degree
$l$. Precompose the whole current
reference by $1+V_l$ and multiply by
$e^{d_l}$. The new maps are
$$
           \Psi\circ(1+V_l),\qquad
                       d_l+D\circ(1+V_l).                           \tag{11}
$$
They give the desired changes at degree
$l$ since $\Psi_1=1$, $D_1=0$. This retains
all complement conditions at larger
degrees as well. In fact the weight-four
output of a composite can only come
from a weight-four output on inputs
all of weight four, with no profile
derivative at either stage. Its projection
to $V_4$ therefore lies in the chosen
complement of the projection of the
nulls there, by the outer map when it
is nonlinear, and by $V_l$ when the
outer map is the identity. All lower
terms belong to the complement by
Planes (1). This also covers the
tangential terms created in passing
back to the barycenter coordinates.
Equation (2) follows from (4) because
the new precomposing maps are bounded.

For (3) the change of the whole expression
in (11) is a sum with at least one
coefficient of $V_l$ or $d_l$ in every
term, acting on a uniformly bounded
current approximation on a shorter list.
Its norm follows from (10), the previous
(3) and the target bound. In particular
the other coefficients of the bare
separated expression have not been
estimated against (10). For several
group differences, expand each adjusted
difference as the previous difference
plus this change. In a change use its
own (10) and retain the previous
approximation on its reduced group.
Use the previous mixed bound on every
other group difference in that term.
This proves the same powers also for
all the separated group estimates.
Equations (9)–(11) finish the induction.
Thus the auxiliary reference coefficients
are absent from the answer.

## 5. Scope of the estimates

All local terms in (7), (8), (11) and
the fixed changes in §2 act on the
original tests before (1) is expanded.
For a joint test these actions use only
a fixed number of derivatives, linear
diagonal restrictions and compact
integrals. This gives a fixed finite
loss of test order. Smooth tensor density
extends the coefficient calculations
with the same signs. In a slab the
supports stay within the original
margins. Apply Sectors (1), (4) and
(6)–(7) to the whole differences in
(8) and (11), using §3 for equality
of the two target values. For the
translated estimate of Sectors (5)
one can first work on tensor tests
in translates of the fixed cubes.
A block across the fixed gaps in
Sectors §3 vanishes and the maps
factor. Telescope over these groups
as there, using the just proved bounds
on their slabs. Equivalently a nonzero
block on such tensor tests has intersecting
profile supports, so restriction and
integration cost uniform constants
independent of the translates. The
partition sum of Sectors §3 gives the
same weight $(1+|y|)^{4p+2}$ for $p$
original positions, after increasing
the finite derivative order.

For $m\ge2$ independent dimension-four
inputs alone the number of rows required
in (9) before symmetries is
$$
             75+24(m-1)+\binom{4m}{4} .
$$
These are the order-zero fields, first
normal derivatives of the six bilinears,
and integrated normal jets through order
four, respectively, as in Comparison §4.
For two inputs there are $169$ rows.
For three there are $618$. On adding
$j$ odd low fields and $b$ bilinears
the top becomes $4-j/2-b$. The dimension
of the normal variable uses **all**
positions. An odd total parity has no
numerical coordinate. The dependence on
the number of stress positions remains
even when the top is unchanged.

This determination uses fixed readings
of the desired completed products.
The separated hierarchy alone would
not fix the prescription. No microscopic
identification of a null column with
an unmodified gauge or fermionic
variation follows from the projection
in §3. The construction uses the common
pair radius of Separation and does not
assume a factorization of the ordered
multipliers of Batches into that form.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
