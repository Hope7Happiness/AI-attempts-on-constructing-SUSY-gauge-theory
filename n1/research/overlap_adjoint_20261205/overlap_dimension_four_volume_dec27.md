# Uniform removal of the common pair cutoff on the physical hierarchy

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **b59195f54bf878b2e33cdcb2f9868fe1a60e8c6d**.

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

* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Columns §§1–4, (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products §§1–5, (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations §§1–4, (1)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits §§1–4, (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Separation (1)–(6)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Fixed marks §§1–3, (1)–(3)](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Connected §§1–3, (1)–(3)](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**.
* [Tuning (1)–(9)](overlap_dimension_four_tuning_dec27.md)
  **1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
* [Numbers (1)–(7)](overlap_dimension_four_numbers_dec27.md)
  **8e8a8195463204d1f36d2e93d6d8deba526de73f**.
* [Reflection §§4–5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Packing (1)–(5)](overlap_dimension_four_packing_dec27.md)
  **b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**.
* [Groups §§1–3, (1)–(4)](overlap_dimension_four_groups_dec27.md)
  **e274a34ca30089e3c2e336a0411326d7452bdaed**.
* [Reflected norm §§2–4, (3)–(6)](overlap_diagonal_density_norm_dec26.md)
  **9aa07406d81c0526053dc4e3a9777ad3fe560c8b**.
* [Derivatives §§3–4, (8)](overlap_schedule_derivatives_dec26.md)
  **fbdcb76d2c635202ced943ba9b9ca62f88abf29e**.

## 1. Differences on separated groups

Use the cells, support margins, $g,p$ and the two
provisional words of Groups §1. A word here means
an insertion in the common integral. It may be a
linear combination with the original external
numbers, including the empty word. Its physical
order is the one of Products §2. Write $A$ for
the coefficient word of $Z$ of Numbers, $A'_q$
for the corresponding word of $Z'$ at separation
level $q$ and $M=M_{0,q}=a_0/a_q$. Use bars for
the words with the final change of Numbers (5).
Each word has a definite parity. Use unit product
profiles in sufficiently high fixed smooth norms
at first. Let $h$ of the groups in a cell carry
the difference $A'_q-A$ and keep either word
on each other group. All groups here use the
same $q$. The assignments in the other cells
of a filled torus are their reflected copies.

We will prove that the absolute value of this
filled coefficient, with $M_{\rm c}=d/\ell$
cells per axis and period $d$, is bounded by
$$
                 \left(C M^{-h/8}\right)^{M_{\rm c}^4}.             \tag{1}
$$
Use $d,\ell$ as in Limits §3. The estimate
for the provisional words is at finite cutoff
beyond the onsets in Groups and Limits. Its
constant is independent of $q,d,N$ for all
sufficiently large $q$. We also prove (1)
with bars at the cutoff limit. Thus on taking
one cell in the four-space limit the error
has a factor $M^{-1/8}$ for **each** difference
in that cell. In particular putting all the
original labels in one group allows completely
overlapping collisions in a single difference.

## 2. Exact selection of a difference

For each group $c$ carrying a difference in
the filled torus, introduce a commuting variable
$z_c$ with $z_c^2=z_c$. At $z_c=0$ use $A$ and at
$z_c=1$ use $A'_q$, with all other choices held
fixed. These variables are separate from the
ordered nilpotent sources. On a finite set the
unique polynomial of degree at most one per
$z_c$ with the prescribed values is given by
interpolating with $1-z_c,z_c$ in every variable.
Products computed modulo $z_c^2=z_c$ therefore
implement exactly the same choices at every
occurrence, including several occurrences
using labels of one group.

For a subset $\Gamma$ of the variable groups
write $z_\Gamma$ for their product. At the full
set the coefficient in the interpolation is
the alternating sum of the values with sign
$(-1)^{|\Gamma|-|S|}$ for the choice one on
$S\subseteq\Gamma$ and zero elsewhere. On
taking the full original source coefficient
this is exactly the joint insertion of all
the differences. Indeed each block is internal
to one group and no pair multiplier meets
another group. Grouping original odd variables
has the same sign for every choice of $S$.
This reasoning uses multilinearity of the
common integral, without multiplying any
separate vacuum expectations.

Use $l_0<q$ fixed below. For $0\le s\le q$
and a coefficient array with expansion
$\sum_\Gamma z_\Gamma F_\Gamma$, use
$$
 \begin{aligned}
 K_s&=M_{\max(s,l_0),q}^{1/8},\\
 \left|\sum_{\substack{\Gamma\\\mathrm{variable\ sets}}}
              z_\Gamma F_\Gamma\right|_{K_s}
      &=\sum_{\substack{\Gamma\\\mathrm{variable\ sets}}}
                        K_s^{|\Gamma|}|F_\Gamma|.                  \tag{2}
 \end{aligned}
$$
Apply this sum at a given root, with the
usual absolute record costs. An array on
a set of original labels depends only on
the incident groups. This is true after
Groups by restriction, and the operation
below $q$ uses products on disjoint sets of
labels, so preserves it. For a product the
output variable set is the union. Since
$K_s\ge1$, its weight is at most the product
of the input weights. This also covers two
occurrences depending on a common $z_c$.
A subtraction such as $F(1)-F(0)$ is made
on the aligned arrays before applying (2).

Let $\Delta$ be an upper bound on the
original dimensions. Use Limits (2) with
$$
   \delta=1/(40p),\qquad
   \kappa_*=\max(\Delta-4,0)+4\delta,\qquad
   r_s=r_*M_{0,\max(s,l_0)}^{-\kappa_*}.
$$
In addition to (2) give each original label
weight $r_s$. At output cover exponent two
let $g_s,h_s$ be the evaluated nonscalar
sums of Connected (1), within one group and
across two or more groups respectively.
All sums over labels and variables are inside
the root supremum. Here $h_s$ is a norm, while
$h$ counts the differences per cell.

## 3. Integration below the separation scale

For a set in one variable group the coefficients
in (2) are $G_s$ and $\Delta G_s$ of Tuning.
The two products are computed on that group
alone. For a fixed choice on a group take just
its array. Since $K_s M_{s,q}^{-1/8}\le1$,
Tuning (1) and Products (6) give, with the
extra output reserve used in Limits §3,
$$
                        g_s\le C r_* M_{0,s}^{-2\delta}.             \tag{3}
$$
Indeed before the radius use loss $\delta$
or smaller for each fixed group subset,
$w_I-4+\delta\le |I|(\kappa_*-2\delta)$.
A nonzero array at cover $n$ reads a profile
or its diagonal derivative within
$C(1+n)b_s a_s$ of its root. The count
$C_\ell(1+n)^4$ of possible cells at a root
is paid by the extra cover. Diagonal lifts in
the proof of Tuning with a nonzero reading
still use the test at their indicated site.
The group and subset counts per cell are fixed.

At $q$ an interpolation on $m$ incident groups
costs at most $3^m$ times a maximum over the
choices at $K_q=1$, by expanding $1-z_c$.
Use Groups (1) with this cost inside the sums.
The radii supply at least a factor $r_*$
in the bound since every set is nonempty.
We get $h_q\le C r_* e^{-c M^{19/20}}$.
The mixed scalar at $q$ has the corresponding
bound even when read at $K_0$ and $r_{l_0}$,
using $K_0^m\le M^{m/8}$ and Groups (1).
Internal scalar subtractions play no role
in this estimate.

For $l_0\le s<q$ take $L=L_{s+1}$,
$j=J_{s+1}$ and use the scale polynomial
$p_s$ of Limits (4). A term on $m\ge2$
groups sees an argument region in each,
so its cover is at least
$c_0(m-1)M_{0,s}^{19/20}$ as in Products
(10), decreasing $c_0$ if necessary.
This holds for each interpolation coefficient
by taking its supporting records separately.
There is no subtraction across these groups.
The cost of passing from $s+1$ to $s$ in
the weights is at most
$L^{(p\kappa_*+1/8)m}$. By (2) all products
at the input weights obey the original
absolute estimates. As in Limits (4),
$$
 \begin{split}
 h_s\le{}&\sup_{m\ge2}\!
  \left\{ L^{(p\kappa_*+1/8)m}
          e^{-2c_0(m-1)M_{0,s}^{19/20}}\right\}\\
    &{}\cdot\left(C_j L h_{s+1}
                   +p_s(g_{s+1}+h_{s+1})^2\right)                 \tag{4}
 \end{split}
$$
if $p_s(g_{s+1}+h_{s+1})\le1/2$. In particular
there is no new interpolation at every step.
For the linear term the set is unchanged.
For the nonlinear term one sums independently
at the input hits using Fixed marks §3.
The variable sets cost no further choices
after these sums. Powers with repeated
original source labels vanish. Ignoring
that restriction in the upper bound gives
the geometric sum used there.

Choose $c_0$ also smaller than the starting
exponential rate and $l_0$ sufficiently large
that for all $m\ge2$ and $s\ge l_0$
$$
 (p\kappa_*+1/8)m\log M_{0,s+1}
      +\log(4(1+C_jL)(1+p_s))
           \le c_0(m-1)M_{0,s}^{19/20}.
$$
Use Step (3)–(4) and $m\le2(m-1)$.
Increase $l_0$ so the exponential at rate
$c_0$ is at most $M_{0,s}^{-2\delta}$.
Then $p_s\le C_\delta M_{0,s}^\delta$
and (3) give the smallness condition
inductively for small $r_*$. More precisely
take the bound $C r_* e^{-c_0 M_{0,s}^{19/20}}$
for $h_s$ with $C$ at least the constants
at $q$ and in (3). The parentheses in (4)
are at most $C r_*(1+C_j L)$ at the next
input. The displayed choice pays this factor
and leaves the desired exponential. At the
finitely many levels below $l_0$ both
weights stay fixed. Use the same input
bound with no traversal gain and decrease
$r_*$ once for their finitely many smallness
conditions. This gives $h_s\le C_{l_0}r_*$
there, independently of $q,d,N$.

## 4. Numbers, packing and extraction

At a mixed scalar generated at $l_0\le s<q$
pass from the input weights directly to
$K_0,r_{l_0}$. This costs at most
$M_{l_0,s+1}^{(p\kappa_*+1/8)m}$ by (2).
The choice of $l_0$ again pays the cost in
(4). The linear scalar takes only mixed
input, and the nonlinear bound is unchanged.
The mixed terms accumulated at $q$ obey the
estimate of §3. With $V_s=(d/a_s)^4$, the
total absolute cost of mixed numbers at
the final weights is thus at most
$$
 C\sum_{\substack{s<l_0\\\mathrm{levels}}}V_s
  +C\sum_{\substack{s\ge l_0\\\mathrm{levels}}}
             V_s e^{-c_0 M_{0,s}^{19/20}}\le C' d^4 .               \tag{5}
$$
Decrease $c_0$ here for the first mixed
input at $q$ if necessary. Use $M_{0,s}\ge3^s$.

In each variable group use the whole remaining
scalar **in the exponent**, $H+z_c(H'-H)$
of Numbers (3). Its cost on each sublist
is bounded by $C(1+K_0 M^{-1/8})\le2C$
by Numbers (4). A fixed group uses $H$ or
$H'$ with the same bound. This cancellation
is made before taking absolute values, since
all these numbers are independent of the
remaining variables of integration. There
are at most $g(2^p-1)$ such subsets per cell.

At level zero apply the packing and exponential
estimate of Limits (6) to these numbers and
(3)–(4). Explicitly the sum of the regular
costs over roots is at most $C V_0$. Dropping
exclusions in the absolute packing sum gives
at most the exponential of its analogous
sum, by the unordered divisor. The original
unmarked factor and inverse vacuum together
cost at most $\exp(C d^4)$ by Reflection §4.
All products in this calculation obey (2).
Hence in the weighted sum the full coefficient
costs at most $\exp(C' d^4)$. The full variable
set in §2 uses $hM_{\rm c}^4$ variables. The
original labels are at most $pg M_{\rm c}^4$.
Removing both weights gives
$$
 \exp(C'd^4)\,r_{l_0}^{-pg M_{\rm c}^4}
                      K_0^{-hM_{\rm c}^4}
       \le\left(C''M^{-h/8}\right)^{M_{\rm c}^4},
$$
since $d^4=\ell^4 M_{\rm c}^4$ and
$K_0=M^{1/8}M_{0,l_0}^{-1/8}$. This is (1).
The argument also works for arbitrary choices
of the allowed groups in each cell with the
same margins and bounds. Use the total number
of variable groups in place of $hM_{\rm c}^4$,
including when some cells are empty.

## 5. Removing the volume dependence

Fix $q$ first. Take the cutoff subsequences of
Numbers §3 on the selected periods. For each
fixed $d$ there are finitely many reflected
cells. The coefficient words at this limit
are actual linear combinations of completed
products, possibly with fewer labels or none.
Indeed the blocks with surviving fields have
tests supported away from all their pair
diagonals by Separation (1). Its averaged
singletons are those of Translations. Use the
inverse of Translations (5) as needed to write
them in the provisional hierarchy, with fixed
scalar coefficients at this limit. No bound
uniform in $q$ for the separate coefficients
is needed in taking the cutoff limit. Fixed
smooth joint tests with the original margins
follow by Limits §4. The reflected choices are
the conjugate transports with the word reversed,
including all source signs. Use a radial cutoff
or transport the chosen cutoff with the cell.
For scalar terms the reflected coefficient is
its conjugate and the support may be empty.
All terms in a cell have the same parity, and
a constant is possible only in even parity.

Thus the reflection forms of Limits §2 and
the four-axis chessboard argument of Limits §4
apply to each entire cell word. These are the
forms of the original hierarchy after taking
the cutoff limit. We require no positivity of
a separate cutoff measure. With the other
cells vacant take the power $1/M_{\rm c}^4$
of (1). More generally the bound for finitely
many prescribed occupied cells is the product
of the respective rooted bounds. For each
fixed list the constant of one cell is
independent of the other cell lists. One may
take separate filled estimates for them. This
proves for the one-cell insertion the estimate
$$
            C M^{-h/8}
              \prod_{\substack{i\\\mathrm{original\ labels}}}
                        \|f_i\|_{C^{r_0}}                           \tag{6}
$$
at the cutoff limit with a fixed finite order
$r_0$. We restored the profile norms by
multilinearity. It suffices to take the
maximum of the per-position orders above
for every sublist and reflected image.
The estimate holds also with the provisional
words translated together by any vector of
the closed level-zero cell. In that assertion
use a fixed larger cell for the bounds on
the translates, preserving the group gaps.

## 6. Returning to the original physical numbers

On one group let $D=C-P_N C$ of Translations (5)
and $D'=C'-P_N C'$ of Numbers (5). Use these
identities on the integrated polynomial for
that group alone. At the cutoff limit both
$D,D'$ are bounded on each compact list and
$$
              |(D'-D)_I|\le C_I M^{-1/8}                           \tag{7}
$$
on unit profiles. To see this, use the finite
logarithms in Numbers (5). Every term of the
difference telescopes with one $Z'-Z$ on a
sublist, bounded by (6) even at all translates
in the average. Other factors use (6) with
$h=0$. The cutoff limits in the average are
justified at fixed $q,d$ by Numbers (7),
Limits (1) and the compact translation net
of Translations §3. Thus only the logarithm
of an already normalized polynomial with
constant one enters (7).

The scalar changes factor across groups by
their diagonal support. Acting on the whole
source insertion for a group and extracting
its assigned coefficient gives
$$
     \overline A'_q-\overline A
       = e^D(A'_q-A)+(e^{D'}-e^D)A'_q .                            \tag{8}
$$
Here the multiplication means the signed
source convolution over sublists. In the
first term of (8) the variable group remains,
unless that difference is zero. The second
term supplies the same small factor in a
number by (7). A group with no difference
uses the bounded exponential alone. There
are at most a fixed number of terms per
cell. Use the arbitrary assignments of §4
at the cutoff limit before summing over
these terms. This proves (1) with bars,
including for the reflected words, and
then (6) with bars. In particular there
has been no averaging of separate vacuum
expectations on a list with contacts.

For every fixed $q$ choose limits of the
bounded field and multiple numerical
coordinates in Tuning (9) and Numbers (6)
along the selected periods. Take a common
diagonal choice at all integer $q$ on the
countable finite basis lists, after the
corresponding cutoff choices. These choices
leave the fixed target limits unchanged.
The numerical grids in Numbers (6) become
the ordinary integral of the indicated
diagonal derivative by Riemann convergence
at fixed period. The other terms at fixed
$q$ are completed tests at fixed distances
on the surviving fields. Use Limits and
Translations on them. All coefficients on
a sublist remain independent of the rest.

Equation (6) now holds in four-space with
bars and the same constants. In particular
for one complete list $I$, any compact box
and some finite $r$,
$$
 \boxed{\displaystyle
 \left|(\overline Z'_q-\overline Z)_I(\Phi)\right|
            \le C_I M^{-1/8}\|\Phi\|_{C^r}.}                       \tag{9}
$$
Here $\overline Z'_q$ denotes the just
specified separated expression at the
limits and $\overline Z$ the original
completed physical functional. For a
joint test on $p$ positions use a smooth
extension by zero and cutoffs in a larger
box. Each tensor Fourier mode with index
$k\in\mathbb Z^{4p}$ costs at most
$C(1+|k|)^{p r_0}$ in (6). Take
$r=p r_0+4p+2$ by integrating by parts
in a largest component, as in Limits §4.
The remaining weight is summable. For
several separated groups keep separate
boxes or a finite partition preserving
their margins. Total derivatives are
read on the original profiles as in
Derivatives (8), increasing the required
order by the total number of derivatives.
All reductions precede the application
of the pair multipliers. A unit insertion
has no cutoff and is read separately.

This gives simultaneous convergence as
$q\to\infty$ on the same hierarchy, with
the common smooth radius $a_q$ and the
sublist coefficients specified above.
The bound is for the removal of that
radius. It supplies no rate of convergence
in depth or in period.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
