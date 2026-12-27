# Removing overlapping collision cutoffs before evaluating the observed history

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2, E16.2 and E10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **8f32d26e5f6c0c84654ef3c491c13b5343fd11a2**.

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

* [Output (1)–(9)](overlap_original_current_output_dec27.md)
  **147d23e999d9203fc71e0d7b3c264754b653770a**.
* [Stability (1)–(10)](overlap_dimension_four_stability_dec27.md)
  **53ca13eca07363abcf7cf8c168a544aa1d5a3b15**.
* [Unequal (1)–(6)](overlap_dimension_four_unequal_dec27.md)
  **92cfda36cfd3a8d442f6fa89b96aa5e70f46613b**.
* [Batches (1)–(5)](overlap_dimension_four_batches_dec27.md)
  **ba74552ecbb592d43686ca57ebbec53f13af80ee**.
* [Grids §§1–4](overlap_dimension_four_grids_dec27.md)
  **cd6add3563fd637761cadf3a77022d4973799f95**.
* [Volume (1)–(9)](overlap_dimension_four_volume_dec27.md)
  **3c92ee439af322716b14d5bf81bbfe63c4451c87**.
* [Groups (1)–(4)](overlap_dimension_four_groups_dec27.md)
  **e274a34ca30089e3c2e336a0411326d7452bdaed**.
* [Separation (1)–(5)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Products (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Limits (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Reflection §§4–5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Fixed limit §§1–5, (1)](overlap_joint_schedule_limits_dec26.md)
  **61cffc261002b5877ff8a6035100c614e8fbff8b**.
* [Joint volume (1)–(4)](overlap_joint_schedule_volume_dec26.md)
  **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
* [Null operators (1)–(18)](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.

## 1. Measuring before the final integration

Use the ordered batches of Batches and Stability
on finitely many physical polynomial positions
of arbitrary fixed dimensions. Restrict to
their actual independent columns, or the
additional formal columns on the common
selection specified there. Use the same
derivative prescription on every sublist.
A batch at $t$ concerns the smooth factors of
radius $a_t$ on its labelled sets, with the
shapes, orders and signs of Batches (1)–(5).
Levels are ordered from finest to coarsest
in the construction. Include numerical terms
and all profile derivatives on the earlier
multipliers in their stated order. These
are the full source operations of Batches.
In particular at a tie the repeated factors
in Batches §5 are retained.

Let $F',F$ be two such insertions differing
at the one batch $t$ of Stability §1, possibly
by deleting it. The later operations on their
respective inputs must be recomputed. Fix
observation level $s$ and period $d$ as in
Output, with all batch levels sufficiently
late depending on $s$ and the fixed input
data. Use the cutoff limits $\nu_s$ of Output
§1 on the entire observed history. For a
compact smooth joint profile $\Phi$ there
is a finite derivative order $r$ with
$$
 \boxed{\displaystyle
  \|\nu_s((F'-F)(\Phi))\|_{\rm TV}
         \le C_{s,d} M_{0,t}^{-1/8}\|\Phi\|_{C^r}.}                \tag{1}
$$
Here $M_{l,t}=a_l/a_t$ and the total variation
uses the full output Hilbert norm. For a
bounded local auxiliary observation $Y$ on
the common history with the margins and norm
of Joint volume §3,
$$
 \boxed{\displaystyle
  |\omega_d((F'-F)(\Phi)Y)|
          \le C_s M_{0,t}^{-1/8}\|\Phi\|_{C^r}\|Y\|_* .}            \tag{2}
$$
The second estimate holds uniformly at all
sufficiently large selected periods and in
the four-space limit on the same local tests.
Neither constant depends on the other event
levels or their ratios. Both assertions allow
multiplication by the measured factor of
Fixed limit (1), with its row and graph costs
and the same degree restrictions as there.
The comparison to the original co-occurring
microscopic marks is a separate step.

## 2. Stopping with the scalar exponent intact

First use a single group, tensor profiles
and the actual finite regulators of Batches
§2. Work at $N$ beyond all the stated
thresholds, in particular $M_{0,N}\ge M_{0,q}^2$
for each batch $q$. Use the *same* reference
probabilities at $s$. Denote by $G_s,U_s$
the nonscalar arrays and remaining number of
Batches. In the latter include the initial
numerical terms even when their compensating
steps lie below the stop. The estimate of
Stability (2) at $s$ gives on a sublist $I$
of top $w_I$ from Batches (2), per root,
$$
 |\delta G_s(I)|+|\delta U_s(I)|
      \le C_{\epsilon,I} M_{0,s}^{w_I-4+\epsilon}
                                       M_{s,t}^{-1/8}.              \tag{3}
$$
Here $\delta$ is the second history minus the
first in the convention of Stability and
$\epsilon>0$ is small and fixed. Use the
aligned decomposition on the level-$s$
grid supplied by Grids (2)–(3). On the
empty list the difference vanishes.
An equivalent check on the total number
is to subtract from its level-zero value
the sum of the signed full extractions at
levels $0$ through $s-1$, as in Output (6).
There are no further batches in that range.
Each of those differences has the same
factor $M_{s,t}^{-1/8}$ up to a fixed
constant. This does not bound any individual
divergent bare subtraction by (3).

The separate bounds at $s$ follow by the
finite telescoping of Batches (4) on each
input history, from Products (6), Separation
(3) and Grids §4. The number of roots at
$s$ is fixed. In the exponential and the
disjoint packing of the normalized density
of Limits (1) align the records and telescope
each marked product once. One term has (3),
all others the separate bounds. The
unmarked bound of Reflection §4 is common.
Since $M_{s,t}^{-1/8}=M_{0,s}^{1/8}M_{0,t}^{-1/8}$,
$$
     \|\mathcal H_{s,N}((F'-F)(\Phi))\|_\infty
              \le C_{s,d} M_{0,t}^{-1/8}
               \prod_{\substack{i\\\mathrm{input\ positions}}}
                                    \|f_i\|_{C^{r_0}}               \tag{4}
$$
for $\Phi$ the tensor of the $f_i$ and some
fixed $r_0$. The density is understood by
linear extension on the specified insertions,
including their numbers. Integration against
the remaining conditional laws and exterior
transfer give the same bound on the output
measure. For fixed levels the passage to
the limits in §4 therefore proves (1).

## 3. Uniformity for local reads

Use the filled cells of Limits §3 and enlarge
the fixed early threshold $l_0$ of Stability
to be at least $s$. This only raises the
onset for the finitely many kinds of events.
In a cell allow $h$ groups with the same
changed level $t$ and other groups with no
change, with all the gaps of Unequal §2.
Use $M_{\rm c}=d/\ell$ for the even number
of cells on one axis and $V_s=(d/a_s)^4$
for the site count. For each changed group
use the commuting idempotent of Stability
§3. Its coefficient is the difference
on the two histories of that group.
The weights $K_l=M_{\max(l,l_0),t}^{1/8}$
of Stability (6) assign $K_s=K_0$ at the
stop. Use the ordinary weights $r_l$ on
the original positions, as in Volume §2.

The proof of Stability §§3–4 above the
coarsest batch supplies the following inputs
at that batch. Single-group arrays and their
numbers have the separate bounds and (3)
at that level. Mixed terms have the extra
cover gained in Unequal (3)–(4) in the
weighted sum over incident idempotents.
Below the coarsest batch use Volume (3)–(5)
only down to $s$. Each mixed number produced
at $l\ge l_0$ costs at most
$M_{l_0,l+1}^{(p\kappa_*+1/8)m}$ to restore
the final weights on $m$ incident groups,
with group size bound $p$ and $\kappa_*$
of Volume. The same cover in Stability §4
pays this independently of $s,t$.
For internal numbers stop with (3) and
the separate bounds. Grids §4 or the
finitely many steps below $s$ in §2 gives
cost at most $C_s$ per group at the final
weights. Indeed $K_0 M_{s,t}^{-1/8}\le1$.
For each root the summation over candidate
cells uses the spare cover of Limits §3,
including roots carrying a scalar Taylor
center. With $g$ the number of groups per
cell, the analogue of Stability (9) for
the **whole density** at $s$ is thus
$$
 \exp(Cd^4+C_s V_s)\,
 r_{l_0}^{-pg M_{\rm c}^4} K_0^{-h M_{\rm c}^4}
           \le \left(C_s' M_{0,t}^{-h/8}\right)^{M_{\rm c}^4}.
                                                                    \tag{5}
$$
This uses the absolute packing estimate of
Limits (6) before testing any output. The
mixed scalar bound did not require suppression
by an additional independent power per step.

For bounded observations in each cell use
Limits (7). The majorants integrate as the
product of the individual reference $L^1$
costs by disjointness of their read regions.
At the cutoff limit the homogeneous cell
words are finite linear combinations with
the given parity and are reflected with the
transported coefficients. The chessboard
inequality of Limits §4 with just one
occupied cell takes the $1/M_{\rm c}^4$
power of (5). First combine the auxiliary
reads on the common history to $s$, then
average the resulting observation over site
rotations there and split by parity, as
in Joint volume §3. This proves (2) at
$h=1$ on tensor tests, and gives the stated
power per changed group if several are used.

## 4. Joint tests, limits and surviving positions

For each fixed history of batches take the
common subsequences of Unequal §5 and
Stability §4, in cutoff and then period.
The new field and number coefficients at
the fixed levels are bounded in finite
coordinates by Batches (3). In particular
this simultaneous choice includes earlier
histories irrespective of their continuation.
The grids for a number converge to the
diagonal integrals, also with the remaining
derivatives in the other variables. The
multipliers, profile restrictions and
derivatives are continuous on the compact
tests at fixed levels. Apply Limits (1),
Fixed limit §4 and Joint volume (2)–(3)
on each resulting term. This passes the
finite sums to the two limits, with
variation convergence at fixed period and
the asserted local testing thereafter.

For a joint profile use the Fourier argument
of Output §4 with $r=(r_0+4)p+2$ for $p$
original positions, taking the largest
required tensor order $r_0$. The summable
bound is independent of all event levels by
(4)–(5). For graph parameters use the same
bound under the supremum before integrating
with the measured coefficient measure.
The arguments on the measured variables
use the **one** coefficient on the whole
graph and the original permutation sign.
This proves (1)–(2) as stated. For deleting
any subset of events the cost, in either
norm with its corresponding test factors,
is at most
$$
                C\sum_{\substack{E\\\mathrm{deleted\ events}}}
                                 M_{0,q_E}^{-1/8},                 \tag{6}
$$
by the same telescoping as in Stability (10).
The remaining insertion has the restricted
batches in their retained order, with all
their coefficient choices on those inputs.

There is a useful exact support consequence.
Give every unordered original pair at least
one pair event with the stated plateau
near zero. Extra events on larger sets are
allowed. Then every final term expands into
numbers and **separated single fields**, at
a positive physical gap for that fixed history.
To prove this, follow a term of the recursion
of Batches §1 in the order in which it acts
on the test. Each surviving field position
carries a nonempty set of original labels.
Choose a label in each of two distinct final
positions. Neither label was ever consumed
by a number and they never belonged to one
position. At their pair event both were
present in different blocks. Therefore the
factor $1-\eta_E$ of Batches (1) on that
difference occurs. At later test operations
it can be differentiated or evaluated on a
partial diagonal. The two selected variables
remain distinct and every derivative still
vanishes on the plateau. Integration of
numbers on other variables does not alter
this vanishing. This proves the support claim
on taking the minimum of the finitely many
positive plateau radii. In particular the
claim uses all copies of a repeated factor,
even when some are differentiated. The
resulting gap can depend on the **finest**
event level. On such tests Products §4
reduces the innermost product to the
singletons. With only a partial list of
events the statement applies just to the
pairs so covered.

Finally one may start with any fixed admissible
change of products of Null operators Proposition
1, including its numerical exponential. Expand
this fixed transformation first on the original
tests. Use events on the surviving variables
of each resulting list and include every
sublist with its inherited coefficients.
The derivative and weight composition is
Batches (2). Each of the finitely many
resulting tests has norm controlled by a
fixed higher seminorm of the original one.
For comparisons with common event labels
carry the original sets onto the surviving
positions as in Batches §1. Omit an event
contained in one position or missing a
consumed label. The same proof gives (6)
and the support assertion. This uses a
specified transformation on the original
formal columns. It makes no assertion that
a null field tested against an arbitrary
fixed-level history can be dropped.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
