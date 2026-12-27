# The physical gluino equation acting on the observed history

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **9a532665ad3d7b3543b51be92cd7464c74be3f31**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Earlier equations (1)–(5)](overlap_field_equations_dec26.md)
  **03137729b0077af437f84542206828fbeeda1e5b**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Chain (2)–(4)](overlap_occupied_chain_dec24.md)
  **c9c0d637e7553f0a75746d932f12cff6a0d4211e**.
* [Spin history §1](overlap_schedule_bands_dec26.md)
  **74bd292239c35addb62e0774ca61a0914f78a452**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Fixed marks §§2–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Hybrid (2) and §2](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Transport (1)–(5)](overlap_microscopic_marks_transport_dec26.md)
  **286cb32a18c186b232083936c10b49cb99eee797**.
* [Auxiliary §§2–4](overlap_microscopic_marks_auxiliary_dec26.md)
  **b2eb6e8d4745de6cc28f2c7686f3659e166df2ad**.
* [Products (3)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits (1), (8), §§2–4](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Graph (1)–(3)](overlap_microscopic_marks_graph_dec26.md)
  **634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
* [Weak graph §2](overlap_variation_graph_dec27.md)
  **ae47b6bfaefde288240025c3576c762f8f9ab318**.
* [Breaking (1)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Spin (1)–(9)](overlap_variation_spin_dec27.md)
  **be65098bb0d708f185babdffaf05aed11c0ffb77**.
* [Connected (1)–(3)](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**.
* [Reflection (13)–(14) and §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Measured volume §§1–3](overlap_joint_schedule_volume_dec26.md)
  **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
* [Period (1)](overlap_variation_spin_volume_dec27.md)
  **d74a183219329118aa63866e0ec8a220aae32de9**.
* [Incidence (1)–(2)](overlap_variation_incidence_dec27.md)
  **02ede945f88b2757c5fedf9d1f0454448adda994**.

## 1. Two exact integrations by parts

Use the field order of Earlier equations (1)–(3), with
$\psi=\lambda+\chi$. A slot of the microscopic spinor
includes its spin, adjoint color and site. Use upper slots
for the letters and lower slots for their left derivatives
$\partial_a$. Let $g$ be the smooth spin matrix of Spin,
sampled at the sites with the identity in color. Write $D$
for the microscopic overlap and $C$ for the charge matrix.
The two even insertions are
$$
 \begin{aligned}
   &-(g\lambda)^T C D\lambda+\operatorname{tr}g,\\
   &\phantom{-}(g\chi)^T C\chi+\operatorname{tr}g .
 \end{aligned}                                                       \tag{1}
$$
The trace uses all slots. In particular the first insertion
alone has the trace of **one** copy. For $g$ a function
times $1$ or $P_\pm$, $g^T C=Cg$.

For any polynomial $E$ of the centered letters with the same
gauge and history arguments, insertion of the two lines of
(1) acts under the original integral by, respectively,
$$
 \begin{aligned}
       &\delta_g E-K^{ab}\partial_b\partial_a E,\\
       &K^{ab}\partial_b\partial_a E,\qquad
       \delta_g E=(g\psi)^a\partial_a E,\qquad
       K^{ab}=g^a{}_c(C^{-1})^{cb}.
 \end{aligned}                                                       \tag{2}
$$
Indeed differentiation of the weight in $\lambda$ gives
$CD\lambda$, and in $\chi$ gives $-C\chi$. In the first
line move $CD\lambda$ to the left, integrate by parts on
$(g\lambda)^aE$ and obtain
$-\operatorname{tr}(g)E+(g\lambda)^a\partial_a E$ before
restoring the trace. For the second line the two sign
changes give the same formula with $\chi$. Finally
$\chi^c$ on the left of a polynomial gives
$(C^{-1})^{cb}\partial_b$ on that polynomial, proving (2).
All identities hold on the undivided coefficients. In
particular no inverse of $D$ occurs.

## 2. An individual physical row

Let $T$ be the completed physical source polynomial in
Incidence §1. Take its coefficients only after moving the
sources to their designated positions. Let $u_Y$ be the
joint pullback of the bounded output test there, using
the **centered** auxiliary slots. Write $\omega_{d,N}$
for the original integral with its one vacuum denominator.
Use the full coefficient measure by letting $Y$ read every
coordinate and every bounded test. Define the following
difference for the first line of (1) only:
$$
 \begin{aligned}
 &\omega_{d,N}\!\left(
       \left[\big(-(g\lambda)^T CD\lambda+\operatorname{tr}g\big)T
                -\delta_g T+K^{ab}\partial_b\partial_a T\right]u_Y
                   \right)\\
 &\quad=\omega_{d,N}\!\left(T\,\delta_g u_Y\right)
  -\omega_{d,N}\!\left(
       (K^{ba}-K^{ab})(\partial_a T)(\partial_b u_Y)
               +K^{ab}T\partial_b\partial_a u_Y\right).
 \end{aligned}                                                       \tag{3}
$$
This follows from (2) on $T u_Y$, since $T$ is even in the
combined algebra. The order in the last deletion is
$\partial_b\partial_a$. The two mixed deletions add for
skew $K$.

The first term on the right has the limit of Spin (1)–(9)
and Period (1). If $K$ is symmetric the last expectation is zero
for every polynomial, already before integration. Equivalently
$$
                  g^T C+Cg=0 .                                      \tag{4}
$$
Indeed $K^T=-C^{-1}g^T$. The space in (4) has dimension
$4\cdot5/2=10$ on the spin factor, since multiplication by
the invertible $C^{-1}$ identifies it with the symmetric
matrices. In these ten directions (3) proves convergence
for the full weight range of Spin (2), including arbitrary
numbers of weight-four fields. At no stage has a link
equation been added. For the sum of both lines of (1) the
same conclusion with the ordinary derivation holds for
every $g$ in this weight range.

## 3. Six remaining spin directions on the thirty low fields

For any finite list of the six bilinears and twenty-four
curvature–gluino fields with any repetitions, and any $g$,
the last expectation of (3) has total variation at most
$$
             C_{s,d}\|g\|_\infty\,M_{0,N}^{-1/3},\qquad
             M_{0,N}=a_0/a_N,                                      \tag{5}
$$
at fixed observing level $s$ and period $d$. The constant
includes the fixed test bounds. Derivatives on the profiles
are allowed. The physical supports may meet the entire
read region.

To prove (5), take the two types of terms separately.
For one deletion in the physical list, first use
$\partial_a T=(\partial_a S)T$ with $S$ the even starting
exponent, including all subtractions. Each monomial of
$\partial_a S$ is a replacement of one ordinary letter
in one starting stencil. In the mixed term the other end
is one row of the output at the same site, with the
fixed matrix $K^{ba}-K^{ab}$. Its source before assigning
the two copies is $B_s^T\zeta'$ in the notation of
Transport (1). Keep the other output positions in
$B_s^T\zeta$. The left derivative supplies the exterior
permutation to the indicated position. In the last term
of (3) there are two output ends with the skew part of
$K$ and no physical end. They are the two possible
orders in the coefficient of the site half form. In
particular no factor proportional to the total number
of output sites is lost at the microscopic step.

These are exactly the one-replacement and one-half-form
bounds of Auxiliary §§2–4, with constant entries of the
pairing replaced by entries bounded by $2\|C^{-1}\|\|g\|_\infty$.
For clarity, the argument needs only the absolute majorants
there, independently for the two signed terms. Divide
by $\|g\|_\infty$ when nonzero. Per root the one-external-slot
input costs at most $C M_{0,N}^{-9/20}$, by the singleton
and pair list in Auxiliary §2. The two-external-slot input
costs at most a constant. The passive ends cannot contract
again. The linear child sums of Transport (2) have costs
$C_j$ and $C_j/L$, respectively, at ratio $L$ and index $j$.
Thus Auxiliary (3)–(5) apply with their unchanged factors
$M_{0,N}^{-9/20}M_{l,N}^{1/20}$ and $M_{l,N}^{-3/4}$
at level $l$. No new factor from $g$ occurs under gauge
differentiation. The zero-external-degree arrays on each
complementary sublist are the full physical arrays, with
the same scalar restoration as in Auxiliary §4. At $s$
the bound is $C_{s,d}Q_N^c M_{0,N}^{-2/5}$ in the whole
exterior norm, with $Q_N$ of Auxiliary (2). This gives
(5). In this calculation a repeated output or physical
coordinate has the sign and possible zero of exterior
extraction. The bound does not need distinct sites.

The graph comparison of Graph (1)–(3) applies to these
two terms before subtraction. Only finitely many original
slots and windows occur in a coordinate term. The new
pairing is site diagonal and deterministic. The absolute
coordinate sum has the polynomial bound there by the same
argument as for the auxiliary half form. This proves (5)
also on the shared graph. Joint profiles follow by the
Fourier argument of Limits §4. First take the cutoff
limit at fixed period. On the local observations of Period,
the remaining first term on the right of (3) has a period
limit with its tail bound (1). No estimate uniform on the
entire expanding history was used.

Consequently (3) gives the individual measured response
of the unscaled physical gluino row in **all sixteen**
directions on the low list. It retains its full contact
on the physical factors on the left. This row uses
$\lambda$ as multiplier. Replacing it by the centered
letter in the projected equations of Incidence §3 or
multiplying (5) by an unbounded physical calibration
requires another estimate.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
