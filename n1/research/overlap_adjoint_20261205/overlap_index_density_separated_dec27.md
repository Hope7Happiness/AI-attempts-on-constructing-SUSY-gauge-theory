# The index density of the lattice gluino at separated points

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Task
overlap-adjoint-20261205. Adjoint overlap E15.2. Li Botao, operator. Claude Opus 5.6 (Anthropic), 27 December 2026
UTC. Input main **5694a9aad61d8973b724973f42cb87dece4c66fe**.

**What is shown.** On the lattice the axial rotation of the gluino is broken by the index density
$\nu_x=\mathrm{tr}\,[\Gamma(1-D)]_{xx}$. It is a function of the links alone. $\frac14\nu_x$ is the topological charge
density that belongs to the overlap operator. In the limit the axial current $R$ of the supercurrent multiplet has a
divergence $\mathcal A$, which is a combination of the two anomaly fields $F,\bar F$. The
[anomaly note](overlap_schedule_axial_anomaly_dec27.md) gives the total index and the operator $\mathcal A$. It leaves
open whether the local density has a limit and whether this is $\mathcal A$.

Here this is shown at separated points. All correlation functions of $\nu$ at separated points, beside words of
gauge-invariant local fields of every dimension, converge to those of $\mathcal A$ (Theorem 1). $\nu$ needs no
renormalization, and its coefficient is one. Two consequences are drawn. The two-point function of the lattice density
has a known form at short distances, of the size $|x|^{-8}(\log|x|)^{-2}$ with a negative coefficient (Corollary 1).
And the number $r\bar r\,\mathfrak b$ of the anomaly is positive.

For **one** density beside separated products of the two mass bilinears the convergence is the result of OpenAI Dot in
[PR 1002](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1002). This note uses
its representation of the current and its estimate. New are the identity (4) for several densities, the general words,
and §5. The results are conditional on PR 1002 with the repairs of
[the review](overlap_axial_profile_cross_family_review_dec27.md), on the packets below and on their November inputs.
Spin is antiperiodic on all four axes. No grade is changed here.

| Name | Packet | Used |
|---|---|---|
| Words | [overlap_occupied_words_dec24.md](overlap_occupied_words_dec24.md), blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1** | (1), (3) |
| Rotation | [overlap_occupied_rotation_dec24.md](overlap_occupied_rotation_dec24.md), blob **9b74dea22bc3b6cf0aa8807c834afbf127780494** | §2 |
| Common | [overlap_schedule_common_dec26.md](overlap_schedule_common_dec26.md), blob **c07cdcd69795530093b3566ba10ce8640ca61923** | §1 |
| Products | [overlap_schedule_products_dec26.md](overlap_schedule_products_dec26.md), blob **6e9b4c707fe61b3e652d119cd70eb058fc749b41** | (4), (6), (7) |
| Fixed marks | [overlap_order_marks_dec26.md](overlap_order_marks_dec26.md), blob **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b** | §2 |
| Translations | [overlap_schedule_translations_dec26.md](overlap_schedule_translations_dec26.md), blob **5f988c639db34254db83b538ce41e709b3d2a66e** | (5) |
| Limits | [overlap_schedule_limits_dec26.md](overlap_schedule_limits_dec26.md), blob **6cb1cb6755310124994ad9b99596bf95b2c66336** | Theorem, (8) |
| Breaking | [overlap_schedule_breaking_dec26.md](overlap_schedule_breaking_dec26.md), blob **0992360b2935d173f30409d694a615f25f76e188** | Lemma 1, Theorem 3, Corollary 2 |
| Both deletions | [overlap_composite_contacts_dec25.md](overlap_composite_contacts_dec25.md), blob **02e29204efe6f5ff3735143eb36d3046fb870056** | Lemma 1 |
| Field equations | [overlap_schedule_field_equations_dec26.md](overlap_schedule_field_equations_dec26.md), blob **674823e519b703f01a1f50f78ac91f3258a65b38** | §3, Theorem 1 |
| Matching | [overlap_current_comparison_matching_dec26.md](overlap_current_comparison_matching_dec26.md), blob **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1** | (1), (2), (6) |
| Older fields | [overlap_schedule_older_fields_dec26.md](overlap_schedule_older_fields_dec26.md), blob **9619a59c52f07cfea9d24405b46bfa1a675e0575** | Lemmas 1, 3, Theorem 2 |
| Running | [overlap_running_witness_dec25.md](overlap_running_witness_dec25.md), blob **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1** | Theorems 1, 2, (14)–(20) |
| Algebra | [overlap_supercharge_algebra_dec25.md](overlap_supercharge_algebra_dec25.md), blob **5d6e73239bb2937d3225e85794f27910c7446791** | (17), (18), Theorem 3, Corollary 2 |
| Anomaly note | [overlap_schedule_axial_anomaly_dec27.md](overlap_schedule_axial_anomaly_dec27.md), blob **d517f1289ea54951a6948ee0fa24ee3da62a02f3** | (9), §3 |

*Bridge* is `np-actual-centered-axial-current-leading-physical-bridge-dec27.md` at the head
**f3890a9e25641f6a704a4950a882157706696b08** of PR 1002, blob **f2b441d846951d9267d847a2d0d4e552198d8778**, and
*Onsite* is `np-onsite-centered-local-axial-ward-contact-dec27.md` there, blob
**c3148e0515d8c91efccec7e15847625051f24b1c**.

## 1. Statement

**The setting** is the common functional of Limits: the massless $SU(2)$ overlap with one adjoint Majorana field,
periodic links and trivial center background, on the selected periods $d$ and cutoffs $N$, with $a=a_N$. The schedule
is chosen such that its lower bounds on the ratios include those of Bridge, of Breaking and of this note. By Common §1
there are such schedules, and the packets hold for each of them. $\omega_\infty$ and the prescribed products belong to
this schedule. (For low fields at separated points they do not depend on it, by Matching and Older fields. For higher
weights and for coincidences this is not claimed.) All fields are centered, with the scalars of Translations (5).
$T_N(O_1\cdots O_k)(\Phi)$ is the prescribed product at the cutoff of gauge-invariant local fields of any dimensions,
with a joint profile $\Phi\in C_c^\infty((\mathbb R^4)^k)$. Coincidences inside this product are allowed.

For a real function $f\in C_c^\infty(\mathbb R^4)$ put
$$
     \nu(f)=\sum_xf(ax)\,\nu_x,\qquad \nu_x=\mathrm{tr}_{\rm spin,color}\,[\Gamma(1-D)]_{xx}=-\tfrac12\,\mathrm{tr}\,[\operatorname{sign}H]_{xx} .         \tag{1}
$$
Its sum over all $x$ is the index. It is a multiple of four in this background. $\delta_f$ is the derivation on
polynomials in the centered letters $X$ that multiplies $X_x$ by $f(ax)\Gamma$. $R_\mu$, $F$, $\bar F$ and the numbers
$a_{\rm A},r,\bar r$ are those of Algebra (17), (18), where $a_{\rm A}$ is written $a$. They are carried to the common
functional by Older fields. Put
$$
              \mathcal A=\partial\!\cdot\!R=\frac{r\bar F-\bar rF}{3a_{\rm A}} .                                               \tag{2}
$$

**Theorem 1.** *Let $K\subset\mathbb R^4$ be compact, $\operatorname{supp}\Phi\subset K^k$ and
$W_N=T_N(O_1\cdots O_k)(\Phi)$.*

*(a) Let the supports of $f_1,\dots,f_m$ and $K$ be pairwise disjoint. Then*
$$
 \boxed{\ \lim_{d\to\infty}\lim_{N\to\infty}\omega_{d,N}\big(\nu(f_1)\cdots\nu(f_m)\,W_N\big)=\omega_\infty\big(\mathcal A(f_1)\cdots\mathcal A(f_m)\,W\big)\ } .       \tag{3}
$$
*(b) Let only the supports of the gradients $\mathrm df_1,\dots,\mathrm df_m$ and $K$ be pairwise disjoint. Then*
$$
   \lim_{d\to\infty}\lim_{N\to\infty}\omega_{d,N}\Big(\prod_i\big(\nu(f_i)-\delta_{f_i}\big)W_N\Big)=(-1)^m\,\omega_\infty\Big(\prod_iR_\mu(\partial_\mu f_i)\,W\Big) .          \tag{3a}
$$
*The limits are those of the selected cutoffs and periods, on the further subsequences of Matching and Older fields.*

In (b) a function $f_i$ may be constant and not zero near $K$ or near the gradient of another one. $\delta_{f_i}$ acts
on $W_N$ only. So the contacts of the densities with $W$ are the charges of the letters, and there is no contact
between two densities with such profiles: the axial current is neutral.

## 2. An exact identity for several densities

Fix the links. $\Pi=(1+\operatorname{sign}H)/2$ is a projection, $\Psi$ its filled state, $\Omega_+$ that of $P_+$,
and $X$ the letters of Words (1). $\mathrm d\Gamma(A)=\sum a^\dagger_iA_{ij}a_j$ is the second quantization. Write $f$
also for the multiplication by $f(ax)$, and
$$
     \mathsf C_i=(1-\Pi)[f_i,\Pi]\Pi,\qquad \mathsf C_B=[f_{i_1},[f_{i_2},\dots[f_{i_{n-1}},\mathsf C_{i_n}]\cdots]]\quad\text{for } B=\{i_1<\dots<i_n\} .
$$

**Lemma 1.** *For each polynomial $W$ in the letters, with coefficients that can depend on the links,*
$$
 \Big\langle\Omega_+,\Big(\prod_{i=1}^m(\nu(f_i)-\delta_{f_i})W\Big)\Psi\Big\rangle=\sum_{\pi}\Big\langle\Omega_+,W\prod_{B\in\pi}\mathrm d\Gamma(\mathsf C_B)\,\Psi\Big\rangle .       \tag{4}
$$
*The sum is over all partitions $\pi$ of $\{1,\dots,m\}$ into nonempty blocks. The factors stand in the order of
decreasing largest elements. No rank of $\Pi$ is excluded.*

*Proof.* Let $t_i=\mathrm{Tr}\,\Pi f_i$. The operators $\mathrm d\Gamma(f_i)$ commute with each other. By Words (1)
$[\mathrm d\Gamma(f),X]=f\Gamma X$, so $W\mathrm d\Gamma(f_i)=\mathrm d\Gamma(f_i)W-\delta_{f_i}W$. On the bra
$\mathrm d\Gamma(f_i)$ is the number $\mathrm{Tr}\,P_+f_i$. As $D=P_+\Pi+P_-(1-\Pi)$,
$\nu(f)=\mathrm{Tr}\,P_+f-\mathrm{Tr}\,\Pi f$. So the left side of (4) is
$\langle\Omega_+,W\prod_i(\mathrm d\Gamma(f_i)-t_i)\Psi\rangle$. On the ket
$(\mathrm d\Gamma(f_i)-t_i)\Psi=\mathrm d\Gamma(\mathsf C_i)\Psi$, because $(1-\Pi)f_i\Pi=\mathsf C_i$. Apply the
factors with $i=m,m-1,\dots,1$ one after the other, and move each to the right with
$[\mathrm d\Gamma(A),\mathrm d\Gamma(B)]=\mathrm d\Gamma([A,B])$. The new element joins a block or stands alone at the
right end. $\square$

For $m=1$ this is (A) of Bridge. The word in field order has on both sides the same phase $\mathrm i^k$, by Words (3).
(4) can be integrated over the links with the gauge weight. There $\Pi$ is a projection, and nothing is divided by the
value of the empty word.

## 3. Blocks with two densities do not contribute

Let $\delta_0>0$ be the least distance between the compact sets in Theorem 1. By Rotation §2 the entries of $\Pi$ are
sums over chains of $n$ blocks of fixed radius, with the bound $Ce^{-cn}$, also with derivatives in the links. Let
$\mathsf C_i^{\rm s}$ be the part of $\mathsf C_i$ with at most $c_1\delta_0/a$ blocks. The number $c_1$ is fixed and
so small that all sites and links that $\mathsf C_i^{\rm s}$ reads have a distance at most $\delta_0/4$ from
$\operatorname{supp}\mathrm df_i$.

**Lemma 2.** *In the expectation of (4) one can keep the partition into single elements only, and put there*
$$
   \mathrm d\Gamma(\mathsf C_i)\ \to\ A_i=X_+^TJ_{\rm spin}\,(\mathsf C_i^{\rm s})_{+-}X_-+\mathrm{Tr}\,P_+\mathsf C_i^{\rm s} .                                      \tag{5}
$$
*The error is at most $C_{W,d,f}\,a^{-C}e^{-c\delta_0/a}$ for $N\ge N_0(d)$.*

*Proof.* *Blocks.* The entry $(x,y)$ of $[f_i,\mathsf C_j]$ is $(f_i(ax)-f_i(ay))\,\mathsf C_j(x,y)$. In $\mathsf C_j$
the factor $[f_j,\Pi]$ contains a difference of values of $f_j$ at two points of the chain. Join the blocks of the
chain by lattice paths. If the entry is not zero, then the path meets the supports of $\mathrm df_i$ and of
$\mathrm df_j$. So the chain has at least $c\delta_0/a$ blocks. The same holds for each longer commutator. So all
entries of $\mathsf C_B$ with $|B|\ge2$ and of $\mathsf C_i-\mathsf C_i^{\rm s}$ are at most $Ce^{-c\delta_0/a}$.

*Letters $X^\dagger$.* Write $a,a^\dagger$ by $X,X^\dagger$. In the blocks $--$ and $-+$ of $\mathsf C_i$ a letter
$X^\dagger$ stands on the left. In $++$ exchange the two operators. This gives the scalar in (5) and a term with
$X^\dagger$ on the left. Move each $X^\dagger$ to the left, through the letters of the other
$\mathrm d\Gamma(\mathsf C_j)$ and of $W$, to the bra, where it is zero. It has a bracket only with a letter at the
same site. This site is far from $\operatorname{supp}\mathrm df_i$, or the letter of the other row is far from
$\operatorname{supp}\mathrm df_j$. So the coefficient of the bracket is exponentially small. The letters of $W_N$ are
at a distance $O(a)$ from $K$.

*The integral.* All terms that are left out are now words in the letters $X$ alone. Their number and their
coefficients are at most $C_{W,d}\,a^{-C}$, and each has a factor $e^{-c\delta_0/a}$. Lemma 1 of Both deletions bounds
the integral of the **absolute value** of such a word by a constant for the period $d$ times a power of $\log a^{-1}$,
relative to the vacuum, also with a bounded factor that depends on all links. So no array is needed for these words,
as in the proof of Corollary 2 of Breaking. $\square$

So $\omega_{d,N}(\prod_i(\nu(f_i)-\delta_{f_i})W_N)=\omega_{d,N}(W_NA_1\cdots A_m)+O(a^{-C}e^{-c\delta_0/a})$. The
$A_i$ are even polynomials in the letters $X$, which anticommute. So they commute with each other.

## 4. Proof of Theorem 1

**One factor.** Use the routing of Bridge §1 in $A_i$. It becomes a sum over links $e$ of $\mathrm d_ef_i$ times a
covariant row at $e$. By question 3 of the review, in field order
$$
     A_i=\kappa_N\,S_N(f_i)+G_i,\qquad S_N(f)=a\sum_{x,\mu}(\partial_\mu f)(ax)\,\tfrac14\,\psi_x^TC\gamma_\mu\Gamma\psi_x,\qquad\kappa_N\to1,                               \tag{6}
$$
$$
      |G_{i,s}|\le C_\epsilon\,M_{0,s}^{-1+\epsilon}\,\omega_s,\qquad\omega_s=M_{s,N}^{-1/20} .                                                          \tag{7}
$$
Here $|G_{i,s}|$ bounds the array of $G_i$ at the level $s$, and its scalar, at each root. The component along the
link is the only reading by the flips of pairs of axes. $\psi$ is the centered field, and the row in operators has the
opposite sign by Words (3). The current $S_N(f)$ is a number $c_{d,N}$ times the prescribed field of weight three on
$\partial_\mu f$. This is (2) of Matching and Lemma 1 of Running. $c_{d,N}$ is bounded for $d\ge d_0$ and
$N\ge N_0(d)$, by (6) of Matching and Theorem 1 of Running. So the array of $S_N(f)$ is at most
$C_\epsilon M_{0,s}^{-1+\epsilon}$ by Products (6), and that of $A_i$ too.

**The scalar of one label.** The labels are even here. The integration extracts from a single label a scalar at each
root and level. By (7) alone the sum over the roots need not be small. For a raw insertion $B$ of one label let
$B^{\rm ren}$ be $B$ minus the sum of these numbers, as in Lemma 3 of Older fields. We have
$$
     \omega_{d,N}(S_N(f))=0,\qquad |\omega_{d,N}(A_i)|+|\omega_{d,N}(G_i)|\le C_{d,f}\,a^{-C}e^{-c\delta_0/a} .                                        \tag{7a}
$$
The first is in §1 of Matching: the expectation of $\psi_x^TC\gamma_\mu\Gamma\psi_x$ is a vector under the flips of
pairs of axes. For the second use (4) and Lemma 2 with $m=1$ and $W=1$, and $\omega_{d,N}(\nu(f))=0$. The latter holds
since $\nu_x$ is odd under the reflection of an axis, see §5. So for each $B$ of the three kinds
$$
            B=B^{\rm ren}-\omega_{d,N}(B^{\rm ren})+O(C_{d,f}\,a^{-C}e^{-c\delta_0/a}) ,                                           \tag{7b}
$$
and the extracted numbers do not occur.

**Lemma 3.** *Let $B_i\in\{A_i,S_N(f_i),G_i\}$ for $i\in I\subset\{1..m\}$. For $N\ge N_0(d)$*
$$
        \Big|\omega_{d,N}\Big(\prod_{i\in I}B_i^{\rm ren}\;W_N\Big)\Big|\le C_{W,d}\prod_i\|f_i\|_{C^n},\qquad\text{and}\quad\le C_{W,d}\,a^{1/20}\prod_i\|f_i\|_{C^n}\quad\text{if one }B_i\text{ is }G_i .      \tag{7c}
$$
*The same holds for $W_N=1$.*

*Proof.* *The first step.* One row is admissible by Lemma 1 of Breaking, as in question 2 of the review. That lemma is
for one occurrence of one row, because the number of sites from which a failed plaquette is reached is not controlled
to a power. Here several rows occur. But the row $B_i$ reads only sites and links at a distance at most $\delta_0/4$
from $\operatorname{supp}\mathrm df_i$, and $W_N$ only those at a distance $O(a)$ from $K$. So a failed plaquette is
reached by one of the rows, with its one occurrence, or by $W_N$, whose stencils have finite range and obey Fixed
marks §2. The bound for the first step is a product over the failed plaquettes. So it holds for the whole word.

*The recursion.* Each $B_i$ is a group of its own in the sense of Products §5, and $W_N$ with its inner subtractions
is one group. There are no subtractions between the groups. The labels of $W_N$ alone obey (6) and (9) of Products. A
set with labels of at least two groups has the gain (10) there, which is smaller than each power of $M_{0,s}^{-1}$ for
$s\ge s_0(\delta_0)$. So its arrays, and its scalars summed over the levels, are at most the product of the bounds of
its labels. If $G_i$ is one of them, exactly one factor in each term of the forcing contains it. There is the
additional factor $\omega_s$, which changes by $L^{1/20}$ in one step. The gain pays this for $s\ge s_0$, and there
are finitely many other steps. The scalars of the sets $\{B_i\}$ are subtracted. So the density of the word at a fixed
level $s$ is at most $C_{s,W,d}\prod_i\|f_i\|$ relative to the vacuum, with the factor $\omega_s$ in the second case.
Integrate the levels below $s$ beyond the onset at $d$. This is the end of the proof of Theorem 3 of Breaking, and for
$W_N=1$ and local rows it is Lemma 3 of Older fields. $\square$

**Several factors.** Insert (6) for $i=1,\dots,m$ in $\omega_{d,N}(W_NA_1\cdots A_m)$ and expand. In a term with some
$G_i$ write each row by (7b), and expand again. Each summand contains $G_i^{\rm ren}$ in one of the expectations in
(7c), or an exponentially small number. So these terms are at most $C_{W,d,f}\,a^{1/20}$. They tend to zero in the
order of limits of the theorem.

**The leading term.** $\kappa_N^m\,\omega_{d,N}(S_N(f_1)\cdots S_N(f_m)W_N)$ is $(\kappa_Nc_{d,N})^m$ times a
prescribed product, since the supports are separated. In the limit $S_N(f)$ is $-\zeta R_\mu(\partial_\mu f)$, with
$R$ carried to the common functional by Matching, and $\zeta=1$ by §3 of the review. The products converge by Limits,
with $W$ at coincidences too. This is (3a).

**(a).** If also the supports of the $f_i$ and $K$ are disjoint, $\delta_{f_i}W_N=0$ for small $a$, up to stencils
that do not reach $\operatorname{supp}f_i$. So (3a) is a statement on $\prod_i\nu(f_i)$. On the right
$-R_\mu(\partial_\mu f_i)=(\partial\!\cdot\!R)(f_i)$ by definition. (2) says that an element of the space $\mathcal V$
of Older fields is null in the functional with the fixed ratio. The map $r$ of Theorem 2 there kills it, by (b) there,
and $r$ respects the derivative up to elements of $\mathcal N_2$, by (c) there. These are null beside all words of
local fields of every dimension, by Lemma 1 there and Theorem 1 of Field equations. So (2) holds beside each word at a
positive distance from $\operatorname{supp}f_i$, here the word of $W$ and of the other factors. Apply it for
$i=1,\dots,m$. $\square$

## 5. The two-point function

Let $F_0(x,y)\ge0$ be a smooth function, not zero, with support in $K\times K'$ for disjoint compact sets as in
Theorem 2 of Running, and $F_{0,\rho}(x,y)=F_0((x-z)/\rho,(y-z)/\rho)$.

**Corollary 1.** *The limits*
$$
   \mathcal Q(\rho)=\lim_{d\to\infty}\lim_{N\to\infty}\sum_{x,y}F_{0,\rho}(ax,ay)\ \omega_{d,N}\big(\tfrac14\nu_x\,\tfrac14\nu_y\big)
$$
*exist, and as $\rho\to0$*
$$
   \boxed{\ \Big(\log\frac1\rho\Big)^2\,\mathcal Q(\rho)\ \longrightarrow\ -\frac43\,r\bar r\,\mathfrak b\int\!\!\int\frac{F_0(x,y)}{|x-y|^8}\,\mathrm dx\,\mathrm dy\ },\qquad r\bar r\,\mathfrak b>0 .                          \tag{8}
$$
*Here $r,\bar r$ are the numbers of (2) and $\mathfrak b>0$ that of Running (19).*

*Proof.* *Existence.* For $F_0=f\otimes g$ this is (3). In general take cutoff functions that are one on $K,K'$ with
disjoint supports, and expand $F_{0,\rho}$ in a Fourier series on a cube. Its coefficients decrease faster than each
power. By (4), Lemma 2, (7b) and (7c) $|\omega_{d,N}(\nu(f)\nu(g))|\le C_d\|f\|_{C^n}\|g\|_{C^n}$ with some $n$, for
supports in these two sets and $N\ge N_0(d)$. So at each period one can take the limit $N\to\infty$ term by term. The
limit is a product of two prescribed fields with coefficients that are bounded in $d$. By (8) of Limits it obeys the
same bound with a constant that does not depend on $d$. So the limit $d\to\infty$ can also be taken term by term.

*The law.* By (18) of Algebra $\mathcal A=\frac13(\mathsf X-\bar{\mathsf X})$. So
$\mathcal Q(\rho)=\frac1{144}\,\omega_\infty\big((\mathsf X-\bar{\mathsf X})(\mathsf X-\bar{\mathsf X});F_{0,\rho}\big)$.
By Corollary 2 of Algebra the two mixed terms give $96\,r\bar r\,\mathfrak b$ each, with the sign minus, and the other
two give zero. $\frac{2\cdot96}{144}=\frac43$.

*The sign.* Let $\theta$ be the reflection of an axis at a grid plane of Limits, $f\ge0$ with support on the positive
side and $f^\theta$ its image. The matrix $\gamma_\mu\Gamma$ of the reflected axis anticommutes with $\Gamma$ and
conjugates the Wilson operator into that of the reflected links. So $\nu_{\theta x}(\theta U)=-\nu_x(U)$. $\nu$ is
real, and the gauge measure is positive and invariant. With (3) the antilinear reflection of the limit maps
$\mathcal A(f)$ to $-\mathcal A(f^\theta)$, beside all words. By the half-space positivity of Limits
$$
                         -\,\omega_\infty\big(\mathcal A(f^\theta)\,\mathcal A(f)\big)\ \ge\ 0 .                                          \tag{9}
$$
Take $f=f_\rho$ and $z$ in the plane. Then $\mathcal Q(\rho)\le0$ for all $\rho$, so $r\bar r\,\mathfrak b$ is a real
number $\ge0$ by the law. It is not zero, by Theorem 3 of Algebra and $\mathfrak b>0$. $\square$

*Meaning.* (8) is a statement on a function of the links only, in the limit of the lattice measure. The first limit is
the continuum limit at a fixed physical distance. The leading order of perturbation theory has this form, and it gives
a value for the constant. There the topological density is $\frac{g^2}{32\pi^2}F\widetilde F$. With the free field the
two-point function is $-\frac{9}{64\pi^8}g^4|x|^{-8}$, and $g^2\sim\frac{4\pi^2}{3\log(1/|x|)}$ by the coefficient
$\frac{3}{\pi^2}$ of the running of $\beta=4/g^2$. Together this is $-\frac1{4\pi^4}|x|^{-8}(\log\frac1{|x|})^{-2}$.
So (8) agrees with it exactly if $r\bar r\,\mathfrak b=\frac3{16\pi^4}$. This number is proposed in
[PR 1010](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1010) by another way.
It is not proved here.

**Local angles.** Multiply the gauge weight by $\exp(\frac{\mathrm i}4\sum_x\vartheta(ax)\nu_x)$ with a real profile
$\vartheta$. At $\vartheta=0$ its derivatives of any order in directions whose supports are disjoint from each other
and from $K$, beside $W_N$, converge to those of $\exp(\frac{\mathrm i}4\mathcal A(\vartheta))$. This is (3).

## 6. What this gives and what it does not

* For E15.2 it gives one item that the anomaly note lists as missing: the limit of the local density of the index and
  its relation to $F$ and $\bar F$. The operator that breaks the rotation in the limit is the limit of the operator
  that breaks it on the lattice. The coefficient is exact. The other items for E15.2 remain, see §5 of the review.
* It gives a microscopic function of the links that is a physical field without a renormalization, beside all local
  fields at a positive distance. The raw axial current is a second example, by (6). No acceptance item of E13.2 or
  E16.2 is met by this.

It does **not** give

* densities at coinciding points. (4) is exact there too, but the double commutators are then not small. So the
  topological susceptibility is not treated,
* the density beside fields at the same point. (3a) needs $\mathrm df_i=0$ near $K$,
* the density beside measured links, elementary gluino rows or open color indices,
* a comparison with the product of the lattice curvature and its dual, or with other lattice definitions of the
  charge,
* limits of the single index classes,
* a rate in $N$, or a coefficient of relative order $g^2$.

## 7. Finite check

    python3 -I -B -W error check_overlap_axial_profile_dec27.py

[The script](check_overlap_axial_profile_dec27.py) serves this note and the review. It works in exact Gaussian
rationals. For this note it tests (4) for two and three densities on ten slots at three sites, with projections of
rank four and six and general functions $f_i$ (three densities at rank four only), as an equation of states and beside
words with up to four letters, of which a random part is used at length four. It tests also that two $\mathsf C_i$
have the product zero, the kernel of a commutator, the scalar and the row in (5) with three controls, and that
$\gamma_\mu\Gamma$ acts as stated in §5. These are 338 of the 1062 comparisons. 48 of them are also counted for the
review. It tests no estimate and no limit.

## 8. Review

An independent Claude agent tried to refute this note, the review and the script. This is an AI review of the same
model family. It derived (4), (5), the normalizations and (8) again, partly with its own program on eight modes, and
found no false formula. It found two gaps in the first version of §4. The scalars of a single even label were not
treated, and the admissibility of one row was used for several rows of infinite range. (7a)–(7c) and the cut in (5)
are the repairs. It also found a wrong reason for the integral in Lemma 2, now replaced by Lemma 1 of Both deletions,
a claim of a bound uniform in $d$ at a finite cutoff in Corollary 1, a wrong statement on the independence of the
schedule, a missing argument for (2) beside words of every dimension, a control in the script that compared zero with
zero, and wrong counts. All these points were checked and repaired. The repaired version was not read by a second
agent. A review by a different model family is requested.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
