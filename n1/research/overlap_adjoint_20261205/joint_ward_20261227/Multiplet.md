# Joint Ward identities for the stress tensor and both supercurrents

The choice of contact terms in a product of currents also affects products containing a stress tensor. We construct a single prescription on the selected four-dimensional functional. A comparison through one stress insertion fixes the starting point of the proof. Covariance then controls the field terms at **every** stress degree. The numerical terms require a separate consistency argument.

## 1. Statement and inputs

The upstream references are to revision `0d9f05203b3f9541830535dd9acb488aef6368af`. Use the choice of [Selection](../overlap_full_action_selection_dec26.md) §§1–2 and [Stress](Stress.md) §1, including the analytic hypotheses of the cited results and their November inputs. Take the depth sequence and the summable sequence of period estimates in Selection §1 first. Fix the target coupling in its full-measure set, then pass to the bounded-deficit period subsequence and the common refinements. We retain the charge symmetry modulo four of this selected functional throughout. Use the interacting massless adjoint Majorana overlap theory with periodic SU(2) links, spin antiperiodic on all four axes, trivial imposed center background, all saturated coefficients and the common vacuum denominator. Take the cutoff limit at each fixed period before the selected period limit. Assume the stated zero vacuum energy density $e_{\rm vac}=0$ throughout. The construction acts on these completed limits.

Let $U$ be the centered filtered representatives of [Orders](../overlap_full_action_orders_dec26.md) §2, with the identity treated separately. The **multiplet sources** are $\mathcal J=(h,j)$, where $h$ couples to the symmetric stress $\Theta$ by full matrix contraction and
$$
 j=(\psi,\bar\psi,V,f,g)
 \quad\text{couples to}\quad
 (J_{\mu\alpha},\bar J_{\mu\dot\alpha},R_\mu,\chi,\bar\chi).
$$
The bars on source names distinguish the two chiralities. Use smooth compactly supported tests for the sources and the symmetry parameters. The current sources are odd. A bilinear means one of the six indicated components. The larger low space $V_3\oplus V_{7/2}$ has dimensions $6+24$ and includes other odd fields. We write $\mathcal J_{\rm all}$ for the full list of representative sources, with finitely many labels used at a time.

**Theorem 3 (joint prescription).** There is an invertible local change of the polynomial moments on $U$, identical on centered singletons, for which
$$
 \boxed{\begin{aligned}
 X_v F^{\rm joint}_W(\mathcal J_{\rm all})&=0,\\
 Y_u F^{\rm joint}_W(\mathcal J)&=0 .
 \end{aligned}}                                                     \tag{M1}
$$
Here $X$ is Stress (3) and $Y$ is (M3) below. The second line uses the restriction to the multiplet, with both spinor parameters arbitrary together. It gives the four real directions described in §2. There is no additional numerical term in either equation. The identities hold coefficientwise on every finite list, with arbitrary repetitions, joint smooth compact tests and all internal collisions. No convergence in source degree is assumed.

For both lines take the same fixed exterior $W$ as in [Contacts](../overlap_full_action_contacts_dec26.md) §1 and [Field equations](../overlap_schedule_field_equations_dec26.md), Lemma 2(b). Every active projection and every parameter support has positive distance from the local supports and observation reads of $W$, including the margins of [Reflection](../overlap_schedule_reflection_dec26.md) §5. The local part of $W$ can have internal coincidences. Both parities and the empty exterior are allowed. No variation of a read or supersymmetry action on general complementary sources is required. Section 6 treats a separate application to physical measured words.

A change on a block $I$ uses a field of top $\Delta_{\rm out}$ or an integrated number of top zero, with total test derivative order $k$ satisfying
$$
 \Delta_{\rm out}+k\le b(I)=4+\sum_{i\in I}(\Delta_i-4).
$$
This is Stress (2). The change factors on separated groups and respects charge, graded symmetry, reflected order and rigid spin covariance of polynomial moments. It preserves the separated normalization $a>0$ of [Physical charges](../overlap_physical_charges_dec25.md), Theorem 1. In particular the mixed pair retains the stress contribution, both improvements and the fixed sum of derivative contacts.

We use the following results in addition to Stress, Theorem 1.

* [Pair](../overlap_schedule_pair_contact_dec27.md) §§1–4, Theorems 1–3, transfer the physical pair and flat multiplet contacts to the common schedule. [Current contacts](../overlap_current_contacts_dec26.md) (abbreviated Uc), Lemmas 1–3 and Theorem 1, specify the contact tensors. [Algebra](../overlap_supercharge_algebra_dec25.md) (13)–(18), Theorem 3, (33) and (38)–(39) fixes the interacting multiplet and spin conventions.
* [Numbers](../overlap_ward_numbers_dec26.md) (1)–(5), Lemma 1, Theorem 1(b) and (24)–(27) distinguish the two flat numerical Ward terms. [Comparison](../overlap_dimension_four_stress_dec27.md) (1)–(4) compares individual one-stress terms using [Inverse](../overlap_dimension_four_inverse_dec27.md) §§1–3.
* [Ward](../overlap_full_action_ward_dec26.md) §1 and Contacts supply the single-null reduction and coefficient detection. We obtain a universal local number in §4 before proving the two-supercurrent bracket in §5. [Closure](Closure.md) gives the algebraic comparison with the jets used by [Descent](Descent.md). Only after verifying the hypotheses of Descent, Theorem 2, do we remove the number.

## 2. Common representatives and the comparison at first stress degree

### Singletons and the real structure

Write $r$ for the low identification of [Older fields](../overlap_schedule_older_fields_dec26.md), Theorem 2(c). For the charge intertwining used here, see [Matching](../overlap_current_comparison_matching_dec26.md), the symmetry of the two column maps and its passage to the joint limits in (6) and the following paragraph. In the scalar normalization of Uc §1 we use $\chi=\bar r_{\rm alg}\varphi$ and $\bar\chi=r_{\rm alg}\bar\varphi$, where $r_{\rm alg},\bar r_{\rm alg}$ are the nonzero constants called $r,\bar r$ in Algebra (17). The algebraic antisymmetric parts of the vector-spinors in that formula are essential. We use no free gamma-trace constraint.

By [Planes](../overlap_dimension_four_planes_dec27.md) (1), Inverse §1 and Numbers after (26), the six bilinears, their 24 actual first derivatives and the ten symmetric stress components are independent in the separated quotient. This includes independence of the trace from the axial divergence. To see the rank of the currents, apply $\bar{\mathsf q}_{\dot\beta}$ to a putative relation $\sum_{\nu,\alpha}\lambda^{\nu\alpha}J_{\nu\alpha}=0$. In Algebra (17), transported by Pair §3, step 4, take the coefficient of each $\Theta_{\nu\nu}$ modulo bilinear gradients. For fixed $\nu$ it gives
$$
 a\sum_\alpha\lambda^{\nu\alpha}t^\nu_{\alpha\dot\beta}=0
 \qquad\text{for both }\dot\beta .
$$
Each axis matrix $t^\nu=(\gamma_\nu C^{-1})_{01}$ is invertible by the Euclidean Clifford relations. The same argument applies to the other chirality. The charges distinguish the summands, giving **sixteen independent components**. Vanishing of the separated kernel on $V_{7/2}$ alone would not prove this rank.

Use [Angular](../overlap_full_action_angular_dec26.md) §1 and [Transport](../overlap_joint_stress_transport_dec27.md) §1. The centered symmetric stress class transforms as a tensor, also under reflected conjugation and with neutral charge. For continuous rotations use the tensor action of Angular and Transport directly. For a coordinate reflection or internal charge, transforming the translation identity and correcting the indices gives a symmetric conserved class with the same flux. This class still intertwines the proper signed permutations, since these symmetries normalize that group. Thus [Freedom](../overlap_joint_stress_freedom_dec27.md) (2) identifies it. In the quotient choose invariant complements at each top, retaining the stress, the gradients and the current summands. One can average a real inner product over the compact spin and internal actions, scalar phases and their normalizing reflected conjugations. Invariance under scalar phases makes the complements complex. Choose actual nested sections by averaging the lifting maps over the **finite** signed spin group, charge and reflected conjugations, conjugating on both domain and range. This fixes previously equivariant subspaces, including the 24 first derivatives of the bilinears. Continuous spin on the section is transported from the quotient. Literal finite equivariance of a prescribed section does not follow from equivariance of its classes.

Here are the reflection conventions explicitly. Put $D=\operatorname{diag}(1,1,1,-1)$, $d_\mu=D_{\mu\mu}$ and use the Pauli frame of Closure §1 with axes numbered $1,\ldots,4$. Set
$$
 E=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 C=\gamma_4\gamma_2,\qquad H_s=(C\gamma_4)_{s,1-s},
 \qquad (H_0,H_1)=(E,-E).
$$
Here $s=0,1$ denotes undotted and dotted chirality respectively, so $J^0=J$ and $J^1=\bar J$. The two blocks $\epsilon_s$ of $C^{-1}$ are $-E,E$. Write $\mathscr R$ for physical field reflection and $\tau$ for conjugating coefficients, pulling profiles back by $D$ and reversing Grassmann order, fixing real odd generators. The single-current rule of [Energy bounds](../overlap_energy_bounds_dec25.md) (21) and Older fields gives $\mathscr R J^s_{\mu a}=d_\mu(H_s)_{ab}J^{1-s}_{\mu b}$ at the reflected point. With row tests $\psi_s=(\psi,\bar\psi)_s$ and $u_s=(\varepsilon,\bar\varepsilon)_s$, the induced source involution is
$$
 \begin{aligned}
 (\psi^\#)_{1-s}^{\mu}&=-d_\mu\tau(\psi_s^\mu)H_s,&
 (u^\#)_{1-s}&=-\tau(u_s)H_s,\\
 V^\#&=-D\tau(V),&(f^\#,g^\#)&=(\tau(g),\tau(f)),\\
 h^\#&=D\tau(h)D,& v^\#&=D\tau(v).
 \end{aligned}
$$
Reversing $\psi J$ puts the odd test on the right. Restoring it to the left accounts for the minus sign. The derivative in the divergence cancels the vector sign of the current.

For the bilinear signs, a separated shell moved back across a homogeneous word $B$ gives
$$
 \mathscr R(\mathsf q_{s,a}B)
 =(-1)^{|B|}(H_s)_{ab}\mathsf q_{1-s,b}(\mathscr R B).
$$
In the displayed basis $H_1(t^\nu)^t H_0^t=-d_\nu\overline{t^\nu}$. Reflect the mixed flux in Algebra (17) and compare the four independent matrices $\overline{t^\nu}$. The tensor $\Theta+\mathcal C^1/2+\varsigma\mathcal C^3/4$ goes to the $D$-conjugate of $\Theta-\mathcal C^1/2+\varsigma\mathcal C^3/4$. Neutrality and spin leave only a scalar times $D$ on the single bilinear vector. Taking the trace fixes that scalar to $-1$, since $\operatorname{tr}\mathcal C^1=-3\partial\cdot R\ne0$ and $\operatorname{tr}\mathcal C^3=0$. Thus the two combinations $\mathsf X,\bar{\mathsf X}$ of Algebra (18) interchange. Now
$\mathsf q_\alpha\mathsf q_\beta\chi=-a\epsilon_{0,\alpha\beta}\mathsf X/2$
and the dotted formula holds on $\bar\chi$. Also $\bar{\mathsf q}\bar{\mathsf q}\chi=\mathsf q\mathsf q\bar\chi=0$ by Algebra (13). The shell sign on the intermediate odd field and $H_0\epsilon_1 H_0^t=-\epsilon_0$ give $\mathscr R\chi=\bar\chi$ and its converse, using the nonzero images of Algebra, Theorem 3. This fixes the phases in the normalized basis.

Strip off a real odd mark on the left. Constant fixed spin rows are
$$
                 (z,-\bar z H_0),\qquad z\in\mathbb C^2 .
$$
This is a real space of dimension four. Acting on $\chi$ and $\bar\chi$ tests the two spin rows separately by Algebra (13) and (17). Each map to the opposite current trace has rank two, since antisymmetrization on the equal-type spin indices has two independent components on the eight-dimensional vector-spinor. Thus the four directions act independently. For profiles the relation pairs $x$ with $Dx$. It places no pointwise Majorana constraint on a Euclidean Weyl test. Other allowed axes follow by proper signed rotations.

Polarize odd positions and the two supersymmetry parameters with **independent** odd generators anticommuting with the fields. Use distinct commuting square-zero marks for even positions. The combined insertions are even. Extracting $m$ odd marks to the left costs $(-1)^{\binom m2}$, including a marked divergence. In field order use Reflection (13) for reversal within one composite and (14) for reversal of the list. The latter sign factors under a partition since
$\binom{\sum m_i}2=\sum_i\binom{m_i}2+\sum_{i<j}m_i m_j$.
This includes number blocks. No second phase is inserted in field order.

### Fixing the three products

1. Fix the centered symmetric equivariant lift $\Theta$ just chosen. In Inverse (1)–(2) choose the singleton map with $B_{\rm lin}(\Theta^1)=\Theta$ literally and with the specified low and profile-derivative values. This is the representative meant by $r\Theta^1$ below. For an initially different lift, transport the product first by Inverse (3)–(5), including both kinds of contacts evaluated on the evolving argument. A null difference can meet other labels.
2. Fix $T_1$ to be the older standard product with the **zero supercurrent remainder** of Numbers, Theorem 1(b), extended as in Comparison §2. Choose **one** $T^*$ of Pair, Theorems 2 and 3, using that $T_1$ and that lift, including the numerical choice in Pair §4. Keep this same choice in Comparison (1), (4) and throughout the proof. Denote its common moments by $F^*_W$.
3. In [Covariance](../overlap_full_action_covariance_dec26.md) (1) start with the common $T^\circ$ on unit inputs. Apply Pair, Theorem 1(a)–(b), to this product. **Add** the pair change $(c'-c)/2$ for the mixed pair and $-c$ for either equal-chirality pair to the existing prescription. Indeed $(c,c')$ changes to $(c+\delta,c'-\delta)$. This realizes (S1) of Uc. Its unique bilinear coefficient is equivariant by rotating the pair and separated polynomial probes. Charge and reflected reversal preserve the target by the preceding formulas and Pair (1)–(2), which interchange the two mixed contacts under reflected exchange. Extend the correction by zero on invariant complementary inputs. Now perform the stress construction of Stress, Theorem 1, with this initial matter correction. Its subsequent changes contain a stress input and keep (S1). Call the resulting moments $F_W$, before scalar descent.

### Proof of the one-stress comparison

At $h=0$ write $K(v)=\operatorname{sym}\partial v$ and $T_vj=\partial_i(v^i j)-\rho(S_v|_0)j$, with $\rho$ the representation on coefficient vectors. Then $X_v|_0$ has components $(K(v),T_vj)$. Moving $T_vj$ to the other side gives the negative derivative of the **whole** product $v^i j$ and the spin term of Uc (3). Since the matter action is linear here, $X_vF_W|_0=0$ implements (S2)–(S3) with zero numerical remainder. Those field conditions by themselves leave a number. In particular, on separated polynomial probes Pair, Theorem 2(b), and the moment form of Numbers (24) give
$$
 (X_v F^*_W)|_0=b_v^*[j]F^*_W(0,j),\qquad b_v^*[0]=0 .
$$
The number is independent of the probe, since each numerical contact multiplies the product on the remaining list. Centering gives the last equality. The choice killing the supercurrent remainder need not kill $b_v^*$. To see the freedom explicitly, take a nonzero weight-two number $\ell[h;j]$ in the pure one-stress kernel of Numbers, Theorem 1(c) and its proof. The [exact rank audit](../overlap_ward_numbers_exact_audit_dec26.md) gives dimension seven before restricting to this kernel and dimension one for the zero-stress projection, hence six for its kernel. It vanishes at $h=\theta_u(j)$, the stress source in §3. Adding $\ell$ to the exponent preserves the flat supercurrent equation but adds $\ell[K(v);j]$ to $b_v^*$. This last functional cannot vanish identically. There is positive matter degree, so after eliminating one matter momentum modulo integrated derivatives, the stress momentum is independent and at most one derivative is available. A symmetric transverse tensor of this order is zero by the cycling argument of §4, contradicting $\ell\ne0$.

We compare in ordinary source coordinates through first degree in $h$. For a matter list with $n$ currents and $b$ bilinears put $\sigma=n/2+b$. A nonsingleton block has budget $4-\sigma$. At zero stress only a pair of odd low labels can give a field, in $V_3$. With one stress and at least one low label the only field blocks are
$$
 (\Theta,V_{7/2})\to V_{7/2},\qquad
 (\Theta,V_3)\to V_3,\qquad
 (\Theta,V_{7/2},V_{7/2})\to V_3.
$$
None carries a derivative. Keep all 24 odd directions in intermediate outputs. These low spaces have no separated nulls. The stress singleton is evaluated on its actual lift, including its lower profile derivatives. Inverse (2) and Comparison §2 allow these restricted maps on the independent low and stress coordinates. One reads the independent top-four parts of the ten stresses first and subtracts their lower contributions before reading the other coordinates. Equivalently, use just the low sources and these ten stress profiles, since all nonsingleton field outputs through this order remain low. The resulting maps with identity linear part admit ordinary arity inverses through this order. This argument imposes no derivative rule on new products with independent derivative labels.

Compose with the inverse for $T^*$. On multiplet inputs the zero-stress relative field block vanishes by (S1). Thus, modulo terms with at least two stress profiles, the comparison has the form
$$
 F_W(h,j)=e^{q_0[j]+q_1[h;j]}F^*_W(h,j+\delta[h;j])\pmod{h^2}.
$$
Here the last argument may run over the full low space, $\delta$ and $q_1$ are linear in $h$, $q_0=O(j^2)$ and $\delta[h;0]=q_1[h;0]=0$ by the common centered singletons. The scalar derivative bound is $4-\sigma$ by composition. Use exactly the same exterior $W$ in both moments.

Apply $X_v$ and set $h=0$. After cancellation of the exponential one obtains
$$
 \begin{aligned}
 0&=N_v[j]\,F^*_W(0,j)+D_j F^*_W(0,j)[\delta[K(v);j]],\\
 N_v[j]&=Dq_0[j][T_vj]+q_1[K(v);j]+b_v^*[j].
 \end{aligned}
$$
The derivative in the first line includes complementary low directions. At degree zero $N_v[0]=0$. At the first remaining matter degree the field term is a single centered insertion. Taking $W=1$ kills that coefficient of $N_v$. Separated polynomial probes of the appropriate parity then detect the field. A compact $v$ affine near a small support prescribes any constant symmetric $K(v)$ there. Give one label an arbitrary profile there and, for a triple, make the second low profile one on its support. The derivative-free list above forces the whole corresponding $\delta$ to vanish. Do this first for one low input of the multiplet, including bilinears, then for two currents. This also accounts for a previously merged pair. No field possibility remains, and the vacuum series with unit constant term gives $N_v=0$ in every degree. We have proved
$$
 \boxed{F_W(h,j)=\exp\!\big(q_0[j]+q_1[h;j]\big)F^*_W(h,j)
                       \pmod{h^2}.}                              \tag{M2}
$$
Equivalently $q_0+q_1$ through this order is the difference $\log F_1-\log F^*_1$ of the two vacuum logarithms. The maps on the active blocks have now been compared, so (M2) holds beside every common permitted unchanged exterior. A changed exterior is expanded on its own side of the gap. In particular (M2) does not equate the prescriptions used *inside* a coinciding exterior.

## 3. The covariant source law

For $A^i{}_k=\partial_k v^i$ put $e=e^t=(I-2h)^{1/2}$, $\gamma=(I-2h)^{-1}$ and $d_\gamma=\sqrt{\det\gamma}$. All operations are formal near the identity. Recall Stress (3),
$$
 \begin{aligned}
 eS_v+S_ve&=Ae-eA^t,\\
 X_v h&=K(v)+v\cdot\partial h-Ah-hA^t,\\
 X_v j&=v\cdot\partial j+(\operatorname{div}v)j-\rho(S_v)j .
 \end{aligned}
$$
The last line also acts on every other representative summand. The projection onto the multiplet and its inclusion both intertwine $X$.

**Flat rule.** Use the divergence shift **minus** the field contacts of Uc (3), (11)–(13) and Theorem 1(c), with both chiralities. More explicitly let $D_u$ insert $\partial_\mu u_s$ in the corresponding current source. For a polarized list use the contact $C_u$ on each incident subset once, with left marks as in §2. Thus the flat vector is
$$
 B^0(u,j)=D_u-\sum_{\ell=1}^3\frac1{\ell!}C_u(j,\ldots,j).
$$
Here $C_u$ denotes the source of the output field. Its one-label entries use Algebra (13)–(17), (33) and Uc (2)–(3). In particular the trace used for the scalar flux is the algebraic antisymmetric spinor projection in Algebra (17). For the three-label entry take the negative $k_{\nu_0}$ coefficient prescribed in Uc Theorem 1(c), using (8), (9), (14) there, before the subtraction in $B^0$. This specifies the polynomial without using a curved bracket. In the unparameterized entries of Uc (12)–(13) pull the odd marks out with the sign of §2. In symbols $p$ differentiates the divergence parameter only, $P$ differentiates the entire incident product, and a field derivative contributes $-P$ on its profile.

Write $S_u$ for the $j$ action of this vector. The stress component of $B^0$, fixing the sign in Numbers (3), is
$$
 \theta_u(j)^{\nu\rho}
 =+a\,t^{(\rho}_{\alpha\dot\alpha}
   \big(\bar\varepsilon^{\dot\alpha}\psi^{\nu)\alpha}
           +\varepsilon^\alpha\bar\psi^{\nu)\dot\alpha}\big).
$$
Both signs are positive because both mixed contacts in Uc (3) have a leading minus in left-parameter order. Parentheses average the two orders. In field order $\bar J J$ the two divergences have overall factors $+a,-a$ and inside the respective stress parentheses the additions are
$\mathcal C^1/2+\varsigma\mathcal C^3/4$ and
$-\mathcal C^1/2+\varsigma\mathcal C^3/4$.
Here $\mathcal C^1_{\mu\nu}=\partial_\nu R_\mu-\delta_{\mu\nu}\partial\cdot R$ and $\mathcal C^3_{\mu\nu}=\epsilon_{\mu\nu\rho\sigma}\partial_\rho R_\sigma$ with the orientation of Algebra. The derivative coefficients in Pair (1) obey
$c_{\mu\nu}=c'_{\mu\nu}=a(t^\mu R_\nu-t^\nu R_\mu)/2$ with spin indices suppressed. Their sum is fixed. The equal-chirality derivative coefficients vanish, and the equal-chirality fluxes are improvements. These equations do not discard either mixed improvement. To use unit normalization in the jet calculation multiply both current tests and both odd parameters by $\sqrt a$, leaving the other coordinates fixed, by Uc §4. Undo that basis change for the physical law.

**Frame rule.** Evaluate $B^0$ on $u,j/d_\gamma$ in the orthonormal frame $e$. Replace each derivative, including a derivative of a product, by the induced torsion-free covariant derivative. The transpose in $e=e^t$ is complex bilinear. The Christoffel matrix $(\Gamma_i)^a{}_b=\Gamma^a{}_{ib}(\gamma)$ acts on coordinate columns. Use
$$
 \omega_i=e^{-1}(\partial_i e+\Gamma_i e),\qquad
 \nabla_a=e^i{}_a(\partial_i+\rho(\omega_i)),\qquad
 \rho_{\rm spin}(\Omega)u=-\tfrac12\Omega_{ab}u\mathsf S_{ab},
 \qquad \mathsf S_{ab}=[\gamma_a,\gamma_b]/4 .
$$
Here $\gamma_a$ are Clifford matrices, distinct from the metric $\gamma$. Write the resulting components as $\widehat B_h,\widehat B_j$ and set
$$
 \boxed{\begin{aligned}
 Y_u h&=e\widehat B_h e^t,&
 e\dot e+\dot e e&=-2Y_u h,\\
 a_u&=\operatorname{skew}(e^{-1}\dot e),&
 Y_u j&=d_\gamma\widehat B_j-\rho(a_u)j .
 \end{aligned}}                                                     \tag{M3}
$$
This prescribes the tangent in the density coordinate itself. There is no further $\dot d_\gamma\,j/d_\gamma$ term. At $h=0$ the skew part vanishes and the flat rule is recovered.

For a fixed near-identity pullback $\phi$ let $Q$ be the right rotation restoring the symmetric frame. With $D_j,D_{\rm spin}$ denoting the corresponding representations (lifted near the identity), the transformations are
$$
 e'=(D\phi)^{-1}(e\circ\phi)Q,\quad
 j'=\det(D\phi)D_j(Q)^{-1}(j\circ\phi),\quad
 u'=D_{\rm spin}(Q)^{-1}(u\circ\phi).
$$
The covariant entries of $\widehat B$ are tensorial by Uc Theorem 1 and the frame connection. Differentiating the restored frame gives
$a'_{u'}=Q^{-1}(a_u\circ\phi)Q+Q^{-1}Y_u Q$.
The inhomogeneous term supplies the derivative of the inverse restoring rotation on $j$. Differentiate this naturality of $Y$ along a pullback, allowing the transformed parameter to vary. With the original parameters frozen in the bracket,
$$
 [X_v,Y_u]=-Y_{\widetilde u},\qquad
 \widetilde u=v\cdot\partial u-\rho_{\rm spin}(S_v)u .              \tag{M4}
$$
A source-dependent parameter on a right side is substituted before taking any of its spatial derivatives. This convention applies to all brackets below.

## 4. Reduction to a universal number at every stress degree

Use the ordinary source presentation of Stress (5),
$F_W=e^s M_W(B)$, where $M_W(J)=\omega(T(\exp J)W)$, $B(J)=J+O(J^2)$ and $s=O(J^2)$. For this calculation extend the tangent (M3) by zero in the complementary directions along the multiplet. We claim
$$
 Y_u F_W=\mathcal A_u F_W+e^s D M_W(B)[C^{\rm rem}_u].             \tag{M5}
$$
The marked field output $C^{\rm rem}_u$ is in the full $U$. It acts on the indicated incident subset by normal derivatives, leaving all other slots to the ordinary expansion. The number $\mathcal A_u$ is integrated, local and common to all exteriors. For either kind of output, with $r_h$ stresses and matter deficit $\sigma$,
$$
                 \Delta_{\rm out}+k\le 9/2-\sigma .                \tag{M6}
$$

Indeed separate $D M_W(B)[D_u]$ from $D M_W(B)[D B[Y_u]]$ and retain $D s[Y_u]M_W(B)$. The shift inserts the **summed** centered current divergence on the test, a separated null of top $9/2$ by Ward §1. Apply Contacts (1) to it in the original product with the actual remaining $B$ outputs. The other terms have a marked block from differentiation. In (M3) a connection costs one derivative, metric powers cost zero and the flat rule is homogeneous with parameter weight $-1/2$. Composition gives (M6).

As in Stress §§3–4, form the ordinary source maps with unit input multiplicities in Covariance. Later compositions use fresh profiles. Fix symmetric normal directions on every marked subset including the parameter slot, as in Stress, Lemma 2. Differentiate before restriction. Split derivatives on a marked set into normal derivatives and derivatives of its whole profile. A common derivative integrates to zero on a number. In $T$ use the exact label $w e_\mu$ for $w$ on $\partial_\mu$ of its test. Its class is $-P_\mu[w]$, with $P_\mu$ the distributional derivative of the output. Split that label at its new top and apply Contacts to its null part with **all unused blocks still present**. Each further nonzero incidence consumes a nonempty set and preserves the bound by addition of the excesses $\Delta_i-4$. This terminates. For a fixed final marked subset, its initial block, feeding blocks and successive incidences can be combined with every partition of the complement exactly once. This gives (M5), also when the marked subset ends in a number. It would be incorrect to drop a null output inside such a history.

**Initial degree.** By (M2), Pair, Theorems 2(b), 3, and Numbers, Theorem 1(b), on separated polynomial probes we have
$$
 (Y_u F_W)|_{h=0}
 =\big(S_u q_0+q_1[\theta_u(j);j]\big)F_W(0,j).
$$
Only the value and first stress derivative at zero enter. Subtract this equation from (M5) at $h=0$ and induct on the number of matter slots. At a first remaining coefficient all proper marked subsets have disappeared. There is just one centered field and a number times $\omega(W)$. The vacuum test first kills the numerical difference. The separated polynomial tests detect each field coefficient by Contacts §2. In coordinates consisting of a common point and differences $z$, use a prescribed common profile times $z^\beta/\beta!$ and a cutoff equal to one near $z=0$. This isolates each normal jet. Odd outputs require odd exterior probes, in particular for an even number of current inputs. Thus $C^{\rm rem}_u=0$ at $h=0$ as coefficient arrays, valid for every permitted exterior. The flat number has no weight-zero term. The shift differentiates its parameter, $q_0$ starts in degree two, and $\theta_u$ contains a current while $q_1[h;0]=0$. The intrinsic energy contribution of Numbers, Lemma 1, is zero by hypothesis.

**Induction in stress degree.** Set $R_{u,W}=Y_u F_W-\mathcal A_u F_W$. Using (M4) and $X_v F_W=0$ gives
$$
 X_v R_{u,W}=-R_{\widetilde u,W}-
      \big(X_v\mathcal A_u+\mathcal A_{\widetilde u}\big)F_W .
$$
Assume the marked fields vanish below stress degree $r_h\ge1$ for every matter list. Substituting $\widetilde u$ cannot lower this degree. The parenthesis vanishes below degree $r_h-1$ by testing with $W=1$, since $F_1(0)=1$. At degree $r_h-1$ the only contribution on the left inserts $K(v)$ in degree $r_h$ of $R_{u,W}$. At this fixed degree induct on the matter count as well. All lower matter coefficients of the parenthesis at degree $r_h-1$ vanish in the same induction. The equation now compares one centered output evaluated on $K(v)$ with a number times $\omega(W)$. The vacuum kills the number and the separated probes detect the field.

To see injectivity of this test, eliminate the **parameter** momentum of $u$ as in Stress (8). The stress momentum $p$ is independent even for a single stress and no matter. In normal coordinates based at the parameter position it differentiates just the stress profile. Any transfer of a total derivative is made with its actual label as above, or on the last detected class by the invertible change of normals. The field polynomial in this leg satisfies $p_a U_{ab}=0$ with $U_{ab}=U_{ba}$. A constant term must vanish. A linear coefficient $T_{abc}p_c$ would be symmetric in $a,b$ and antisymmetric in $a,c$, hence zero by cycling. By (M6) and $\Delta_{\rm out}\ge3$ there is at most one derivative. Thus the whole coefficient vanishes. This proves at all degrees
$$
                    Y_uF_W=\mathcal A_u F_W,\qquad
             X_v\mathcal A_u=-\mathcal A_{\widetilde u}.           \tag{M7}
$$
Only the vacuum series was inverted. All distributional arguments on product tests extend to arbitrary compact joint tests. Cover the allowed compact support by finitely many product boxes slightly enlargeable within the gap, apply a smooth partition of unity and use smooth tensor approximation there. Each operation has finite order at fixed degree.

**Symmetry of the number.** A rigid rotation on a plateau covering the supports of $u,h,j$ in (M7) gives infinitesimal spin invariance of the local functional, since $K(v)$ and all its derivatives vanish there. Exponentiation gives rigid spin invariance. Charge follows from the source law and the vacuum. A scalar requires an odd number of current sources. With the lift of inversion changing the undotted spin sign, $n_\varepsilon+n_{\bar\psi}+n_V+k$ is even. The total charge
$n_{\bar\psi}-n_\psi+n_{\bar\varepsilon}-n_\varepsilon+2n_f-2n_g$
vanishes modulo four. Twice the weight is the negative of this charge modulo four, as in Numbers, Lemma 1. The extra $h$ slots are neutral and inversion even. Thus (M6) gives precisely the allowed weights $0,2,4$.

**Reflection of the full law.** Here is a way to check the nonlinear entries without assuming a real choice of the auxiliary scalar in (M2). Reflect the flat restriction of (M7) in the reflection-compatible $F$, taking the reflected polynomial exteriors back to the right. The combined marked insertion is even. Compare the conjugate equation with (M7) for $u^\#$. The shifts coincide by §2. At a first differing matter degree the vacuum kills the scalar difference and the source difference inserts one field zero on separated probes. At positive matter degree (M6) allows top plus derivatives at most four. On transferring total momentum, the only classes needed are the six bilinears, their 24 first derivatives, the sixteen currents and the ten stresses. They are independent by §2. In particular the coefficient of the former total momentum on a bilinear is detected separately from its undifferentiated part. Hence the difference vanishes as a differential operator. This proves flat equivariance in both chiralities at once.

For the frame extension $e^\#=D\tau(e)D$, $d_\gamma^\#=\tau(d_\gamma)$ and $\omega_i^\#=d_i D\tau(\omega_i)D$. The identity $\overline{\mathsf S^{(s)}_{ab}}H_s=d_a d_b H_s\mathsf S^{(1-s)}_{ab}$ follows from the Clifford matrices. The Sylvester equations for $S_v,\dot e$ have unique formal solutions. Thus (M3) intertwines the same reflection at every order. In the vacuum we obtain
$$
 \mathcal A_u(\mathcal J)=F_1(\mathcal J)^{-1}Y_uF_1(\mathcal J),
 \qquad \mathcal A_{u^\#}(\mathcal J^\#)=\tau\mathcal A_u(\mathcal J).
$$
In an integral the reflected variable is changed back with absolute volume. This reality of the actual anomaly will be used in §6.

## 5. Closure before numerical subtraction

Take independent evenized parameters $u,t$. Write $c(u,t)$ for Uc (4), namely $c^\rho=-a\,\bar\varepsilon^{\dot\alpha}\varepsilon^\alpha t^\rho_{\alpha\dot\alpha}$ for the dotted parameter followed by the undotted one, zero for equal chiralities and extended by antisymmetry in the two transformations. Here $t^\rho$ denotes a spin tensor. Write $\eta_0$ for Uc (6) in its displayed Grassmann order, with both mirror terms and the reversed mixed order given by antisymmetry. It is linear in the current profiles and zero on bilinears. Put
$$
 \xi=e\,c(u,t),\qquad
 \eta=\eta_0(u,t,j/d_\gamma)+\rho_{\rm spin}(a_u)t
                               -\rho_{\rm spin}(a_t)u .            \tag{M8}
$$
We show that $\mathcal D=[Y_u,Y_t]-X_\xi-Y_\eta$ is zero as a vector field on the multiplet sources.

First, $\mathcal D$ is natural. Keep $\phi$ fixed when differentiating the pullback of §3. If $c_u=Q^{-1}Y_uQ$, differentiation of the transformed second parameter produces $-\rho_{\rm spin}(c_u)t'$. Thus pushing forward the bracket gives the bracket with frozen primed parameters plus
$-Y_{\rho_{\rm spin}(c_u)t'-\rho_{\rm spin}(c_t)u'}$.
By the transformation of $a_u$ in §3 precisely the same correction appears in pushing forward $Y_\eta$. The $X_\xi$ term transforms by the vector pullback and $\eta_0$ is tensorial. The corrections therefore cancel. This argument differentiates no coordinate system chosen as a function of a varying jet.

For an output coupled to a field of top $\Delta$, the derivative count on all inputs satisfies
$$
                           k\le5-\sigma-\Delta.                    \tag{M9}
$$
Composing the two bounds (M6) subtracts four at the inserted coordinate. The vector parameter uses both spinors without derivatives, and the spinor parameter in (M8) includes one current of weight $1/2$, giving the same count. By the chain rule and (M7),
$$
 \mathcal D F_W=
 \big(Y_u\mathcal A_t-Y_t\mathcal A_u-\mathcal A_\eta\big)F_W .    \tag{M10}
$$
This uses the Ward laws with their numbers still present. Substitution of a source-dependent parameter in a linear identity is allowed coefficientwise with the full derivative of each substituted profile.

**No stress inputs.** At $h=j=0$, Uc (4) gives the shift equality as a vector, including $+K(\xi)$. For the next degree we need the first stress derivative of the shift at $j=0$. On a symmetric test $H$ its current component is
$$
 \big((\operatorname{tr}H)\delta_{im}-H_{im}\big)\partial_m u
                       -(\partial_m H_{i\ell})u\mathsf S_{\ell m}.
$$
Indeed $\delta e=-H$, $\delta d_\gamma=\operatorname{tr}H$ and $\delta\omega_{i,\ell m}=\partial_mH_{i\ell}-\partial_\ell H_{im}$. This is $-C_u(p;\Theta(H))$ in Uc (3). In that contact the $-P G$ part gives $H_{i\ell}(p_m+k_m)u\mathsf S_{\ell m}$ in derivative symbols, where $k$ acts on $H$. By [Coinciding points](../overlap_coinciding_ward_dec25.md) (18) and (S2), the other part gives
$(H_{im}-\delta_{im}\operatorname{tr}H)p_m u-H_{i\ell}p_m u\mathsf S_{\ell m}$.
The sum with the subtraction sign gives the displayed variation for every $H$.

Consequently Uc (5) for one label $A$ is applicable as a vector equality. At first matter degree the expression before subtracting the shift of $\eta_0$ is
$$
 C_t(C_u(A))-C_u(C_t(A))+C_\xi(A)
            +C_u(D_t,A)-C_t(D_u,A).
$$
It equals $D_{\eta_0}$ by Uc (5)–(6), with the derivative on the entire product of tests. Both restoring matrices in (M8) vanish at $h=0$. This proves the first degree as an equality of differential operators. A test only in the separated quotient could miss a divergence at this step.

For at least two matter slots induct on their number. If all smaller coefficients of $\mathcal D$ vanish, (M10) with $W=1$ first gives zero for all smaller scalar coefficients. At the current degree the left side is one centered insertion, so again the vacuum kills the scalar. The insertion vanishes beside every separated polynomial detector. Here $\sigma\ge1$, and (M9) bounds total top by four. Change the independent profile momenta to one sum and all but one input momentum. Transfer the sum to the field by integration by parts. Only a bilinear can receive a derivative and it can receive only one. Independence in §2 separates all the undifferentiated outputs and these 24 derivatives, on each monomial of the remaining momenta. This recovers even the coefficient of the original sum momentum. Hence $\mathcal D$ vanishes as a profile operator in this degree.

**Positive stress degree.** At a first possible positive degree $r_h$, differentiate naturality of $\mathcal D$ with an infinitesimal pullback. At degree $r_h-1$ the only term left replaces a stress by $K(v)$. Variations of the output and of both parameters multiply lower coefficients. These are differential expressions at a point, so all profile momenta are independent. By §4 every nonzero monomial of such a transverse tensor requires at least two derivatives in each of the $r_h$ stress legs. Equation (M9) leaves only $r_h=1$, $\sigma=0$, $\Delta=3$, with both derivatives on the stress.

In this case (M10) again reduces to a centered singleton and a number, since the lower stress degrees of its scalar vanish by the vacuum equation. Give one parameter an arbitrary compact profile and the other the value one there, with the chosen spin components and independent odd marks. In a selected component of $H$ take a quadratic monomial divided by its multi-index factorial on a neighborhood of that support and cut it off inside the gap. This isolates any prescribed symmetric second derivative. The vacuum and separated probes of the six bilinear components kill the last possibility. Thus $\mathcal D=0$.

Together with Stress (4) and (M4) this proves Descent (D1). In (M10) take $W=1$ and cancel its invertible series to obtain $Y_u\mathcal A_t-Y_t\mathcal A_u=\mathcal A_\eta$. This completes (D2). In particular the physical bracket has been proved independently of scalar descent. Closure identifies the corresponding linear jet complex and checks the nonlinear table in the same convention.

## 6. A single scalar correction and the scope of the comparison

### The common prescription

Apply Descent, Theorem 2, using (M3)–(M10) and the flat linear terms of §3. It gives a local $L$ of weight at most four with no constant or singleton, $X_vL=0$ and $Y_uL=\mathcal A_u$. For a complex solution use
$$
 L^\star(\mathcal J)=\tau\big(L(\mathcal J^\#)\big),\qquad
 L_{\rm r}=\tfrac12(L+L^\star).
$$
The reflection identity at the end of §4 implies $Y_uL^\star=\mathcal A_u$ and $X_vL^\star=0$. We use that identity in addition to consistency. Conjugation alone would not preserve an arbitrary right side. This is a real-linear projection of a simultaneous solution for both chiralities. It preserves charge, spin invariance, the order bound and absence of singletons. Henceforth write $L$ for this real primitive.

Let $\pi$ keep the stress and project the other sources to their multiplet summands. It intertwines $X$ because the compensator depends only on $h$. Define
$$
       F^{\rm joint}_W=e^{-L\circ\pi} F_W .
$$
The chain rule proves (M1). On every polarized list the exponential sums all disjoint selections of numerical blocks multiplying the entire untouched complement. Its inverse uses the opposite exponent. Neither the map nor its inverse enlarges supports. Across a strict reflection gap the substitutions are separate, with conjugate reversed ordering. They give a congruence of the initial Gram forms, with the inverse on finite words as in Covariance §4. This preserves positivity on its given domain. No averaging of exponentiated moments is involved. This proves Theorem 3.

### Old low words through one stress

Here the exterior is restricted. Take a low word $W_{\rm old}$ of Pair §1 in the older $T_1$ fixed in §2. Each group is a completed product of fields in the **whole** $V_3\oplus V_{7/2}$, possibly coinciding inside the group. Groups are separated from each other and from the active tests. Define
$$
 \begin{aligned}
 W_{\rm old}&=\prod_\lambda T_1\!\left(\prod_{i\in I_\lambda} A_i\right)(\Phi_\lambda),\\
 W_*&=(r W_{\rm old})_{T^*}
   =\prod_\lambda T^*\!\left(\prod_{i\in I_\lambda}r A_i\right)(\Phi_\lambda)
 \end{aligned}
$$
in the given order. The empty word is included. There are no observation reads or higher exterior labels in this comparison. Express the active inputs by the same singleton map and identify $\mathsf h=h$. With the exterior **held at this value**, Comparison (1) gives
$Z_1[\mathsf h,j;W_{\rm old}]=e^{u_{\rm old}[h;j]}F^*_{W_*}(h,j)\pmod{h^2}$.
The local $u_{\rm old}$ has one stress and positive matter degree. Consequently (M2) gives
$$
 \boxed{\begin{aligned}
 F^{\rm joint}_{W_*}(h,j)
   &=e^{\Delta_0[j]+\Delta_1[h;j]}\,
       Z_1[\mathsf h,j;W_{\rm old}]\pmod{h^2},\\
 \Delta_0&=q_0-L_0,\qquad
 \Delta_1=q_1-L_1-u_{\rm old}.
 \end{aligned}}                     \tag{M11}
$$
Here $L_i$ denotes stress degree $i$ on the multiplet. The sign of $u_{\rm old}$ follows from expressing the common moment in terms of the old one. This holds at every matter degree, without a restriction on the two chirality counts, by Comparison §§2–3. Truncation is after expansion on sublists. Each exponent has derivative order at most $4-\sigma$ on the indicated list.

In particular the subscript on the left does **not** direct one to reevaluate the exterior in the joint prescription. If a current pair inside a group is changed from $T^*$ to the joint product, its scalar difference $(q_0-L_0)_{\rm pair}$ adds that coefficient times the moment with the pair removed. An active exponential cannot supply this term. For multiplet-only low groups use the inverse exponential $e^{-(q_0-L_0)}$ separately on each exterior group to express $W_*$ using joint products. For complementary odd pairs even a $V_3$ discrepancy is allowed. Use their full field and number changes instead, or leave $W_*$ as displayed. For example the freedom in Numbers, Theorem 1(c), includes a change of $q_0$ up to sign with a nonzero $\psi\,\partial\bar\psi$ term. Adding the same flat kernel pair of numbers to the older and auxiliary products preserves the flat supercurrent equations and their comparison, but changes a coinciding mixed exterior on suitable tests. Thus the fixed-exterior qualification matters even within the flat zero-remainder family.

Comparison (4) gives $u_{\rm old}[\theta_u(j);j]=0$. By (M7) at zero stress and $Y_uL=\mathcal A_u$ we obtain
$$
                  S_u\Delta_0+\Delta_1[\theta_u(j);j]=0 .
$$
Equivalently differentiate (M11) in the flat Ward direction with empty exterior, using the zero remainder of Numbers, Theorem 1(b). For a different old prescription with remainder $a^1_u$ in the same flat source law, the corresponding equation would have right side $-a^1_u$. For instance adding $\int\operatorname{tr}(h)fg$ to the old exponent preserves (S1)–(S3) but adds $\int\operatorname{tr}(\theta_u(j))fg$ to its supercurrent remainder, nonzero for suitable independent tests. Finally, if $F^*$ is replaced by $e^\ell F^*$ with the kernel term of §2, both $q_1$ and $u_{\rm old}$ must be decreased by $\ell$. Changing only one of these comparisons would leave a spurious factor at general $h$.

### More stress insertions

There is a concrete obstruction to extending (M11) by numbers alone in the same coordinate. Consider the common product $T_A$ of [Applications](../overlap_dimension_four_applications_dec27.md) §1. It uses $e^{u_{\rm old}}F^*$ to all degrees with the stated extension. Its pure stress pair still satisfies Uc (9) by Pair, Theorem 2(b). For one $K=K(v)$ and one symmetric $H$, put $\Omega=(A-A^t)/2$. Modulo a number the stress output profiles of that prescription and the inverse-metric law are respectively
$$
 \begin{aligned}
 P_A(v,H)&=-v\cdot\partial H+[\Omega,H]
             -\tfrac12(\operatorname{tr}K)H-\tfrac12(\operatorname{tr}H)K,\\
 P_g(v,H)&=-v\cdot\partial H+AH+HA^t .
 \end{aligned}
$$
Indeed Uc (9) gives $-\partial_i(v^i H)$, the spin commutator and the trace correction $\big((\operatorname{tr}K)H-(\operatorname{tr}H)K\big)/2$. The second line is minus the linear variation of $h$ in $X_v$. In particular
$$
 P_g(v,H)-P_A(v,H)=Q(K,H)=KH+HK+\tfrac12\big((\operatorname{tr}K)H+(\operatorname{tr}H)K\big).
$$
For $v=x$ near the support of $H=fI$ this gives $6\Theta^\mu{}_\mu(f)$ as an insertion. Subtracting the vacuum reading times $\omega(W)$ removes the number. The trace is detectable by §2, and one can taper $v$ before the detector. Thus the field difference survives.

In fact this fixes the field part of the whole pure pair in the separated quotient. Subtract the stress output on $Q$ from the difference of the two pair prescriptions. Its remaining field block on two symmetric tests is zero on $K(v),H$ after subtracting the vacuum multiple. Anchor at $H$ to keep the first momentum independent. The budget is four, so a field leaves at most one derivative. The transverse argument of §4 kills this block. This calculation is on a last detected output. Any null part in a different lift must still be transported at higher degrees.

If the old pair response is desired, the real equivariant reparametrization
$$
 h=\phi(H)=H-\tfrac12 Q(H,H)=H-H^2-\tfrac12(\operatorname{tr}H)H
$$
subtracts this difference at the pair by the chain rule. It has an arity inverse and keeps the zero- and one-stress coefficients. Both vector fields must then be pulled back, including $(D\phi_H)^{-1}$ on the stress output. This choice neither fixes the pair number nor determines the old higher products. The agreement of the pair field term in the new chart does not establish the higher Ward laws for $T_A$.

For an all-degree translation write $F^{\rm joint}_W=e^{s_{\rm J}}M_W(B_{\rm J})$ on the full representatives, with $s_{\rm J}=s-L\circ\pi$ and $B_{\rm J}=B$. Recover $M_W$ by substituting $B_{\rm J}^{-1}$ and multiplying by $\exp(-s_{\rm J}\circ B_{\rm J}^{-1})$. Use Orders (4) first for other original labels, including all incident null contacts, and restore singleton means when undoing centering. This does not invert a quotient projection.

For the multiplet the forward translation can also be made on the original **independent** polynomial columns. Expand every $B_{\rm J}$ output in the original $T$ by its actual profile derivatives. Denote the resulting map by $\bar B$, with linear part $i$ the multiplet inclusion, and the centered exponent by $\bar s$. All surviving tops are at most four. There is a filtered differential left inverse $p$ of $i$ by the triangular argument of Inverse (2) and the sixteen-component rank above. Explicitly, read the independent stress components at top four, subtract their lower contributions, then project the remaining low profiles. On independent sources $\zeta$ use
$$
 C(\zeta)=\zeta+\bar B(p\zeta)-i p\zeta,\qquad d(\zeta)=\bar s(p\zeta).
$$
Then $C(i\mathcal J)=\bar B(\mathcal J)$, $C_1=\mathrm{id}$ and $d=O(\zeta^2)$. The derivative in a lower contribution spends the corresponding difference in tops. These are admissible maps by [Null operators](../overlap_schedule_null_operators_dec26.md), Proposition 1. For another presentation $G_W=e^t M^{\rm ind}_W(C_0)$ on the same centered independent columns, $C_0$ invertible, the exact formula on the multiplet is
$$
 F^{\rm joint}_W=
  \exp\!\big(\bar s-t\circ C_0^{-1}\circ\bar B\big)
                    G_W(C_0^{-1}\circ\bar B).
$$
For the two integrations use [Dimension-four comparison](../overlap_dimension_four_comparison_dec27.md) (1) and Inverse (5)–(6) on their common polynomial domain, including the chosen extensions and transport of the exterior. This generally involves field changes.

Throughout this translation a derivative already in an original label acts before restrictions. There is no additional requirement identifying a new independent gradient density with the flat derivative operation in all changed products. For example, for $D_0 k=-\partial_i k^i$ on a scalar gradient test, the flat vector and scalar density actions give
$D_0(T_vk)-T_v(D_0 k)=-\partial_i(K^i{}_b k^b)$.
This follows by comparing $-\Omega k$ with $-Ak$ in the vector-density law. Imposing both actions and the unchanged flat identification next to a stress would force the scalar singleton on this difference to vanish. A local dilation contradicts gradient independence. The profile convention in $T$ avoids this extra requirement.

### Measured words and original currents

Two applications have distinct domains.

* On the physical words of [Evaluation](../overlap_joint_covariance_evaluation_dec27.md) (1)–(3), evaluate the **whole** ordered measured coefficient on its common graph, with the graded sign and all its joint contacts. These measured positions may overlap polynomial supports. Polynomial derivatives, diagonal restrictions, permutations and compact scalar integrations commute with that evaluation by (3) there and [Measured stress](../overlap_joint_stress_measured_dec27.md) §1, increasing the smooth order for the fixed list. Apply the polarized linear identities to the resulting polynomial test. Other polynomial spectators still require the gap unless included as active labels in the domain of the law. This gives no Ward action on an arbitrary fixed history or on a separately displaced edge.
* For a microscopic realization use the independent-column change above **before** the event expansion of [Events](../overlap_original_current_events_dec27.md) §4 and [Prescription](../overlap_original_current_prescription_dec27.md) §§1–5. Keep the numerical exponential on every complementary list, the original labels on surviving positions and the inherited batches. Omit events internal to a single merged position or missing a consumed label. The bound $4-\sigma\le4$ permits at most six mutually separated original clover currents per surviving field, plus scalar terms, even for arbitrarily many stress inputs. Use the specified common slow exhaustion and the fixed graph, finite lists of fixed positive nested ternary widths, lifts, shared paths, margins and combined equation subtractions on the domains there. The six-current bound concerns the surviving inputs through top four. Additional higher positions can require fields at the common retained level. Fix the event data before the inner resolutions $q_4,q_{7/2},q_3$, retained level and cutoff, removing the resolutions from the inside. The coefficients of the initial change are fixed at the selected limit. This is a realization of completed moments, with no finite-cutoff Ward identity for the new coordinates assumed.

For the distinguished current apply the derivative or centered difference to the original test before the full change. Keep both $\sharp$ and $\flat$ pieces, the actual finite projections even in consumed blocks and the combined counterterms of [Original Ward](../overlap_original_current_ward_dec27.md) (3). [Matrix](../overlap_original_current_matrix_dec27.md) (6)–(7) compares the combined modified row with the matching gauge completion. The limit $q_N\to1$ alone does not permit dropping $(1-q_N)\mathcal E_2$ separately.

The direct comparison of Original Ward §4 uses **two physical positions only**. With the measured rows of [Readings](../overlap_original_current_readings_dec27.md) §§1–2, subtract $\mathcal L_N^{\rm test}\nu^0$ in source order, keeping the actual unmarked joint measure with all other sources. The sign is positive in field order. For a change by $+v$ in the bilinear field block in field order, use the negative shift of Readings (7) on the actual finite rows, including the quadrature ratio. On the common cutoff refinement of [Measured bilinear](../overlap_bilinear_measured_contact_dec27.md), Proposition 3, at each sufficiently large selected period, Readings (8) on axial inputs gives the negative axial matrix in the measured spin basis. Pulling both slots back by $C^{-1}$ gives the opposite of the single axial contact in field order, so in the limit this correction agrees with matching the inserted bilinear separately. A pure number needs no mixed correction. Additional physical positions use the full prescription. This comparison supplies neither vanishing of unsubtracted readings nor separate limits for every microscopic variation. No assertion about other state selections, unprescribed numerical schemes or zero-density source sectors follows from (M1).
