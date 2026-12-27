# Simultaneous point separation in operator norm, vacuum sectors and measured words

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **55e81f64ea134121184072f965d4b108e409535e**.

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

* [Separation §1, (1)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Tuning (1)–(9)](overlap_dimension_four_tuning_dec27.md)
  **1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
* [Numbers (1)–(7)](overlap_dimension_four_numbers_dec27.md)
  **8e8a8195463204d1f36d2e93d6d8deba526de73f**.
* [Uniform volume §§1–6, (1)–(9)](overlap_dimension_four_volume_dec27.md)
  **3c92ee439af322716b14d5bf81bbfe63c4451c87**.
* [Selection §§1–2](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Limits §§3–5, (2)–(11)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Translations §§2–4, (5)–(10)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Slab §§1–3, (1)–(5)](overlap_diagonal_density_slab_dec26.md)
  **3baf44b89977cfbce4ebb808ea7e96fdb85e9341**.
* [Fibers §§1–3, (1)–(6)](overlap_diagonal_density_fibers_dec26.md)
  **8b774d4f37e5013115ad45d2af33023fc6f9d25b**.
* [Tempered §§1–2, (1)–(4)](overlap_diagonal_density_tempered_dec26.md)
  **d86d12b4a6a882aa7330ddf524ee465583071b7c**.
* [Supported §§1–4, (1)–(6)](overlap_diagonal_density_supported_dec27.md)
  **c199245d2fb51aaf35eac4d83980bfa8955e12bd**.
* [Adoption §§1–4](np-D12-supported-selection-adoption-dec27.md)
  **f0aa2ce1b04dc6c98b0bd6797a25064e0efc42a5**.
* [Evaluation §§1–4, (1)–(4)](overlap_joint_covariance_evaluation_dec27.md)
  **b05723c06ecd352845b0eed53e1d945ec387f16e**.
* [Joint space §§1–4, (1)–(7)](overlap_joint_covariance_space_dec27.md)
  **dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**.
* [Measured §1, (1)](overlap_joint_stress_measured_dec27.md)
  **4ce4f2a83f8b636b03723e37bc880a1b0f563936**.

## 1. Operator estimate with two free time margins

Use Selection at its almost-everywhere choice
with $e=0$. Use $A'_q,A$ **with bars** of Uniform
volume §1 on the original four-space hierarchy.
In this note retain those bars explicitly. The
coefficient $\overline A'_q$ uses the limiting
fields, the block coefficients of Tuning (9)
and the numbers of Numbers (6). It is a finite
sum of original completed lists on joint tests
at fixed $q$. Different groups have a fixed
positive gap and may each contain arbitrary
coincidences. Use $h$ differences
$\overline A'_q-\overline A$, and either word
on every other group. Call the resulting
ordered product $E$ and its joint test $\Phi$.
Here $h$ counts groups, not positions.
Write $M=M_{0,q}$.

Put their compact supports in the open slab
$0<x_4<\tau$. Let $\mathbf O(E,\tau)$ be the
operator of Slab §1 and $H$ the nonnegative
energy. For integers $k,l\ge0$, with $r$
a sufficiently high finite order, we have
$$
 \boxed{\displaystyle
 \|(1+H)^k\,\mathbf O(E,\tau)\,(1+H)^l\|
             \le C M^{-h/8}\|\Phi\|_{C^r}.}                       \tag{1}
$$
The operator is understood by bounded extension.
The constant is independent of $q$ for large
$q$. It can depend on the support margins
and the fixed list.

First take tensor tests and $k=l=0$. Choose
a side $\ell=3^i/2$ and integer $m$ as in
Slab §2 so the supports still have an upper
margin at $\tau'=\ell/m\le\tau$. Choose
$\ell$ also large enough in the spatial
directions. Work at $\tau'$ and add the
remaining heat on the right. For a vector
$\psi$ in the span of the separated words
in a small box of Slab §1 write $B$ for the
formal adjoint times the insertion at $\tau'$.
With $n$ a multiple of $m$, Slab (1) gives
$$
  \|\mathbf O(E,\tau')\psi\|^2
  \le \|\psi\|^{2-2/n}
                  \langle\psi,B^n\psi\rangle^{1/n}.                \tag{2}
$$
In the $2n$ interior slabs of this product
the reflected insertion has the reversed
order and reflected coefficients. In one
time cell are $m$ separate copies, some
reflected, with $mh$ variable groups.
There is a common positive margin between
the groups in consecutive slabs. The two
endpoint words occupy their own cells.
Translate the full geometry to common
grid faces, using the corrected products
at the limit. The limiting numbers are
integrals of constant-coefficient jets,
the pair multipliers depend on differences
and the original completed words obey
Translations (1). This permits the shift
also for $\overline A'_q$ with the same
coefficients. Reflections at nongrid
positions in this description amount
to translated reflected data with that
same rule. No finite-cutoff positivity
at a fractional shift is required.

Use Uniform volume (6), (8) with bars, on
each cell of this assignment at fixed $n$,
then take both limits there. It permits the
finitely many copies and their adjoints as
separate groups. In applying its filled bound
one transports each group including all its
coefficients. A reflected pattern is the
conjugate image at a grid plane translated
by a finite displacement inside the reference
cell, so the translated estimates and the
reflection rule give the same bounds. For
example a common radial cutoff can be kept
on every image. There is no need for a
different field fit on a displaced copy.
The same two interior patterns repeat up to
full cell shifts. Each endpoint bound is
independent of $n$ and $q$. The interior
constants are independent of the endpoint
lists by the separate chessboard estimates.
Consequently with $f_i$ the individual
profiles of $E$,
$$
 \langle\psi,B^n\psi\rangle
   \le C_\psi
     \left(C M^{-mh/8}
       \prod_{\substack{i\\\mathrm{positions\ in}\ E}}
                           \|f_i\|_{C^{r_0}}^m\right)^{2n/m}.       \tag{3}
$$
All profiles of the interior word are counted
once per copy. Even when a numerical block
removes all positions, the corresponding
profile costs are in the bound.

Apply (2), take $n$ to infinity through these
multiples and take the square root. This gives
(1) at $k=l=0$ on a dense domain. At fixed
$q$ Slab (2) already identifies every term
as a bounded operator, so the bound holds on
the entire space. Use the same Fourier series
as in Uniform volume §6 in the operator norm,
with $r=pr_0+4p+2$ for $p$ positions, and a
finite partition respecting the margins.
To identify this sum with the actual
insertion one may use convergence with
all derivatives at fixed $q$. This avoids
any assertion of uniform boundedness for
a single uncompensated term of the cut
expression.

Take $u>0$ smaller than both margins.
Slab (3) puts $e^{-uH}$ on each side
of the shorter insertion. The bound
just proved on that interval and
$\sup_{t\ge0}(1+t)^j e^{-ut}<\infty$
for $j=k,l$ prove (1).

## 2. The supported vacuum

For $\lambda$ in the simultaneous set of
Fibers use $\mathbf O_\lambda,H_\lambda,
\Omega_\lambda,\omega_\lambda$ there.
Estimate (1) applies also in each such
sector with the same constants. To justify
this on the **existing** set, at fixed
$q$ regard the difference as a finite sum
of completed tests, including numerical
terms multiplying the empty word. The
simultaneous bound of Fibers (2) for finite
linear combinations gives
$$
        \|\mathbf O_\lambda(E,\tau)\|
                          \le\|\mathbf O(E,\tau)\|.
$$
Indeed for any finite list take the
rational combinations and dense tests
used in that construction, then pass in
operator norm on both sides. An empty
term uses the heat of length $\tau$.
The heat factorization holds in every
such fiber by Fibers (3). In particular
$$
 \begin{aligned}
  |\omega_\lambda(E)|&\le C M^{-h/8}\|\Phi\|_{C^r},\\
  \|(1+H_\lambda)^k[E]_\lambda\|
        &\le C_k M^{-h/8}\|\Phi\|_{C^r}
                                  \qquad(\text{positive supports}).
 \end{aligned}                                                       \tag{4}
$$
For the first line translate all positions
into a slab before applying Fibers (4).
For the second use Fibers (5). The order
and constants can be increased for the
chosen compact box.

Thus every point of the adopted compact
set inside this simultaneous set, in
particular the selected $y_*$ of Supported
§4, obeys (1) and (4). The common coefficients
were chosen before passing to the sectors.
No new mean subtraction in a sector is
used. For compact polynomial tests one can
apply Supported (6) at each fixed $q$ to
every term with precisely its two distant
reflected preparations. Then let $q$
increase in (4). The argument does not
exchange the preparation limit with a
moving separation radius.

## 3. No restriction on the translates in the distribution bound

For a single difference on $p$ positions in
arbitrary translates of a fixed cube of side
$b$, the estimate extends to every Schwartz
test $\Phi$ with the following bound, uniform
in the same sectors:
$$
 \left|\omega_\lambda\big((\overline A'_q-\overline A)(\Phi)\big)\right|
 \le C M^{-1/8}
   \max_{|\alpha|\le r}\sup_{y\in\mathbb R^{4p}}
            (1+|y|)^{4p+2}|\partial^\alpha\Phi(y)|.                \tag{5}
$$
We give the localization at the level of the
**difference** to avoid constants depending
on distances between the boxes.

For tensor tests group the time intervals as
in Tempered §2, joining intervals at distance
at most one. Each time component fits a slab
of width between $1/2$ and $p(b+1)+1$ with
margins $1/4$. In each such slab choose spatial
grid offsets by Limits §5, using
$\ell>p(b+2\delta_0+2a_0)$ with fixed
$\delta_0>0$. Take $\ell$ large enough that
for every one of the allowed widths $s$ and
$m=\lceil\ell/s\rceil$ we have
$0\le s-\ell/m\le s^2/\ell<1/8$. There are
only finitely many choices for $m$.
The spatial cells used by the profiles in
one slab number at most $p$. Regard the
labels in each such cell of that slab as
one group.

The uncut word restricts to the juxtaposition
of these groups. So does the cut word once the
support radius of $\eta(\cdot/a_q)$ is less
than both $2\delta_0$ and one. Every block term
across a gap vanishes on the joint test and
the cross multipliers are identically one.
The signs of grouping the two words are the
same. In the difference telescope the ordered
groups, using one group difference with cut
groups on one side and uncut ones on the other.
No crossing of time intervals within one group
or operator product for simultaneous spatial
pieces is assumed.

For each time component repeat (2)–(3) for
its full insertion at width $\ell/m$. Apply
the cell bound separately to each of its
occupied spatial cells. The patterns containing
the chosen difference have one factor
$M^{-m/8}$ per corresponding interior time
cell, and all the other patterns use $h=0$.
There are at most $p$ spatial cell constants
per time cell. Each is uniform by the fixed
margins after translation to a reference cell.
Choose the period for every fixed configuration
and $n$ before taking the root, and then use
the simultaneous fiber bound of §2. This gives
the gain $M^{-1/8}$ on the slab containing
the difference, with bounded norms on the
others. Compose only the successive time slabs
using Fibers (3), with heat contractions in
all intervening gaps. This proves the tensor
bound independently of the translates, since
there are at most $p$ telescoping terms.
The joint Fourier argument of §1 and the
translated smooth partition of unity of
Tempered (3) give (5). At fixed $q$ the
separated expression acts on Schwartz tests
by diagonal restrictions, integration in
scalar positions and multiplication by smooth
functions of differences with bounded derivatives.
These are continuous operations on Schwartz
spaces. Thus the extension by the partition
is the indicated expression.

## 4. The retained measurements

Use the physical list of Evaluation §1, with
one measured apparatus including all its
overlaps, the common graph $W_0$ and the
retained polynomial start $t(N)$ even on
sublists. At fixed $q$ use exactly the same
separated expression in the polynomial
positions, keeping the other arguments in
the joint functional. For the following
identity write $F$ for the joint test and
$\mathcal M$ for its full measured evaluation
in the order of Evaluation (1).
For one difference,
$$
 \omega_\infty\big((\overline A'_q-\overline A)(F)\big)
   =\omega_\infty^{\rm phys}
           \big((\overline A'_q-\overline A)(\mathcal M F)\big).
                                                                    \tag{6}
$$
The analogous slab insertion on the joint
space is the polynomial insertion on the right
by Joint space (6)–(7). On the left the blocks
and pair factors act only on polynomial
positions. There is no cutoff between two
measurements or between a polynomial position
and a measurement.

Indeed the scalar test factors in Separation
(1) are independent of all measured arguments.
The diagonal profile derivatives precede
those factors, and commute with $\mathcal M$
by Evaluation §2. So do all numerical
integrals and changes of order with their
signs. A block has the total parity of its
inputs, and collecting the entire measured
list first uses exactly the same signed
permutation. Apply Evaluation (2) to the
result at this fixed $q$. No derivative
estimate on the pair factors is needed in
passing to large $q$ after this identity.

For $j>0$ smooth measured positions use
Evaluation (3) with its separate order $m$
and the required polynomial order $r$. On
compact charts (4) or Uniform volume (9)
bounds (6) in absolute value by
$$
       C M^{-1/8}
          \sup_{W_0}\|F(W_0;\cdot)\|_{C^{r+(m+4)j+2}} .            \tag{7}
$$
At $j=0$ use order $r$ and the indicated
finite variation bound. This also applies
to the completed measured rows with the
tail bounds of Evaluation. In a sector use
the same polynomial insertion on $\mathcal M F$
as given by the decomposition of the slab.
This gives (7) for the resulting sector
readings and (1) for their operators with
the measured test cost. It does not require
a separate pointwise law for the microscopic
graph in a prepared sector. For separated
products of several differences on a joint
test use (1) with the corresponding $h$
after one full evaluation. In particular
no product of individual mean readings was
used for touching measured regions.

All these conclusions use the retained
measurement prescription. They do not
identify the coincidence of a mark born
at the microscopic depth with a link or
a block field there, or the positive-degree
coefficients of a microscopic Legendre
response.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
