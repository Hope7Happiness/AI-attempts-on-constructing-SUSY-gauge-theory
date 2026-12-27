# Simultaneous current replacements in the entire observed coefficient measure

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E16.2 and E10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **582df21a962a89f8a95016fd88bd8cb62a525944**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
ordered substitution with shared draws. Assume the
November estimates of §§7–16 and 118–120 used in the
cited adjoint inputs. Use the selected massless SU(2)
adjoint Majorana overlap, periodic fundamental links,
spin antiperiodic on all four axes, zero angle, trivial
imposed center, all saturations and one original vacuum
denominator. Take the cutoff limit at fixed period before
the selected period limit in the same physical units.

* [Current generation (1)–(11)](overlap_original_current_generation_dec27.md)
  **45c85c32ba057f1bd0a1e7540d0cdb6a89bf64a1**.
* [Regulator parts (6)–(11), Theorem 3](overlap_schedule_regulator_parts_dec27.md)
  **c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
* [Generation §§2–6, §8](overlap_schedule_generation_dec26.md)
  **702d2bc52d65bc6a58f90f4540b00a5fa5a1c3b1**.
* [Short distance §§1–4](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Columns (4)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Arrays (1)–(5)](overlap_diagonal_density_arrays_dec26.md)
  **4dace7fba8eb17b58343330b2ca7e011e584a432**.
* [Norm (1)–(7)](overlap_diagonal_density_norm_dec26.md)
  **9aa07406d81c0526053dc4e3a9777ad3fe560c8b**.
* [Local density (1)–(4)](overlap_diagonal_density_local_dec26.md)
  **35515869cc1bde938293cc00fcd9a11ad9090df2**.
* [Reflection §§4–5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Limits (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Translations (1)–(10)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Fixed limit §§1–5, (1)](overlap_joint_schedule_limits_dec26.md)
  **61cffc261002b5877ff8a6035100c614e8fbff8b**.
* [Joint volume (1)–(4)](overlap_joint_schedule_volume_dec26.md)
  **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
* [Evaluation (1)–(4)](overlap_joint_covariance_evaluation_dec27.md)
  **b05723c06ecd352845b0eed53e1d945ec387f16e**.

## 1. A replacement inside the fixed-level output

Use the two replacements of Current generation
§§1–4, through (10). Fix a sufficiently large
selected physical period $d$ with both reference
projections nonzero in each channel, as in
Regulator parts Theorem 3(b), and a level $s$
to be observed. For a word
$A$ let $\mathcal H_{s,N}(A)$ be the normalized
exterior coefficient density of Limits (1) at
cutoff $N$. It contains the full ket and all
pending scalar subtractions. Write $\nu_s(A)$
for its cutoff limit as a measure on the history
from $s$ to zero, with the full output, in Fixed
limit §4. For the physical polynomial entries we
use the corrected singletons and completed
products of Translations. Their limiting marginal
is the same at the microscopic and retained starts by
Reflection (12) and Fixed limit. In this note
the auxiliary rows on the resulting measure
are centered. Raw auxiliary measurements in
the original integral require a further comparison.

Use finitely many compact regions of positive
mutual distances on the torus in a common lift. In region $i$
take one field of weight $w_i=3$ or $7/2$,
with physical vector $v_i$ and profile $f_i$.
Denote its difference from the indicated
replacement by $R_i(f_i)$, with original sign
positive. This difference includes numbers,
the sum over roots, and all choices made at
the **one** interior level $q_i$ for that
replacement. A surviving bilinear at the
second weight is at this step an actual
single field. Use an exterior $W$ consisting
of any fixed completed polynomial product in
a compact region at positive distance from
these regions, or the identity. No distances
are required within $W$ or between the
observations and the fields.

There is a common choice of the replacement
maps independent of $W$, $s$, the observations
and the other positions. With $M_i=M_{0,q_i}$
of Generation, at the cutoff limit
$$
 \boxed{\displaystyle
 \left\|\nu_s\left(
    \left(\prod_{\substack{i\\\mathrm{ordered\ regions}}}
                        R_i(f_i)\right) W\right)\right\|_{\rm TV}
       \le C_{s,d,W}
         \prod_{\substack{i\\\mathrm{regions}}}
              M_i^{-4/5}|v_i|\,\|f_i\|_{C^{\mathsf r}} .}           \tag{1}
$$
The norm is total variation with the output
Hilbert norm. Take the $q_i$ sufficiently large and interior
above the fixed threshold $l_0\ge s$ of §2.
They may coincide or differ.
Here and below $\mathsf r$ is a sufficiently
large fixed order. For compact local tests of
the auxiliary history there is a version with
constant independent of $d$ in §4. This will
apply also after the selected period limit.
All estimates are for fixed degrees, compact
supports and fixed positive gaps.

## 2. Products of thin remainders

First use the exponent of Products, before the
translation change. By the linear operations of
Current generation §§3–4, each difference in
(1) is a sum over at most $C M_i^4$ roots. At
one root it is a fixed finite sum of the
following remainders, with absolute coefficients
bounded by
$$
        C P_{q_i}^C M_i^{w_i-4+\epsilon}|v_i|
                                  \|f_i\|_{C^{\mathsf r}} .         \tag{2}
$$
Here $\epsilon=1/100$. Normalize the shapes in
their finite smooth norms when using this bound.
The remainders are the tuned pair of Current
generation (8) and the tuned singleton of its
§4. Use the full singleton subtractions and
retain the actual within-group numbers
of (6) below.
All input estimates concern the bounded
thin coordinates (6) there. In particular a
component of $J$ is converted back to the
actual input of (6) **before** using a norm.

It suffices to treat any one assignment of
these remainders $X_i$ at the roots. At a
cutoff first use the tuning of Generation
Lemmas 3–4 at that cutoff, including its
finite matrices of Short distance. In the
filled torus of Limits §3 place at most a
fixed number of groups per cell. A shrinking
group is one $X_i$, and an ordinary group is
a completed exterior word. Groups in a cell
are at fixed positive gaps. Require the same
margins from the cell faces. We can choose
the cell for any fixed local list once $d$
is sufficiently large. For a single fixed
period with no cell argument use the same
bounds on just the indicated groups, with
their periodic gaps.

For a nonempty subset $I$ of one shrinking
group let $\theta_I$ be the exponents of
Generation §5, with full exponent
$\theta_i=w_i+1-3\epsilon$ for a pair and
$w_i+1-\epsilon$ for a singleton. Use the
weight on level $l$
$$
 \Omega'_l(I)=
 \begin{cases}
    \rho_i^{|I|} M_{\max(l,l_0),q_i}^{\theta_I-\epsilon/2},
                                                 & l<q_i,\\
    (\rho_i M_{q_i,l}^{-B-1})^{|I|},              & l\ge q_i .
 \end{cases}                                                        \tag{3}
$$
Here $l_0\ge s$ is fixed before the $q_i$,
$B$ exceeds all the fixed upper growth
exponents of Short distance Lemma 1, and
$\rho_i=c_* P_{q_i}^{-C'}$. We multiply (3)
over incident groups and use $r_l$ of Limits
(2) on each ordinary label, with its $p$
large enough for the exterior. Products of
weights dominate that of any disjoint union
by Generation (15). Each input occurrence
of a correction carries all the original
labels it replaces. This is the substitution
of Arrays §2. In particular a pair field
has a single occurrence with two variables.

For clarity the per-root estimates are as
follows. Let $g_l,h_l$ be the sums of absolute
weighted costs inside the root supremum,
within one group and across groups respectively.
One may first take the same patterns with the
same $q_i$ in every cell. For $g_l$ sum over
the finitely many shrinking patterns in one
cell. For each, before moving the root at
$q_i$ use Short distance Lemma 1, after the
move use Generation (16). The move changes
the location and frame of a summand in the
evaluated array. Its value in the full output
is unchanged. Indeed at $q_i$ add the common
root to its support for the estimate, keeping
its original arguments, predicates and
exclusions. The identity on the sum of
placements holds before the next substitution,
by Columns §1 and Generation §3. Transport
the slots back when evaluating in the
original frame. No pending subtraction is
recomputed. Ordinary placement is kept on
all terms already meeting other groups.
A mixed use of a moved term takes its actual
support as well as its new root. Above $q_i$
spare cover sums over possible cells at a
root, and below it the number of possible
cells of the ancestor is bounded, as in Norm
§2. Thus, with $\delta=1/(40p)$,
$$
 \begin{aligned}
 g_l\le{}& C r_* M_{0,l}^{-2\delta}
      +C\sum_{\substack{i\\\mathrm{shrinking\ patterns}}}
          \rho_i P_{q_i}^C
          \begin{cases}
           M_{\max(l,l_0),q_i}^{-\epsilon/2},& l<q_i,\\
           M_{q_i,l}^{-1/2},& l\ge q_i .
          \end{cases}                                              \tag{4}
 \end{aligned}
$$
At $q_i$ both placements have the displayed
bound. Since $p_l\le P_{q_i}$ below $q_i$
and $p_l\le C P_{q_i}M_{q_i,l}^{1/4}$ above,
the scale polynomials of Products obey
$p_l g_{l+1}\le C(r_*+c_*)$ for large enough
fixed $C'$. Here use also
$p_l\le C_\delta M_{0,l}^{\delta}$ for the
ordinary contribution.

There are no initial terms across groups.
An entry on $m\ge2$ groups has cover at least
$c_0(m-1)M_{0,l}^{19/20}$ for $l\ge l_0$ by
Products (10). Each occurrence still sees a
point of its group, including a correcting
profile in a fixed enlargement of the
shrinking ball. Across one step the ratio
of weights costs at most $L^{C m}$ for
$L=L_{l+1}$, including any number of crossings
$l=q_i-1$, since the number of labels per
group is bounded. Hence Norm (5) applies
unchanged. Choose $l_0$ to pay
$M_{l_0,l+1}^{C m}$ and the linear factor
$4(1+C_j L)(1+p_l)$ by
$\exp(c_0(m-1)M_{0,l}^{19/20})$, where
$j=J_{l+1}$. By (4), taking $r_*,c_*$ small
gives the condition $p_l(g_{l+1}+h_{l+1})\le1/2$
and the descending bound
$$
       h_l\le C(r_*+c_*) e^{-c_0 M_{0,l}^{19/20}}
                             \qquad(l\ge l_0).                      \tag{5}
$$
For $l<l_0$ the weights are constant and
finitely many steps only change the constant.
These estimates use the spare output cover
of Limits §3.

## 3. The pending numbers and the full output

Stop at $s$. For a subset within one shrinking
group write $H_s(I)$ for the number remaining
in the exponent including all starting numbers,
and $W_l(I)$ for the **full signed** scalar added
in the step from $l+1$ to $l$. Then
$$
          H_s(I)=H_0(I)-
                \sum_{\substack{0\le l<s\\\mathrm{steps}}} W_l(I),
          \qquad H_0(I)=0 .                                        \tag{6}
$$
The last equality is the tuned scalar cancellation
for these groups, including on proper subsets.
This is an identity of coefficients in the
exponent. For example for a pair the scalar
removed is the sum across levels with the
prescribed sign, not the expectation of the
pair times any exterior. At a singleton the
original full subtraction is kept. As in Norm §1, remove the **actual**
remaining number after placement for each
nonempty subset, even if a singleton already
had its full initial scalar subtraction. A
zero remaining number requires no action.
This formulation needs no identity between
the distributions of numerical records before
and after the move. At fixed $q_i$ the remaining
number is bounded by the proof of Norm §1.
For a singleton this follows also by summing
the finitely many pending steps below $q_i$
with the fixed-level bounds there. An extra
number on a bilinear input of the second
replacement contributes a lone current in the
physical expression. On a bilinear being
replaced it contributes a number. These are
allowed outputs in Current generation §1.
Numerical changes in the exponent do not
alter the nonscalar tuning or any of the
inverses there.

In the finitely many steps in (6) the ratio
to the level-zero weights is one. The linear
scalar on the weighted inputs and the
nonlinear absolute sum are bounded by (4)
and submultiplicativity, with a fixed cost
per group by the one-root estimate of
Generation (4). This proves a bound independent
of $q_i$ for the **weighted** number at the
stop. For ordinary groups use the pending
subtractions of Limits §3. For a mixed scalar
at $l\ge l_0$ restoring all level-zero weights
costs at most $M_{l_0,l+1}^{C m}$. This follows
also when some $q_i$ lie between these levels,
by multiplying the step ratios. The choice
following (4) pays this cost as in Norm §3.
The total mixed cost is at most $C d^4$ by
the summable series in Limits §3.

Let $M_{\rm c}=d/\ell$ count cells on an axis,
and $V_s=(d/a_s)^4$ count level-$s$ sites.
Use Limits (6) with the weights still on
the labels. There the regular exponential,
absolute packing and unmarked factor with
its single inverse vacuum cost at most
$\exp(Cd^4+C_sV_s)$. This estimate precedes
evaluation against any output bra, including
for an odd coefficient. For a fixed coefficient,
the product of the level-zero weights on any
partition dominates the weight on its union.
Thus removing them on one copy per cell of
the indicated list gives the essential
supremum bound
$$
 \left(C_s
    \prod_{\substack{i\\\mathrm{shrinking\ groups\ in\ a\ cell}}}
        P_{q_i}^C M_i^{-\theta_i+\epsilon/2}\right)^{M_{\rm c}^4}.
                                                                    \tag{7}
$$
The ordinary costs and the fixed factors from
$l_0$ are included. The estimate also holds
with the corresponding factors for any
sublists in the ordinary groups. With no
filling use the same proof at fixed period,
retaining $C_{s,d}$ and the product once.
The later conditional draws and substitutions
on the output have bounded norm at fixed
$s,d$ as in Fixed limit §4. They give the
same order in total variation.

For fixed levels $q_i$ pass to common limits
of the finitely many auxiliary matrices,
vectors and numbers as in Norm §4. These
are bounded for fixed $q_i$ by Current
generation §§3–4 and Short distance (4).
For the two input lines of the current use
their coefficients on the selected period
and then their four-space limits. The two
projections at the reference are nonzero
for every sufficiently large selected period
by Regulator parts Theorem 3. The conversion
to a fixed level is invertible. The matrices
in the thin coordinates have the uniform
bounds of Current generation (6)–(7).
No uniform bound on the conversion from the
trace component to the second input of (1)
there as $q_i$ grows is required.

To take a common choice on all profiles, use
that only the singleton tuning depends on
the variable shape in (2). Its coefficients
are linear and bounded in a fixed $C^r$ norm
at each fixed level by Generation Lemma 3
and the proof of (16) there, with all other
profiles fixed. This also holds for any
one-position scalar bookkeeping from Norm
§4 by the finite-level bounds there. Select
on a countable dense set on each rescaled
compact and extend by that bound. There
are countably many levels, cells, basis
vectors and selected periods. Take the
cutoff choices first and then the period
choices. Correct by Translations (5)–(7)
as in Current generation §4 with **exact**
numerical coefficients at each fixed
resolution. For the exterior this uses
bounded combinations of ordinary sublists.
For a shrinking difference it reexpresses
the same difference and introduces only
numbers or single currents in addition
to the indicated pairs. There is no
diagonal joining two regions. For each
fixed resolution the resulting expressions
are finite combinations of fixed products.
Their output measures converge by Limits (1)
and Fixed limit (1). This argument makes
no strong convergence claim on a varying
output space in the period limit.

Use the one-copy version of (7) and sum
(2) over the cells of each profile. Each
difference contributes at most
$$
   C P_{q_i}^C M_i^{4+w_i-4+\epsilon-w_i-1+7\epsilon/2}
               \le C' M_i^{-4/5}
$$
times its profile and vector norms. This is
(1). Constants in (1) are bounded by fixed
smooth seminorms on each exterior list by
the proof for ordinary groups.

## 4. Local auxiliary tests and several replacements

Take a bounded observation $Y$ in one cell
with the level-$s$ read margins of Limits §3.
It may overlap every shrinking group. Use the
centered output on the actual shared history.
For a gauge-invariant observation of definite
parity the filled estimate (7) gives Limits
(7) with the displayed additional factors.
Indeed the observation majorants integrate
as a product of the $L^1$ norms against the
disjoint reference probabilities. Send the
cutoff to its limit at fixed resolutions.
Reflection transports the actual root choices
and their numbers as in Norm §4. The chessboard
argument of Limits §4 with one nonempty
cell now extracts the $1/M_{\rm c}^4$ power.
For a reflected norm put the word and its
reflection in two adjacent cells and take
the square root. This use of reflection
requires the stated half-space margins.
For a general local observation in the
one-cell integral first transfer every earlier
read on the same history to $s$, then average
over site rotations there and split by parity,
as in Joint volume §3. For
the scalar evaluation one obtains, in the
notation $\|\cdot\|_*$ there,
$$
 \left|\omega_d\left(
      \left(\prod_{\substack{i\\\mathrm{ordered\ regions}}}
                             R_i(f_i)\right) W Y\right)\right|
   \le C_{s,W}\|Y\|_*
          \prod_{\substack{i\\\mathrm{regions}}}
              M_i^{-4/5}|v_i|\|f_i\|_{C^{\mathsf r}} .             \tag{8}
$$
The constant is independent of large selected
$d$. At fixed resolutions the finite combination
passes to Joint volume (3), preserving the bound.
For a measured coordinate list one may integrate
(8) with its **whole** measured coefficient
measure at any fixed graph under Fixed limit (1).
Use the original permutation sign in that
formula. The constants acquire just the row and
graph bounds of Joint volume (2).

Expand a product of replacements as the product
of the original fields minus their respective
differences. The empty difference set gives
the target. Every other set is estimated by
(1) or (8) with the remaining original fields
in $W$. Hence simultaneous replacement on a
separated list costs at most
$$
              C\sum_{\substack{i\\\mathrm{replaced\ positions}}}
                                 M_i^{-4/5}                         \tag{9}
$$
on unit profiles, with the appropriate exterior
and observation bounds. No estimate of a
growing individual approximant by an absolute
sum of its coefficients enters (9).

For joint profiles in a compact part of the
separated configuration space use finitely
many product boxes preserving every required
gap and a smooth partition of unity. The
replacement maps act on individual positions.
At fixed levels they are linear combinations
of bounded profile functionals on the cells
and fixed outputs, hence they act continuously
on the joint test and give the same result
on different such expansions. For a replaced
position the output depends only on the
values in cells meeting its support, with
support enlargement at most $C a_{q_i}$.
One can therefore use the same global maps
in all boxes once $q_i$ are large. For $p$
positions, after increasing $\mathsf r$ for
the fixed exterior, take
$(\mathsf r+4)p+2$ derivatives on each
compact joint box. The localized Fourier
series costs at most
$C(1+|n|)^{p\mathsf r}$ per mode before its
coefficient, for $n\in\mathbb Z^{4p}$.
Integration by parts as in Local density §2
gives summable majorant
$C(1+|n|)^{-4p-2}$. This proves (9) on joint
tests with that norm. With a shared graph
parameter take the supremum norm before
summation as in Evaluation (1)–(2).

The constants in (9) can depend on the fixed
separation of the surviving positions. The
claim does not permit those positions to
approach on the scale of their replacement
pairs. Within an exterior product arbitrary
coincidences were allowed from the start.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
