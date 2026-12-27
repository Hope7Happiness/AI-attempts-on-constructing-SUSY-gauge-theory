# Microscopic clover rows with retained polynomial spectators of any dimension

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2, E10.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **1d1eaf01bf67ee5abf4c7a6336719b900d250c79**.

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

* [Matrix (1)–(7)](overlap_original_current_matrix_dec27.md)
  **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
* [Matching (1)–(7)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Paired §1](overlap_microscopic_marks_paired_dec26.md)
  **ab01574607e252b655977924dda45d43c00c6ace**.
* [Block (1)–(4)](overlap_microscopic_marks_block_dec26.md)
  **c59bd402aae03b0d063e9504350be1bb5e587fdd**.
* [Birth §§1–2](overlap_division_birth_dec25.md)
  **170603305e81144c98941902622042c53fb9ad61**.
* [Fixed marks §§1–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Products (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Columns (4)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Reflection §§4–5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Limits (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Translations (1)–(10)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Sewing (1)–(4)](overlap_joint_schedule_sewing_dec26.md)
  **599d8226d8e7f5990d673531c3631825515b9c8b**.
* [Contacts (1)–(4)](overlap_joint_schedule_contacts_dec26.md)
  **24bc7c181e95df09246f538a18e4f703027665f6**.
* [Fixed limit §§1–5, (1)](overlap_joint_schedule_limits_dec26.md)
  **61cffc261002b5877ff8a6035100c614e8fbff8b**.
* [Joint volume (1)–(4)](overlap_joint_schedule_volume_dec26.md)
  **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
* [Output (1)–(9)](overlap_original_current_output_dec27.md)
  **147d23e999d9203fc71e0d7b3c264754b653770a**.

## 1. Different starts in one polynomial product

Use the massless fit and the units of Products,
including its ordered inverse matrices. Fix a
period $d$, an observation level $s$, and finitely
many groups of compactly smeared physical
polynomial fields. Assume positive periodic gaps
between groups. Within a group keep all
coincidences and subtractions. At cutoff $N$
choose a common intermediate level $t$ with
$s<t<N$, above the references needed below.
Give each whole group either the original start
$N$ or the retained start $t$. Take $t$ large
enough for the fixed gaps and types. For the
last scalar correction use the microscopic
change of Translations (5) also at the retained
start, as in Sewing §4. This change factors
over the groups by diagonal support. Keep the
actual ordered variables of the whole list.

For this insertion write $\mathcal H_s^{\rm mix}$
for the normalized density at $s$ with its entire
output ket. With $\mathcal H_{s,N}$ the one
using start $N$ everywhere, we claim
$$
 \boxed{\displaystyle
 \|\mathcal H_s^{\rm mix}-\mathcal H_{s,N}\|_\infty
             \le C_{s,d} M_{s,t-1}^{-1/20}.}                       \tag{1}
$$
Here $M_{l,r}=a_l/a_r$ in mesh spacings. Constants
include the lists, vector bounds, gaps and fixed
compact profile seminorms. There is no claim
on a gap closing simultaneously with $a_t$
in this estimate. This extends the two choices
in Limits (1) to a separate choice on each
group. In particular the constant is independent
of $N,t$ above the thresholds.

## 2. Inserting on the incoming marked ket

Up to level $t$ integrate only the original
groups. Take the ordered retained raw stencils
with their masks at $t$ on the **left** of the
resulting ket, as in Birth. Multiply the complete
retained exponent, including every one-group
subtraction and scalar. Apply the sign of the
permutation from the original list, and convert
as in Reflection (13)–(14). These are even
operations in the algebra with the sources.
Terms supported on several groups in a local
subtraction vanish exactly. Thus this gives
the prescribed product without introducing a
subtraction between groups.

Here are details of the first step to $t-1$.
The old entries are the incoming regular entries
and the selected packing with their marked
coefficients. The additional ordered list in
Birth §2 consists of the retained letters.
A retained occurrence has its original profile
and a marker set disjoint from those already
installed. For the matching omit an argument
projection only at a new raw end. In particular
retain the stationary displacement and the two
old lists. A hit of a new end on an old marked
factor is part of that matching. The old degree
can also be carried by a factor unconnected
to the new occurrences. No reordering into an
already projected incoming tensor is made.

The estimates of Fixed marks Proposition 1 and
Products (7) apply to this step. More explicitly,
color each incident input by its disjoint label
set. If only old inputs occur it is the original
step. If only new inputs occur the old marked
coefficient is empty and the step is Birth §2
on the same unmarked background. Otherwise each
term of the connected coefficient contains both
kinds of colored inputs. Each end has its list
index, so there is still one receiver of a
specified target. The two end bounds in Birth
and the old estimates use the same fixed
enlarged send bound, irrespective of the colors.
The incoming marked regular and packed costs
are the actual ones at $t$ with the cover of
Products §3. Each retained raw cost is its
stencil cost of that section. Failed masks
are charged on their assigned domains, also
when met by an old packed occurrence. The
hit estimates and restoration are absolute
multilinear estimates on these input costs.
In the proof of Products (7) give the different
types their respective radii there. For $k$
nonempty disjoint inputs this gives the bound
$$
                   p_{t-1}^{k-1}
                    \prod_{\substack{i=1,\ldots,k\\
                                       \mathrm{inputs}}}
                                   |G_t(I_i)|                      \tag{2}
$$
for $k\ge2$, with $p_l$ the scale polynomial
and $G_t(I_i)$ the ordinary or raw input on
$I_i$. A sum over finitely many allocations
at fixed degree can be included in the scale
polynomial. There is no one-input occurrence
combining a new group with an old one.
A single old occurrence can already have
several old groups. Thus (2) needs no estimate
on a preexisting combined raw stencil. In
particular the two choices of start use one
joint history throughout the whole step.

## 3. Comparison on separated groups

Put $\omega_l=M_{l,t-1}^{-1/20}$ for $l<t$.
Consider the evaluated arrays $G_l(I)$ and
extracted scalar $W_l(I)$ of Products and let
$\Delta$ mean mixed minus all original. If $I$
belongs to one group the estimates are exactly
Products (6), or the differences vanish. If it
meets $m\ge2$ groups, for all sufficiently late
$l<t$ we have
$$
 \begin{aligned}
       |G_l(I)|+|W_l(I)| &\le C e^{-c(m-1)M_{0,l}^{19/20}},\\
 |\Delta G_l(I)|+|\Delta W_l(I)|
                     &\le C\omega_l e^{-c(m-1)M_{0,l}^{19/20}} .
 \end{aligned}                                                       \tag{3}
$$
Use induction on sublists. At $t-1$ the gain
$\omega_{t-1}$ is one, so use separate bounds.
Every term meeting $m$ groups reads at least
one point of each. This includes a raw stencil
with a derivative at a collapsed input, and
an incoming marked entry with the original
support record. A connecting tree for a cover
of size $n$ has physical length at most
$C n b_{t-1} a_{t-1}$, including the input
arguments and the added sites, as in Products
§5. The gap forces $n\ge c(m-1)M_{0,t-1}^{19/20}$.
Use the two spare units of cover in Products
(10). The linear mixed old input has cost at
most $C_j L_t$ times its input cost, with
$L_t=a_{t-1}/a_t$ and $j=J_t$. The terms in
(2) cost only fixed powers of $M_{0,t-1}$
before the gain, by Products (6), the raw
bounds and induction on proper lists. The
same support bound holds for the scalar.

Below that step the two recursions are the
same, with different inputs. In each nonlinear
product telescope on a single changed input
using the second estimate of (3) or Products
(6). The cost of switching $\omega_{l+1}$ to
$\omega_l$ is $L_{l+1}^{1/20}$, paid by the
spare cover just as for the linear term in
Products (10). This proves (3) down to the
fixed late threshold. Below it the finitely
many steps have fixed costs and fixed ratios
of the weights.

For mixed sets in the all-original product
whose retained groups have not yet entered
the mixed product, the missing terms from
levels $l\ge t$ are bounded by Products (10).
For such sets entirely in the old groups
they are identical. At fixed $d$ the cost
of summing changed mixed numbers above $s$
is bounded by
$$
 C_{s,d}\omega_s+
 C_d\sum_{\substack{l\ge s\\\mathrm{late\ steps}}}
 M_{0,l}^4 e^{-c M_{0,l}^{19/20}}
 \begin{cases}
   \omega_l,&l<t,\\
   1,&l\ge t
 \end{cases}
                \le C'_{s,d}\omega_s .                             \tag{4}
$$
Indeed both weights in the sum are at most
$\omega_s M_{s,l}^{1/20}$. Within one group
use Products (9) and the pending subtraction
estimate of Reflection (12). There are no
pending mixed subtractions. At level $s$ all
arrays, remaining numbers and their differences
thus satisfy the separate bounds and the
difference with factor $\omega_s$ used in
Reflection (12). Telescope the marked factors
with one distinguished difference and use the
unchanged unmarked packing and vacuum bound.
The common change of Translations is bounded
on sublists by Sewing §4. This proves (1),
including the case with odd overall output.
The change applies to the entire coefficient
in its original sign convention.

## 4. The microscopic rows with arbitrary retained spectators

Now take as original groups any fixed list
of pairwise separated microscopic clover
rows of Paired §1 realized by Products (3)
with the conversion of Matching (1), uniformly
bounded physical reference vectors and uniformly
bounded smooth profile seminorms of the required
orders. Use fixed profiles and fixed or convergent
vectors for the limiting statement, or finite basis
expansions with converging coefficients. This
includes the actual currents and projections of
Matrix. The more general sitewise data of Paired
are only used within the estimate of Block. Use
any fixed number of the other groups of
§1 as retained spectators. No separation is
required inside a spectator group. Keep the
actual measured links $W$, the ordinary and
equation coordinates at any finite list of
nested positive widths and the auxiliary
observations of Block §1. There is no
separation from any measured observable.
Use the combined equation subtraction, actual
shared noise and all original incidences of
Block (2) with the currents. Let $A$ be the
history from $s$ to zero with full output.
Use measured probability Haar image
$W_*(\widehat Z\,dH)$ as in Block (1), with
the actual finite elementary entries.
For the original insertion with the indicated
retained spectators write $\nu^{\rm mix}$
for its coefficient measure on $(W,A)$.
Use $\nu_{s,N}^{\rm all}$ for the marginal
with **all polynomial groups at $N$**, no
elementary variables and the centered output.
In the ordered variables,
$$
 \boxed{\displaystyle
 \|\nu^{\rm mix}-
      W_*(\widehat Z\,dH)\otimes\nu_{s,N}^{\rm all}\|_{\rm TV}
       \le C_{s,d,t} a_N^{1/4}
                         + C_{s,d} M_{s,t-1}^{-1/20}.}             \tag{5}
$$
The $\nu^{\rm mix}$ here includes the whole
output polynomial designated in Block, raw
or centered, and the tensor product uses
the signed permutation to the specified
coefficient order.

Indeed first stop at $t$ in Block (1) for
just the separated original rows. Keep the
entire output with both species of auxiliary
variables of Block §2. Extract the retained
stencils by their ordered left action on
the output at $t$, as in Contacts §3 and
Birth §1. Use the centered positions for
this action. Use the actual raw, centered
or mixed external output and its specified
incident terms, with shared draws below
$t$ on every coefficient. For the rule
that retains incidences on the added
slots use the corresponding raw components
of Block (2) before extraction. The latter
comparison has the same leading centered
coefficient on every allocation of the two
species. No elementary source is used in
computing a retained stencil. At fixed
$t,d$ the number of extracted entries and
the sum of the operator costs are bounded
independently of $N$ by Products (12).
The same holds with the scalar correction
on each complementary sublist. Transfer
through the remaining levels and keep the
history from $s$ on. This costs a fixed
factor on the error in Block (1). This
is the only estimate in (5) which uses
the possibly large stencil cost at $t$.

On the comparison side the measurement is
already a tensor factor. The extraction
and transfer now give exactly the centered
mixed density of (1). Apply that estimate
and the variation bound on the elementary
factor of Sewing §4. This gives the second
term in (5) with constant independent of
$t$. The argument works on every sublist,
including the two empty choices of original
and retained groups.

For a compact joint test of positions with
the stated gaps, partition into finitely
many product boxes preserving the gaps and
sum the Fourier expansion of Output §4.
All the bounds above have finite smooth
seminorms, by multilinearity before norm
estimation. The exponent in (5) at fixed
$t$ uses only Paired §1 on the unit profiles,
Products (12) and fixed orders of Limits.
Thus (5) holds on joint tests with a finite
increase of order. For common reference
vectors depending on cutoff apply the bounds
on their fixed bases and expand with the
actual coefficients. A limiting replacement
of the vectors is allowed on the bounded
right-hand comparison measure, if they
converge. No rate for this replacement is
used.

In particular on any fixed family of such
tests, send $N$ to infinity first at fixed
$t,d$ in the bound, then $t$ to infinity.
For a single sequence take a sufficiently
slow common $t(N)$ as in Fixed limit §2,
including (5) in the finite lists for the
choice of thresholds. This amounts to a
further choice of the onset of the retained
level. The common limiting measure is still
Fixed limit (1), since the second term uses
the microscopic marginal. No alteration
of $a_N$, the coupling, the physical units
or the unmarked denominator is involved.
The limit on local tests as $d$ increases
is then Joint volume (3). No unrestricted
exchange of $N$ and $t$ is used.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
