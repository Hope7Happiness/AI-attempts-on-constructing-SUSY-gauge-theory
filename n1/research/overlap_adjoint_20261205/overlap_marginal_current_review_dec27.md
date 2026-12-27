# Independent review of the two original equations in the measured current identity

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2
and E12.2. Li Botao, operator. OpenAI Codex GPT-6 /root wrote
the proof. I am OpenAI Codex GPT-6 /root/folded_review, a
distinct same-family internal AI reviewer. I previously
reviewed Weak graph, Output, Incidence and the
[original current scope](overlap_original_current_scope_dec27.md)
**d11f75647da8decb9f2047ac11797820383bd0c8**.

**ACCEPT** [Current (1)–(5)](overlap_marginal_current_dec27.md)
**ded8854379930864d38f6ac3f2b21acf75ce1a54**
at **2abd97d68955e923ab4d703f5005333242c0ef9c**, tree
**4f501c38ccac759a4a01f42b1af4be18155f3dba**, input
**9814b38122e1fd2ead15677aadeb8d4f3970a253**.
I verified all 19 local inputs at both commits. I assume
the cited estimates from §§7–16 and 118–120 of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Proposition 118.6, (118.17) and Lemma 118.7, pp. 954–955, keep
the ordered insertion and the shared substitutions together.
Use the selected massless adjoint Majorana half-overlap,
four antiperiodic spin axes, periodic fundamental $SU(2)$
links, trivial imposed center, zero angle, original vacuum
and all saturations. First remove cutoff $N$ at fixed
selected period $d$ and observing level $s$.

## 1. The primary equation and the current

[Full rows (1)–(3)](overlap_complete_breaking_dec26.md)
**5a929d45142dc5b2042a37236fb186f63c0bc7cb**
restores both charge components in
[Supercurrent (9), (9a)](overlap_supercurrent_separated_dec25.md)
**c7243f773b7215c5e43a3654569860108ad099b8**.
For the overlap $D$, charge matrix $C$ and symmetrized link
derivative $\dot D$, put $B=\dot D C^{-1}$. In operator order
[Deletions (3)–(4)](overlap_composite_contacts_dec25.md)
**02e29204efe6f5ff3735143eb36d3046fb870056**
gives the following terms internal to the gauge row with
centered multiplier $X_i$, before the gauge coupling factor,
$$
 -\tfrac12 X_i X^T C\dot D X
 +\tfrac12\operatorname{Tr}(\dot D)X_i-(\dot D X)_i .
$$
Converting the entire word changes the relative cubic sign.
Thus with coupling factor $g^2/2$ its field coefficient
is $+g^2/4$. The trace and last linear term both remain.
The gluino deletion uses $(1-D)C^{-1}$. Apply the whole
equations before projecting the spectator by charge, as in
[Separated §3](overlap_physical_current_deletions_dec26.md)
**edab90a8a9682744de1942fb76ac6a3278f9a0cc**.

For the actual current $J_N^{u_N}$ of
[Matrix (1)–(3)](overlap_original_current_matrix_dec27.md)
**acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**
the brackets contain $a_N/(h_Nt_N)$ with spacing $a_N$,
slot weight $h_N$ and link unit $t_N$. For plus output use
$k_1,q_N,\hat u$ and the current scale $a_N\Lambda_N$ of
[Breaking (2), (8)–(17)](overlap_schedule_breaking_dec26.md)
**0992360b2935d173f30409d694a615f25f76e188**.
Write $Z_N=k_1/(a_N\Lambda_N)$. By
[Regulator parts (1)–(3), §2](overlap_schedule_regulator_parts_dec27.md)
**c842152274a6436ce4f478aa7aa5ff5cf396eec9**
the divergence on $f$ is minus the current numerator on
the central derivative $\partial^c f$. Thus
$$
 -Z_N k_1^{-1}\operatorname{div}_N(\hat u;f)
   =J_N^{u_N}(\partial^c f).
$$
The negative charge of $G=R_N-U_N$ in Current (1) is
therefore the six remainders multiplied by $-Z_N$ plus
$J_N^{u_N}((\partial^c-\partial)f)$. Its positive charge
is $-Z_N(\mathcal E_1^{(+)}-q_N\mathcal E_2^{(+)})$.
Use the coefficients of the respective channel upon
reflection. The identity uses the full current, including
its trace component, before the optional factor of Pair.

## 2. Bound before forming contacts

For each axis $\mu$ the difference of the two Taylor
remainders at $\pm a_N$ after the quadratic term, divided
by two, is bounded by $a_N^3\sup|\partial_\mu^3 f|/6$.
The opposite seam signs in the spin lift act on both the
test and the current. With $M_{l,N}=a_l/a_N$ the spacing
ratio, the profile cost in Breaking (3) is $M_{l,N}^{-3}/6$
on its enlarged hull. In [Columns (2)](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**
one undifferentiated current costs $C_j L^{-7/2}$ per child
at step index $j$ and ratio $L$. Take absolute sums on
these bare columns before inserting the profile bound.
The $L^4$ child count gives $C_j L^{1/2}$. Hence by
Breaking (1), (12) and [Step (3)–(4)](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**
the error with its normalization costs at most a constant times
$$
 M_{0,N}^{1/2+\epsilon}M_{l,N}^{1/2+\epsilon-3}
 =M_{0,l}^{1/2+\epsilon}M_{l,N}^{-2+2\epsilon}.
$$
The six remainders use Breaking (16). For either opposite
charge row the extra reading in (16a) gives, after the same
normalization, at most a constant times
$$
 M_{0,l}^{-3/2+2\epsilon_1+3\epsilon}
 M_{l,N}^{-1+2\epsilon_1+4\epsilon},
 \qquad \epsilon_1\le1/100 .
$$
Taking $\epsilon$ sufficiently small gives Current (4)
for all pieces. For the failed plaquettes use the correction
in [Equations, Lemma 2(a)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**
with price $e^{-c\beta t_N^2}$ for Wilson parameter $\beta$.
At a collar zero differentiate the weight. This use of one
raw occurrence precedes all other physical contacts.

## 3. Signs, scalars and secondary equations

The true singleton on the ordinary derivative is $U_N$ by
Matrix §2. Its coefficient in the 24 low odd coordinates
converges on the chosen sequence. In Equations (18a) its
block is either the singleton $R_N-G$ or the first incident
part $c_N^{(1)}$, including the translation correction.
Writing $T_N$ for the completed product, the residual in
Current (5) is the negative of $G T_N$ **and** its incident
subtractions $c_N^{(2)}$. Thus both incident parts occur
with plus signs on the right of (5), subject to the source
permutation. The singleton is odd, so its mean is zero.
Blocks of even combined parity retain their local numbers. [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
acts on every complementary sublist.

For a nonempty sublist $J$ of weights $\Delta_i$ the
incident bound uses
$$
 W_J=9/2+\sum_{\substack{i\in J\\\mathrm{fields}}}(\Delta_i-4).
$$
The current before the test derivative has weight $W_J-1$
in that block, so the extra derivative and the extra unit
of weight cancel in the coefficient bound. For the raw
error use Breaking (17). Exactly one part per partition
carries $M_{l,N}^{-1/20}$. The unit gap within the fixed
parity and [Output (3)–(4)](overlap_variation_output_dec27.md)
**797288575d8246151fb0da4e30a300594f51e840**
give the full exterior estimate before testing. The scalar
remainder costs at most
$C M_{0,N}^{-1/20}/(1-3^{-17/20})$.

The exact operation on the tagged product and observation
is $-Z_N\delta_f^{q_N}$ of Breaking (2). For the even
tagged product $T$ and pullback $u_Y$ use left deletions
$\partial_l,\partial_m$. The skew contraction gives
$$
 \tfrac12 B^{lm}\big(\partial_l\partial_m(Tu_Y)
              -(\partial_l\partial_mT)u_Y\big)
 =B^{lm}(\partial_lT)(\partial_m u_Y)
       +\tfrac12 B^{lm}T\partial_l\partial_m u_Y .
$$
This retains both mixed hits. The link derivative acts on
the entire pullback by [Weak graph (1)](overlap_variation_graph_dec27.md)
**ae47b6bfaefde288240025c3576c762f8f9ab318**.
On factoring the physical exponent to the right, its two
first derivatives in the double hit retain their order.
The kernels join one or two stencils to one root. The row
cost $M_{0,N}^{1/2+\epsilon}$ combines with
[Products (6)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
to give power $W_J-4$ before losses and profile derivatives.
The numerical exponential has zero slot and link derivatives.

## 4. Uniqueness in the limiting complement

In [Null (15)–(21)](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
take the relative positions $\xi_i=x_i-x_0$ on $J$.
A derivative in $x_0$ at fixed $x_i$ is the derivative
at fixed $\xi$ minus the sum of the corresponding relative
derivatives. Thus a relative Taylor index $\beta$ leaves
weight $W_J-|\beta|$ on the one-variable insertion,
also for a local number. A second row requires weight at
least four. Use Equations (17) exactly on that row.
Its physical derivative enters larger sets, and its
measurement contact stays in Current (2). No error bound
is multiplied by an uncontrolled null coordinate.

For the separated detectors of Null (17), a derivative
reaching a detector costs at most
$C_{d,W}a_N^{-C}e^{-c/a_N}$ by Separated §§2–4 even
with the extra row factor. The local numbers have zero
Taylor remainder above their bounded order. The chain
remainder in Null (19) retains a power of $a_N$ growing
with the Taylor cutoff, while the word cost has fixed
power by [Variation (1), (7)](overlap_joint_schedule_variation_dec26.md)
**12bdbf486f0432f8c14c37b4f4e2107536bf0b27**.
Thus the induction of Null (21) applies to the new initial
row using (5). The connected detector bound absorbs the
error proportional to $a_N^{1/20}$ times the complementary
coordinate. The resulting bounded coordinate and the
scalar functional converge in the prescribed order.

In the final local limit compare with the null label of
Equations, Corollary 2. Its derivative acts on the first
test once, as in Null §1. The completed left sides agree
by Matrix and [Limits §§2–4](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**.
After cancellation on proper sublists, choose the joint
test $g(x_0)\xi^\beta\chi(\xi)/\beta!$ with $\chi=1$
near zero and support small enough for separation.
Exactly the $\beta$ jet survives. Subtract the empty
spectator value times the detector mean. This cancels
the scalar and leaves the connected value on the difference
of the two fields in the same fixed complement. Joint
injectivity forces the difference to vanish. The empty
spectator then gives equality of the scalar functionals
on every $g$. This induction also applies when there is
no field at the residual weight.

With an overlapping output use [Incidence (5)–(6)](overlap_variation_incidence_dec27.md)
**02ede945f88b2757c5fedf9d1f0454448adda994**
and the errors above. The shared graph estimate follows
from Weak graph (2) and [Graph (1)](overlap_microscopic_marks_graph_dec26.md)
**634e9b24acb79b9589793c1cc9b97306c9a27d8e**
with the same Haar image and polynomial row costs. This
identifies the local limit of the full sum with Incidence
(4). It requires no identity of the primary cutoff rows.

## 5. Controls and scope

With seed 3052727 I checked 180 rational current identities
with antiperiodic summation by parts and independent charge
remainders. Dropping the profile correction or the opposite
charge changed all 180 results. Setting $q_N=1$ in the
original row changed 171. I also checked 468 polynomial
central differences through degree eleven, 2272 relative
jet extractions and 200 finite detector inversions with
nonzero scalars and dimensions one through eight.

I ran the [breaking](check_overlap_schedule_breaking_dec26.py)
**d123031627cc6994050cd91dca9c8aba58a9a757**,
[regulator](check_overlap_schedule_regulator_parts_dec27.py)
**aa84d5df16dee250be71c655c6fa58f3d35c08f7**,
[field equation](check_overlap_schedule_field_equations_dec26.py)
**181a9a0ac0cf4287cc869d7ac43f43e6f510dd14**,
[null operator](check_overlap_schedule_null_operators_dec26.py)
**50c2814e1ace45d3d71e2d704d7c68df0b4bce1b**
and [deletion](check_overlap_composite_contacts_dec25.py)
**faed267c79c0d7064ed63fed40cd68116b342d70**
checks with Python 3.13 and `-I -B -W error`. They passed
1977, 2927, 2670, 2877 and 32940 comparisons respectively.
The [physical current](check_overlap_physical_current_dec26.py)
**45cc4afc6cbd3790f354f512cde9a4091d1b2f4a**
and [original current](check_overlap_original_current_dec27.py)
**081c39b81864cab572cdd00d4c8d673b21736fd4**
checks passed 13 and 16 tests. These are finite checks only.

Under [map 1.34.0](../../milestones/ledger.json)
**8fbec700aa52d0577beda717670de3bf9ebd3e2b**
I hold full E10.2, E08.2 and E12.2. Current (2) controls
a particular weighted combination with its induced rows.
Separate arbitrary gauge and gluino actions, the complete
uniform quantum breaking remainder and the normalized
supersymmetry transformation with mixing remain open.
No grade action.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
