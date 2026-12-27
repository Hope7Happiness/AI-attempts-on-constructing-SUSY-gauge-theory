# The separate original gauge variation on an overlapping gauge history

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **2abd97d68955e923ab4d703f5005333242c0ef9c**.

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
* [Current (1)–(5)](overlap_marginal_current_dec27.md)
  **ded8854379930864d38f6ac3f2b21acf75ce1a54**.
* [Calibration §1](overlap_variation_calibration_dec27.md)
  **360329061f0690f8a7c174d59eeab8ac0d6a1a01**.
* [Ward §1](overlap_original_current_ward_dec27.md)
  **5ebe06f7204ec638758fd011d6a364b08e2ecc68**.

## 1. Exact separation before the limits

Let $Y(W,A)$ be any bounded Borel function of the
stabilized shared graph $W$ and of the gauge history
$A$ from a fixed observing level $s$ through zero.
Read **no exterior letters** in the measurement.
Use the original conditional draws at fixed links
$U$ as in Weak graph §1. Then
$$
      u_Y(U)=\int Y(W(U),A)\,d\Pr(A\mid U),\qquad
      \partial_j u_Y=0
               \quad\text{for every fermion coordinate }j .       \tag{1}
$$
Indeed the empty measured monomial is the unit on
each history. The original fermion weight stays
inside the expectation $\omega_{d,N}$ at period $d$
and cutoff $N$. No integration of those fermions
enters (1).

For an arbitrary finite physical list $I$ use its
completed product $T_N(O_I)$, with arbitrary
coincidences both inside $I$ and with the variation
and measurement. Use the even source exponential
$T$ of Incidence first, extracting the required
ordered coefficient afterwards. With the two full
rows of Current and smooth spin test $f$,
$$
 \begin{aligned}
 \mathcal I_N(\mathcal E_1(f),T;Y)&=0,\\
 \mathcal I_N(\mathcal E_2(f),T;Y)
   &=-\frac{g^2}{2h_Nt_N}
     \sum_{\substack{o,\nu,i\\
       \mathrm{sites,\ Euclidean\ directions,\ color\ basis}}}
       \omega_{d,N}\big(f(a_No)\gamma_\nu X^i(o)\,
                         T\,\mathcal X_\nu^i u_Y\big).              \tag{2}
 \end{aligned}
$$
Here $a_N$ is the spacing, $h_N,t_N$ the slot and
link units, $g^2=4/\beta$ with the Wilson parameter
of Supercurrent, $X^i$ the centered spinor in
orthonormal adjoint component $i$, and
$\mathcal X_\nu^i$ at $o$ the **sum** of the two
transported link derivatives of Deletions. The
color metric is the invariant one in Weak graph.
Use the spin row of Ward §1 and the Euclidean
Clifford action there. The second line is the
weak pairing of Weak graph (1) on the entire
pullback, including the conditional law. The
velocity and the product in that order are part
of the density when the derivative is moved by
Haar integration.

To verify (2), use the first expression for
Incidence (1). A single deletion on $T u_Y$ equals
the deletion on $T$ times $u_Y$. The same holds for
the double deletion by (1), including both cross
terms in Incidence (2). Only the link derivative
on $u_Y$ remains, with coefficient and sign from
Deletions (4). Its word has the same degree as
the force times $T$, so the conversion to field
order gives no relative sign. This uses the
whole original row with its trace and one-letter
correction. The spinor inserted in (2) is on the
left of the physical word. Odd source coefficients
must be moved with their signs. With $R_N$ and
$Z_N=k_1/(a_N\Lambda_N)$ of Current (1), this gives
$$
       \mathcal I_N(R_N(f),T;Y)
         =Z_N q_N\mathcal I_N(\mathcal E_2(f),T;Y).                 \tag{3}
$$

## 2. The low fields and the general test condition

Take any list of the six dimension-three bilinears
and twenty-four dimension-$7/2$ fields of Matrix
and Calibration. The number of each kind in a
nonempty sublist $J$ is denoted by $n_3(J)$ and
$n_{7/2}(J)$. With $\beta$ now a relative Taylor
index of Current, the secondary weight is
$$
 W_J-|\beta|=\tfrac92-n_3(J)-\tfrac12 n_{7/2}(J)-|\beta|
             \le 4 .                                               \tag{4}
$$
Equality requires exactly one label of dimension
$7/2$, no bilinear and $\beta=0$. Below four the
row is absent. At four, Calibration §1 gives
twenty-four summations by parts and sixteen
gluino equations. The former vanish identically.
The latter act by single fermion deletions on the
measurement and hence give zero by (1), even
beside the complete complementary list. This
is exact at each cutoff **before** bounding their
coefficients.

More generally, take any dimensions and a smooth
joint profile $h$ with the following property
for every nonempty sublist and relative index,
$$
             W_J-|\beta|\ge\tfrac92
               \quad\Longrightarrow\quad h_{J,\beta}=0 .          \tag{5}
$$
Here $W_J,h_{J,\beta}$ are Current (2)–(3).
These are vanishing functions of the remaining
variables, so their derivatives also vanish.
For all larger weights the row thus acts on zero.
The remaining argument is exactly (4), since
the weights are half-integral. In particular any
further fields of arbitrary dimensions can be
included away from the equation support. They
can meet the low fields and the measurement.

Consequently **all** secondary terms in Current
(2) vanish under (5). At each sufficiently large
selected $d$ the weak gauge variation (2) with
factor $Z_Nq_N$ converges as a measure in total
variation. To remove $q_N$, write $\|\cdot\|_{\rm TV}$
for this norm on the graph and history. By
Breaking (9), eventually $|q_N|\ge1/2$, and
$$
 \begin{aligned}
 \|Z_N(q_N-1)\mathcal I_N(\mathcal E_2,T_N(O_I))\|_{\rm TV}
    &\le 2|q_N-1|\,
            \|\mathcal I_N(R_N,T_N(O_I))\|_{\rm TV}\\
    &\le C_{I,h,s,d}|q_N-1|\ \longrightarrow\ 0 .                  \tag{6}
 \end{aligned}
$$
The profiles in (6) are contracted as in Current.
For either output chirality, in the subsequent
selected period limit on local reads,
$$
 \boxed{\displaystyle
 \lim_d\lim_N Z_N\mathcal I_N(\mathcal E_2,T_N(O_I);Y)(h)
        =\big(\mathfrak D_{V,f} Z[\eta;Y]\big)_I(\Phi) }           \tag{7}
$$
for $h=f\otimes\Phi$ satisfying (5), with the
conserved current label $V$ on $\partial f$
as in Current. For joint tests use the continuous
kernel on the right of Incidence (4), restricted
to (5). In this case apply Current to the joint
test first and discard the zero secondary terms
afterwards. Multiplying the current by its fixed
physical factor multiplies both sides by that factor.

The correction in (6) concerns the gauge derivative
on the measurement. The unseparated expression
$\omega_{d,N}(\mathcal E_2 T u_Y)$ also contains
$\omega_{d,N}((\delta_{\mathcal E_2}T)u_Y)$.
Equation (6) gives no estimate on this second
term. With measured fermions, (1) fails and both
single and double deletion terms have to be retained.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
