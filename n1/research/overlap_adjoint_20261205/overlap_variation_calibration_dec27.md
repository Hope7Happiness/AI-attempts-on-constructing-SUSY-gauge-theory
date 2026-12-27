# The physical spin coefficients of the weight-four gluino equation

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **c82eeb35faeda2a43eacd8ab0d8e14ba8041d797**.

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

## 1. Which numerical coefficients

Use total weight four, the even physical null space of
Equations (15) and the fixed projection $V\mapsto V_N$
of Null §2. In Equations (1) there are twenty-four
summation-by-parts relations. They have independent
first-derivative profile entries from the six bilinears.
The sixteen further relations are the gluino equation
times a gluino. Indeed the ordinary weight-four sector
has dimension $85$ with $69$ independent free fields
by Table 1 there. The sixteen spin entries span its
equation sector. There is no gauge equation multiplier
of weight one in this construction. The summation-by-parts
rows in Equations (5) have identically zero variation.

Expand $R^{V_N}$ in this basis, using Equations (12)–(13)
including the reference conversion of Null (13). Denote
the array of coefficients of the sixteen rows in (2) of
Equations by $\alpha_{d,N}(V)$, with the first spin label
that of $DX$ and the second that of its multiplier. In
this notation $a_r^4$ at the reference level $r$ is
outside $\alpha$, as in Equations (13). The coefficient
multiplying the centered spinor in the deletion, before
applying $1-D$, is exactly
$$
             g_{d,N}(V)=2a_r^4 h_N^{-2} C^{-1}\alpha_{d,N}(V).    \tag{1}
$$
This is Deletion (2) with the physical coefficients
restored. Use the specified $X$ coordinates of Equations
§2 throughout. Any fixed change of row basis must be
expanded back into these entries first.

**Claim.** The linear maps (1) have norm limits, first as
$N\to\infty$ at each sufficiently large selected $d$ and
then as $d\to\infty$. No further choice of subsequence
is needed. The assertion concerns exactly (1), including
$h_N^{-2}$. We do not assert convergence of $\alpha$ with
this factor removed.

## 2. A left inverse on the observed coefficients

Use the fixed level $t$ and the six observations of Test
(5). Write $Y_{ij}$ for the observed spin pair with
$i<j$, and extend it by $Y_{ji}=-Y_{ij}$, $Y_{ii}=0$.
Here $i,j$ enumerate spin components. The site sum,
common mask, color contraction and profile in all entries
are those of Test. For a numerical spin matrix $g$ write
$n(g)$ for its infinitesimal action on the six columns.
Thus on the ordered pair,
$$
 Y_{ij}\ \longmapsto\
       \sum_{\substack{k=1,\ldots,4\\\mathrm{spin\ components}}}
         \big(g^i{}_k\,Y_{kj}+g^j{}_k\,Y_{ik}\big).                \tag{2}
$$
The matrix has the output pair as its row and input pair
as its column. For a skew coefficient matrix $b$ of
bilinears, the coefficient after the variation is
$g^T b+b g$. Extend matrix entries antisymmetrically in
either pair of labels. For three distinct components
$i,j,k$ the following formulas recover all sixteen entries:
$$
 \begin{aligned}
 g^i{}_k&=n(g)_{kj,ij},\\
 g^i{}_i&=\tfrac12\big(n(g)_{ij,ij}+n(g)_{ik,ik}
                                 -n(g)_{jk,jk}\big).
 \end{aligned}                                                     \tag{3}
$$
There is no sum in (3). The diagonal entry in a pair is
$g^i{}_i+g^j{}_j$. For off-diagonal entries the second
term in (2) still contains the original $i$ so cannot
contribute to the pair $kj$. This proves (3) with the
ordering signs included.

Take a smooth test $f_0$ equal to one on the entire
finer neighborhood of these six measured pairs. Such
a compact neighborhood can be fixed before the cutoff
or period limit. Indeed each column has displacement at
most $2(J_l-1)(L_l-1)a_l$ at a step $l\to l-1$ by
Spin §2. The sum over $l>t$ converges since $J_l$ grows
at most linearly and $a_{l-1}\le a_t3^{t+1-l}$. The
mask of Birth §1 is unchanged by the spin replacement.
Put the enlarged neighborhood in a fixed cell for
Period (1), using the periodic continuation of $f_0$
on the large tori. There is no requirement of disjointness
between $f_0$ and the second physical profile.

For each matrix $g$ evaluate the replacement
$B_t(1-D)(f_0 g)_N$ of Deletion §1 against the six
physical labels $P_{N,j}$ of Test and the six $Y_i$.
Denote the resulting linear map to six-by-six matrices
by $H_{d,N}$. In this matrix notation $i,j$ now enumerate
pairs, with $j$ the physical row. For the replacement
without $D$, the evaluation is exactly
$A_{d,N}n(g)$ with $A_{d,N}$ of Test (5). All spin signs
in $B_t$ are scalar, so this last assertion holds before
averaging. In particular there is no unmeasured right
leg on which a second deletion is needed.

Apply Deletion (1) to each of the sixteen fixed matrix
units. By finite dimensionality this gives convergence
in map norm:
$$
 \begin{aligned}
  H_{d,N}&\longrightarrow H_d,\qquad H_d(g)=A_d n(g),\\
  H_d&\longrightarrow H_\infty,\qquad H_\infty(g)=A_\infty n(g).
 \end{aligned}                                                     \tag{4}
$$
Test §4 proves that $A_\infty$ is invertible. Apply (3)
after multiplication on the left by $A_\infty^{-1}$.
This gives a fixed left inverse of $H_\infty$ on the
matrix space. Consequently there is $c>0$ with
$$
       \|H_{d,N}(g)\|\ge c\|g\|
         \qquad(d\ge d_0,\ N\ge N_0(d)).                           \tag{5}
$$
For example choose twice $c$ as the reciprocal of the
norm of this left inverse, then make the map difference
in (4) smaller than $c$ by the two successive choices
of thresholds. No estimate for the rate of growth of
the physical row coefficients was used here.

## 3. Recovering the coefficients

For a null vector $V$ take the same thirty-six tests of
Incidence (1) with the actual row $R^{V_N}(f_0)$. Write
the resulting matrix as $J_{d,N}(V)$. There is just one
physical spectator of dimension three in each test.
Its only nonempty incident sublist has
$W_J=4+(3-4)=3$. Thus **no second row** occurs in
Incidence (3), even when $f_0$ meets the second profile.
That result and its period limit give the two successive
limits of $J_{d,N}(V)$. In particular the matrix is bounded
beyond the successive thresholds. On the other hand the
identity (2) of Deletion is exact:
$$
                    J_{d,N}(V)=H_{d,N}(g_{d,N}(V)).                \tag{6}
$$
Equations (5) and (6) first bound the unknown matrix (1).
Now at fixed $d$ use
$$
 \|H_d(g_{d,N}(V))-J_d(V)\|
 \le \|H_d-H_{d,N}\|\,\|g_{d,N}(V)\|
                  +\|J_{d,N}(V)-J_d(V)\| .
$$
The right hand side tends to zero. Applying (3) to
$A_d^{-1}J_d(V)$ gives the limit $g_d(V)$. Repeat with
$A_\infty^{-1}J_\infty(V)$ to obtain $g_\infty(V)$.
Carrying this out on one fixed basis proves the two
norm limits claimed in §1. The reconstructed value is
independent of the detecting tests as it is the limit
of the very same matrices (1). The choice of physical
projection and of the equation representatives has
been kept fixed.

## 4. Return to the whole low-field list

For any test $f$ and any completed list of the thirty
low fields, the individual output term of Incidence (1)
for $R^{V_N}(f)$ equals the replacement of Deletion with
$f g_{d,N}(V)$. Apply (1) of Deletion with the bound
just proved. Spin (3), (9) and Period (1) on the fixed
matrix units then give, on the original prescription,
$$
       \lim_{d\to\infty}\lim_{N\to\infty}
        \mathcal I_N(R^{V_N}(f),T;Y)
          =\nu_s(f g_\infty(V))(T;Y).                              \tag{7}
$$
On the right $\nu_s$ denotes the spin multiplication of
Spin in the two limits on local observations. This also
equals the corresponding coefficient of Incidence (4),
since $W_J<4$ on every nonempty incident sublist.
Equivalently the same value follows from the first line
of Euler (1) with the physical subtraction on the left
of Euler (3), by its bound (5). Equation (7) includes
the shared graph and coincident physical profiles,
with the joint test prescription of Limits §4.

Injectivity in (5) is for a **given spin matrix** acting
on the measured coefficients. It does not imply that
$V\mapsto g_\infty(V)$ has rank sixteen. In particular
the twenty-four profile rows act by zero before passage
to the limit. This argument also does not normalize a
gauge equation, a secondary nonscalar insertion of
Null (15) with possibly unbounded null part, or a
transformation on a general measured open color line.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
