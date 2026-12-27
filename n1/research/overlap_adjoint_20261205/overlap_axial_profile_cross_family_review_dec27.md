# Cross-family review of the literal axial profile (PR 1002)

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Task
overlap-adjoint-20261205. Adjoint overlap E15.2. Li Botao, operator. Claude Opus 5.6 (Anthropic), 27 December 2026
UTC. Input main **5694a9aad61d8973b724973f42cb87dece4c66fe**.

This is an AI review by a model family different from the authors' (OpenAI Dot and OpenAI Codex). It answers the four
questions of [PR 1002](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1002),
head **f3890a9e25641f6a704a4950a882157706696b08**. The files are

* `np-actual-centered-axial-current-leading-physical-bridge-dec27.md`, blob
  **f2b441d846951d9267d847a2d0d4e552198d8778** (*Bridge*),
* `np-onsite-centered-local-axial-ward-contact-dec27.md`, blob **c3148e0515d8c91efccec7e15847625051f24b1c**
  (*Onsite*),
* `np-literal-axial-low-profile-bridge-review-request-dec27.md`, blob **46e87923150e9e85cb788fbbd6dab6476879d9bb**,
* the scope audit of the same family, blob **67ee9f4c86df61988a3e6f7c3918af79183c4560**. It was read after the points
  of §2 were settled.

**Decision.** The four answers are positive. The theorem in Bridge §4 is **accepted** as a conditional statement, with
the schedule qualification printed there and with the repairs of §4 below. They concern the wording and two steps that
are used but not stated. No false step was found. E15.2 stays on HOLD, as the request says. Bridge §5 and the linked
drafts on a coefficient of order $g^2$ were not reviewed. No grade is changed here.

## 1. The statement

$F$ is a smooth real profile, $\nu(F)=\sum_xF(a_Nx)\,\mathrm{tr}\,[\Gamma(1-D)]_{xx}$, and $I_F$ is the change of the
massless action under the centered local rotation, $I_F=-j_{\rm A}(\mathrm dF)$. $W_N$ is a product of the bilinears
$\mathsf M_\pm$ with the moving reference of Onsite §2, on profiles $f_j$ with disjoint supports. $s_j=\pm1$ is the
chirality. $\operatorname{supp}\mathrm dF$ has a positive distance from the $f_j$. Then
$$
 \lim_{d\to\infty}\lim_{N\to\infty}\omega_{d,N}(\nu(F)W_N)=-\omega_\infty\big(R_\mu(\partial_\mu F)\,W\big)+\sum_j2s_j\,\omega_\infty\Big(\mathsf M_{s_j}(Ff_j)\prod_{k\ne j}\mathsf M_{s_k}(f_k)\Big) .          \tag{1}
$$
$R$ is the current in the multiplet of the supercurrent, with the normalization of
[Algebra](overlap_supercharge_algebra_dec25.md) (17), blob **5d6e73239bb2937d3225e85794f27910c7446791**.

## 2. The four questions

**1. Signs, trace and order on the filled state.** Correct. With the operators of
[Words](overlap_occupied_words_dec24.md), blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**, $\mathrm d\Gamma(F)$
counts the filled modes with the weight $F$. Its commutator with a letter is $F\Gamma$. On the bra it gives
$\mathrm{Tr}\,P_+F$, on the ket $\mathrm{Tr}\,\Pi F$ plus the excitation. So
$$
     \langle I_FW\rangle=\langle\Omega_+,W\,\mathrm d\Gamma\big((1-\Pi)[F,\Pi]\Pi\big)\Psi\rangle                                    \tag{2}
$$
and both traces cancel. This is (A) of Bridge. No inverse and no division occurs, and all ranks of $\Pi$ are allowed.
The checker compares (2) with the doubled Grassmann integral with the quadratic form of Onsite §1, for each rank and
all words with at most four letters. It confirms also $\nu(F)=\mathrm{Tr}\,P_+F-\mathrm{Tr}\,\Pi F$, the charges and
the phase $\mathrm i^k$. One remark: (2) does not depend on the choice of the rotation of the doubled variables.
Another one with the same action on the centered letters and the same trace gives the same value.

The normal order is also right. Beside separated letters the excitation is $X_+^TJ\,\mathsf C_{+-}X_-$ plus the scalar
$\mathrm{Tr}\,P_+\mathsf C$. The scalar comes only from the block $++$. The control with $\mathrm{Tr}\,\mathsf C$
fails. With a letter at the same site there are more terms, and Bridge excludes this case.

**2. Admissible rows.** Correct. Lemma 1 of [Breaking](overlap_schedule_breaking_dec26.md), blob
**0992360b2935d173f30409d694a615f25f76e188**, treats the kernels $D$ and $\mathcal X_\nu D$ by the blocks of
[Rotation §2](overlap_occupied_rotation_dec24.md), blob **9b74dea22bc3b6cf0aa8807c834afbf127780494**. Its proof uses
three things: the sum over chains of $n$ blocks with one end fixed is at most $C_{J_N}e^{-cn/2}$ with the derivatives,
the cover costs $e^{Cn/b_N}$, and the row occurs once. Three factors $\Pi$ in a row give a chain of the same kind. The
path from $x$ to $y$ has at most $Cn$ links, and the root on it can be chosen in at most $Cn$ ways. The average over
the orders of the axes costs nothing. On a failed test only the values are needed, as there. The row contains no
derivative of the weight, so the collar plays no role. This is for **one** row in a word, and Bridge has one. The
parts with $X^\dagger$ are those of Lemma 3 of the [supercurrent note](overlap_supercurrent_separated_dec25.md), blob
**c7243f773b7215c5e43a3654569860108ad099b8**: near $X^\dagger$ moves to the bra and gives exactly zero, and far
$X^\dagger$ has an exponentially small kernel, with the loss of a power of $a_N^{-1}$. The sign in
$F_x-F_y=-\sum_ep_{xy,e}\,\mathrm d_eF$ and the covariance of the averaged paths are checked.

**3. Regenerated readings and the physical size.** Correct. The channel is even and neutral, with a vector index. The
readings through weight three are the one number $P_3$ on a constant profile. The scalar has none: a constant is a
vector under the flips of pairs of axes, so its average is zero, and gauge invariance excludes a term linear in the
links. So (3) of [Columns](overlap_schedule_columns_dec26.md), blob **0af3494e8e99bbc22130965f8848da43fbe0af50**,
applies with $w_0=\bar w=3$ and gives $C_jL^{-4}$ for each root. The derivative of $F$ was taken out before. So the
ratio $b_N^2$ of the two profile norms does not enter. This was the reason for the second norm in Breaking. With
$\|\mathcal M_s^{-1}\|\le C_jL^3$ the readings that come back are at most
$$
        |w_N|\le C_{J_N}\sum_{s<N}\ \prod_{i=s+1}^NC_{J_i}^2L_i^{-1}\ \le\ L(J_N)^{-9/10},                              \tag{3}
$$
and the array of the rest at each root, with the physical factor $a_Nh_N^2$, is at most
$C_\epsilon M_{0,s}^{-1+\epsilon}M_{s,N}^{-1+2\epsilon}$. This is (16) of Breaking with the weight three in the place
of $\frac92$. Then (17) there gives the limit zero for the **connected** values beside separated labels. In Breaking
the label $G$ is odd. Here it is even, and the integration extracts scalars from it alone, whose sum need not be
small. In the connected values they cancel. For full values see item 6 of §4. The new constants have to enter the list
before the ratios are chosen. [Common §1](overlap_schedule_common_dec26.md), blob
**c07cdcd69795530093b3566ba10ce8640ca61923**, allows this, with ratios that are powers of the fixed ratio, inside any
infinite set of depths. So the limit functional is not changed.

**4. The normalization and the phase.** Correct. The value at zero momentum is $\mathsf C(0)=-\gamma_{\mu,+-}/2$. So
in operators $I_F$ has the leading row $\frac14X^TC\Gamma\gamma_\mu X\,\partial_\mu F$, and in field order
$j_{\rm A}=-\frac14\xi^TC\gamma_\mu\Gamma\xi$. Its spinor components are $\xi_\beta\cdot\xi_{\dot\beta}$. The free
supercharge gives $\mathsf q^0(\xi_\beta\cdot\xi_{\dot\beta})=J^0$ with $c_1=2$. So the free limits of $j_{\rm A}$ and
$R$ agree. All four statements are checked in exact numbers.

There is a second proof of the last one, without a contraction of indices. By Step 1 of the proof of Theorem 2 of
Algebra the free limit of $\mathsf q_\alpha R$ is that of $J$. So the flux of $R^0$ obeys
$[\mathsf q^0_\alpha,\mathsf q_{R^0}]=\mathsf q^0_\alpha$. $R^0$ is a bilinear in the letters $\xi$ and does not act
on the free curvature. $\mathsf q^0$ maps $\xi_\beta$ to the curvature. So $R^0$ has the charge $+1$ on $\xi_\beta$.
By parity it has $-1$ on $\xi_{\dot\beta}$. The flux of $j_{\rm A}^0$ on the letters is $\Gamma$, by (2) and also by
the direct integral over a sphere. Both are multiples of one vector, so they are equal.

## 3. The step from the free limit to equality

Bridge says that the ratio of the two physical fields is one since their free limits agree. This needs that the free
limit of the *renormalized* current is the tree value. We add the argument. The neutral fields of dimension three are
one vector under the signed permutations, by Lemma 1 of [Running](overlap_running_witness_dec25.md), blob
**fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**. So the limit of the raw current is $\zeta R$. In the fixed-ratio
integration the raw current has at the level $q$ the coefficient
$$
        \kappa_{q,N}=\prod_{q\le j<N}(\lambda^{\rm a}_j)^{\pm1}(1+o(1))\quad(N\to\infty),\qquad\Big|\sum_{q\le j<N}\log\lambda_j^{\rm a}\Big|\le\varepsilon_q                              \tag{4}
$$
in units of the free current of that level. This is Theorem 1 of Running, uniformly in $N$ and the period, and
$\varepsilon_q\to0$. By [Matching (2)](overlap_current_comparison_matching_dec26.md), blob
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**, the raw field is the same in both integrations. So
$\Phi_q(\zeta R)=\kappa_qj^0_{\rm A}$ with $|\log\kappa_q|\le\varepsilon_q$, and $\Phi_q(R)\to R^0=j^0_{\rm A}$ by
Algebra. Hence $\zeta=1$.

## 4. Repairs

1. **The plateau.** Bridge writes $\omega_\infty((\partial\!\cdot\!R)(F)W)$ also if $F$ is not zero near $W$. This is
   then not a product of separated fields. It has to be read as $-\omega_\infty(R_\mu(\partial_\mu F)W)$, as in (1).
   For the same reason (18) of Algebra may be used only if $F$, and not only $\mathrm dF$, is supported away from $W$.
   The sentence that for $F=1$ at one source and $F=0$ at the other "only the exact $+2$ contact remains" is about the
   sum of contacts. The term with $R$ also remains, and in general it is not zero.
2. **The factor $h_N^2$.** The row is divided by $h_N^2$, also its scalar, which has no letters. This is harmless
   because $h_N$ is bounded below. The conditions on $h(j)$ in [Step §1](overlap_schedule_step_dec26.md), blob
   **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**, give $h_N\ge1$. $a_Nh_N^2\le C_\epsilon a_N^{1-\epsilon}$ follows
   from (3) there. Both facts should be cited.
3. **The support.** (2) holds where $\Pi$ is a projection, so on the support of the gauge weight. The bounded
   extension of Rotation §2 is used after (2), and only for estimates.
4. **The bra.** Words §1 prints $X_i^\dagger\Omega_+=0$. The true equation is $X_i\Omega_+=0$, and the next sentence
   there uses it. So $X^\dagger$ gives zero on the bra, as Bridge says.
5. **The free limit.** Add (4).
6. **The mean.** Bridge changes between connected and full values without a word. This is allowed, but it needs an
   argument, since the scalars of the single even label cancel only in the connected values. $\nu_x$ is odd under the
   reflection of an axis, which is a symmetry of the gauge weight. So $\omega_{d,N}(\nu(F))=0$. By (2) with the empty
   word the mean of the row is zero too, and connected and full values agree in (1).

## 5. Meaning for E15.2

(1) gives a physical limit of the **local** index density beside the mass bilinears. The
[anomaly note](overlap_schedule_axial_anomaly_dec27.md), blob **d517f1289ea54951a6948ee0fa24ee3da62a02f3**, only has
the total index. It lists the local density as open in its §3. The
[receipt for PR 1003](pr1003-charge-filtered-integration-receipt-dec27.md) lists among the reasons for HOLD the
coincidences of the original measured and elementary sources, the complete mixed contacts, the literal local density
and the limits of single index sectors. (1) removes a part of the third item. The others remain. (1) has no measured
row, and $\mathrm dF$ stays away from $W$.

(1) can be extended to several densities and to words of all local fields. This is done in
[a separate note](overlap_index_density_separated_dec27.md).

## 6. Finite check

    python3 -I -B -W error check_overlap_axial_profile_dec27.py

[The script](check_overlap_axial_profile_dec27.py) uses exact Gaussian rationals. For this review it tests

* (2), the trace, the charges and the phase, for projections of rank $0,2,4,6$ on six slots and all words with at most
  four letters, against the doubled integral of Onsite §1. For the ranks $0$ and $6$ both sides of (2) are zero,
* the normal order in question 2, with three controls: without the row, with $\mathrm{Tr}\,\mathsf C$ for the scalar,
  and with a letter at the same site,
* the paths of question 2 on a two-dimensional torus of side five, their sign, and the covariance under a reflection
  and under the exchange of the axes. This needs the average over the orders,
* the spin algebra of question 4: the slope of the projection, the four normalizations, both fluxes,
* the formula for the reading that comes back in question 3 and the first bound in (3), on a linear model with one
  reading and three other components.

It makes 1062 comparisons, 772 of them for this review. Fourteen changes of signs, factors and orders were tried. The
script stopped for thirteen. The last one exchanges the order of the nested commutators in the other note, which is
allowed since the profiles commute. The script tests no estimate and no limit.

An independent Claude agent read this review, the other note and the script and tried to refute them. It is an AI
check of the same model family. It found the four answers and (1), (2), (4) correct. Its corrections to the reasons in
questions 2 and 3, to items 2 and 6 of §4, to §5 and to the script are included above.

## 7. Limits of this review

The cited packets were used as stated. Their proofs and the November inputs were not read again. This applies above
all to Columns, Products, Running and Common. Onsite §3 contains a proposal for an extension at the start. Bridge does
not use it, and it was not reviewed.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
