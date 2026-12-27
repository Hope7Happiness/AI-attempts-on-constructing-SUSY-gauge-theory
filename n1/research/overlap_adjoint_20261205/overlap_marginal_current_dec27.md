# The two original equations in the measured current identity

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **9814b38122e1fd2ead15677aadeb8d4f3970a253**.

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
* [Breaking (14)–(17)](overlap_schedule_breaking_dec26.md)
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
* [Supercurrent (9), (9a), (14)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Separated (1), §3](overlap_physical_current_deletions_dec26.md)
  **edab90a8a9682744de1942fb76ac6a3278f9a0cc**.
* [Deletions (1)–(4)](overlap_composite_contacts_dec25.md)
  **02e29204efe6f5ff3735143eb36d3046fb870056**.
* [Columns (1)–(2)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.

## 1. Which row acts on the measurement

Use a smooth spin test $f$ with its spin transitions,
the two **whole** rows of Full rows, and the current
of Matrix before the optional physical factor of Pair.
Write $a_N$ for the spacing, $N$ for the cutoff and
$d$ for the period. Use the coefficients and current
scale of Breaking (8)–(12). Set
$$
 \begin{aligned}
  Z_N&=\frac{k_1}{a_N\Lambda_N},\qquad
  R_N(f)=-Z_N(\mathcal E_1-q_N\mathcal E_2)(f),\\
  U_N(f)&=J_N^{u_N}(\partial f)
       =\frac{\hat u_1 S[\partial f]+\hat u_2 T[\partial f]}
              {a_N\Lambda_N},\qquad G=R_N-U_N .                    \tag{1}
 \end{aligned}
$$
The brackets include the factor $a_N/(h_Nt_N)$ of
Matrix. The current is paired with the ordinary
derivative with a **plus** sign, contracting the vector
slots with the Euclidean metric. Use the coefficients
of the chosen output chirality throughout. We prove
the formula for plus output. Reflection of the spin
spaces and charges gives the formula with the other
output and its own coefficients.

Let $I$ be any fixed list of the local polynomial fields
of Products of dimensions $\Delta_i$. Use the completed
product $T_N$ of Matrix, with all the numbers of
Translations. For the exterior coefficient measurement
$Y$ and its pullback $u_Y$ use Incidence §1 at fixed
level $s$, including the shared graph. No separation
from any of the fields is required. Use the sign of
Incidence (3) throughout, with the sources of that
equation. Then
$$
 \begin{aligned}
 &\mathcal I_N(R_N,T_N(O_I);Y)(h)\\
 &\quad+\sum_{\substack{\varnothing\ne J\subseteq I\\
                         \mathrm{incident\ sublists}}}
     \ \sum_{\substack{|\beta|\le p\\\mathrm{relative\ Taylor\ indices}}}
        \pm\mathcal I_N(R_N(J,\beta),T_N(O_{I\setminus J});Y)
                                      (h_{J,\beta})                \tag{2}
 \end{aligned}
$$
converges in total variation at fixed $s,d$ on the selected
sequence. Here $h$ is the smooth joint test, $f\otimes\Phi$
for product tests, and $p$ is sufficiently large as in
Incidence. For $i\in J$ put $\xi_i=x_i-x_0$, with $x_0$
the equation position. Use $h_{J,\beta}=\partial_\xi^\beta
h|_{\xi=0}$ in coordinates $x_0,\xi$ and the other
positions. The secondary rows in (2) are Null (15)
applied by (5) below. They depend only on the corresponding
sublist and the physical prescription. They can occur only if
$$
       W_J-|\beta|\ge4,\qquad
       W_J=\tfrac92+\sum_{\substack{i\in J\\\mathrm{fields}}}
                                    (\Delta_i-4).                  \tag{3}
$$
In the subsequent limit on local reads the result is
Incidence (4) with the conserved current on the test
$\partial f$. This identifies the operation in the **same**
complement as Null. No equality of the row in (1) to
the row of a chosen cutoff projection is required.

## 2. Estimate of the difference in (1)

The two charge parts of $G$ must both be retained. By
Regulator parts (1)–(3), with the six remainders
$\Delta_N^i$ there and the central difference $\partial^c$
in physical units,
$$
 \begin{aligned}
 G^{(-)}(f)&=-Z_N\sum_{\substack{1\le i\le6\\\mathrm{breaking\ terms}}}
          \Delta_N^i(f)+J_N^{u_N}((\partial^c-\partial)f),\\
 G^{(+)}(f)&=-Z_N(\mathcal E_1^{(+)}-q_N\mathcal E_2^{(+)})(f).
 \end{aligned}
$$
Indeed the negative-charge row before multiplication
by $-Z_N$ contains $k_1^{-1}\operatorname{div}_N(\hat
u;f)$, which has the minus sign in Regulator parts (1).
For the six terms use the one-label array estimate in
Regulator parts §2. For the second line use Breaking
(16), (16a) on the selected cutoffs for each of the
two terms. The numbers $k_1,q_N,\hat u$ are bounded.

Here are the details for the profile error, before it
meets a second label. Write $M_{l,N}=a_l/a_N$ and
$L_i=a_{i-1}/a_i$ at levels $l,i$. In each coordinate
direction $\mu$, Taylor's formula on the lifted segment gives
$$
  |a_N(\partial^c_\mu-\partial_\mu)f(x)|
    \le \tfrac16 a_N^3
       \sup_{|t|\le a_N}|\partial_\mu^3 f(x+t e_\mu)|
    \le \tfrac16 M_{l,N}^{-3}\|f\|_l .
$$
Here $e_\mu$ is the coordinate vector and the last norm
is Breaking (3) on the hull with these shifted reads.
One may use the stronger profile norm with length
$b_l^2a_l$ on the same hull. As in Regulator parts §2,
sum the single bare current columns in absolute norm
before multiplying by this supremum. Their cost through
level $l$ is at most
$C_{J_N}\prod_{i=l+1}^N(C_{J_i}L_i^{1/2})$
by Columns (2), since each of the $L_i^4$ children
has lowest weight $7/2$. Here $J_i$ is the schedule
index of Step. By its delays and Breaking (12) the
contribution after division by $a_N\Lambda_N$ is at most
$$
 \begin{aligned}
 C_\epsilon M_{0,N}^{1/2+\epsilon}M_{l,N}^{-5/2+\epsilon}
    &= C_\epsilon M_{0,l}^{1/2+\epsilon}M_{l,N}^{-2+2\epsilon}.
 \end{aligned}
$$
The exponent loss can be taken arbitrarily small.
All pieces are admissible by Breaking, Lemma 1 and
the finite shifted stencil and profile derivative just
used. The derivative reads at $N$ come with $a_N$.
Thus $G$ is one odd raw label of weight $9/2$ without
singleton scalar, with array per root bounded by
$$
          C_{d,\epsilon} M_{0,l}^{1/2+\epsilon}M_{l,N}^{-1/20}.
                                                                    \tag{4}
$$
No estimate here drops the central difference correction
in an unsubtracted product.

## 3. The secondary rows and the limit

By Matrix §2, $U_N$ is the actual singleton in the
physical product with bounded converging reference
vector and the indicated derivative. Use Equations
(18a) for this product. In that identity replace its
singleton by $R_N-G$. Call the incident terms from the
exponent $c_N^{(1)}(J)$, including the translation
correction. Let $c_N^{(2)}(J)$ be the incident terms
for $G$ of Breaking (14). In the output notation of
Output §1, with profiles suppressed, this gives
$$
 \begin{aligned}
  \mathcal H_{s,N}[T_N(U_N O_I)]
  ={}&\mathcal H_{s,N}[R_N T_N(O_I)]\\
     &+\sum_{\substack{\varnothing\ne J\subseteq I\\
                         \mathrm{incident\ sublists}}}
         \pm\mathcal H_{s,N}[(c_N^{(1)}(J)+c_N^{(2)}(J))
                                  T_N(O_{I\setminus J})]
       +E,\qquad \|E\|_{\rm TV}\le C_{s,d}a_N^{1/20}.              \tag{5}
 \end{aligned}
$$
Indeed the difference in (5) is the negative of the
output with $G T_N(O_I)$ and its subtractions.
Estimate it by (4) and Output (3)–(4), inserting the
translation exponential on the complementary labels.
The argument uses the weight gap one in each fixed
parity and one occurrence of (4) in each partition.
There is no mean term by oddness. For separated
spectators the same estimate follows by Breaking (17)
and the proof of Equations (18).

For the first term on the right of (5) use **exactly**
$$
 \omega_{d,N}(R_N T_N(O_I)u_Y)
   =\mathcal I_N(R_N,T_N(O_I);Y)
       +\omega_{d,N}((\delta_{R_N}T_N(O_I))u_Y),
 \qquad
 \delta_{R_N}=-Z_N\delta^{q_N}_f .
$$
The operation is Breaking (2), with the link part
weighted by $q_N$. Use the entire rows before any
projection and convert the ordered operator identity
on the whole word to field order as in Separated §3.
In particular the two deletions on the same word and
the mixed terms of Incidence (2) are present. The weak
link derivative is Weak graph (1).

Take $K^0(J)$ in Null (20) to be the coefficient on $J$
of this physical variation factored on the right by
the exponential, plus the two contacts in (5). This
specifies the start of the recursion for (2). To check
its weight, $|Z_N|\le C_\epsilon M_{0,N}^{1/2+\epsilon}$
by Breaking (12). Both full equations have the kernels
of Deletions and Breaking, Lemma 1. The factors
in normalized coordinates cost at most another
$C_\epsilon M_{0,N}^\epsilon$. Exactly as in Null,
Lemma 1, one or two hits on the physical exponent
join the hit stencils to one root. They add
$\Delta_i-4$ for each of their labels. For
$c_N^{(1)}$ the undifferentiated current would give
$W_J-1$. The derivative on its test raises the
allowed derivative order and the weight by one
together. For $c_N^{(2)}$ use (4) with Breaking
(17) at $l=N$. Thus every term is a contact insertion
of weight $W_J$, including the allowed local numbers.

Now form $K(J)$ by Null (20), take (19) there and use
(15) there on each Taylor coefficient. Keep its row
as $R_N(J,\beta)$ in (2). This gives (3) since there
are no null directions below four. To see convergence
of the complementary field and scalar coordinates,
apply (5) with the list $J$ alone and with the separated
detectors of Null, Lemma 2. In this calculation the terms
hitting those detectors are bounded by
$C_{d,W}a_N^{-C}e^{-c/a_N}$ by Separated §§2–4 and
the bound on $Z_N$. The physical product on the left
converges by Matrix. The induction of Null (21) applies
verbatim with these two inputs. In particular it
uses no bound for a growing row times an error.

For overlapping measurements repeat Incidence (5)–(6)
on these $K(J)$. The bound (4) supplies the initial
error in (5) here. Subsequent errors are those for
Null (16), since the secondary rows are now the
original ones of that lemma on their new data.
Neither the fixed number of shifted profile reads
nor the one additional derivative in (1) changes
the polynomial cost independent of $p$ in Incidence
§2. This proves the fixed-period claim first for
the full output without the graph. Weak graph (2)
applies to the first row of (2) and its derivative
of the physical product too, by the polynomial
bound on $Z_N$ and the same chain estimates.
The joint graph conclusion follows as in Incidence
§3. The local limits of the completed terms follow
by Limits (8).

Finally let $V$ be the physical label $J^u(\partial f)$
with the derivative viewed as part of the label.
It is null by Equations, Corollary 2. Compare the
limiting separated formulas obtained here and for
the cutoff projections of $V$ in Null. They have the
same completed left side by Matrix and Limits and
zero singleton mean. Suppose the coordinates agree
for proper sublists. Subtract on the list $J$ alone
and take $h=g(x_0)\xi^\beta\chi(\xi)/\beta!$ with
$\chi=1$ near zero and supported close enough to
preserve separation. Only the difference at $\beta$
remains. Subtract the empty-spectator value times
the detector mean. The scalar disappears. The
connected values on the finite detectors of Null
(17) are jointly injective on the chosen complement,
so the field difference is zero. The empty spectator
then gives zero scalar difference for every $g$.
This proves the induction, including the first
singleton. It identifies the subsequent local limit
of (2) with $\mathfrak D_{V,f} Z[\eta;Y]$ in the
notation of Incidence (4), pairing the test once.
It makes no identification of the two cutoff rows
or of their separate finite-period coordinates.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
