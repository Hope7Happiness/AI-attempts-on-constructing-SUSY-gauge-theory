# Detecting all six bilinears with one fixed auxiliary level

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **e7519fd33e1ea96958e1c4d023b35d3fee7ff6f9**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Birth §§1–2](overlap_division_birth_dec25.md)
  **170603305e81144c98941902622042c53fb9ad61**.
* [Columns (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Fixed marks §§2–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Connected (1)–(3)](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**.
* [Hybrid (1)–(4)](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Products (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (3)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Reflection (12)–(14) and §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Limits (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Matching (1)–(6)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.

## 1. Comparing two starts after the cutoff limit

Use the separated reflected test of Matching §§2–3 in the
increasing schedule. At a fixed short physical scale its
six-by-six reflected bilinear matrix in physical reference
coordinates has strictly positive smallest eigenvalue
in the iterated limits. Write $f$ for the first profile,
$f'$ for the other, and keep the reflection on the second
basis, including conjugation and reversal. Fix this choice
from now on. In particular there is a positive distance
between the two supports.

For a physical vector $v$ in the six-dimensional space
write $O_N(v;f)$ for the one physical insertion. Write
$O_t(v;f)$ for its retained start at $t<N$ on the same
incoming history. This uses (3) of Products built with
start $t$, the scalar compensation of Products §4 and the
same final change of Translations as for $O_N$. In particular
the latter change cancels in the difference. Let $P_N$
be the physical singleton on the second support, in the
reflected basis. For bounded physical vectors we have
$$
 \boxed{\displaystyle
   \limsup_{N\to\infty}
   \left|\omega_{d,N}\big((O_t(v;f)-O_N(v;f))P_N\big)\right|
                        \le C M_{0,t-1}^{-1/40}.}                 \tag{1}
$$
Here $M_{l,u}=a_l/a_u$. The constant is uniform in large
selected $d$ and large $t$, with the cutoff limit first
at each fixed $d,t$. A bound depending arbitrarily on $d$
in (1) would not give a single measurement working through
both limits.

## 2. Filling the cells

Choose the cells of Limits §3 with side $\ell$ and margins
adapted to both supports. Use **two groups of one label**
in each occupied cell, separated by a fixed positive
distance from each other and from all other groups. The
first label is the difference of starts in (1), the second
is physical. Allow also the reflected copies. Write
$m=d/\ell$ for the even number of cells on each axis.
At fixed $t,d$ there are finitely many cells. The support
margin includes every guard of the retained bilinear for
all sufficiently large $t$ by Reflection §5.

Use a separate square-zero source for each label. Give a
first label a minus sign on the physical insertion at $N$
and a plus sign on its retained insertion at $t$, with
their respective scalar terms. Integrate the physical
sources down to $t$ and put the new raw sources on the left
on this step. No local counterterm meets two groups since
the closed supports are separated. There is also no term
carrying both choices of the same label. Hence the required
coefficient is exactly the product of the differences and
the second labels, with its full set of disconnected terms.
For a mixed raw and old hit use the ordered lists of
Hybrid §2, including hits on old packed entries. All
terms use a single history.

For an evaluated array on a set $I$ let $k(I)$ be the
number of first labels in it. At level $l$ multiply its
norm by
$$
   \lambda_l^{\,k(I)},\qquad
   \lambda_l=
    \begin{cases}
      M_{l,t-1}^{1/40},& l<t-1,\\
      1,& l\ge t-1 .
    \end{cases}                                                     \tag{2}
$$
Take the absolute costs of the **combined** marked
coefficients at this level, with the exponential cover
and radii of Limits (2). These are bounds on an exact
algebraic recursion, not an alteration of a density.

On a single group the first-label array below $t$ is
the difference of Products (6). No cross-group term can
enter a singleton. It carries $M_{l,t-1}^{-1/20}$ for
$l\le t-1$, so (2) leaves at least
$M_{l,t-1}^{-1/40}$ of decay. At $t$ the two inputs
may be bounded separately and above $t$ there is only
the original one. The second label has the ordinary
bound throughout. With $p=1,\Delta=3$ in Limits, take
$\delta=1/40,\ \kappa_*=4\delta$. Thus the one-group
sum, denoted by $g_l$ there, remains bounded by
$C r_* M_{0,l}^{-2\delta}$. The additional output cover
unit used for the placement sum is available for the
difference too. Apply the difference recursion of
Products §3 once with that output reserve, using the
input bound at exponent two. At the step of birth
the weight is one, so separate bounds suffice.
All first-label occurrences in an original microscopic
stencil have the same local failure count as before.
Each new raw one already uses its guard.

For a set meeting $b\ge2$ groups, every contributing
term contains one selected point of each such group,
with the support information of Hybrid (3). The cover
at a late output level $l$ costs at least
$c_0(b-1)M_{0,l}^{19/20}$. There is no local lift
subtraction on such a set. In a connected contribution
the sets on the inputs partition the output set.
Consequently the exponents $k$ add, also for a nonlinear
term with many first labels. The cost of restoring (2)
from the input weights is at most
$$
      (\lambda_l/\lambda_{l+1})^{k(I)}
            \le L_{l+1}^{2(b-1)/40}
$$
since $k(I)\le b\le 2(b-1)$. This argument is applied
to the exact recursion **after combining** the two starts
on each input. No choice of a single first label to carry
all the gains is made.

In the notation of Limits (4), with $L=L_{l+1}$, the
weighted sum $q_l$ over sets meeting several groups
therefore obeys
$$
 \begin{aligned}
 q_l\le \sup_{b\ge2}
 \left\{L^{2(\kappa_*+1/40)(b-1)}
 e^{-2c_0(b-1)M_{0,l}^{19/20}}\right\}
       \big(C_j L q_{l+1}+p_l(g_{l+1}+q_{l+1})^2\big).             \tag{3}
 \end{aligned}
$$
At $t\to t-1$ include both single-group inputs in $g_t$.
The linear term across groups there can have only old
inputs. In the nonlinear sum the two types use the
same hit majorant by Hybrid (2). The tree sum of
Connected (3) retains its factorial divisor and label
radii, since at a hit the sum of the two costs is an
upper bound even before excluding a repeated label.
As in Limits the supremum in (3) bounds each absolute
summand before dropping the output restrictions in the
positive majorant. No extra factor depending on the
total number of groups occurs.

Increase the late threshold $l_0$ in Limits (5) for
the displayed additional power of $L$, using Step
(3)–(4). With the same small-radius induction as there,
$p_l(g_{l+1}+q_{l+1})\le1/2$ and
$q_l\le C r_* e^{-c_0 M_{0,l}^{19/20}}$ on these
steps. For the finitely many earlier steps take smaller
radii per first label by the fixed factor
$L_{l+1}^{1/40}$ if needed before summing. Undoing all
these changes loses at most a fixed factor per first
label.

## 3. Numbers and extraction

Use the output at level zero. For each singleton its full
extracted scalar has been subtracted, separately on its
own start. The final scalar change cancels for a difference.
For the physical second label the corrected singleton
subtraction vanishes in the original operator by Matching §1.
When estimating the restored exponent its last numerical
change is bounded per group by Translations and Limits §4.
Equivalently take this last change outside the sum and
expand on complementary sublists. There are no products
of scalar changes on overlapping groups.

For a mixed scalar extracted at $l$ restore the weight
$\lambda_0^{k(I)}$ directly from the input weight, with
the terminal label radii as in Limits §3. The price for
both restorations is at most
$$
           M_{0,l+1}^{\,2(\kappa_*+1/40)(b-1)} .
$$
Indeed $\lambda_0/\lambda_{l+1}\le M_{0,l+1}^{1/40}$
also for $l\ge t-1$. The spare cover absorbs this
power with the same larger threshold. Summing these
numbers at their terminal weights costs $C d^4$ by
the convergent sum after Limits (5). The bound includes
mixed scalars above $t$ where the difference has only
its negative summand. All arguments use the actual
unmarked packing and vacuum denominator.

At level zero use Limits (6)–(7), with no other observed
variables. Since every filled cell has one first label,
the resulting bound for the filled coefficient multiplied
by $\lambda_0^{m^4}$ is
$$
                         C^{m^4}\exp(C' d^4).                       \tag{4}
$$
Apply it beyond the cutoff onset at this fixed period.
For the reflection argument at a fixed $d,t$, take any
subsequence attaining the upper limit in (1). At the
retained start the finite list of matrix entries and
numerical subtractions has fixed bounds by Products
(6), (12) and the fixed number of levels through zero.
Take a limit point on that subsequence. Reflected copies
use their corresponding reflected entries by Reflection
(13)–(14). The retained insertion is now a fixed bounded
centered auxiliary observation, including its mask,
plus a number. The physical insertion is a physical
label of Limits. Therefore their difference and the
products with the second label are in the cutoff-limit
reflection form by linearity and the stated margins.
This uses reflection positivity only after the cutoff
limit. The chessboard inequality of Limits §4 applied
to (4) takes the power $1/m^4$ since the other cells
are empty. With $d^4/m^4=\ell^4$ it gives (1) independently
of the choice of that limit point.

## 4. A fixed nonsingular matrix of measured words

Use the six ordered pairs $X_\alpha\cdot X_\beta$,
$\alpha<\beta$, in exactly the spin and color convention
of Matching §1, with its conversion to field order.
At level $t$ take the masked pairs of Birth §1 smeared
with $f$ by the level-$t$ site sum, with no scalar or
matrix of normalization included. The mask is the common
guard of those six pairs. It uses only the fixed good
neighborhood at this level. Denote the six observations
by $Y_i$, and the six physical second insertions by
$P_{N,j}$. Keep the orientation of $P_{N,j}$ on the
left. Use the matrix
$$
        A_{d,N}(j,i)=\omega_{d,N}(P_{N,j}Y_i).                      \tag{5}
$$
For fixed $t$ the $Y_i$ are local tests in Limits (8).
Their finitely many inputs and the reference law on
them stabilize at large periods. In particular (5) has
the two successive limits $A_d,A_\infty$.

Each retained physical first insertion is a linear
combination of these six $Y_i$ plus a number, by
Products (3). There are no lower nonscalar fields or
profile derivatives at this weight. The coefficient
matrix, denoted by $B_{d,N,t}$, includes all powers
of $h_t$ and $a_t$ and the ordered inverse. It is
bounded at any fixed $t$ independently of the two
regulators by Products (6) per site or Columns (6)–(8)
on that fixed interval. The number times the second
insertion has zero expectation by Matching §1.
Thus the mixed matrix of (1) with the retained first
insertion is exactly $A_{d,N} B_{d,N,t}$.

Write $G_{d,N}$ for the all-physical reflected matrix
and let $\gamma>0$ be the smallest eigenvalue of its
four-space limit. By (1) choose one fixed $t$ so large
that
$$
             \limsup_{N\to\infty}
              \|A_{d,N} B_{d,N,t}-G_{d,N}\|<\gamma/4
$$
at all sufficiently large $d$. Use the entry bounds
with their finite dimension factor. At these periods
enlarge the onset so the cutoff limit of $G_{d,N}$
is within $\gamma/4$ of its four-space limit. Along
any subsequence on which the bounded matrices $B_{d,N,t}$
converge, the least singular value of the product in
the limit is at least $\gamma/2$. If $C_t$ bounds
the matrix norms of $B_{d,N,t}$, then for each unit
column $x$,
$$
             \gamma/2\le C_t\|A_d^\dagger x\| .
$$
Pass to $d\to\infty$. The measured matrix $A_\infty$
is invertible. This proves a joint rank test with the
same finite observation level for all sufficiently large
periods. It needs no regulator-independent bound on
$C_t$ as $t$ increases, nor a limit of the individual
entries of the retained normalization.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
