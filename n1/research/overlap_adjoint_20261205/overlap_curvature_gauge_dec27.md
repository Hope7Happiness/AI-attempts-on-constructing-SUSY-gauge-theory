# A nonzero gauge variation on a single fixed observation level

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **4389351951c3d0d7d885a6ddcad02f286ae80fcb**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Fields (2)–(5), Lemma 2](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Four (1)](overlap_original_current_four_dec27.md)
  **bb8b8165a172ced83decfb314c9997e7bf02706b**.
* [Reflection (12)–(14), §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Birth §§1–2](overlap_division_birth_dec25.md)
  **170603305e81144c98941902622042c53fb9ad61**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Columns (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Hybrid (1)–(4)](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Test (1)–(5)](overlap_variation_test_dec27.md)
  **bbac3c67c66feaaab80ab5bd755b87d49e6ec1c9**.
* [Short (3)–(9)](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Equations (1), (15), Theorem 1](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Symmetry (1)–(6), Theorems 1–3](overlap_schedule_symmetry_dec26.md)
  **3d37f7dc1b91786a7556e9a66f32785911267f97**.
* [Pair, Theorem 4](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Matrix (1)–(3)](overlap_original_current_matrix_dec27.md)
  **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
* [Current (1)–(5)](overlap_marginal_current_dec27.md)
  **ded8854379930864d38f6ac3f2b21acf75ce1a54**.
* [Gauge (1)–(7)](overlap_marginal_gauge_dec27.md)
  **ec581b658b70975412b0f395bc928f2358c1d897**.

Use the zero vacuum energy selection of Symmetry,
Proposition 1. Keep its common schedule and the same
subsequences as in Limits. For a smooth spin test $f$,
let $R_N(f)$ be the two-charge row of Current (1),
with $Z_N=k_1/(a_N\Lambda_N)$ and the relative link
coefficient $q_N$ there. Use $\mathcal I_N$ for the
part acting on the observation in Gauge (2)–(3).
We prove that for each output chirality there are a
fixed level $t$, a bounded gauge observation $Y$ at
$t$, and a separated physical word $W$ away from
$\operatorname{supp} f$, with
$$
 \boxed{\displaystyle
  \lim_d\lim_N Z_N q_N\,\mathcal I_N(\mathcal E_2(f),W_N;Y)
   =\lim_d\lim_N \mathcal I_N(R_N(f),W_N;Y)\ne0.}                 \tag{1}
$$
Subscripts on words denote the actual physical insertions.
The test can be constant on the entire enlarged region
of the observation. The word may be taken of the charge
opposite to the current. The assertion concerns the
derivative of the conditional expectation in Gauge.
There is no requirement of a pointwise derivative of
either a mask or the observation.

## 1. A closed space of clover measurements

Use the proper signed permutations in four Euclidean
directions. At even parity the central element of the
spin double cover acts trivially. Average first over
the eight diagonal sign changes of product one. On the
image the remaining action factors through the ordinary
permutations of four objects. Average over the identity
and the three double transpositions, then subtract the
average over all permutations. This gives a projector
on the even field and profile coordinates through weight
four. All three averages use the normalized finite group
measure. They commute with the transport maps by
Reflection §5, including their inverses on the reading
spaces.

Here is its full image. Write $F_{ij}$ for the curvature
in the oriented coordinate plane $ij$ with orthonormal
coordinate labels $i,j$, and the dot for the given
adjoint metric. Use the three even orderings
$(i,j,k,l)=(1,2,3,4),(1,3,4,2),(1,4,2,3)$.
For each take
$$
 F_{ij}\cdot F_{ij}+F_{kl}\cdot F_{kl},\qquad F_{ij}\cdot F_{kl}.
                                                               \tag{2}
$$
Keep the two independent differences within each list
of three. No sum is intended on the chosen plane labels.
Indeed a pair of planes survives the first average only
if coincident or complementary. The double transpositions
interchange opposite planes and fix each unordered
partition. On the second list the sign of reordering
the four axes cancels the product of axis signs by
properness. The permutation action is the ordinary one
on the three partitions in both lists. This proves the
four-dimensional assertion within the curvature sector.

At weight three, equal-chirality pairs are alternating
spin pairs by color contraction and thus scalars for the
proper group. Opposite chiralities give a vector. Neither
survives the three operations. At weight four the remaining
terms of Four (1), including the derivatives on the lower
profiles, have two spinors and one vector index. For equal
chiralities the inversion of all axes acts by a minus sign
from the vector and a plus sign on the pair. For opposite
chiralities the space is a sum of vector tensor squares,
since the two Weyl representations tensor to the vector.
On a vector tensor square the diagonal sign average keeps
only the four diagonal entries. The double transpositions
are transitive on them, so their average already equals
the permutation average. Numbers also disappear.
This accounts for all $21+64+24+6$ nonscalar coordinates.

In particular the ordered inverse of Columns (7) on a
vector of this image at the reference level has only the
four coordinates (2) at the start. The raw stencil map
of Fields preserves the number of letters, also after
the signed average. Thus the retained **singleton** on
a fixed smooth scalar profile $g$ in these coordinates
is a linear combination of fixed bounded gauge functions
of the level-$t$ links, plus a number. Its basis consists
of the corresponding masked clover differences on $g$,
without the factors of $t_t$ or the inverse matrix.
Here $t_t$ is the link unit of Step. For fixed sufficiently
large $t$ the coefficient matrix is bounded in $N,d$
by Columns (8), Products (3), (6) and the bounds on
the fitted numbers on this fixed interval. The mask
is the retained regular test of Birth. Its local reads
stabilize on the enlarged box as in Test §4.
No assertion about the letter content of the *integrated*
array is needed.

## 2. A nonzero physical flux

The change $I_q$ of Symmetry, Theorem 3, at an interior
level $q$ intertwines these proper group operations.
For the free comparison this follows also from Short
(6)–(8). In (2) any Wick pair would leave no factor and
is omitted. The raw clovers, constant factors and common
supports respect the same actions. The reading and
ordered change to the reference do so by Reflection §5.
Hence the image under $I_q$ is still in (2).

For the chirality of $\mathsf Q_\alpha$ in Symmetry
(6), take the difference of the squares of two distinct
components of the anti-self-dual curvature, that is of
$\bar F$ in the dotted spin frame. Concretely use
$F_{ij}-F_{kl}$ on each of the first two orderings of
(2) in the orientation where this is the dotted
component. Reverse the sign between the two planes
for the other orientation. The square uses the same
adjoint metric. The difference belongs to the displayed
image.

To see that the free variation is nonzero, set the
second dotted component to zero in the free jets.
The first is a nonzero linear functional of
$\bar F_{\dot\beta\dot\gamma}$. By Symmetry (6)
its variation is that functional on
$k_2\partial_{\alpha\dot\beta}\bar X_{\dot\gamma}$,
with $k_2\ne0$. For fixed $\alpha$ the symmetric
dotted derivative is arbitrary. The massless Weyl
equation removes its alternating part. Set both the
first curvature component and the selected derivative
component in one and the same unit color direction,
using an independent odd generator for the latter.
The variation of the square is twice their pairing,
which is nonzero. The constant curvature and first
spinor jet can be prescribed independently on free
solutions as in Equations §1. No total derivative
has been set to zero.

By Symmetry, Theorem 3(b), after multiplication by its
phase and $a_q^{1/2}$ the corresponding variations in
the short-distance coordinates tend to this nonzero
element modulo the converging null spaces. Fix one
large $q$. There is therefore a fixed vector $V$ of
(2) with $\mathsf Q_\alpha V\ne0$ in the physical
quotient. Exchange the dotted and undotted components
for the other chirality.

By definition of that quotient there are a profile
$g$ and a word $W$ supported away from it, with
$\omega(\overline O(\mathsf Q_\alpha V;g) W)\ne0$.
Take $f$ equal to the indicated spin component near
$\operatorname{supp} g$, with compact support away
from $W$. Write $J^u$ for the current of Matrix,
before the fixed nonzero conversion of Pair, Theorem 4.
Then Symmetry (1)–(3) gives
$$
   \omega\big(J^u(\partial f)\,O(V;g)\,W\big)\ne0,\qquad
   \omega\big(J^u(\partial f)\,W\big)=0 .                          \tag{3}
$$
The second equality is conservation away from the
other insertions. It also discards the subtracted
mean of the singleton. Split $W$ into homogeneous
pieces of the exact charge modulo four and use the
opposite charge in (3). Equivalently expand the
centered words and select a nonzero summand.
All spin profiles use their original transitions
on the lift.

## 3. Detecting (3) at fixed resolution

We detail the uniformity in the period. For any fixed
separated list $P_N$ of physical fields away from $g$
one has, at fixed $d,t$ before increasing either,
$$
 \limsup_{N\to\infty}
 \left|\omega_{d,N}\big((O_t(V;g)-O_N(V;g))P_N\big)\right|
       \le C M_{0,t-1}^{-1/40},\qquad M_{l,u}=a_l/a_u .             \tag{4}
$$
$O_t$ uses the retained prescription of Hybrid §1 on
the same history. Include the same final change of
Translations on its singleton. The constant is independent
of large selected $d,t$. We will use the empty list and
the list $J^u(\partial f)W$ of (3). The latter uses fixed
physical coordinates for the current. After (4) it is also
permissible to use the converging coordinates of Matrix
at fixed $t$.

Here is the extension of Test (1) needed in (4).
Place a copy of the configuration in each cell of
Limits §3, with the reflections there. Take one group
of one label for each separate position, and use one
distinguished difference in each cell. Choose common
margins and side $\ell$ before the two regulators,
large enough to include all the supports and the
enlargements from the retained masks for all large
$t$. In Limits (2) take $p=1$ and $\Delta$ the maximum
weight in the list including $V$, so that
$$
 \delta=1/40,\qquad \kappa_*=\max(\Delta-4,0)+4\delta.
$$
Use $D+1$ derivatives at the indicated $D$ of Limits
and the finitely many further ones for derivative
labels. In a cell use one source for both starts
of the distinguished label, with opposite signs.
The other labels enter only at $N$. Insert the retained
ones by Hybrid §2. All cross-group subtractions vanish
by their diagonal support. All singleton scalars are
subtracted on the respective starts. The final common
translation change cancels for a difference and the
ones for the other positions can be expanded separately
on complementary sublists as in Test §3.

For a contributing subset $I$ of labels let $k(I)$
count distinguished labels in it. Multiply each combined
array by $\lambda_l^{k(I)}$ at level $l$ with
$\lambda_l=M_{l,t-1}^{1/40}$ for $l<t-1$, one
otherwise. A singleton costs before radii at most
$C M_{0,l}^{\Delta_i-4+\delta}$ by Products (6).
For a distinguished singleton below $t$ the same bound
includes $M_{l,t-1}^{-1/20}$. This pays its weight,
leaving half that exponent. Use the additional output
cover unit once as in Limits §3 for the placement sum.
At $t$ both lists use separate bounds. Hence the local
sum $g_l$ of Limits (3) still costs at most
$C r_* M_{0,l}^{-2\delta}$ with the radii there.

For $b\ge2$ groups the support gain of Hybrid (3)
and Limits (4) is unchanged. The input sets partition
$I$, hence $k$ is additive. With $L=L_{l+1}$ the
additional loss for restoring the weights is at most
$L^{k(I)/40}\le L^{2(b-1)/40}$. The factor inside
the supremum of Limits (4) is therefore
$$
   L^{2(\kappa_*+1/40)(b-1)}
       \exp(-2c_0(b-1) M_{0,l}^{19/20}).
$$
The positive count of nonlinear hits is unchanged:
take the two input costs at $t$ on their own ordered
lists and on every other step the cost after the
linear subtraction. The retained guard uses the
original support and the physical flags have their
original multiplicity. Thus the small-radius induction
of Test (3) applies with this $\kappa_*$. At the
finitely many early levels absorb one factor
$L^{1/40}$ per distinguished label by reducing its
radius. At a mixed scalar extraction the direct
cost to restore all terminal weights is at most
$M_{0,l+1}^{2(\kappa_*+1/40)(b-1)}$, summable
with the spare cover as in Limits (5).

For $m=d/\ell$ the filled coefficient after multiplication
by $\lambda_0^{m^4}$ is bounded by $C^{m^4}\exp(C'd^4)$
from Limits (6)–(7). The fixed number of further
singletons per cell changes $C$ only. At fixed $t,d$
pass to a subsequence attaining the upper limit in
(4), then to limit points of the finitely many
retained coefficients and numbers. Their bounds here
need only be for fixed $d,t$ by Products and the
finitely many steps to zero. Reflection (13)–(14)
applies to their reflected copies. Each cell is now
a linear combination of physical insertions and
retained observations, with the prescribed margins.
The chessboard inequality of Limits §4 takes the
$m^4$-th root, giving (4) since $d^4/m^4=\ell^4$.
For (3) the whole cell has even parity. An odd cell
has vanishing single-cell expectation.

Choose $t$ large enough that the right side of (4)
for the nonempty list is less than one fourth the
absolute value in (3). At this fixed $t$ write
the retained singleton as the sum of its bounded
coefficients on the four tests of §1 and a number.
The number is bounded in successive upper limits:
use (4) with the empty list, the physical singleton
limit and the limits of the fixed four tests in
Limits (8). Consequently its contribution to the
nonempty test vanishes in those limits by the second
identity of (3). If all four measured entries vanished
in the iterated limit, the first identity of (3)
would contradict (4). Choose a test $Y$ with nonzero
entry. The argument permits the matrices and numbers
of the retained start to vary with both regulators.
Only the test selected from the four is held fixed.

Finally the supports of $W$ do not meet the support of
$f$. All secondary tests of Current (2) vanish. On the
right of that result the contact coefficients on $W$
also have zero tests. The single mean is zero by
parity. Thus the limit is precisely
$\omega(J^u(\partial f)W Y)$, with the current
on the left. The even $Y$ contributes no permutation
sign. Gauge (3) now proves (1). In particular there
are $c>0,d_0,N_0(d)$ for which the absolute value
on the left before taking the limits is at least
$c$ for all selected $d\ge d_0$, $N\ge N_0(d)$.
This gives one gauge test in the current channel.
It does not measure the normalization of a pure
gluino equation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
