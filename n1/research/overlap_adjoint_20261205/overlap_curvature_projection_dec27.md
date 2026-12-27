# Recovering the gauge coefficient of every null spinor in the current channel

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **69322088d78bfd905472b0d6557afc1d95182987**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Equations (1)–(18a), Theorems 1–2](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Null (4)–(7), (13)–(22)](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Products (3)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Breaking (4)–(17)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits (1), (8), §§2–4](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Graph (1)–(3)](overlap_microscopic_marks_graph_dec26.md)
  **634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
* [Weak graph (1)–(5)](overlap_variation_graph_dec27.md)
  **ae47b6bfaefde288240025c3576c762f8f9ab318**.
* [Variation (1), (7)](overlap_joint_schedule_variation_dec26.md)
  **12bdbf486f0432f8c14c37b4f4e2107536bf0b27**.
* [Output (1)–(5)](overlap_variation_output_dec27.md)
  **797288575d8246151fb0da4e30a300594f51e840**.
* [Incidence (1)–(6)](overlap_variation_incidence_dec27.md)
  **02ede945f88b2757c5fedf9d1f0454448adda994**.
* [Matrix (1)–(3)](overlap_original_current_matrix_dec27.md)
  **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
* [Regulator parts (1)–(5), §2](overlap_schedule_regulator_parts_dec27.md)
  **c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
* [Full rows (1)–(4)](overlap_complete_breaking_dec26.md)
  **5a929d45142dc5b2042a37236fb186f63c0bc7cb**.
* [Supercurrent (4)–(14), Lemma 2](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Separated (1), §3](overlap_physical_current_deletions_dec26.md)
  **edab90a8a9682744de1942fb76ac6a3278f9a0cc**.
* [Deletions (1)–(4)](overlap_composite_contacts_dec25.md)
  **02e29204efe6f5ff3735143eb36d3046fb870056**.
* [Columns (1)–(2)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Current (1)–(5)](overlap_marginal_current_dec27.md)
  **ded8854379930864d38f6ac3f2b21acf75ce1a54**.
* [Detector (1)–(4)](overlap_curvature_gauge_dec27.md)
  **69042975e1d9bbeacd82ed3324b76ff3aa3908df**.
* [Short (3)–(9)](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Reflection §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Gauge (1)–(7)](overlap_marginal_gauge_dec27.md)
  **ec581b658b70975412b0f395bc928f2358c1d897**.

Use the same zero vacuum energy selection as Detector.
Work with plus output and the charge $-1$ of the
supercurrent. The other output uses its own reflected
coefficients throughout. We use all five formal
coordinates of Supercurrent §3 before factoring out
any identities. These are multiplicities of the output
spin representation. The two output components of each
row have common coefficients.

## 1. The four null directions

In the order $(v_1,v_2;x_1,x_2,x_3)$ of Supercurrent
(4), (7), the two $v$ entries test currents on first
derivatives of the profile and the three $x$ entries
use the ordinary profile. In these coordinates the
free summations by parts and the two free equations
have the following rows:
$$
 \begin{pmatrix}
   1&0&1&0&0\\
   0&1&0&1&0\\
   0&0&1&0&1\\
   0&0&0&0&1
 \end{pmatrix}.                                                    \tag{1}
$$
The first two signs follow by moving the central
difference of the stencil to the test. The last two
rows are Supercurrent (11). The minor on columns
$1,2,3,5$ has determinant one.

For completeness, these exhaust the free null space
in the channel. Equations, Lemma 1, gives only the
three types used in (1). Average any representation
of a null spinor over the proper spin group of the
lattice and project the charge. Summation by parts
has multiplicity two by Supercurrent, Lemma 2. For
the Dirac equation the only multiplier is a curvature.
The endomorphisms of the output Weyl space are the
scalar and the corresponding three-dimensional half
of the two-forms, by the chiral Clifford matrices.
The even diagonal signs on the six planes have three
distinct nontrivial characters, equal on complementary
planes. In each character the half of the two-forms
has dimension one. A proper signed permutation fixing
a plane and reversing the orientation of its complement
and itself acts with the same sign on the two. To
distinguish the two halves use the permutation
$(13)(24)$ on the first pair $12,34$. It exchanges
these planes, hence the intertwiner to a specified
half must kill the other eigenspace. Conjugate for
the other partitions. Transitivity then leaves one
coefficient. For the gauge equation the only multiplier
is a gluino. The maps between the opposite Weyl spaces
are the vector by the four Clifford matrices. The four
vector characters of the even diagonal signs are
distinct, and permutations are transitive, leaving
one coefficient here too. Lower weights and profile
derivatives of equations cannot occur by the same
weight count. Thus the dimension in (1) is four.
The two unprojected multipliers used below are the
ones of Supercurrent (9), (9a), with both charges
restored.

Use Equations (7)–(12) on this channel, with the
linear profile in units of the actual mesh $a_s$,
as in Equations §3. Use the actual common columns,
with (1) identifying the **readings**. In particular
a centrally differenced whole current need not be
the chosen stencil for its germ. Take the exact
summations by parts of Equations (5) for $S,T$ and
the charge-$-1$ projections of the two equations.
The summations by parts are sums of rooted terms
until the final site sum. The value on an affine
profile gives the stated $v$ reading. The two shifted
products have the same germ as the differentiated
current by the product rule on jets. This gives their
$x$ readings, also when a stencil for that germ uses
two separate derivatives. The remaining parts have
the lower reading estimates of Equations, Lemma 2.
For the other two rows the one-label estimate is
also Breaking (4)–(11). All maps here commute with
the proper group and the charge by Reflection §5
and Supercurrent §3. The joint spinor coordinate
space therefore has five dimensions at every level.

Write $\mathcal N_{d,N}$ for the span in this
channel of the four transported effective vectors
$\mathcal L_{N,r}^{-1}\mathsf w_i$ of Equations (9)
at period $d$ and cutoff $N$ with fixed reference
$r$. Equations (10) and the minor in (1) give
dimension four at large $N$. In applying Equations
(6) to a charge projection, split the **whole**
spectator into charges modulo four. Only the
opposite sector pairs, and there the unprojected
identity applies. Thus all iterated limit points
are physical null directions by Equations (13)–(15).
Conversely the short-distance inclusion of
Equations, Theorem 1, bounds the dimension of the
physical null space in this channel by four. Indeed
the maps of Short (3)–(8) intertwine the proper
group and charge. Take limits in the fixed
five-dimensional multiplicity space. The limiting
physical null space $\mathcal N$ has dimension four.

As in Null §2, choose finitely many separated
physical tests with joint kernel $\mathcal N$.
For all large selected $d$ their fixed-period
kernel has dimension at most four and contains
every limit point at this period. This proves
$\mathcal N_{d,N}\to\mathcal N_d\to\mathcal N$.
Use the projection $V\mapsto V_N$ of Null (13)
along a fixed complement to $\mathcal N$ in the
channel. It is an isomorphism on $\mathcal N$
onto $\mathcal N_{d,N}$ with uniformly bounded
inverse beyond the successive thresholds. All
changes between the one-label units and those
of Products at the reference are fixed as in
Equations §3.

## 2. Using both charges in the equation

For $V\in\mathcal N$ write $\mathcal L_{N,r}V_N$
in the four effective vectors $\mathsf w_i$ at the
microscopic level. Let $\alpha_1(V),\alpha_2(V)$
be its coefficients on the last two rows, depending
on $d,N$. By Equations (7), (10), (13) and the
uniformly independent readings, with $M_{l,s}=a_l/a_s$,
$$
   |\alpha_1(V)|+|\alpha_2(V)|
             \le C_\epsilon M_{0,N}^{1/2+\epsilon}|V| .
$$
Use the **full** row
$$
 a_r^4\big(\alpha_1(V)\mathcal E_1+
                       \alpha_2(V)\mathcal E_2\big).               \tag{2}
$$
The summations by parts have identically zero full
sum and operation. The difference between the row
with those terms included and the physical singleton
has the array bound
$$
  C_{d,\epsilon}|V| M_{0,l}^{1/2+\epsilon}
                       M_{l,N}^{-1/20}                             \tag{3}
$$
at level $l$. For the negative charge this is
Equations (11), (14), including the shifted profile
reads of (5) there. For the other charge use
Breaking (16a) **separately** on each equation.
Indeed for an arbitrarily small $\eta>0$ the two
contributions before multiplication by the coefficient
are bounded by a constant times
$$
 M_{l,N}^{-3/2+\eta}
       + M_{l,N}^{1/2+\eta} M_{0,N}^{-2+2\epsilon_1+2\eta},
       \qquad 0<\epsilon_1\le 1/100 .
$$
After paying $M_{0,N}^{1/2+\eta}$, their powers of
$M_{l,N}$ are $-1+2\eta$ and $-1+2\epsilon_1+4\eta$,
respectively. This gives (3) without an estimate
of the ratio of either coefficient to the current
normalization. There is no singleton scalar by
oddness. At a failed collar use the correction of
Equations, Lemma 2(a).

The following are consequences for measured contacts.
Let $I$ be a fixed physical list with its completed
product $T_N(O_I)$, and use the measurement, smooth
joint tests, signs and ordered source variables of
Incidence (1)–(4). Take the primary row (2) and add
the secondary rows of that calculation on all
nonempty incident sublists. This completed sum
converges in variation at fixed observation level
and period, then on the stabilized local tests.
Its limit is the operation of Incidence (4) for
$V$ in the fixed complement prescription.

To specify that statement, first use the singleton
$V_N$ in the physical product. Subtract the row
including the two summations by parts, with the
difference carried as an insertion of weight $9/2$.
Its incident terms use Breaking (14), (17) with
(3) and Output (3)–(4). In this calculation the
exact summations by parts may be removed after
summing on the primary position; use their rooted
entries in obtaining (3). In the primary term use
the whole operation of Equations (16) on the product
and the measurement, splitting by Incidence (1)–(2).
For the terms on the physical exponential use Null
(20), including the incident coefficients for the
difference just taken and the original singleton.
The first row on each nonempty sublist $J$ has weight
$$
          W_J=\tfrac92+
             \sum_{\substack{i\in J\\\mathrm{physical\ fields}}}
                                 (\Delta_i-4).
$$
This follows from Null, Lemma 1, with the bound on
$\alpha_i$ and (3) for the extra insertion. All
deletions and cross derivatives are taken before
any projection. Use (19), (15) of Null for the
subsequent rows. Terms on separated detectors are
exponentially small times a fixed inverse power
of $a_N$ by Equations, Lemma 2(b), for the full
rows. Hence the induction of Null (21) gives the
limiting complementary and scalar coordinates as in
Current §3. The induction for overlapping output
then uses Incidence (5)–(6), with (3) supplying the
first error $C_{s,d} a_N^{1/20}$ at level $s$.
The graph replacement of Incidence §3 applies since
the coefficients have the stated polynomial bound.
This proves the convergence claim in exactly the
same contact scheme. In particular the physical
measurement of a null direction separated from $I$
has limit $\omega(O(V;f)W Y)$ for $W$ a separated
word there, with no incident terms.

## 3. The coefficient as a ratio of measured values

Let $V_J$ denote the null vector of Equations,
Corollary 2, in these reference units, so its field
on $f$ is $J^u(\partial f)$, with the sign and
normalization of Current (1). Fix once the three
tests $f,W,Y$ of Detector (1) in the given chirality.
None depends on $V$. Recall that $R_N$ of Current is
$-Z_N(\mathcal E_1-q_N\mathcal E_2)$ and
$Z_N=k_1/(a_N\Lambda_N)$. Then
$$
 \boxed{\begin{aligned}
 \lim_d\lim_N \frac{a_r^4\alpha_2(V)}{Z_N q_N}
   &=\frac{\omega(O(V;f)W Y)}
           {\omega(J^u(\partial f)W Y)},\\
 \lim_d\lim_N \frac{a_r^4\alpha_2(V_J)}{Z_N q_N}&=1 .
 \end{aligned}}                                                    \tag{4}
$$
Both limits on the first line exist in linear map
norm. The ratio on the left can use $Z_N$ alone
in the denominator, since $q_N\to1$.

Indeed at each finite cutoff the primary output
of (2) for these tests is exactly
$$
 \begin{aligned}
 &a_r^4\alpha_2(V)\mathcal I_N(\mathcal E_2(f),W_N;Y)\\
 &\hspace{18mm}=\frac{a_r^4\alpha_2(V)}{Z_Nq_N}
                 \mathcal I_N(R_N(f),W_N;Y).
 \end{aligned}                                                     \tag{5}
$$
Use Gauge (1)–(3) here, including the derivative
of the draw law. No secondary row occurs since the
spectators are away from $f$. Both measured values
converge separately by §2 and Current. The second
one is bounded away from zero by Detector (1).
Division gives (4) on a fixed basis, hence in norm.
It shows in particular why the value is independent
of the successful gauge test. It is also independent
of the complement used to project $V$ at this weight, since
the limiting projection is the identity on $\mathcal N$
and the numerator on the separated list is the
physical singleton. Choices of all other coordinates
are kept fixed.

The functional in (4) has rank one and kernel of
dimension three. The finite kernels in $\mathcal N$
converge as subspaces in the successive limits.
Indeed project by subtracting $V_J$ times the
finite functional divided by its value at $V_J$.
This is a projection onto the kernel and converges
in norm by (4). Under $V\mapsto V_N$ its image is
exactly the span of the two effective summations
by parts and the effective gluino equation. Thus
this three-dimensional space has both limits,
without dividing by the length of any individual
transported row. This gives no separate convergence of
the individual lines or of the two-dimensional
summation-by-parts space.

## 4. A pure gluino variation with its physical coefficients

Subtract from the completed expression of §2 the
completed expression of Current (2) times the
actual scalar $a_r^4\alpha_2(V)/(Z_N q_N)$.
Use the same relative tests in both. The primary
term of this difference is **exactly**
$$
 \boxed{\displaystyle
   a_r^4\left(\alpha_1(V)+\frac{\alpha_2(V)}{q_N}\right)
        \mathcal I_N(\mathcal E_1,T_N(O_I);Y).}                    \tag{6}
$$
Here the measurement $Y$ is unrestricted in the
class of Incidence, including any exterior letters.
The two gauge terms cancel before the limits, since
the sign on $\mathcal E_2$ in $R_N$ is positive.
All remaining secondary terms are the differences
with this same scalar. Their sum **with** (6)
converges by §2, (4) and Current. In the notation
of Incidence (4) the resulting operation is
$$
    \mathfrak D_{V,f} Z[\eta;Y]-
       \frac{\omega(O(V;f_0)W Y_0)}
            {\omega(J^u(\partial f_0)W Y_0)}
                \mathfrak D_{V_J,f} Z[\eta;Y].                    \tag{7}
$$
Here $f_0,W,Y_0$ are the fixed tests of (4), while
$f$ can be any new test with its original spin
transition. We used one fixed set of complements
for all further sublists, as in Current §3.
Take coefficients with the ordered signs of
Incidence. The statement on joint profiles follows
by the same distributional interpretation there.
In particular the scalar in (4) is independent of
the profile on which the operation is being tested.

Whenever $h_{J,\beta}=0$ for $W_J-|\beta|\ge4$
on every nonempty sublist, there is no secondary
row at all. Then (6) itself converges as a measure
in variation at fixed $s,d$ and has (7) as its local
limit. This includes **every finite list of the six
bilinears with arbitrary coincidences**, since
$W_J=9/2-|J|\le7/2$, and any additional physical
groups away from the variation. In the latter case
every incident sublist containing such a position
has all its relative tests zero. There is no
restriction on the intersection of the measurement
with the supports. The operation in (6) uses
$2\gamma(F)\cdot P_+ D X/(h_Nt_N)$ of Supercurrent
with both input chiralities, and the whole
$(1-D)C^{-1}$ of Deletions (1) on the measured
word. The sign in field order is the relative
$\mathrm i^2=-1$ of that identity.

Neither (4) nor (6) proves that
$a_r^4(\alpha_1+\alpha_2/q_N)/Z_N$ has a limit,
or that (7) is nonzero. They give the pure
fermionic primary with the indicated physical
row coefficients. A bare $Z_N$ in their place
and separate limits of arbitrary secondary
terms would require further estimates.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
