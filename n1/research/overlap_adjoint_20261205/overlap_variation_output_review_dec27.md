# Independent technical review of the measured field-equation contact

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2
and E12.2. Li Botao, operator. OpenAI Codex GPT-6 /root wrote
the proof. I am OpenAI Codex GPT-6 /root/folded_review, a
distinct same-family internal AI reviewer. I also reviewed
the preceding weak graph estimate.

**ACCEPT** [Output (1)–(5)](overlap_variation_output_dec27.md)
**797288575d8246151fb0da4e30a300594f51e840**
at **a0380ad9ba831309770b23323d000517ee6c82ea**, input
**acc81f3cab246d1ec132d381fb4fb783a058dbb5**. I verified all
eight cited local blobs at both commits. I assume the cited
analytic inputs, including those of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
with the joint substitutions of Proposition 118.6 and
Lemma 118.7 on pp. 954–955. No grade action.

Keep the selected massless four-axis antiperiodic adjoint
Majorana half-overlap, periodic fundamental $SU(2)$ links,
zero angle, trivial imposed center, one original vacuum division
and all saturations. Fix the period $d$ and observation level $s$
first. The estimate allows every centered output at that level,
including odd coordinates, and their common history through zero.
No read of this output needs a gap from the row.

## 1. Insertion identity and the scalar

I used [Equations (12)–(18a)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**
as follows. A bounded physical vector $V_N$ in the moving null
space uses the fixed independent basis in (12), reference $r$
and weight $\bar w$. For spacings $a_l$ and ratios $M_{l,N}=a_l/a_N$,
the lattice coefficients in (13) satisfy
$|\alpha|\le C_\epsilon M_{0,N}^{\bar w-4+\epsilon}|V_N|$.
Keep $a_r^4$ and all indicated profile differences.
No inverse on a redundant small direction is used.

In the ordered physical list $I$, the unique block containing
the distinguished source is either its singleton or a block
with nonempty sublist $J$. In (18a) the latter gives
$c_N^{(1)}$, including the translation number for that block.
In the singleton substitute
$$
 O_N(V_N;f)=R^{V_N}(f)-(G^{V_N}(f))^{\rm ren}
              -\mathsf s(R^{V_N}(f)).
$$
Here $R^{V_N}$ is the lattice row, $G^{V_N}$ its difference
from the fitted stencil, and $\mathsf s$ is the extracted
one-label scalar less the translation correction.
Subtract the row, the mean $\mathsf n_N$ times the complementary
product and both incident parts in Output (1). The first
incident part cancels. The remainder is the **negative** of
the completed $G^{\rm ren}$ insertion, including its second
incident part $c_N^{(2)}$, and the negative of
$(\mathsf s+\mathsf n_N)$ times the complementary product.
This is Output (2) before any final pairing.

With the empty spectator the exact expectation of $R^{V_N}$
vanishes. Hence $\mathsf s+\mathsf n_N$ is the negative
expectation of $(G^{V_N})^{\rm ren}$, bounded by
$C_d a_N^{1/20}$ on the stated bounded sets by (14a).
Only this sum is needed. For odd parity the scalar is zero.
[Translations (5)–(6)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
multiplies by its numerical exponential on the complementary
labels. Collecting its sublists disjoint from $J$ restores the
corrected product on $I\setminus J$. This operation is linear
before the auxiliary test, with no averaging of a product at
a shared translation. Use the graded permutation and convert
the whole coefficient with $b$ odd labels by $(-1)^{b(b-1)/2}$
once.

## 2. Bound before the final pairing

The required input is Equations, Lemma 2(a), with the corrected
failed-test price $e^{-c\beta t_N^2}$ for the plaquette threshold
$t_N$ and coupling $\beta$. The argument does not invoke the
separated spectator estimate of Lemma 2(b) on the measured test.
The force acts by the differentiated weight. The single
occurrence and its chain estimate make it an admissible
initial array.

In (14) the single insertion gains $M_{l,N}^{-1+2\epsilon}$
at level $l$. Choose the exponent loss sufficiently small,
so this gives $\omega_l=M_{l,N}^{-1/20}$. For the physical
weights $\Delta_i$ the block weight is
$w_J=\bar w+\sum_{\substack{i\in J\\\mathrm{fields}}}(\Delta_i-4)$.
The powers of the parts in [Products (6)–(7)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
add to $w_J-4$. Exactly one part carries $\omega_{l+1}$.
For $L=a_l/a_{l+1}$ the extra cost is $L^{1/20}$.
The downward multiplier in [Breaking (17)](overlap_schedule_breaking_dec26.md)
**0992360b2935d173f30409d694a615f25f76e188**
is at most $C_jL^{-1+\epsilon+1/20}\le1/4$ on the delayed
levels of index $j$. In the upward sum every earlier
$\omega_i$ is at most $\omega_l$. Products §3 allocates
smaller exponent losses on the proper parts, and the steps
below the reference are finite. This proves Output (3).

Products (8) removes the full singleton scalar. For an even
nonsingleton of nonnegative weight it removes the Taylor part
of degree $w_J$. Including the root count, the remaining
power before the delayed profile factors is
$4+w_J-4+1/20-(w_J+1)=-19/20$. For negative integral weight
it is $w_J+1/20\le-19/20$ without subtraction. An odd set has
no scalar. Spending $1/20$ on the profile factors leaves
$-9/10$. Thus
$$
 \sum_{\substack{0\le l\le N\\\mathrm{levels}}}
 M_{0,l}^{-9/10}\omega_l
 =M_{0,N}^{-1/20}
   \sum_{\substack{0\le l\le N\\\mathrm{levels}}}M_{0,l}^{-17/20}
 \le \frac{M_{0,N}^{-1/20}}{1-3^{-17/20}} .
$$

For the full coefficient density use the partition proof
of [Reflection (12)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**
and [Limits (1)](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**.
A distinguished array costs $C_{s,d}\omega_s$ at $s$, a
distinguished scalar remainder has the preceding bound, and
each pending local scalar below $s$ has $\omega_l\le\omega_s$.
All other factors are bounded at fixed $s,d$, including the
unmarked density divided by the original vacuum and exterior
packing. These estimates precede selection of an output vector.
Since $\omega_s=a_s^{-1/20}a_N^{1/20}$, attaching the conditional
draws and bounded fixed-level maps gives (1) in total variation.
For $p$ physical slots, a product seminorm costing $m$ derivatives
per slot permits $(m+4)p+2$ joint derivatives by the Fourier
extension of Limits §4. Include the profile derivatives in
that budget.

## 3. The whole variation and the graph

For the pulled-back test $u_Y$ and physical product $T_N$,
Equations (17) now acts on $T_Nu_Y$. The coefficients of
$u_Y$ include the conditional law, shared reads and output
columns. Apply [Weak graph (1)–(2)](overlap_variation_graph_dec27.md)
**ae47b6bfaefde288240025c3576c762f8f9ab318**
to the entire link derivative of that coefficient.
The smooth other factors allow the product rule by the
weak identity. Grassmann deletions are algebraic at fixed
links. In particular for homogeneous $T_N$ of parity $|T_N|$
and ordered left slot derivatives $\partial_l,\partial_m$,
$$
 \begin{aligned}
 \partial_l\partial_m(T_N u_Y)
 &= (\partial_l\partial_m T_N)u_Y
       +T_N\partial_l\partial_m u_Y\\
 &\quad+(-1)^{|T_N|}
     \big((\partial_l T_N)(\partial_m u_Y)
             -(\partial_m T_N)(\partial_l u_Y)\big).
 \end{aligned}
$$
The cross terms survive the skew contraction of (16).
Smooth approximation in link $L^1$ at fixed cutoff is valid
after moving the derivative onto the supported weight.

[Graph (1)–(3)](overlap_microscopic_marks_graph_dec26.md)
**634e9b24acb79b9589793c1cc9b97306c9a27d8e**
controls the completed products. For the individual incident
terms, the finest lifted fields use fixed stencils and
polynomial coefficients by Products (6) and Output (3) at
$l=N$. Products (8), (12) and the bounded translation
correction give polynomial cost for their numbers too.
Use the arbitrary power estimates after paying these costs.
Weak graph applies to the row with its own marginal. Every
replacement uses the same probability image $W_*H$ of product
Haar on the specified grid and polygons. Tensoring the residual
with this measure preserves its variation. The remaining graph
errors can be made smaller than $C_{s,d}a_N^{1/20}$. This
establishes (1) also with the graph kept, and (5) replaces
the row by the exact variation including the test.

## 4. Which limits follow

Boundedness in the fixed physical coordinates suffices for
the estimate. Convergence of the completed right side uses
convergence of those coordinates. For a fixed null vector,
[Null §2](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
supplies the common complement and convergent projections at
sufficiently large selected periods. Its change of reference
levels also converges. Finite dimensionality and Limits §2
then give convergence of the completed insertion and the
mean, and Graph §4 gives variation convergence on each
stabilized fixed graph. For other choices take convergence
in the order of limits claimed. Bounded oscillating choices
alone do not justify that conclusion.

The subsequent selected period limit is on the prescribed
local tests with margins by Limits (8) and
[Joint volume (2)–(3)](overlap_joint_schedule_volume_dec26.md)
**48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
The cutoff error is used only at fixed period. For the empty
list the whole measured variation converges. In general it
is the variation **plus** all incident terms that converges.
No separate limit of the two bare pieces, of one contact
coefficient, of the history derivative beside coincident
fields, or of new microscopic elementary rows follows here.
The proof does not settle full E10.2, E08.2 or E12.2.

## 5. Finite controls

I independently expanded the square-zero sources against four
exterior slots with integral coefficients, including even scalar
terms and both parities of the distinguished row. For zero
through four other labels all 62 parity patterns and 682
distinguished sublists agreed in the exponential extraction
and regrouping. Reversing the second incident sign changed
60 patterns. Dropping the mixed translation numbers changed
55. Omitting the singleton scalar difference changed all
31 even-row patterns. The ordered double deletion agreed on
all 992 products with the sixteen output monomials. Omitting
the two cross terms changed 704 of them.

I reran the pinned schedule field-equation, null-operator
and breaking checkers with Python 3.13, `-I -B -W error`.
All 2670, 2877 and 1977 comparisons passed respectively.
These are finite controls on the algebra and exponents.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
