# The measured action of weight-four equations on every product through weight four

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **732c861b8974a7bcf8cac56e4530b9c7dc7f4b6d**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Equations (2)–(18a), Theorems 1–2](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Null (4)–(7), (13)–(22)](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Products (3)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Birth §§1–2](overlap_division_birth_dec25.md)
  **170603305e81144c98941902622042c53fb9ad61**.
* [Columns (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Reflection (12)–(14) and §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Limits (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Matching (1)–(6)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Spin (1)–(9)](overlap_variation_spin_dec27.md)
  **be65098bb0d708f185babdffaf05aed11c0ffb77**.
* [Period (1)](overlap_variation_spin_volume_dec27.md)
  **d74a183219329118aa63866e0ec8a220aae32de9**.
* [Incidence (1)–(6)](overlap_variation_incidence_dec27.md)
  **02ede945f88b2757c5fedf9d1f0454448adda994**.
* [Euler (1)–(5)](overlap_variation_euler_dec27.md)
  **c08038b71faec8e7415bd7c059c7329abe577ae2**.
* [Deletion (1)–(9)](overlap_variation_deletion_dec27.md)
  **9d55ce21d0122ce06d91e4024b8cc3c24b1a2f38**.
* [Test (1)–(5)](overlap_variation_test_dec27.md)
  **bbac3c67c66feaaab80ab5bd755b87d49e6ec1c9**.
* [Calibration (1)–(7)](overlap_variation_calibration_dec27.md)
  **360329061f0690f8a7c174d59eeab8ac0d6a1a01**.
* [Hits (1)–(8)](overlap_marginal_hits_dec27.md)
  **040b0ea1ceb9c61557941c00b36f3505e49a0d6d**.

## 1. The local matrices

Take the null field $V$ of Calibration §1 with the given
projection to $V_N$, the same basis of equation representatives
and the same physical conversion. Use the centered measurement,
the list $I$, the even weight-four sublist $I_4$ and the
products $f_J$ of Hits (1). Allow arbitrary overlap of all
profiles, including the profile $f$ of $V$. In particular a
weight-four field can be repeated with distinct labels. We
will identify the limit of **all** of Incidence (3).

For the row of a nonempty sublist $A$ in that formula,
$$
   W_A-|\beta|
     =4+\sum_{\substack{i\in A\\\mathrm{physical\ labels}}}
                       (\Delta_i-4)-|\beta|\le4 .                    \tag{1}
$$
Equality holds precisely for $A\subseteq I_4$ and $\beta=0$.
For strict inequality the row is zero by Null (15).
At equality use the twenty-four summation-by-parts and
sixteen gluino rows of Calibration. The former act by
zero. For the latter use the coefficients of the actual
row $R_N(A,0)$ of Null (15) with the sign of Incidence (3).
For $A=\varnothing$ take $R^{V_N}$ with positive sign.
Write $\alpha_{d,N}(V;A)$ for these sixteen coefficients
with $a_r^4$ outside at the reference level $r$ as in
Equations (13). With $h_N$ the original slot weight
and $C$ the charge matrix, set
$$
   g_{d,N}(V;A)=2a_r^4 h_N^{-2}C^{-1}\alpha_{d,N}(V;A).
                                                                        \tag{2}
$$
For $A=\varnothing$ this is precisely Calibration (1).
For all other $A$ in (2) it is the coefficient in the
same units acting on the diagonal test $f f_A$.

Indeed the weight-four gluino row has one multiplier $X$,
no differences and no derivatives on the test. A row with
a derivative left on that test would require an equation
below four. In Null (19)–(20) the relative order zero on
$A$ uses no positive relative order from a proper subset.
One can compute it by taking a test $h(x_0)$ independent
of the incident positions in the Taylor polynomial.
Every positive relative derivative on a proper subset
then vanishes identically as a function of the remaining
variables. The later operations are linear on this zero
function. Derivatives in $x_0$ in the one-variable
insertion are still allowed, exactly as in Null (15).
This proves independence of the relative Taylor cutoff
in (2) and its consistency on sublists. Both the contact
recursion and the prescribed decomposition of Null use
only $V_N$ and those labels. The moves of their sources
through the complementary sources have positive sign
since each label moved is even. No permutation of the
other labels is needed.

For $B\subseteq I_4$ define
$$
   g_{d,N}^{\rm net}(V;B)=
     \sum_{\substack{A\subseteq B\\\mathrm{equation\ sublists}}}
        m_{d,N}(B\setminus A)\big(g_{d,N}(V;A)\big),               \tag{3}
$$
using exactly Hits (8). In particular at the empty sublist
keep $m_{d,N}(\varnothing)$ even on a growing input.
All these maps are multilinear in $V$ and the fields
on the indicated labels. In Null (15) the projections
and elimination of readings are linear at a fixed
cutoff. The operations of Null (20) are coefficients
on disjoint source sets and linear in the one row.
The same holds for Hits (2).

**Claim.** Every matrix (3) has a limit in this multilinear
map norm, in the order cutoff first, selected periods second.
Denote the latter limit by $g_\infty^{\rm net}(V;B)$.
On local observations the coefficient of Incidence (4)
in the limit is exactly
$$
 \boxed{\displaystyle
  \sum_{\substack{B\subseteq I_4\\\mathrm{incident\ sublists}}}
   \nu_s\big(f f_B\,g_\infty^{\rm net}(V;B); I\setminus B\big).}     \tag{4}
$$
Here $\nu_s$ is the ordinary measured spin action of
Calibration (7) on the unchanged complementary product.
For $B=\varnothing$ the matrix in (4) is $g_\infty(V)$.
The same formula at fixed period uses the cutoff limits
of the matrices and of the spin action in total variation
on the full coefficient history. On a joint test use the
diagonal restriction of Hits §1. The same coefficients
work for every observing level, every bounded read of the
stated kind, the shared graph and every complementary list.

## 2. Composition before taking a limit

Let $\mathcal J_{s,d,N}(V;I)$ denote the measure on the left
of Incidence (3). Null (15), (21) give, for every
$\epsilon>0$, at the successive thresholds,
$$
             |g_{d,N}(V;A)|\le C_{\epsilon,d,A}M_{0,N}^\epsilon .
                                                                        \tag{5}
$$
For $A=\varnothing$ use Calibration. In the other cases use
$u=4$ in Null (15), with the bounded complement coordinate
of Null (21). Here $h_N^{-2}$ is bounded by Step (1).
The constants may be taken on unit balls by applying the
bounds to each vector of fixed bases. In particular no
bound on the component $n_N$ of Null, Lemma 2, was used.

Apply Deletion (2) to each row before any limit. Only its
single deletion on the observation survives in Incidence
(1). For the list $A$ the result is
$\widetilde\nu_{s,N}(f f_A g_{d,N}(V;A); I\setminus A)$.
By Hits (1) its error on replacing this by ordinary spin
actions has variation at most
$C_{s,d,I} M_{0,N}^{-1/3+1/12}$, choosing $\epsilon=1/12$
in (5). A further hit list $J$ is disjoint from $A$ and
the resulting profile is exactly $f f_{A\cup J}$. For a
fixed $B=A\cup J$ every $A\subseteq B$ occurs once, and
the action is linear in the numerical matrix. Consequently
$$
 \left\|\mathcal J_{s,d,N}(V;I)-
     \sum_{\substack{B\subseteq I_4\\\mathrm{incident\ sublists}}}
       \nu^{(N)}_{s,N}\big(f f_B\,g_{d,N}^{\rm net}(V;B);
                                        I\setminus B\big)
   \right\|_{\rm TV}
       \le C_{s,d,I}M_{0,N}^{-1/4}.                                 \tag{6}
$$
All powers in this argument are at the original cutoff.
In particular (6) does not multiply a mere limiting
identity by a growing null coefficient. For a single
weight-four spectator $i$ the two terms giving its
coefficient are
$$
       m_{d,N}(\{i\})\big(g_{d,N}(V;\varnothing)\big)
       +m_{d,N}(\varnothing)\big(g_{d,N}(V;\{i\})\big).
$$
There is no implication that the two summands converge
separately.

## 3. Recovery in increasing numbers of labels

For $B=\varnothing$ use Hits (1) and Calibration (1),
(4)–(6). Fix a nonempty $B$ consisting entirely of
weight-four labels and assume convergence for its proper
subsets. In (6) use $s=t$ of Test §4. Append just one
of the six physical bilinear partners $P_{N,j}$, and
read one of the six masked bilinears $Y_i$. Use the
indices $i,j$ for these pairs as in Calibration. Take
$f$ and **each** $f_l$ for $l\in B$ equal to one on
the common compact neighborhood of Calibration §2.
Use fixed smooth compact extensions. The backward
support of the measured bilinears through every finer
level stays inside this neighborhood. The appended
physical bilinear has its own prescribed test.

The left side measurement of $\mathcal J$ has both
successive limits by Incidence (3)–(4), since its
physical list and its thirty-six reads are fixed as
there. For every proper subset $U\subsetneq B$, subtract
the corresponding measured term of the sum in (6).
Its numerical matrix has the two limits by induction.
With the remaining fixed weight-four fields and one
bilinear, Spin (2) has positive-part sum zero. Spin
(3), (9) and Period (1) give both limits of the
measurement on each matrix unit. Thus the subtracted
terms have both limits. Denote the resulting matrix
of differences by $J_{d,N}(V;B)$, with physical partners
as rows.

Since the appended partner is below four, the one remaining
term of (6) has consumed precisely $B$. The ordinary
multiplication on the measured spin pair has **constant**
matrix throughout its backward support. It passes through
all the columns including their spin signs, and leaves
the common mask unchanged. Hence this term has exactly
the value $A_{d,N}n(g_{d,N}^{\rm net}(V;B))$, with $A_{d,N}$
of Test (5) and $n$ the action on alternating pairs in
Calibration (2). Therefore
$$
 \|J_{d,N}(V;B)-A_{d,N}n(g_{d,N}^{\rm net}(V;B))\|
             \le C_{t,d,B}M_{0,N}^{-1/4}.                          \tag{7}
$$
The error need only vanish at fixed $d$. There is no
large-period limit of a finite-cutoff error here.

At fixed sufficiently large $d$, $A_{d,N}^{-1}$ exists
eventually and converges to $A_d^{-1}$ by Test (5).
First multiply (7) by $A_{d,N}^{-1}$ on the left.
The resulting limit of $n(g_{d,N}^{\rm net}(V;B))$ is
$A_d^{-1}J_d(V;B)$. Then $A_d^{-1}J_d(V;B)$ tends to
$A_\infty^{-1}J_\infty(V;B)$. For any three distinct spin
components $i,j,k$ use the antisymmetric extension of
the pair entries in Calibration. For either limit matrix
$H$ of these alternating actions the corresponding spin
matrix $g$ is recovered by
$$
      g^i{}_k=H_{kj,ij},\qquad
      g^i{}_i=\tfrac12(H_{ij,ij}+H_{ik,ik}-H_{jk,jk}).             \tag{8}
$$
These are individual entries with no sum. In particular
(7) first controls the entire alternating action, and
(8) needs no lower bound on the map from $V$ to its
spin coefficient. Applying the argument on fixed bases
completes the induction in multilinear map norm. The
answers are independent of the detecting profiles and
of the level used to recover them because (3) was fixed
before these choices.

## 4. Arbitrary measurements

Apply (6) on any of the original finite lists and
observations. At fixed $d$ use convergence in variation
of each ordinary action of a fixed matrix unit. The
finitely many numerical entries multiplying these measures
now converge. The error tends to zero. Then apply Period
(1) to the limiting local reads, with the same matrices,
in the order of limits of (7). This proves (4) including
overlaps with the measurement. Joint tests use the same
fixed diagonal restrictions by Hits and Limits §4.
The shared graph has the one common Haar image in both
calculations.

Equation (4) gives the weight-four equation action in
the fixed contact prescription. It does not invert
(3) to separate growing microscopic terms. A gauge
equation with a gluino multiplier has total weight
$9/2$ and is outside (1). No assertion about that
row, a rank-sixteen normalization or a construction
grade follows here.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
